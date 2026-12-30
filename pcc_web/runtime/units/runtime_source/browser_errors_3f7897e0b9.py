# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_errors_ts_JsBrowserErrors_284a663127(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663635373237323666373237333566373437335f733461373334323732366637373733363537323435373237323666373237333566333533363330"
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
def fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8(state, local_t2p_l9867_dc7843995d_0):
    "Generated function: fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8"
    global _linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8 = True
    with state._heap.frame(state, (local_t2p_l9867_dc7843995d_0,)) as _roots:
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
                        local_t2p_l9868_d4c79c2bd0_5 = _roots.bind(_Cell(value_5))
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
                    value_7 = _roots.keep(local_t2p_l9868_d4c79c2bd0_5)
                    value_8 = value_7
                local_t2p_l9869_52c592ad88_8 = _roots.bind(_Cell(value_8))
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
                value_10 = local_t2p_l9867_dc7843995d_0.get()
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
                local_t2p_l9870_6cbe6e90ec_17 = _roots.bind(_Cell(value_17))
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
                    value_21 = local_t2p_l9869_52c592ad88_8.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l9870_6cbe6e90ec_17.get()
                value_25 = _storage._copy_ce16abd79699d0(value_24, False)
                if value_19 is not None:
                    raise value_19
                value_20._cell(0).value = _storage._store_ce16abd79699d0(value_20._cell(0).value, value_25)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l9867_dc7843995d_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("Error")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_27, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l9871_4217349b77_30 = _roots.bind(_Cell(value_30))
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
                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_32)
                local_t2p_l9872_23f00317b6_32 = _roots.bind(_Cell(value_32))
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
                value_34 = local_t2p_l9871_4217349b77_30.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("Error.constructor")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("captureStackTrace")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("value")
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l9870_6cbe6e90ec_17.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _storage._copy_ce16abd79699d0(value_40, False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9871_4217349b77_30.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _roots.keep(local_t2p_l9872_23f00317b6_32)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_ce16abd79699d0(value_49, True)
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _storage._copy_722c8d56560652(value_52, True)
                        value_54 = _Cell(value_53)
                        value_55 = capture2.get()
                        value_56 = _Cell(value_55)
                        return value_48(value_51, value_54, value_56)
                    return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5), (state, capture0, capture1, capture2,))
                value_57 = _roots.keep(value_48(value_42, value_45, value_47))
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_36, value_37, value_38, value_39, value_58)
                _stmt_stack[-1].append(value_59)
                local_t2p_l9872_23f00317b6_32.value = _storage._store_722c8d56560652(local_t2p_l9872_23f00317b6_32.value, value_59)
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
                        value_60 = [_Cell(item) for item in ("Error", "TypeError", "RangeError", "SyntaxError", "ReferenceError",)]
                        value_61 = _Vector(value_60, 5)
                        local_t2p_l9873_008141fa6a_61 = _roots.bind(_Cell(value_61))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l9873_008141fa6a_61)
                    value_64 = value_63
                local_t2p_l9874_c0ef462189_64 = value_64
                _roots.scopes[-1].append(local_t2p_l9874_c0ef462189_64)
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
                    local_t2p_l9875_2e878f121b_65 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_67 = local_t2p_l9875_2e878f121b_65
                            value_68 = local_t2p_l9874_c0ef462189_64
                            if value_68 is None:
                                raise PortableFault(1, None)
                            value_69 = value_68.get()
                            value_70 = len(value_69.cells)
                            value_71 = int(value_70) & ((1 << 64) - 1)
                            value_72 = float(value_71)
                            value_73 = value_67 < value_72
                            value_74 = value_73
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_74:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_75 = local_t2p_l9874_c0ef462189_64
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    value_77 = local_t2p_l9875_2e878f121b_65
                                    value_78 = value_77
                                    if math.isnan(value_78):
                                        value_78 = 0
                                    elif math.isinf(value_78):
                                        value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                    else:
                                        value_78 = int(value_78)
                                    value_79 = int(value_78) & ((1 << 64) - 1)
                                    if value_79 < 0 or value_79 >= len(value_76.cells):
                                        raise PortableFault(1, None)
                                    value_80 = value_76.cells[value_79].get()
                                    local_t2p_l9876_d178f08563_80 = value_80
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_82 = local_t2p_l9867_dc7843995d_0.get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = local_t2p_l9876_d178f08563_80
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(False)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_83, value_85, value_86)
                                    _stmt_stack[-1].append(value_87)
                                    local_t2p_l9877_dc77011c82_87 = _roots.bind(_Cell(value_87))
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
                                    value_89 = local_t2p_l9876_d178f08563_80
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    local_t2p_l9878_2f29ee58d3_91 = _roots.bind(_Cell(value_91))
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
                                    value_93 = local_t2p_l9877_dc77011c82_87.get()
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _storage._read_tag_722c8d56560652(value_93, _roots.operands[-1])
                                    value_95 = value_94 == 7
                                    if value_95:
                                        def value_96():
                                            nonlocal local_t2p_l9875_2e878f121b_65, local_t2p_l9876_d178f08563_80
                                            with _roots.heap.statement_context:
                                                value_97 = None
                                                try:
                                                    value_99 = local_t2p_l9877_dc77011c82_87.get()
                                                    _stmt_stack[-1].append(value_99)
                                                    if value_99.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_100 = value_99._read(0)
                                                    _stmt_stack[-1].append(value_100)
                                                    if value_100 is None:
                                                        raise PortableFault(1, None)
                                                    value_101 = value_100.get()
                                                    _stmt_stack[-1].append(value_101)
                                                    value_98 = value_101
                                                except PortableFault as value_102:
                                                    value_97 = value_102
                                                    value_98 = None
                                                value_103 = local_t2p_l9876_d178f08563_80
                                                value_104 = value_103
                                                value_105 = local_t2p_l9877_dc77011c82_87.get()
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = _storage._copy_722c8d56560652(value_105, False)
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = _Cell(value_106)
                                                _stmt_stack[-1].append(value_107)
                                                def value_108(capture0):
                                                    def invoke(argument1, argument2):
                                                        return fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef(state, capture0, _Cell(argument1), _Cell(argument2))
                                                    def clone():
                                                        value_109 = capture0.get()
                                                        value_110 = _storage._copy_722c8d56560652(value_109, True)
                                                        value_111 = _Cell(value_110)
                                                        return value_108(value_111)
                                                    return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef), (state, capture0,))
                                                value_112 = _roots.keep(value_108(value_107))
                                                value_113 = value_112
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = local_t2p_l9869_52c592ad88_8.get()
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = _Cell(value_114)
                                                _stmt_stack[-1].append(value_115)
                                                value_116 = local_t2p_l9870_6cbe6e90ec_17.get()
                                                _stmt_stack[-1].append(value_116)
                                                value_117 = _storage._copy_ce16abd79699d0(value_116, False)
                                                _stmt_stack[-1].append(value_117)
                                                value_118 = _Cell(value_117)
                                                _stmt_stack[-1].append(value_118)
                                                value_119 = local_t2p_l9871_4217349b77_30.get()
                                                _stmt_stack[-1].append(value_119)
                                                value_120 = _storage._copy_722c8d56560652(value_119, False)
                                                _stmt_stack[-1].append(value_120)
                                                value_121 = _Cell(value_120)
                                                _stmt_stack[-1].append(value_121)
                                                value_122 = local_t2p_l9876_d178f08563_80
                                                value_123 = _Cell(value_122)
                                                _stmt_stack[-1].append(value_123)
                                                def value_124(capture0, capture1, capture2, capture3):
                                                    def invoke(argument4, argument5):
                                                        return fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                                    def clone():
                                                        value_125 = capture0.get()
                                                        value_126 = _Cell(value_125)
                                                        value_127 = capture1.get()
                                                        value_128 = _storage._copy_ce16abd79699d0(value_127, True)
                                                        value_129 = _Cell(value_128)
                                                        value_130 = capture2.get()
                                                        value_131 = _storage._copy_722c8d56560652(value_130, True)
                                                        value_132 = _Cell(value_131)
                                                        value_133 = capture3.get()
                                                        value_134 = _Cell(value_133)
                                                        return value_124(value_126, value_129, value_132, value_134)
                                                    return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743), (state, capture0, capture1, capture2, capture3,))
                                                value_135 = _roots.keep(value_124(value_115, value_118, value_121, value_123))
                                                value_136 = value_135
                                                _stmt_stack[-1].append(value_136)
                                                value_137 = local_t2p_l9878_2f29ee58d3_91.get()
                                                _stmt_stack[-1].append(value_137)
                                                if value_137 is None:
                                                    raise PortableFault(1, None)
                                                value_138 = value_137.get()
                                                _stmt_stack[-1].append(value_138)
                                                value_139 = (value_138._fields[2].get() if value_138._addressed & (1 << 2) else value_138._fields[2])
                                                value_140 = value_139
                                                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_104, value_113, value_136, value_140,))
                                                _stmt_stack[-1].append(value_141)
                                                if value_97 is not None:
                                                    raise value_97
                                                value_98._cell(6).value = _storage._store_bd2038ed2e069f(value_98._cell(6).value, value_141)
                                        value_96()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_142 = local_t2p_l9875_2e878f121b_65
                                value_143 = value_142 + 1.0
                                local_t2p_l9875_2e878f121b_65 = value_143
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
                value_144 = local_t2p_l9867_dc7843995d_0.get()
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("Error")
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(True)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_145, value_146, value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell("Error.prototype")
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell("toString")
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell("value")
                _stmt_stack[-1].append(value_152)
                def value_153():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_153()
                    return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9), (state, ))
                value_154 = _roots.keep(value_153())
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_149, value_150, value_151, value_152, value_155)
                _stmt_stack[-1].append(value_156)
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
                value_157 = local_t2p_l9869_52c592ad88_8.get()
                _roots.operands[0].append(value_157)
                return value_157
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

