# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_errors_ts_JsBrowserErrors_284a663127(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6572726f72735f7473_s4a7342726f777365724572726f72735f353630"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_factory_06c8aaa93d(self):
        return self._cell(0)

    @property
    def _slot_observe_74e892c911(self):
        return self._cell(1)

_linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8 = False
def fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8(state, local_t2p_l0_f2d30b3280_0):
    "Generated function: fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8"
    global _linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0
                        _stmt_stack[-1].append(value_2)
                        def value_3():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_errors_ts_t2p_static_fn_7_9f27a07e67(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_7_9f27a07e67, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_7_9f27a07e67), (state, ))
                        value_4 = _roots.keep(value_3())
                        value_5 = _roots.keep(Type_t2p_rt_browser_errors_ts_JsBrowserErrors_284a663127(value_2, value_4))
                        local_t2p_l1_135d58562b_5 = _roots.bind(_Cell(value_5))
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
                    value_7 = _roots.keep(local_t2p_l1_135d58562b_5)
                    value_8 = value_7
                local_t2p_l2_2f5406a576_8 = _roots.bind(_Cell(value_8))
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
                value_10 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504(state, capture0, _Cell(argument1))
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        return value_12(value_14)
                    return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504), (state, capture0,))
                value_15 = _roots.keep(value_12(value_11))
                value_16 = value_15
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc(1, (value_16,))
                _stmt_stack[-1].append(value_17)
                local_t2p_l3_4724bf89c3_17 = _roots.bind(_Cell(value_17))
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
                value_19 = None
                try:
                    value_21 = local_t2p_l2_2f5406a576_8.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l3_4724bf89c3_17.get()
                if value_19 is not None:
                    raise value_19
                value_20._cell(0).value = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("Error")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_26, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l4_683efe3e44_29 = _roots.bind(_Cell(value_29))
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
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_31)
                local_t2p_l5_b0cb50bf84_31 = _roots.bind(_Cell(value_31))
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
                value_33 = local_t2p_l4_683efe3e44_29.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("Error.constructor")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("captureStackTrace")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("value")
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l3_4724bf89c3_17.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l4_683efe3e44_29.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _roots.keep(local_t2p_l5_b0cb50bf84_31)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _storage._copy_dd13e61ea76522(value_45, True)
                        value_47 = _Cell(value_46)
                        value_48 = capture1.get()
                        value_49 = _storage._copy_e18b50ad06c684(value_48, True)
                        value_50 = _Cell(value_49)
                        value_51 = capture2.get()
                        value_52 = _Cell(value_51)
                        return value_44(value_47, value_50, value_52)
                    return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5), (state, capture0, capture1, capture2,))
                value_53 = _roots.keep(value_44(value_39, value_41, value_43))
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_34, value_35, value_36, value_37, value_54)
                _stmt_stack[-1].append(value_55)
                local_t2p_l5_b0cb50bf84_31.value = value_55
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
                        value_56 = [_Cell(item) for item in ("Error", "TypeError", "RangeError", "SyntaxError", "ReferenceError",)]
                        value_57 = _Vector(value_56, 5)
                        local_t2p_l6_67104717c4_57 = _roots.bind(_Cell(value_57))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = _roots.keep(local_t2p_l6_67104717c4_57)
                    value_60 = value_59
                local_t2p_l7_cf2c831fd4_60 = value_60
                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_60)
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
                try:
                    local_t2p_l8_73d7c64049_61 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_63 = local_t2p_l8_73d7c64049_61
                            value_64 = local_t2p_l7_cf2c831fd4_60
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            value_66 = len(value_65.cells)
                            value_67 = int(value_66) & ((1 << 64) - 1)
                            value_68 = float(value_67)
                            value_69 = value_63 < value_68
                            value_70 = value_69
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_70:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_71 = local_t2p_l7_cf2c831fd4_60
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    value_73 = local_t2p_l8_73d7c64049_61
                                    value_74 = value_73
                                    if math.isnan(value_74):
                                        value_74 = 0
                                    elif math.isinf(value_74):
                                        value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                    else:
                                        value_74 = int(value_74)
                                    value_75 = int(value_74) & ((1 << 64) - 1)
                                    if value_75 < 0 or value_75 >= len(value_72.cells):
                                        raise PortableFault(1, None)
                                    value_76 = value_72.cells[value_75].get()
                                    local_t2p_l9_48b1474cb7_76 = value_76
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l0_f2d30b3280_0.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = local_t2p_l9_48b1474cb7_76
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(False)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_79, value_81, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    local_t2p_l10_bfb1783f2d_83 = _roots.bind(_Cell(value_83))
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
                                    value_85 = local_t2p_l9_48b1474cb7_76
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_eb6345e9da(state, value_86)
                                    _stmt_stack[-1].append(value_87)
                                    local_t2p_l11_3de17e38ad_87 = _roots.bind(_Cell(value_87))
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
                                    value_89 = local_t2p_l10_bfb1783f2d_83.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = value_89.tag
                                    value_91 = value_90 == 7
                                    if value_91:
                                        def value_92():
                                            nonlocal local_t2p_l8_73d7c64049_61, local_t2p_l9_48b1474cb7_76
                                            with _roots.heap.statement_context:
                                                value_93 = None
                                                try:
                                                    value_95 = local_t2p_l10_bfb1783f2d_83.get()
                                                    _stmt_stack[-1].append(value_95)
                                                    if value_95.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_96 = value_95._read(0)
                                                    _stmt_stack[-1].append(value_96)
                                                    if value_96 is None:
                                                        raise PortableFault(1, None)
                                                    value_97 = value_96.get()
                                                    _stmt_stack[-1].append(value_97)
                                                    value_94 = value_97
                                                except PortableFault as value_98:
                                                    value_93 = value_98
                                                    value_94 = None
                                                value_99 = local_t2p_l9_48b1474cb7_76
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = local_t2p_l10_bfb1783f2d_83.get()
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell(value_101)
                                                _stmt_stack[-1].append(value_102)
                                                def value_103(capture0):
                                                    def invoke(argument1, argument2):
                                                        return fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef(state, capture0, _Cell(argument1), _Cell(argument2))
                                                    def clone():
                                                        value_104 = capture0.get()
                                                        value_105 = _storage._copy_e18b50ad06c684(value_104, True)
                                                        value_106 = _Cell(value_105)
                                                        return value_103(value_106)
                                                    return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef), (state, capture0,))
                                                value_107 = _roots.keep(value_103(value_102))
                                                value_108 = _Cell(value_107)
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = local_t2p_l2_2f5406a576_8.get()
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = _Cell(value_109)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = local_t2p_l3_4724bf89c3_17.get()
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = _Cell(value_111)
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = local_t2p_l4_683efe3e44_29.get()
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = _Cell(value_113)
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = local_t2p_l9_48b1474cb7_76
                                                value_116 = _Cell(value_115)
                                                _stmt_stack[-1].append(value_116)
                                                def value_117(capture0, capture1, capture2, capture3):
                                                    def invoke(argument4, argument5):
                                                        return fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                                    def clone():
                                                        value_118 = capture0.get()
                                                        value_119 = _Cell(value_118)
                                                        value_120 = capture1.get()
                                                        value_121 = _storage._copy_dd13e61ea76522(value_120, True)
                                                        value_122 = _Cell(value_121)
                                                        value_123 = capture2.get()
                                                        value_124 = _storage._copy_e18b50ad06c684(value_123, True)
                                                        value_125 = _Cell(value_124)
                                                        value_126 = capture3.get()
                                                        value_127 = _Cell(value_126)
                                                        return value_117(value_119, value_122, value_125, value_127)
                                                    return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743), (state, capture0, capture1, capture2, capture3,))
                                                value_128 = _roots.keep(value_117(value_110, value_112, value_114, value_116))
                                                value_129 = _Cell(value_128)
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = local_t2p_l11_3de17e38ad_87.get()
                                                _stmt_stack[-1].append(value_130)
                                                if value_130 is None:
                                                    raise PortableFault(1, None)
                                                value_131 = value_130.get()
                                                _stmt_stack[-1].append(value_131)
                                                value_132 = (value_131._fields[2].get() if value_131._addressed & (1 << 2) else value_131._fields[2])
                                                value_133 = _Cell(value_132)
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_100, value_108, value_129, value_133])
                                                _stmt_stack[-1].append(value_134)
                                                if value_93 is not None:
                                                    raise value_93
                                                value_94._cell(5).value = _storage._store_1ace6f09ebc9cd(value_94._cell(5).value, value_134)
                                        value_92()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_135 = local_t2p_l8_73d7c64049_61
                                value_136 = value_135 + 1.0
                                local_t2p_l8_73d7c64049_61 = value_136
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_137 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("Error")
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(True)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_138, value_139, value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell("Error.prototype")
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("toString")
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("value")
                _stmt_stack[-1].append(value_145)
                def value_146():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_146()
                    return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9), (state, ))
                value_147 = _roots.keep(value_146())
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_142, value_143, value_144, value_145, value_148)
                _stmt_stack[-1].append(value_149)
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
                value_150 = local_t2p_l2_2f5406a576_8.get()
                _roots.operands[0].append(value_150)
                return value_150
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

