# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_errors_ts_JsBrowserErrors_2d5577b87f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663635373237323666373237333566373437335f733461373334323732366637373733363537323435373237323666373237333566333533393335"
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

_linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_f77172558a = False
def fn_t2p_rt_browser_errors_ts_jsBrowserErrors_f77172558a(state, local_t2p_l6326_61a9cadf74_0):
    "Generated function: fn_t2p_rt_browser_errors_ts_jsBrowserErrors_f77172558a"
    global _linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_f77172558a, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_f77172558a:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_f77172558a = True
    with state._heap.frame(state, (local_t2p_l6326_61a9cadf74_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5._empty_0
                        _roots.operands[-1].append(value_2)
                        def value_3():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_e3634b6d4d(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_e3634b6d4d, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_e3634b6d4d), (state, ))
                        value_4 = _roots.keep(value_3())
                        value_5 = _roots.keep(Type_t2p_rt_browser_errors_ts_JsBrowserErrors_2d5577b87f(value_2, value_4))
                        local_t2p_l6327_f015cfef1e_5 = _roots.bind(_Cell(value_5))
                    value_7 = _roots.keep(local_t2p_l6327_f015cfef1e_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l6328_6bbd4f0dfb_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l6326_61a9cadf74_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_errors_ts_t2p_static_fn_9_23eee9c8eb(state, capture0, _Cell(argument1))
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        return value_12(value_14)
                    return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_9_23eee9c8eb, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_9_23eee9c8eb), (state, capture0,))
                value_15 = _roots.keep(value_12(value_11))
                value_16 = value_15
                _roots.operands[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5(1, (value_16,))
                _roots.operands[-1].append(value_17)
                local_t2p_l6329_1bdaed7e24_17 = _roots.bind(_Cell(value_17))
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l6328_6bbd4f0dfb_8.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l6329_1bdaed7e24_17.get()
                value_25 = _storage._copy_477cc2338fb90c(value_24, False)
                if value_19 is not None:
                    raise value_19
                value_20._cell(0).value = _storage._store_477cc2338fb90c(value_20._cell(0).value, value_25)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_26 = [_Cell(item) for item in ("Error", "TypeError", "RangeError", "SyntaxError", "ReferenceError",)]
                        value_27 = _Vector(value_26, 5)
                        local_t2p_l6330_2f8fb7c533_27 = _roots.bind(_Cell(value_27))
                    finally:
                        _roots.heap.poll()
                    value_29 = _roots.keep(local_t2p_l6330_2f8fb7c533_27)
                    value_30 = _roots.keep(value_29)
                local_t2p_l6331_8055126377_30 = _roots.bind(_Cell(value_30))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6332_7f7f982c21_31 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_33 = local_t2p_l6332_7f7f982c21_31
                            value_34 = local_t2p_l6331_8055126377_30.get()
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            value_36 = len(value_35.cells)
                            value_37 = int(value_36) & ((1 << 64) - 1)
                            value_38 = float(value_37)
                            value_39 = value_33 < value_38
                            value_40 = value_39
                        finally:
                            _roots.heap.poll()
                        if not value_40:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_41 = local_t2p_l6331_8055126377_30.get()
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    value_43 = local_t2p_l6332_7f7f982c21_31
                                    value_44 = value_43
                                    if math.isnan(value_44):
                                        value_44 = 0
                                    elif math.isinf(value_44):
                                        value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                    else:
                                        value_44 = int(value_44)
                                    value_45 = int(value_44) & ((1 << 64) - 1)
                                    if value_45 < 0 or value_45 >= len(value_42.cells):
                                        raise PortableFault(1, None)
                                    value_46 = value_42.cells[value_45].get()
                                    local_t2p_l6333_ef2f1e4389_46 = value_46
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_48 = local_t2p_l6326_61a9cadf74_0.get()
                                    _roots.operands[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _roots.operands[-1].append(value_49)
                                    value_50 = local_t2p_l6333_ef2f1e4389_46
                                    value_51 = _Cell(value_50)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _Cell(False)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_49, value_51, value_52)
                                    _roots.operands[-1].append(value_53)
                                    local_t2p_l6334_a3a5dbbf63_53 = _roots.bind(_Cell(value_53))
                                with _roots.heap.statement_context:
                                    value_55 = local_t2p_l6333_ef2f1e4389_46
                                    value_56 = _Cell(value_55)
                                    _roots.operands[-1].append(value_56)
                                    value_57 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_fcdef3aaaa(state, value_56)
                                    _roots.operands[-1].append(value_57)
                                    local_t2p_l6335_324d225c10_57 = _roots.bind(_Cell(value_57))
                                with _roots.heap.statement_context:
                                    value_59 = local_t2p_l6334_a3a5dbbf63_53.get()
                                    _roots.operands[-1].append(value_59)
                                    value_60 = _storage._read_tag_37f69ecb266d05(value_59, _roots.operands[-1])
                                    value_61 = value_60 == 6
                                    if value_61:
                                        def value_62():
                                            nonlocal local_t2p_l6332_7f7f982c21_31, local_t2p_l6333_ef2f1e4389_46
                                            with _roots.heap.statement_context:
                                                value_63 = _roots.keep(None)
                                                try:
                                                    value_65 = local_t2p_l6334_a3a5dbbf63_53.get()
                                                    _roots.operands[-1].append(value_65)
                                                    if value_65.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_66 = value_65._read(0)
                                                    _roots.operands[-1].append(value_66)
                                                    if value_66 is None:
                                                        raise PortableFault(1, None)
                                                    value_67 = value_66.get()
                                                    _roots.operands[-1].append(value_67)
                                                    value_64 = value_67
                                                except PortableFault as value_68:
                                                    value_63 = value_68
                                                    value_64 = None
                                                value_69 = local_t2p_l6333_ef2f1e4389_46
                                                value_70 = _Cell(value_69)
                                                _roots.operands[-1].append(value_70)
                                                value_71 = local_t2p_l6334_a3a5dbbf63_53.get()
                                                _roots.operands[-1].append(value_71)
                                                value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                                _roots.operands[-1].append(value_72)
                                                value_73 = _Cell(value_72)
                                                _roots.operands[-1].append(value_73)
                                                def value_74(capture0):
                                                    def invoke(argument1, argument2):
                                                        return fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_9d47843d5e(state, capture0, _Cell(argument1), _Cell(argument2))
                                                    def clone():
                                                        value_75 = capture0.get()
                                                        value_76 = _storage._copy_37f69ecb266d05(value_75, True)
                                                        value_77 = _Cell(value_76)
                                                        return value_74(value_77)
                                                    return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_9d47843d5e, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_9d47843d5e), (state, capture0,))
                                                value_78 = _roots.keep(value_74(value_73))
                                                value_79 = _Cell(value_78)
                                                _roots.operands[-1].append(value_79)
                                                value_80 = local_t2p_l6328_6bbd4f0dfb_8.get()
                                                _roots.operands[-1].append(value_80)
                                                value_81 = _Cell(value_80)
                                                _roots.operands[-1].append(value_81)
                                                value_82 = local_t2p_l6329_1bdaed7e24_17.get()
                                                _roots.operands[-1].append(value_82)
                                                value_83 = _storage._copy_477cc2338fb90c(value_82, False)
                                                _roots.operands[-1].append(value_83)
                                                value_84 = _Cell(value_83)
                                                _roots.operands[-1].append(value_84)
                                                value_85 = local_t2p_l6333_ef2f1e4389_46
                                                value_86 = _Cell(value_85)
                                                _roots.operands[-1].append(value_86)
                                                def value_87(capture0, capture1, capture2):
                                                    def invoke(argument3, argument4):
                                                        return fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_47db90f2f8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                                    def clone():
                                                        value_88 = capture0.get()
                                                        value_89 = _Cell(value_88)
                                                        value_90 = capture1.get()
                                                        value_91 = _storage._copy_477cc2338fb90c(value_90, True)
                                                        value_92 = _Cell(value_91)
                                                        value_93 = capture2.get()
                                                        value_94 = _Cell(value_93)
                                                        return value_87(value_89, value_92, value_94)
                                                    return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_47db90f2f8, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_47db90f2f8), (state, capture0, capture1, capture2,))
                                                value_95 = _roots.keep(value_87(value_81, value_84, value_86))
                                                value_96 = _Cell(value_95)
                                                _roots.operands[-1].append(value_96)
                                                value_97 = local_t2p_l6335_324d225c10_57.get()
                                                _roots.operands[-1].append(value_97)
                                                if value_97 is None:
                                                    raise PortableFault(1, None)
                                                value_98 = value_97.get()
                                                _roots.operands[-1].append(value_98)
                                                value_99 = (value_98._fields[2].get() if value_98._addressed & (1 << 2) else value_98._fields[2])
                                                value_100 = _Cell(value_99)
                                                _roots.operands[-1].append(value_100)
                                                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, [value_70, value_79, value_96, value_100])
                                                _roots.operands[-1].append(value_101)
                                                if value_63 is not None:
                                                    raise value_63
                                                value_64._cell(5).value = _storage._store_798546d244897c(value_64._cell(5).value, value_101)
                                        value_62()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_102 = local_t2p_l6332_7f7f982c21_31
                                value_103 = value_102 + 1.0
                                local_t2p_l6332_7f7f982c21_31 = value_103
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_104 = local_t2p_l6326_61a9cadf74_0.get()
                _roots.operands[-1].append(value_104)
                value_105 = _Cell(value_104)
                _roots.operands[-1].append(value_105)
                value_106 = _Cell("Error")
                _roots.operands[-1].append(value_106)
                value_107 = _Cell(True)
                _roots.operands[-1].append(value_107)
                value_108 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_105, value_106, value_107)
                _roots.operands[-1].append(value_108)
                value_109 = _Cell(value_108)
                _roots.operands[-1].append(value_109)
                value_110 = _Cell("Error.prototype")
                _roots.operands[-1].append(value_110)
                value_111 = _Cell("toString")
                _roots.operands[-1].append(value_111)
                value_112 = _Cell("value")
                _roots.operands[-1].append(value_112)
                def value_113():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_errors_ts_t2p_static_fn_2_0a1ce8b855(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_113()
                    return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_2_0a1ce8b855, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_2_0a1ce8b855), (state, ))
                value_114 = _roots.keep(value_113())
                value_115 = _Cell(value_114)
                _roots.operands[-1].append(value_115)
                value_116 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_109, value_110, value_111, value_112, value_115)
                _roots.operands[-1].append(value_116)
            try:
                value_117 = local_t2p_l6328_6bbd4f0dfb_8.get()
                _roots.operands[0].append(value_117)
                return value_117
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_e3634b6d4d(state, local_t2p_l6336_6c32866c1f_0, local_t2p_l6337_9ec677d221_1) -> None:
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_e3634b6d4d"
    with state._heap.frame(state, (local_t2p_l6336_6c32866c1f_0, local_t2p_l6337_9ec677d221_1,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_9_23eee9c8eb = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_9_23eee9c8eb(state, local_t2p_l6338_53c84a18b4_0, local_t2p_l6339_26075af7e5_1):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_9_23eee9c8eb"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_9_23eee9c8eb, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_9_23eee9c8eb:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_9_23eee9c8eb = True
    with state._heap.frame(state, (local_t2p_l6338_53c84a18b4_0, local_t2p_l6339_26075af7e5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6338_53c84a18b4_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l6339_26075af7e5_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(False)
                _roots.operands[-1].append(value_7)
                value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_4, value_6, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_9d47843d5e = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_9d47843d5e(state, local_t2p_l6340_524ca78b70_0, local_t2p_l6341_d605abdca1_1, local_t2p_l6342_cb7b3a66cc_2):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_9d47843d5e"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_9d47843d5e, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_9d47843d5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_9d47843d5e = True
    with state._heap.frame(state, (local_t2p_l6340_524ca78b70_0, local_t2p_l6341_d605abdca1_1, local_t2p_l6342_cb7b3a66cc_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6340_524ca78b70_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6342_cb7b3a66cc_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_47db90f2f8 = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_47db90f2f8(state, local_t2p_l6343_23a57b03e8_0, local_t2p_l6344_da172ccfe4_1, local_t2p_l6345_1fb5c5f12a_2, local_t2p_l6346_cb5b2a0dd3_3, local_t2p_l6347_4f66be51b9_4):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_47db90f2f8"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_47db90f2f8, unit_3e8550d7330a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_47db90f2f8:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_47db90f2f8 = True
    with state._heap.frame(state, (local_t2p_l6343_23a57b03e8_0, local_t2p_l6344_da172ccfe4_1, local_t2p_l6345_1fb5c5f12a_2, local_t2p_l6346_cb5b2a0dd3_3, local_t2p_l6347_4f66be51b9_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l6344_da172ccfe4_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_477cc2338fb90c(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSwapErrorFactory_2060___7d80eb4c0d(state, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l6348_9047630dcd_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_13 = local_t2p_l6346_cb5b2a0dd3_3.get()
                            _roots.operands[-1].append(value_13)
                            value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = local_t2p_l6347_4f66be51b9_4.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _roots.operands[-1].append(value_17)
                            value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsErrorInitialize_83998___309d0a29ba(state, value_15, value_17)
                            _roots.operands[-1].append(value_18)
                        with _roots.heap.statement_context:
                            value_19 = local_t2p_l6346_cb5b2a0dd3_3.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = _storage._read_tag_37f69ecb266d05(value_19, _roots.operands[-1])
                            value_21 = value_20 == 6
                            if value_21:
                                with _roots.heap.scope_context:
                                    try:
                                        value_22 = local_t2p_l6346_cb5b2a0dd3_3.get()
                                        if value_22.tag != 6:
                                            raise PortableFault(1, None)
                                        value_23 = value_22._read(0)
                                        if value_23 is None:
                                            raise PortableFault(1, None)
                                        value_24 = value_23.get()
                                        value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                                        local_t2p_l6349_bafd3b11ac_25 = _roots.bind(_Cell(value_25))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        def value_27():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_28 = _Vector([], 0)
                                                    local_t2p_l6350_081eef937c_28 = _roots.bind(_Cell(value_28))
                                                finally:
                                                    _roots.heap.poll()
                                                value_30 = _roots.keep(local_t2p_l6350_081eef937c_28)
                                                value_31 = _roots.keep(value_30)
                                            return value_31
                                        value_32 = _roots.keep(value_27())
                                        local_t2p_l6351_9c4d87e5f5_32 = _roots.bind(_Cell(value_32))
                                    with _roots.heap.statement_context:
                                        value_34 = _Cell("BrowserError.instance")
                                        _roots.operands[-1].append(value_34)
                                        value_35 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domProper_16a45798fc(state, value_34)
                                        _roots.operands[-1].append(value_35)
                                        local_t2p_l6352_f1cb6c3c98_35 = _roots.bind(_Cell(value_35))
                                    with _roots.heap.statement_context:
                                        def value_37():
                                            try:
                                                local_t2p_l6353_2c7a30c4df_37 = 0.0
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_39 = local_t2p_l6353_2c7a30c4df_37
                                                        value_40 = local_t2p_l6352_f1cb6c3c98_35.get()
                                                        if value_40 is None:
                                                            raise PortableFault(1, None)
                                                        value_41 = value_40.get()
                                                        value_42 = len(value_41.cells)
                                                        value_43 = int(value_42) & ((1 << 64) - 1)
                                                        value_44 = float(value_43)
                                                        value_45 = value_39 < value_44
                                                        value_46 = value_45
                                                    finally:
                                                        _roots.heap.poll()
                                                    if not value_46:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_47 = local_t2p_l6352_f1cb6c3c98_35.get()
                                                                if value_47 is None:
                                                                    raise PortableFault(1, None)
                                                                value_48 = value_47.get()
                                                                value_49 = local_t2p_l6353_2c7a30c4df_37
                                                                value_50 = value_49
                                                                if math.isnan(value_50):
                                                                    value_50 = 0
                                                                elif math.isinf(value_50):
                                                                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                                                                else:
                                                                    value_50 = int(value_50)
                                                                value_51 = int(value_50) & ((1 << 64) - 1)
                                                                if value_51 < 0 or value_51 >= len(value_48.cells):
                                                                    raise PortableFault(1, None)
                                                                value_52 = value_48.cells[value_51].get()
                                                                local_t2p_l6354_5303005c85_52 = _roots.bind(_Cell(value_52))
                                                            finally:
                                                                _roots.heap.poll()
                                                            with _roots.heap.statement_context:
                                                                value_54 = local_t2p_l6354_5303005c85_52.get()
                                                                _roots.operands[-1].append(value_54)
                                                                if value_54 is None:
                                                                    raise PortableFault(1, None)
                                                                value_55 = value_54.get()
                                                                _roots.operands[-1].append(value_55)
                                                                value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                                                                value_57 = value_56 != "stack"
                                                                value_58 = value_57
                                                                if not value_57:
                                                                    value_59 = local_t2p_l6354_5303005c85_52.get()
                                                                    _roots.operands[-1].append(value_59)
                                                                    if value_59 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_60 = value_59.get()
                                                                    _roots.operands[-1].append(value_60)
                                                                    value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                                                                    value_58 = value_61
                                                                if value_58:
                                                                    with _roots.heap.statement_context:
                                                                        value_62 = _Cell("t2p: unexpected native browser Error instance inventory")
                                                                        _roots.operands[-1].append(value_62)
                                                                        value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_62)
                                                                        _roots.operands[-1].append(value_63)
                                                                        raise _Return(value_63)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_64 = local_t2p_l6351_9c4d87e5f5_32.get()
                                                                _roots.operands[-1].append(value_64)
                                                                if value_64 is None:
                                                                    raise PortableFault(1, None)
                                                                value_65 = value_64.get()
                                                                _roots.operands[-1].append(value_65)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_66 = local_t2p_l6354_5303005c85_52.get()
                                                                        _roots.operands[-1].append(value_66)
                                                                        if value_66 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_67 = value_66.get()
                                                                        _roots.operands[-1].append(value_67)
                                                                        value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                                                                        value_69 = _Cell(value_68)
                                                                        _roots.operands[-1].append(value_69)
                                                                        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_69)
                                                                        _roots.operands[-1].append(value_70)
                                                                        value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                                        _roots.operands[-1].append(value_71)
                                                                        value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                                        _roots.operands[-1].append(value_72)
                                                                        value_73 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                                        _roots.operands[-1].append(value_73)
                                                                        value_74 = local_t2p_l6354_5303005c85_52.get()
                                                                        _roots.operands[-1].append(value_74)
                                                                        if value_74 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_75 = value_74.get()
                                                                        _roots.operands[-1].append(value_75)
                                                                        value_76 = (value_75._fields[5].get() if value_75._addressed & (1 << 5) else value_75._fields[5])
                                                                        value_77 = local_t2p_l6354_5303005c85_52.get()
                                                                        _roots.operands[-1].append(value_77)
                                                                        if value_77 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_78 = value_77.get()
                                                                        _roots.operands[-1].append(value_78)
                                                                        value_79 = (value_78._fields[2].get() if value_78._addressed & (1 << 2) else value_78._fields[2])
                                                                        value_80 = local_t2p_l6354_5303005c85_52.get()
                                                                        _roots.operands[-1].append(value_80)
                                                                        if value_80 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_81 = value_80.get()
                                                                        _roots.operands[-1].append(value_81)
                                                                        value_82 = (value_81._fields[3].get() if value_81._addressed & (1 << 3) else value_81._fields[3])
                                                                        value_83 = local_t2p_l6354_5303005c85_52.get()
                                                                        _roots.operands[-1].append(value_83)
                                                                        if value_83 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_84 = value_83.get()
                                                                        _roots.operands[-1].append(value_84)
                                                                        value_85 = (value_84._fields[4].get() if value_84._addressed & (1 << 4) else value_84._fields[4])
                                                                        value_86 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_70, value_71, value_72, value_73, value_76, value_79, value_82, value_85, "browser Error.stack needs original source stack/location evidence"))
                                                                        local_t2p_l6355_2ddcd50305_86 = _roots.bind(_Cell(value_86))
                                                                    value_88 = _roots.keep(local_t2p_l6355_2ddcd50305_86)
                                                                    value_89 = _roots.keep(value_88)
                                                                value_90 = _roots.keep(value_65.capacity)
                                                                try:
                                                                    value_65.cells.append(_Cell(value_89))
                                                                    value_91 = _roots.keep(len(value_65.cells))
                                                                    value_65.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
                                                                    if value_65.capacity != value_90:
                                                                        value_65.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_92 = local_t2p_l6353_2c7a30c4df_37
                                                            value_93 = value_92 + 1.0
                                                            local_t2p_l6353_2c7a30c4df_37 = value_93
                                                        finally:
                                                            _roots.heap.poll()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_37()
                                    with _roots.heap.statement_context:
                                        def value_94():
                                            try:
                                                local_t2p_l6356_7dbf6131b7_94 = 0.0
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_96 = local_t2p_l6356_7dbf6131b7_94
                                                        value_97 = local_t2p_l6349_bafd3b11ac_25.get()
                                                        if value_97 is None:
                                                            raise PortableFault(1, None)
                                                        value_98 = value_97.get()
                                                        value_99 = len(value_98.cells)
                                                        value_100 = int(value_99) & ((1 << 64) - 1)
                                                        value_101 = float(value_100)
                                                        value_102 = value_96 < value_101
                                                        value_103 = value_102
                                                    finally:
                                                        _roots.heap.poll()
                                                    if not value_103:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_104 = local_t2p_l6351_9c4d87e5f5_32.get()
                                                            _roots.operands[-1].append(value_104)
                                                            if value_104 is None:
                                                                raise PortableFault(1, None)
                                                            value_105 = value_104.get()
                                                            _roots.operands[-1].append(value_105)
                                                            value_106 = local_t2p_l6349_bafd3b11ac_25.get()
                                                            _roots.operands[-1].append(value_106)
                                                            if value_106 is None:
                                                                raise PortableFault(1, None)
                                                            value_107 = value_106.get()
                                                            _roots.operands[-1].append(value_107)
                                                            value_108 = local_t2p_l6356_7dbf6131b7_94
                                                            value_109 = _roots.keep(value_108)
                                                            if math.isnan(value_109):
                                                                value_109 = 0
                                                            elif math.isinf(value_109):
                                                                value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                                                            else:
                                                                value_109 = int(value_109)
                                                            value_110 = int(value_109) & ((1 << 64) - 1)
                                                            if value_110 < 0 or value_110 >= len(value_107.cells):
                                                                raise PortableFault(1, None)
                                                            value_111 = value_107.cells[value_110].get()
                                                            _roots.operands[-1].append(value_111)
                                                            value_112 = _roots.keep(value_105.capacity)
                                                            try:
                                                                value_105.cells.append(_Cell(value_111))
                                                                value_113 = _roots.keep(len(value_105.cells))
                                                                value_105.capacity = value_112 if value_113 <= value_112 else max(value_113, max(1, value_112 * 2))
                                                                if value_105.capacity != value_112:
                                                                    value_105.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_114 = local_t2p_l6356_7dbf6131b7_94
                                                            value_115 = value_114 + 1.0
                                                            local_t2p_l6356_7dbf6131b7_94 = value_115
                                                        finally:
                                                            _roots.heap.poll()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_94()
                                    with _roots.heap.statement_context:
                                        value_116 = local_t2p_l6346_cb5b2a0dd3_3.get()
                                        _roots.operands[-1].append(value_116)
                                        if value_116.tag != 6:
                                            raise PortableFault(1, None)
                                        value_117 = value_116._read(0)
                                        _roots.operands[-1].append(value_117)
                                        value_118 = _Cell(value_117)
                                        _roots.operands[-1].append(value_118)
                                        value_119 = local_t2p_l6351_9c4d87e5f5_32.get()
                                        _roots.operands[-1].append(value_119)
                                        value_120 = _Cell(value_119)
                                        _roots.operands[-1].append(value_120)
                                        value_121 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb(state, value_118, value_120)
                                    try:
                                        local_t2p_l6357_9fed5f5097_121 = ""
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        def value_123():
                                            nonlocal local_t2p_l6357_9fed5f5097_121
                                            try:
                                                local_t2p_l6358_aa16159158_123 = 0.0
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_125 = local_t2p_l6358_aa16159158_123
                                                        value_126 = local_t2p_l6349_bafd3b11ac_25.get()
                                                        if value_126 is None:
                                                            raise PortableFault(1, None)
                                                        value_127 = value_126.get()
                                                        value_128 = len(value_127.cells)
                                                        value_129 = int(value_128) & ((1 << 64) - 1)
                                                        value_130 = float(value_129)
                                                        value_131 = value_125 < value_130
                                                        value_132 = value_131
                                                    finally:
                                                        _roots.heap.poll()
                                                    if not value_132:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_133 = local_t2p_l6349_bafd3b11ac_25.get()
                                                                if value_133 is None:
                                                                    raise PortableFault(1, None)
                                                                value_134 = value_133.get()
                                                                value_135 = local_t2p_l6358_aa16159158_123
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
                                                                local_t2p_l6359_4199fbbcae_138 = _roots.bind(_Cell(value_138))
                                                            finally:
                                                                _roots.heap.poll()
                                                            with _roots.heap.statement_context:
                                                                value_140 = local_t2p_l6359_4199fbbcae_138.get()
                                                                _roots.operands[-1].append(value_140)
                                                                if value_140 is None:
                                                                    raise PortableFault(1, None)
                                                                value_141 = value_140.get()
                                                                _roots.operands[-1].append(value_141)
                                                                value_142 = (value_141._fields[0].get() if value_141._addressed & (1 << 0) else value_141._fields[0])
                                                                _roots.operands[-1].append(value_142)
                                                                value_143 = _storage._read_tag_37f69ecb266d05(value_142, _roots.operands[-1])
                                                                value_144 = value_143 == 4
                                                                value_145 = value_144
                                                                if value_144:
                                                                    value_146 = local_t2p_l6359_4199fbbcae_138.get()
                                                                    _roots.operands[-1].append(value_146)
                                                                    if value_146 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_147 = value_146.get()
                                                                    _roots.operands[-1].append(value_147)
                                                                    value_148 = (value_147._fields[0].get() if value_147._addressed & (1 << 0) else value_147._fields[0])
                                                                    _roots.operands[-1].append(value_148)
                                                                    if value_148.tag != 4:
                                                                        raise PortableFault(1, None)
                                                                    value_149 = value_148._read(0)
                                                                    value_150 = value_149 == "message"
                                                                    value_145 = value_150
                                                                value_151 = value_145
                                                                if value_145:
                                                                    value_152 = local_t2p_l6359_4199fbbcae_138.get()
                                                                    _roots.operands[-1].append(value_152)
                                                                    if value_152 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_153 = value_152.get()
                                                                    _roots.operands[-1].append(value_153)
                                                                    value_154 = (value_153._fields[4].get() if value_153._addressed & (1 << 4) else value_153._fields[4])
                                                                    value_155 = _roots.keep(not (value_154))
                                                                    value_151 = value_155
                                                                value_156 = value_151
                                                                if value_151:
                                                                    value_157 = local_t2p_l6359_4199fbbcae_138.get()
                                                                    _roots.operands[-1].append(value_157)
                                                                    if value_157 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_158 = value_157.get()
                                                                    _roots.operands[-1].append(value_158)
                                                                    value_159 = (value_158._fields[1].get() if value_158._addressed & (1 << 1) else value_158._fields[1])
                                                                    _roots.operands[-1].append(value_159)
                                                                    value_160 = _storage._read_tag_37f69ecb266d05(value_159, _roots.operands[-1])
                                                                    value_161 = value_160 == 4
                                                                    value_156 = value_161
                                                                if value_156:
                                                                    try:
                                                                        value_162 = local_t2p_l6359_4199fbbcae_138.get()
                                                                        if value_162 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_163 = value_162.get()
                                                                        value_164 = (value_163._fields[1].get() if value_163._addressed & (1 << 1) else value_163._fields[1])
                                                                        if value_164.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_165 = value_164._read(0)
                                                                        local_t2p_l6357_9fed5f5097_121 = value_165
                                                                    finally:
                                                                        _roots.heap.poll()
                                                                else:
                                                                    pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_166 = local_t2p_l6358_aa16159158_123
                                                            value_167 = value_166 + 1.0
                                                            local_t2p_l6358_aa16159158_123 = value_167
                                                        finally:
                                                            _roots.heap.poll()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_123()
                                    with _roots.heap.statement_context:
                                        value_168 = local_t2p_l6343_23a57b03e8_0.get()
                                        _roots.operands[-1].append(value_168)
                                        if value_168 is None:
                                            raise PortableFault(1, None)
                                        value_169 = value_168.get()
                                        _roots.operands[-1].append(value_169)
                                        value_170 = (value_169._fields[1].get() if value_169._addressed & (1 << 1) else value_169._fields[1])
                                        _roots.operands[-1].append(value_170)
                                        value_171 = local_t2p_l6345_1fb5c5f12a_2.get()
                                        value_172 = local_t2p_l6357_9fed5f5097_121
                                        if value_170 is None:
                                            raise PortableFault(1, None)
                                        value_173 = value_170.invoke(value_171, value_172)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_174 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_174)
                            raise _Return(value_174)
                    except _Thrown as value_12:
                        raise
                except BaseException as value_12:
                    value_11 = value_12
                if not isinstance(value_11, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_11):
                            with _roots.heap.statement_context:
                                value_175 = local_t2p_l6348_9047630dcd_9.get()
                                _roots.operands[-1].append(value_175)
                                value_176 = _storage._copy_477cc2338fb90c(value_175, False)
                                _roots.operands[-1].append(value_176)
                                value_177 = _Cell(value_176)
                                _roots.operands[-1].append(value_177)
                                value_178 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSwapErrorFactory_2060___7d80eb4c0d(state, value_177)
                                _roots.operands[-1].append(value_178)
                    except BaseException as value_12:
                        value_11 = value_12
                if value_11 is not None:
                    raise value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_2_0a1ce8b855 = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_2_0a1ce8b855(state, local_t2p_l6360_4da2700e68_0, local_t2p_l6361_b4ef647868_1):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_2_0a1ce8b855"
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_2_0a1ce8b855, unit_73e301235121, unit_ac2a4879f67a, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_2_0a1ce8b855:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_2_0a1ce8b855 = True
    with state._heap.frame(state, (local_t2p_l6360_4da2700e68_0, local_t2p_l6361_b4ef647868_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6360_4da2700e68_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l6360_4da2700e68_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_8)
                        value_10 = "Method Error.prototype.toString called on incompatible receiver " + value_9
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_11)
                        _roots.operands[-1].append(value_12)
                        _roots.operands[0].append(value_12)
                        return value_12
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l6360_4da2700e68_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l6361_b4ef647868_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsErrorToString_86876____f4e96b53d1(state, value_15, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