def fn_t2p_rt_browser_errors_ts_t2p_static_fn_7_9f27a07e67(state, local_t2p_l9879_4686e55719_0, local_t2p_l9880_354b1a1148_1) -> None:
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_7_9f27a07e67"
    with state._heap.frame(state, (local_t2p_l9879_4686e55719_0, local_t2p_l9880_354b1a1148_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504 = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504(state, local_t2p_l9881_1f330bd490_0, local_t2p_l9882_6be6ef8b67_1):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504 = True
    with state._heap.frame(state, (local_t2p_l9881_1f330bd490_0, local_t2p_l9882_6be6ef8b67_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9881_1f330bd490_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l9882_6be6ef8b67_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_4, value_6, value_7)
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
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5(state, local_t2p_l9883_0a5cb7b745_0, local_t2p_l9884_836c078954_1, local_t2p_l9885_f8fd0c17da_2, local_t2p_l9886_95fcf452a3_3, local_t2p_l9887_c98b839df5_4):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5 = True
    with state._heap.frame(state, (local_t2p_l9883_0a5cb7b745_0, local_t2p_l9884_836c078954_1, local_t2p_l9885_f8fd0c17da_2, local_t2p_l9886_95fcf452a3_3, local_t2p_l9887_c98b839df5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l9883_0a5cb7b745_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_ce16abd79699d0(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l9888_a679ab3a2d_9 = value_9
                _roots.scopes[-1].append(local_t2p_l9888_a679ab3a2d_9)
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
                value_11 = local_t2p_l9887_c98b839df5_4.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(1.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l9889_ef2ff5624f_14 = value_14
                _roots.scopes[-1].append(local_t2p_l9889_ef2ff5624f_14)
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
                value_16 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l9884_836c078954_1.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _storage._copy_722c8d56560652(value_18, False)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l9887_c98b839df5_4.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l9889_ef2ff5624f_14
                                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_28)
                                    if value_29:
                                        value_31 = local_t2p_l9889_ef2ff5624f_14
                                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                                        _stmt_stack[-1].append(value_32)
                                        value_30 = value_32
                                    else:
                                        value_33 = local_t2p_l9885_f8fd0c17da_2.get()
                                        _stmt_stack[-1].append(value_33)
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                                        _stmt_stack[-1].append(value_35)
                                        value_30 = value_35
                                    value_36 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _roots.keep(_Vector([value_25, value_36], 2))
                                    local_t2p_l9890_640a9de0c8_37 = _roots.bind(_Cell(value_37))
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
                                value_39 = _roots.keep(local_t2p_l9890_640a9de0c8_37)
                                value_40 = value_39
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCaptureStackTrace_10927_afde1f4c52(state, value_20, value_41)
                            _stmt_stack[-1].append(value_42)
                            raise _Return(value_42)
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
                    except _Thrown as value_17:
                        raise
                except BaseException as value_17:
                    value_16 = value_17
                if not isinstance(value_16, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_16):
                            _stmt_stack.append([])
                            try:
                                value_43 = local_t2p_l9888_a679ab3a2d_9
                                value_44 = _storage._copy_ce16abd79699d0(value_43, False)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, value_45)
                                _stmt_stack[-1].append(value_46)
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
                    except BaseException as value_17:
                        value_16 = value_17
                if value_16 is not None:
                    raise value_16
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
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef(state, local_t2p_l9891_0f0c5b4150_0, local_t2p_l9892_5517ab50bb_1, local_t2p_l9893_b59522b482_2):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef = True
    with state._heap.frame(state, (local_t2p_l9891_0f0c5b4150_0, local_t2p_l9892_5517ab50bb_1, local_t2p_l9893_b59522b482_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9891_0f0c5b4150_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l9893_b59522b482_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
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
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743(state, local_t2p_l9894_af4bc38dda_0, local_t2p_l9895_29db758cd6_1, local_t2p_l9896_894c07cb65_2, local_t2p_l9897_2068831906_3, local_t2p_l9898_1ca9f220d4_4, local_t2p_l9899_cd8cc8eedc_5):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743, unit_3e8550d7330a, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743 = True
    with state._heap.frame(state, (local_t2p_l9894_af4bc38dda_0, local_t2p_l9895_29db758cd6_1, local_t2p_l9896_894c07cb65_2, local_t2p_l9897_2068831906_3, local_t2p_l9898_1ca9f220d4_4, local_t2p_l9899_cd8cc8eedc_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9895_29db758cd6_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_ce16abd79699d0(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l9900_a1e010fe3c_10 = value_10
                _roots.scopes[-1].append(local_t2p_l9900_a1e010fe3c_10)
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
                value_12 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l9898_1ca9f220d4_4.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _storage._copy_722c8d56560652(value_14, False)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l9899_cd8cc8eedc_5.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a(state, value_16, value_18)
                            _stmt_stack[-1].append(value_19)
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
                            value_20 = local_t2p_l9898_1ca9f220d4_4.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                            value_22 = value_21 == 7
                            if value_22:
                                with _roots.heap.scope_context:
                                    try:
                                        value_23 = local_t2p_l9898_1ca9f220d4_4.get()
                                        if value_23.tag != 7:
                                            raise PortableFault(1, None)
                                        value_24 = value_23._read(0)
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
                                        local_t2p_l9901_5bb2eccec0_26 = _roots.bind(_Cell(value_26))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        def value_28():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_29 = _Vector([], 0)
                                                    local_t2p_l9902_8e0839862f_29 = _roots.bind(_Cell(value_29))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_31 = _roots.keep(local_t2p_l9902_8e0839862f_29)
                                                value_32 = value_31
                                            return value_32
                                        value_33 = _roots.keep(value_28())
                                        local_t2p_l9903_f9cfb48df1_33 = _roots.bind(_Cell(value_33))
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
                                        value_35 = _Cell("BrowserError.instance")
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domProper_6fffc10900(state, value_35)
                                        _stmt_stack[-1].append(value_36)
                                        local_t2p_l9904_642c0901ae_36 = _roots.bind(_Cell(value_36))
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
                                        def value_38():
                                            try:
                                                local_t2p_l9905_7e848ad7c0_38 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_40 = local_t2p_l9905_7e848ad7c0_38
                                                        value_41 = local_t2p_l9904_642c0901ae_36.get()
                                                        if value_41 is None:
                                                            raise PortableFault(1, None)
                                                        value_42 = value_41.get()
                                                        value_43 = len(value_42.cells)
                                                        value_44 = int(value_43) & ((1 << 64) - 1)
                                                        value_45 = float(value_44)
                                                        value_46 = value_40 < value_45
                                                        value_47 = value_46
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_47:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_48 = local_t2p_l9904_642c0901ae_36.get()
                                                                if value_48 is None:
                                                                    raise PortableFault(1, None)
                                                                value_49 = value_48.get()
                                                                value_50 = local_t2p_l9905_7e848ad7c0_38
                                                                value_51 = value_50
                                                                if math.isnan(value_51):
                                                                    value_51 = 0
                                                                elif math.isinf(value_51):
                                                                    value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                                                else:
                                                                    value_51 = int(value_51)
                                                                value_52 = int(value_51) & ((1 << 64) - 1)
                                                                if value_52 < 0 or value_52 >= len(value_49.cells):
                                                                    raise PortableFault(1, None)
                                                                value_53 = value_49.cells[value_52].get()
                                                                local_t2p_l9906_608a1bc6d1_53 = value_53
                                                                _roots.scopes[-1].append(local_t2p_l9906_608a1bc6d1_53)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_55 = local_t2p_l9906_608a1bc6d1_53
                                                                if value_55 is None:
                                                                    raise PortableFault(1, None)
                                                                value_56 = value_55.get()
                                                                _stmt_stack[-1].append(value_56)
                                                                value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                                                                value_58 = value_57 != "stack"
                                                                value_59 = value_58
                                                                if not value_58:
                                                                    value_60 = local_t2p_l9906_608a1bc6d1_53
                                                                    if value_60 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_61 = value_60.get()
                                                                    _stmt_stack[-1].append(value_61)
                                                                    value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                                                                    value_59 = value_62
                                                                if value_59:
                                                                    with _roots.heap.statement_context:
                                                                        value_63 = _Cell("t2p: unexpected native browser Error instance inventory")
                                                                        _stmt_stack[-1].append(value_63)
                                                                        value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_63)
                                                                        _stmt_stack[-1].append(value_64)
                                                                        raise _Return(value_64)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_65 = local_t2p_l9903_f9cfb48df1_33.get()
                                                                _stmt_stack[-1].append(value_65)
                                                                if value_65 is None:
                                                                    raise PortableFault(1, None)
                                                                value_66 = value_65.get()
                                                                _stmt_stack[-1].append(value_66)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_67 = local_t2p_l9906_608a1bc6d1_53
                                                                        if value_67 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_68 = value_67.get()
                                                                        _stmt_stack[-1].append(value_68)
                                                                        value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                                                                        value_70 = _Cell(value_69)
                                                                        _stmt_stack[-1].append(value_70)
                                                                        value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_70)
                                                                        _stmt_stack[-1].append(value_71)
                                                                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                                                        _stmt_stack[-1].append(value_72)
                                                                        value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                                                        _stmt_stack[-1].append(value_73)
                                                                        value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                                                        _stmt_stack[-1].append(value_74)
                                                                        value_75 = local_t2p_l9906_608a1bc6d1_53
                                                                        if value_75 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_76 = value_75.get()
                                                                        _stmt_stack[-1].append(value_76)
                                                                        value_77 = (value_76._fields[5].get() if value_76._addressed & (1 << 5) else value_76._fields[5])
                                                                        value_78 = local_t2p_l9906_608a1bc6d1_53
                                                                        if value_78 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_79 = value_78.get()
                                                                        _stmt_stack[-1].append(value_79)
                                                                        value_80 = (value_79._fields[2].get() if value_79._addressed & (1 << 2) else value_79._fields[2])
                                                                        value_81 = local_t2p_l9906_608a1bc6d1_53
                                                                        if value_81 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_82 = value_81.get()
                                                                        _stmt_stack[-1].append(value_82)
                                                                        value_83 = (value_82._fields[3].get() if value_82._addressed & (1 << 3) else value_82._fields[3])
                                                                        value_84 = local_t2p_l9906_608a1bc6d1_53
                                                                        if value_84 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_85 = value_84.get()
                                                                        _stmt_stack[-1].append(value_85)
                                                                        value_86 = (value_85._fields[4].get() if value_85._addressed & (1 << 4) else value_85._fields[4])
                                                                        value_87 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_71, value_72, value_73, value_74, value_77, value_80, value_83, value_86, ""))
                                                                        local_t2p_l9907_0621fc5b5b_87 = _roots.bind(_Cell(value_87))
                                                                    value_89 = _roots.keep(local_t2p_l9907_0621fc5b5b_87)
                                                                    value_90 = value_89
                                                                value_91 = value_66.capacity
                                                                try:
                                                                    value_66.cells.append(_Cell(value_90))
                                                                    value_92 = len(value_66.cells)
                                                                    value_66.capacity = value_91 if value_92 <= value_91 else max(value_92, max(1, value_91 * 2))
                                                                    if value_66.capacity != value_91:
                                                                        value_66.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_93 = local_t2p_l9905_7e848ad7c0_38
                                                            value_94 = value_93 + 1.0
                                                            local_t2p_l9905_7e848ad7c0_38 = value_94
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_38()
                                    with _roots.heap.statement_context:
                                        def value_95():
                                            try:
                                                local_t2p_l9908_68d08041c0_95 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_97 = local_t2p_l9908_68d08041c0_95
                                                        value_98 = local_t2p_l9901_5bb2eccec0_26.get()
                                                        if value_98 is None:
                                                            raise PortableFault(1, None)
                                                        value_99 = value_98.get()
                                                        value_100 = len(value_99.cells)
                                                        value_101 = int(value_100) & ((1 << 64) - 1)
                                                        value_102 = float(value_101)
                                                        value_103 = value_97 < value_102
                                                        value_104 = value_103
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_104:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_105 = local_t2p_l9903_f9cfb48df1_33.get()
                                                            _stmt_stack[-1].append(value_105)
                                                            if value_105 is None:
                                                                raise PortableFault(1, None)
                                                            value_106 = value_105.get()
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = local_t2p_l9901_5bb2eccec0_26.get()
                                                            _stmt_stack[-1].append(value_107)
                                                            if value_107 is None:
                                                                raise PortableFault(1, None)
                                                            value_108 = value_107.get()
                                                            _stmt_stack[-1].append(value_108)
                                                            value_109 = local_t2p_l9908_68d08041c0_95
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
                                                            value_113 = value_106.capacity
                                                            try:
                                                                value_106.cells.append(_Cell(value_112))
                                                                value_114 = len(value_106.cells)
                                                                value_106.capacity = value_113 if value_114 <= value_113 else max(value_114, max(1, value_113 * 2))
                                                                if value_106.capacity != value_113:
                                                                    value_106.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_115 = local_t2p_l9908_68d08041c0_95
                                                            value_116 = value_115 + 1.0
                                                            local_t2p_l9908_68d08041c0_95 = value_116
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_95()
                                    _stmt_stack.append([])
                                    try:
                                        value_117 = local_t2p_l9898_1ca9f220d4_4.get()
                                        _stmt_stack[-1].append(value_117)
                                        if value_117.tag != 7:
                                            raise PortableFault(1, None)
                                        value_118 = value_117._read(0)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = local_t2p_l9903_f9cfb48df1_33.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_119, value_121)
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
                                        value_123 = local_t2p_l9896_894c07cb65_2.get()
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = _storage._copy_722c8d56560652(value_123, False)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        def value_126():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_127 = local_t2p_l9898_1ca9f220d4_4.get()
                                                    value_128 = _storage._copy_722c8d56560652(value_127, False)
                                                    value_129 = _Cell(value_128)
                                                    value_130 = _Vector([value_129], 1)
                                                    local_t2p_l9909_14dd5f7282_130 = _roots.bind(_Cell(value_130))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_132 = _roots.keep(local_t2p_l9909_14dd5f7282_130)
                                                value_133 = value_132
                                            return value_133
                                        value_134 = _roots.keep(value_126())
                                        value_135 = _Cell(value_134)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCaptureStackTrace_10927_afde1f4c52(state, value_125, value_135)
                                        _stmt_stack[-1].append(value_136)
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
                                        local_t2p_l9910_46b482dd84_136 = ""
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        def value_138():
                                            nonlocal local_t2p_l9910_46b482dd84_136
                                            try:
                                                local_t2p_l9911_b9c49d7434_138 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_140 = local_t2p_l9911_b9c49d7434_138
                                                        value_141 = local_t2p_l9901_5bb2eccec0_26.get()
                                                        if value_141 is None:
                                                            raise PortableFault(1, None)
                                                        value_142 = value_141.get()
                                                        value_143 = len(value_142.cells)
                                                        value_144 = int(value_143) & ((1 << 64) - 1)
                                                        value_145 = float(value_144)
                                                        value_146 = value_140 < value_145
                                                        value_147 = value_146
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_147:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_148 = local_t2p_l9901_5bb2eccec0_26.get()
                                                                if value_148 is None:
                                                                    raise PortableFault(1, None)
                                                                value_149 = value_148.get()
                                                                value_150 = local_t2p_l9911_b9c49d7434_138
                                                                value_151 = value_150
                                                                if math.isnan(value_151):
                                                                    value_151 = 0
                                                                elif math.isinf(value_151):
                                                                    value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
                                                                else:
                                                                    value_151 = int(value_151)
                                                                value_152 = int(value_151) & ((1 << 64) - 1)
                                                                if value_152 < 0 or value_152 >= len(value_149.cells):
                                                                    raise PortableFault(1, None)
                                                                value_153 = value_149.cells[value_152].get()
                                                                local_t2p_l9912_e447c61a3a_153 = value_153
                                                                _roots.scopes[-1].append(local_t2p_l9912_e447c61a3a_153)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_155 = local_t2p_l9912_e447c61a3a_153
                                                                if value_155 is None:
                                                                    raise PortableFault(1, None)
                                                                value_156 = value_155.get()
                                                                _stmt_stack[-1].append(value_156)
                                                                value_157 = (value_156._fields[0].get() if value_156._addressed & (1 << 0) else value_156._fields[0])
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = _storage._read_tag_722c8d56560652(value_157, _roots.operands[-1])
                                                                value_159 = value_158 == 4
                                                                value_160 = value_159
                                                                if value_159:
                                                                    value_161 = local_t2p_l9912_e447c61a3a_153
                                                                    if value_161 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_162 = value_161.get()
                                                                    _stmt_stack[-1].append(value_162)
                                                                    value_163 = (value_162._fields[0].get() if value_162._addressed & (1 << 0) else value_162._fields[0])
                                                                    _stmt_stack[-1].append(value_163)
                                                                    if value_163.tag != 4:
                                                                        raise PortableFault(1, None)
                                                                    value_164 = value_163._read(0)
                                                                    value_165 = value_164 == "message"
                                                                    value_160 = value_165
                                                                value_166 = value_160
                                                                if value_160:
                                                                    value_167 = local_t2p_l9912_e447c61a3a_153
                                                                    if value_167 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_168 = value_167.get()
                                                                    _stmt_stack[-1].append(value_168)
                                                                    value_169 = (value_168._fields[4].get() if value_168._addressed & (1 << 4) else value_168._fields[4])
                                                                    value_170 = not (value_169)
                                                                    value_166 = value_170
                                                                value_171 = value_166
                                                                if value_166:
                                                                    value_172 = local_t2p_l9912_e447c61a3a_153
                                                                    if value_172 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_173 = value_172.get()
                                                                    _stmt_stack[-1].append(value_173)
                                                                    value_174 = (value_173._fields[1].get() if value_173._addressed & (1 << 1) else value_173._fields[1])
                                                                    _stmt_stack[-1].append(value_174)
                                                                    value_175 = _storage._read_tag_722c8d56560652(value_174, _roots.operands[-1])
                                                                    value_176 = value_175 == 4
                                                                    value_171 = value_176
                                                                if value_171:
                                                                    try:
                                                                        value_177 = local_t2p_l9912_e447c61a3a_153
                                                                        if value_177 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_178 = value_177.get()
                                                                        value_179 = (value_178._fields[1].get() if value_178._addressed & (1 << 1) else value_178._fields[1])
                                                                        if value_179.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_180 = value_179._read(0)
                                                                        local_t2p_l9910_46b482dd84_136 = value_180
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
                                                            value_181 = local_t2p_l9911_b9c49d7434_138
                                                            value_182 = value_181 + 1.0
                                                            local_t2p_l9911_b9c49d7434_138 = value_182
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_138()
                                    _stmt_stack.append([])
                                    try:
                                        value_183 = local_t2p_l9894_af4bc38dda_0.get()
                                        _stmt_stack[-1].append(value_183)
                                        if value_183 is None:
                                            raise PortableFault(1, None)
                                        value_184 = value_183.get()
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = (value_184._fields[1].get() if value_184._addressed & (1 << 1) else value_184._fields[1])
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = local_t2p_l9897_2068831906_3.get()
                                        value_187 = local_t2p_l9910_46b482dd84_136
                                        if value_185 is None:
                                            raise PortableFault(1, None)
                                        value_188 = value_185.invoke(value_186, value_187)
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
                            value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                            _stmt_stack[-1].append(value_189)
                            raise _Return(value_189)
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
                    except _Thrown as value_13:
                        raise
                except BaseException as value_13:
                    value_12 = value_13
                if not isinstance(value_12, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_12):
                            _stmt_stack.append([])
                            try:
                                value_190 = local_t2p_l9900_a1e010fe3c_10
                                value_191 = _storage._copy_ce16abd79699d0(value_190, False)
                                _stmt_stack[-1].append(value_191)
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, value_192)
                                _stmt_stack[-1].append(value_193)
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
                    except BaseException as value_13:
                        value_12 = value_13
                if value_12 is not None:
                    raise value_12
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
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9(state, local_t2p_l9913_31ab5b9167_0, local_t2p_l9914_3eea7f97fd_1):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9, unit_51fda80c043a, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9 = True
    with state._heap.frame(state, (local_t2p_l9913_31ab5b9167_0, local_t2p_l9914_3eea7f97fd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9913_31ab5b9167_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l9913_31ab5b9167_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_8)
                        value_10 = "Method Error.prototype.toString called on incompatible receiver " + value_9
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11)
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
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l9913_31ab5b9167_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l9914_3eea7f97fd_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd(state, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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