def fn_t2p_rt_browser_errors_ts_t2p_static_fn_7_9f27a07e67(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1) -> None:
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_7_9f27a07e67"
    with state._heap.frame(state, (local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504 = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504 = True
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l15_c11a0aeb31_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_4, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5 = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5 = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l16_0ee134e0ea_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l21_5df930dc86_8 = value_8
                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_8)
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
                value_10 = local_t2p_l20_414de710bd_4.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l22_ac72df1520_13 = value_13
                _roots.scopes[-1].append(local_t2p_l22_ac72df1520_13)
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
                value_15 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l17_abcbcd630c_1.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_19 = local_t2p_l20_414de710bd_4.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = local_t2p_l22_ac72df1520_13
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_25)
                                    if value_26:
                                        value_28 = local_t2p_l22_ac72df1520_13
                                        value_27 = value_28
                                    else:
                                        value_29 = local_t2p_l18_8601e4b9fd_2.get()
                                        _stmt_stack[-1].append(value_29)
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_27 = value_30
                                    value_31 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _roots.keep(_Vector([value_23, value_31], 2))
                                    local_t2p_l23_70c7383ef8_32 = _roots.bind(_Cell(value_32))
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
                                value_34 = _roots.keep(local_t2p_l23_70c7383ef8_32)
                                value_35 = value_34
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCaptureStackTrace_10854_65a0015403(state, value_18, value_36)
                            _stmt_stack[-1].append(value_37)
                            raise _Return(value_37)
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
                    except _Thrown as value_16:
                        raise
                except BaseException as value_16:
                    value_15 = value_16
                if not isinstance(value_15, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_15):
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l21_5df930dc86_8
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, value_39)
                                _stmt_stack[-1].append(value_40)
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
                    except BaseException as value_16:
                        value_15 = value_16
                if value_15 is not None:
                    raise value_15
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

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef = True
    with state._heap.frame(state, (local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24_80c640f929_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l26_3953cfda15_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743 = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, local_t2p_l31_c45a39a612_4, local_t2p_l32_adacdc6612_5):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743, unit_3e8550d7330a, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743 = True
    with state._heap.frame(state, (local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, local_t2p_l31_c45a39a612_4, local_t2p_l32_adacdc6612_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l28_fa5f01525c_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l33_2273933e52_9 = value_9
                _roots.scopes[-1].append(local_t2p_l33_2273933e52_9)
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
                value_11 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l31_c45a39a612_4.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l32_adacdc6612_5.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsErrorInitialize_103889__bcdac6f967(state, value_14, value_16)
                            _stmt_stack[-1].append(value_17)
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
                            value_18 = local_t2p_l31_c45a39a612_4.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = value_18.tag
                            value_20 = value_19 == 7
                            if value_20:
                                with _roots.heap.scope_context:
                                    try:
                                        value_21 = local_t2p_l31_c45a39a612_4.get()
                                        if value_21.tag != 7:
                                            raise PortableFault(1, None)
                                        value_22 = value_21._read(0)
                                        if value_22 is None:
                                            raise PortableFault(1, None)
                                        value_23 = value_22.get()
                                        value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                                        local_t2p_l34_ff37ecc8ca_24 = _roots.bind(_Cell(value_24))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        def value_26():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_27 = _Vector([], 0)
                                                    local_t2p_l35_b2aa569bbd_27 = _roots.bind(_Cell(value_27))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_29 = _roots.keep(local_t2p_l35_b2aa569bbd_27)
                                                value_30 = value_29
                                            return value_30
                                        value_31 = _roots.keep(value_26())
                                        local_t2p_l36_817f2a98e4_31 = _roots.bind(_Cell(value_31))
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
                                        value_33 = _Cell("BrowserError.instance")
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domProper_3b4846cf47(state, value_33)
                                        _stmt_stack[-1].append(value_34)
                                        local_t2p_l37_91a9f6584d_34 = _roots.bind(_Cell(value_34))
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
                                        def value_36():
                                            try:
                                                local_t2p_l38_1ba6fabe56_36 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_38 = local_t2p_l38_1ba6fabe56_36
                                                        value_39 = local_t2p_l37_91a9f6584d_34.get()
                                                        if value_39 is None:
                                                            raise PortableFault(1, None)
                                                        value_40 = value_39.get()
                                                        value_41 = len(value_40.cells)
                                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                                        value_43 = float(value_42)
                                                        value_44 = value_38 < value_43
                                                        value_45 = value_44
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_45:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_46 = local_t2p_l37_91a9f6584d_34.get()
                                                                if value_46 is None:
                                                                    raise PortableFault(1, None)
                                                                value_47 = value_46.get()
                                                                value_48 = local_t2p_l38_1ba6fabe56_36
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
                                                                value_51 = value_47.cells[value_50].get()
                                                                local_t2p_l39_f5e4bdac94_51 = value_51
                                                                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_51)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_53 = local_t2p_l39_f5e4bdac94_51
                                                                if value_53 is None:
                                                                    raise PortableFault(1, None)
                                                                value_54 = value_53.get()
                                                                _stmt_stack[-1].append(value_54)
                                                                value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                                                                value_56 = value_55 != "stack"
                                                                value_57 = value_56
                                                                if not value_56:
                                                                    value_58 = local_t2p_l39_f5e4bdac94_51
                                                                    if value_58 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_59 = value_58.get()
                                                                    _stmt_stack[-1].append(value_59)
                                                                    value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                                                                    value_57 = value_60
                                                                if value_57:
                                                                    with _roots.heap.statement_context:
                                                                        value_61 = _Cell("t2p: unexpected native browser Error instance inventory")
                                                                        _stmt_stack[-1].append(value_61)
                                                                        value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_61)
                                                                        _stmt_stack[-1].append(value_62)
                                                                        raise _Return(value_62)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_63 = local_t2p_l36_817f2a98e4_31.get()
                                                                _stmt_stack[-1].append(value_63)
                                                                if value_63 is None:
                                                                    raise PortableFault(1, None)
                                                                value_64 = value_63.get()
                                                                _stmt_stack[-1].append(value_64)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_65 = local_t2p_l39_f5e4bdac94_51
                                                                        if value_65 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_66 = value_65.get()
                                                                        _stmt_stack[-1].append(value_66)
                                                                        value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                                                                        value_68 = _Cell(value_67)
                                                                        _stmt_stack[-1].append(value_68)
                                                                        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_68)
                                                                        _stmt_stack[-1].append(value_69)
                                                                        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                                                        _stmt_stack[-1].append(value_70)
                                                                        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                                                        _stmt_stack[-1].append(value_71)
                                                                        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                                                        _stmt_stack[-1].append(value_72)
                                                                        value_73 = local_t2p_l39_f5e4bdac94_51
                                                                        if value_73 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_74 = value_73.get()
                                                                        _stmt_stack[-1].append(value_74)
                                                                        value_75 = (value_74._fields[5].get() if value_74._addressed & (1 << 5) else value_74._fields[5])
                                                                        value_76 = local_t2p_l39_f5e4bdac94_51
                                                                        if value_76 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_77 = value_76.get()
                                                                        _stmt_stack[-1].append(value_77)
                                                                        value_78 = (value_77._fields[2].get() if value_77._addressed & (1 << 2) else value_77._fields[2])
                                                                        value_79 = local_t2p_l39_f5e4bdac94_51
                                                                        if value_79 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_80 = value_79.get()
                                                                        _stmt_stack[-1].append(value_80)
                                                                        value_81 = (value_80._fields[3].get() if value_80._addressed & (1 << 3) else value_80._fields[3])
                                                                        value_82 = local_t2p_l39_f5e4bdac94_51
                                                                        if value_82 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_83 = value_82.get()
                                                                        _stmt_stack[-1].append(value_83)
                                                                        value_84 = (value_83._fields[4].get() if value_83._addressed & (1 << 4) else value_83._fields[4])
                                                                        value_85 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_69, value_70, value_71, value_72, value_75, value_78, value_81, value_84, ""))
                                                                        local_t2p_l40_8779ef86a9_85 = _roots.bind(_Cell(value_85))
                                                                    value_87 = _roots.keep(local_t2p_l40_8779ef86a9_85)
                                                                    value_88 = value_87
                                                                value_89 = value_64.capacity
                                                                try:
                                                                    value_64.cells.append(_Cell(value_88))
                                                                    value_90 = len(value_64.cells)
                                                                    value_64.capacity = value_89 if value_90 <= value_89 else max(value_90, max(1, value_89 * 2))
                                                                    if value_64.capacity != value_89:
                                                                        value_64.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_91 = local_t2p_l38_1ba6fabe56_36
                                                            value_92 = value_91 + 1.0
                                                            local_t2p_l38_1ba6fabe56_36 = value_92
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_36()
                                    with _roots.heap.statement_context:
                                        def value_93():
                                            try:
                                                local_t2p_l41_2e65edf862_93 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_95 = local_t2p_l41_2e65edf862_93
                                                        value_96 = local_t2p_l34_ff37ecc8ca_24.get()
                                                        if value_96 is None:
                                                            raise PortableFault(1, None)
                                                        value_97 = value_96.get()
                                                        value_98 = len(value_97.cells)
                                                        value_99 = int(value_98) & ((1 << 64) - 1)
                                                        value_100 = float(value_99)
                                                        value_101 = value_95 < value_100
                                                        value_102 = value_101
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_102:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_103 = local_t2p_l36_817f2a98e4_31.get()
                                                            _stmt_stack[-1].append(value_103)
                                                            if value_103 is None:
                                                                raise PortableFault(1, None)
                                                            value_104 = value_103.get()
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = local_t2p_l34_ff37ecc8ca_24.get()
                                                            _stmt_stack[-1].append(value_105)
                                                            if value_105 is None:
                                                                raise PortableFault(1, None)
                                                            value_106 = value_105.get()
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = local_t2p_l41_2e65edf862_93
                                                            value_108 = value_107
                                                            if math.isnan(value_108):
                                                                value_108 = 0
                                                            elif math.isinf(value_108):
                                                                value_108 = ((1 << 64) - 1) if value_108 > 0 else 0
                                                            else:
                                                                value_108 = int(value_108)
                                                            value_109 = int(value_108) & ((1 << 64) - 1)
                                                            if value_109 < 0 or value_109 >= len(value_106.cells):
                                                                raise PortableFault(1, None)
                                                            value_110 = value_106.cells[value_109].get()
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = value_104.capacity
                                                            try:
                                                                value_104.cells.append(_Cell(value_110))
                                                                value_112 = len(value_104.cells)
                                                                value_104.capacity = value_111 if value_112 <= value_111 else max(value_112, max(1, value_111 * 2))
                                                                if value_104.capacity != value_111:
                                                                    value_104.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_113 = local_t2p_l41_2e65edf862_93
                                                            value_114 = value_113 + 1.0
                                                            local_t2p_l41_2e65edf862_93 = value_114
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_93()
                                    _stmt_stack.append([])
                                    try:
                                        value_115 = local_t2p_l31_c45a39a612_4.get()
                                        _stmt_stack[-1].append(value_115)
                                        if value_115.tag != 7:
                                            raise PortableFault(1, None)
                                        value_116 = value_115._read(0)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = local_t2p_l36_817f2a98e4_31.get()
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsReplaceProperties_4673__500cf1ac78(state, value_117, value_119)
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
                                        value_121 = local_t2p_l29_4c5d1997b2_2.get()
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = _Cell(value_121)
                                        _stmt_stack[-1].append(value_122)
                                        def value_123():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_124 = local_t2p_l31_c45a39a612_4.get()
                                                    value_125 = _Cell(value_124)
                                                    value_126 = _Vector([value_125], 1)
                                                    local_t2p_l42_cf6373f4d7_126 = _roots.bind(_Cell(value_126))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_128 = _roots.keep(local_t2p_l42_cf6373f4d7_126)
                                                value_129 = value_128
                                            return value_129
                                        value_130 = _roots.keep(value_123())
                                        value_131 = _Cell(value_130)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCaptureStackTrace_10854_65a0015403(state, value_122, value_131)
                                        _stmt_stack[-1].append(value_132)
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
                                        local_t2p_l43_afdf41e8b9_132 = ""
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        def value_134():
                                            nonlocal local_t2p_l43_afdf41e8b9_132
                                            try:
                                                local_t2p_l44_98e87f3811_134 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_136 = local_t2p_l44_98e87f3811_134
                                                        value_137 = local_t2p_l34_ff37ecc8ca_24.get()
                                                        if value_137 is None:
                                                            raise PortableFault(1, None)
                                                        value_138 = value_137.get()
                                                        value_139 = len(value_138.cells)
                                                        value_140 = int(value_139) & ((1 << 64) - 1)
                                                        value_141 = float(value_140)
                                                        value_142 = value_136 < value_141
                                                        value_143 = value_142
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_143:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_144 = local_t2p_l34_ff37ecc8ca_24.get()
                                                                if value_144 is None:
                                                                    raise PortableFault(1, None)
                                                                value_145 = value_144.get()
                                                                value_146 = local_t2p_l44_98e87f3811_134
                                                                value_147 = value_146
                                                                if math.isnan(value_147):
                                                                    value_147 = 0
                                                                elif math.isinf(value_147):
                                                                    value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                                                                else:
                                                                    value_147 = int(value_147)
                                                                value_148 = int(value_147) & ((1 << 64) - 1)
                                                                if value_148 < 0 or value_148 >= len(value_145.cells):
                                                                    raise PortableFault(1, None)
                                                                value_149 = value_145.cells[value_148].get()
                                                                local_t2p_l45_43479e4ff3_149 = value_149
                                                                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_149)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_151 = local_t2p_l45_43479e4ff3_149
                                                                if value_151 is None:
                                                                    raise PortableFault(1, None)
                                                                value_152 = value_151.get()
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = (value_152._fields[0].get() if value_152._addressed & (1 << 0) else value_152._fields[0])
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = value_153.tag
                                                                value_155 = value_154 == 4
                                                                value_156 = value_155
                                                                if value_155:
                                                                    value_157 = local_t2p_l45_43479e4ff3_149
                                                                    if value_157 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_158 = value_157.get()
                                                                    _stmt_stack[-1].append(value_158)
                                                                    value_159 = (value_158._fields[0].get() if value_158._addressed & (1 << 0) else value_158._fields[0])
                                                                    _stmt_stack[-1].append(value_159)
                                                                    if value_159.tag != 4:
                                                                        raise PortableFault(1, None)
                                                                    value_160 = value_159._read(0)
                                                                    value_161 = value_160 == "message"
                                                                    value_156 = value_161
                                                                value_162 = value_156
                                                                if value_156:
                                                                    value_163 = local_t2p_l45_43479e4ff3_149
                                                                    if value_163 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_164 = value_163.get()
                                                                    _stmt_stack[-1].append(value_164)
                                                                    value_165 = (value_164._fields[4].get() if value_164._addressed & (1 << 4) else value_164._fields[4])
                                                                    value_166 = not (value_165)
                                                                    value_162 = value_166
                                                                value_167 = value_162
                                                                if value_162:
                                                                    value_168 = local_t2p_l45_43479e4ff3_149
                                                                    if value_168 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_169 = value_168.get()
                                                                    _stmt_stack[-1].append(value_169)
                                                                    value_170 = (value_169._fields[1].get() if value_169._addressed & (1 << 1) else value_169._fields[1])
                                                                    _stmt_stack[-1].append(value_170)
                                                                    value_171 = value_170.tag
                                                                    value_172 = value_171 == 4
                                                                    value_167 = value_172
                                                                if value_167:
                                                                    try:
                                                                        value_173 = local_t2p_l45_43479e4ff3_149
                                                                        if value_173 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_174 = value_173.get()
                                                                        value_175 = (value_174._fields[1].get() if value_174._addressed & (1 << 1) else value_174._fields[1])
                                                                        if value_175.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_176 = value_175._read(0)
                                                                        local_t2p_l43_afdf41e8b9_132 = value_176
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                else:
                                                                    pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_177 = local_t2p_l44_98e87f3811_134
                                                            value_178 = value_177 + 1.0
                                                            local_t2p_l44_98e87f3811_134 = value_178
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_134()
                                    _stmt_stack.append([])
                                    try:
                                        value_179 = local_t2p_l27_bbe1d21ecf_0.get()
                                        _stmt_stack[-1].append(value_179)
                                        if value_179 is None:
                                            raise PortableFault(1, None)
                                        value_180 = value_179.get()
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = (value_180._fields[1].get() if value_180._addressed & (1 << 1) else value_180._fields[1])
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = local_t2p_l30_f4b3324412_3.get()
                                        value_183 = local_t2p_l43_afdf41e8b9_132
                                        if value_181 is None:
                                            raise PortableFault(1, None)
                                        value_184 = value_181.invoke(value_182, value_183)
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
                        _stmt_stack.append([])
                        try:
                            value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                            _stmt_stack[-1].append(value_185)
                            raise _Return(value_185)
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
                    except _Thrown as value_12:
                        raise
                except BaseException as value_12:
                    value_11 = value_12
                if not isinstance(value_11, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_11):
                            _stmt_stack.append([])
                            try:
                                value_186 = local_t2p_l33_2273933e52_9
                                value_187 = _Cell(value_186)
                                _stmt_stack[-1].append(value_187)
                                value_188 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, value_187)
                                _stmt_stack[-1].append(value_188)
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
                    except BaseException as value_12:
                        value_11 = value_12
                if value_11 is not None:
                    raise value_11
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

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9 = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9, unit_232313f05355, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9 = True
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l46_1d7e83e9bb_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_7)
                        value_9 = "Method Error.prototype.toString called on incompatible receiver " + value_8
                        value_10 = _Cell(value_9)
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
                value_12 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l47_e24738c294_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsErrorToString_113573____d002627540(state, value_13, value_15)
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
