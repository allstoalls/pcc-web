# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_windowC_0afb7a8692 = False
def fn_t2p_rt_browser_document_owner_ts_windowC_0afb7a8692(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_windowC_0afb7a8692"
    global _linked_fn_t2p_rt_browser_document_owner_ts_windowC_0afb7a8692, unit_01f1acaed127, unit_0d29f8aebc7c, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_7c4329879645, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_document_owner_ts_windowC_0afb7a8692:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_f as unit_01f1acaed127
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_e as unit_0d29f8aebc7c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_6 as unit_7c4329879645
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_document_owner_ts_windowC_0afb7a8692 = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Crypto")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke(argument0, argument1):
                        return unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_95fe7fd550(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_5()
                    return _Function(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_95fe7fd550, invoke, clone, state._function_code(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_95fe7fd550), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_7dbdb3b022(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_7dbdb3b022, invoke, clone, state._function_code(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_7dbdb3b022), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("function Crypto() { [native code] }")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSourceHostFunction_8437_76287ef64f(state, value_3, value_4, value_7, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l4_683efe3e44_12 = value_12
                _roots.scopes[-1].append(local_t2p_l4_683efe3e44_12)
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
                value_14 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("Crypto.prototype")
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Cell("subtle")
                        value_20 = _Cell("randomUUID")
                        value_21 = _Vector([value_19, value_20], 2)
                        local_t2p_l5_b0cb50bf84_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l5_b0cb50bf84_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPartialHostObject_22032_7deaa2c3e4(state, value_17, value_18, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l6_67104717c4_26 = value_26
                _roots.scopes[-1].append(local_t2p_l6_67104717c4_26)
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
                value_28 = local_t2p_l6_67104717c4_26
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("Crypto")
                _stmt_stack[-1].append(value_30)
                with _roots.heap.scope_context:
                    try:
                        value_31 = _Vector([], 0)
                        local_t2p_l7_cf2c831fd4_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l7_cf2c831fd4_31)
                    value_34 = value_33
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPartialHostObject_22032_7deaa2c3e4(state, value_29, value_30, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l8_73d7c64049_36 = value_36
                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_36)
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
                value_38 = local_t2p_l4_683efe3e44_12
                value_39 = value_38.tag
                value_40 = value_39 != 7
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l3_4724bf89c3_1.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42.tag
                    value_44 = value_43 != 7
                    value_41 = value_44
                value_45 = value_41
                if not value_41:
                    value_46 = local_t2p_l6_67104717c4_26
                    value_47 = value_46.tag
                    value_48 = value_47 != 7
                    value_45 = value_48
                value_49 = value_45
                if not value_45:
                    value_50 = local_t2p_l8_73d7c64049_36
                    value_51 = value_50.tag
                    value_52 = value_51 != 7
                    value_49 = value_52
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_53 = _Cell("t2p: missing browser Crypto owner")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_53)
                        _stmt_stack[-1].append(value_54)
                        _roots.operands[0].append(value_54)
                        return value_54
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
                value_55 = local_t2p_l6_67104717c4_26
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_57 = _Cell("toStringTag")
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("toPrimitive")
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _roots.keep(_Vector([value_59, value_62], 2))
                        local_t2p_l9_48b1474cb7_63 = _roots.bind(_Cell(value_63))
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
                    value_65 = _roots.keep(local_t2p_l9_48b1474cb7_63)
                    value_66 = value_65
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23586___f0936566f8(state, value_56, value_67)
                _stmt_stack[-1].append(value_68)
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
                value_69 = local_t2p_l8_73d7c64049_36
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_71 = _Cell("toStringTag")
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("toPrimitive")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _roots.keep(_Vector([value_73, value_76], 2))
                        local_t2p_l10_bfb1783f2d_77 = _roots.bind(_Cell(value_77))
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
                    value_79 = _roots.keep(local_t2p_l10_bfb1783f2d_77)
                    value_80 = value_79
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23586___f0936566f8(state, value_70, value_81)
                _stmt_stack[-1].append(value_82)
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
                value_83 = local_t2p_l4_683efe3e44_12
                if value_83.tag != 7:
                    raise PortableFault(1, None)
                value_84 = value_83._read(0)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("prototype")
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l6_67104717c4_26
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(False)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(False)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(False)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_85, value_86, value_88, value_89, value_90, value_91)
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
                value_93 = local_t2p_l6_67104717c4_26
                if value_93.tag != 7:
                    raise PortableFault(1, None)
                value_94 = value_93._read(0)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("constructor")
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l4_683efe3e44_12
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(False)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(True)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(True)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_95, value_96, value_98, value_99, value_100, value_101)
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
                value_103 = local_t2p_l6_67104717c4_26
                if value_103.tag != 7:
                    raise PortableFault(1, None)
                value_104 = value_103._read(0)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_106)
                value_107 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("Crypto")
                _stmt_stack[-1].append(value_109)
                value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(False)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(False)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(True)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_105, value_108, value_111, value_112, value_113, value_114)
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
                value_116 = _Cell("getRandomValues")
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(1.0)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell("function getRandomValues() { [native code] }")
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(False)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(True)
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l2_2f5406a576_0.get()
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l8_73d7c64049_36
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                def value_125(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_486a6d8840(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_126 = capture0.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture1.get()
                        value_129 = _storage._copy_e18b50ad06c684(value_128, True)
                        value_130 = _Cell(value_129)
                        return value_125(value_127, value_130)
                    return _Function(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_486a6d8840, invoke, clone, state._function_code(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_486a6d8840), (state, capture0, capture1,))
                value_131 = _roots.keep(value_125(value_122, value_124))
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_116, value_117, value_118, value_119, value_120, value_132)
                _stmt_stack[-1].append(value_133)
                local_t2p_l11_3de17e38ad_133 = value_133
                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_133)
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
                value_135 = local_t2p_l6_67104717c4_26
                if value_135.tag != 7:
                    raise PortableFault(1, None)
                value_136 = value_135._read(0)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell("getRandomValues")
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l11_3de17e38ad_133
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(True)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(True)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(True)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_137, value_138, value_140, value_141, value_142, value_143)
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
                    local_t2p_l12_ce5cecb714_144 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_146 = local_t2p_l12_ce5cecb714_144
                            value_147 = local_t2p_l3_4724bf89c3_1.get()
                            if value_147.tag != 7:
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
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_156:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_157 = local_t2p_l3_4724bf89c3_1.get()
                                    if value_157.tag != 7:
                                        raise PortableFault(1, None)
                                    value_158 = value_157._read(0)
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158.get()
                                    value_160 = (value_159._fields[3].get() if value_159._addressed & (1 << 3) else value_159._fields[3])
                                    if value_160 is None:
                                        raise PortableFault(1, None)
                                    value_161 = value_160.get()
                                    value_162 = local_t2p_l12_ce5cecb714_144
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
                                    local_t2p_l13_7c5e0b83ce_165 = value_165
                                    _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_165)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_167 = local_t2p_l13_7c5e0b83ce_165
                                    if value_167 is None:
                                        raise PortableFault(1, None)
                                    value_168 = value_167.get()
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = (value_168._fields[0].get() if value_168._addressed & (1 << 0) else value_168._fields[0])
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = value_169.tag
                                    value_171 = value_170 != 4
                                    value_172 = value_171
                                    if not value_171:
                                        value_173 = local_t2p_l13_7c5e0b83ce_165
                                        if value_173 is None:
                                            raise PortableFault(1, None)
                                        value_174 = value_173.get()
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = (value_174._fields[0].get() if value_174._addressed & (1 << 0) else value_174._fields[0])
                                        _stmt_stack[-1].append(value_175)
                                        if value_175.tag != 4:
                                            raise PortableFault(1, None)
                                        value_176 = value_175._read(0)
                                        value_177 = value_176 != "crypto"
                                        value_172 = value_177
                                    if value_172:
                                        def value_178():
                                            nonlocal local_t2p_l12_ce5cecb714_144
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_178()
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
                                    value_179 = local_t2p_l13_7c5e0b83ce_165
                                    if value_179 is None:
                                        raise PortableFault(1, None)
                                    value_180 = value_179.get()
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = (value_180._fields[4].get() if value_180._addressed & (1 << 4) else value_180._fields[4])
                                    value_182 = not (value_181)
                                    value_183 = value_182
                                    if not value_182:
                                        value_184 = local_t2p_l13_7c5e0b83ce_165
                                        if value_184 is None:
                                            raise PortableFault(1, None)
                                        value_185 = value_184.get()
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = (value_185._fields[8].get() if value_185._addressed & (1 << 8) else value_185._fields[8])
                                        value_187 = value_186 == ""
                                        value_183 = value_187
                                    if value_183:
                                        def value_188():
                                            nonlocal local_t2p_l12_ce5cecb714_144
                                            with _roots.heap.statement_context:
                                                value_189 = _Cell("t2p: expected an unbound Window crypto accessor")
                                                _stmt_stack[-1].append(value_189)
                                                value_190 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_189)
                                                _stmt_stack[-1].append(value_190)
                                                _roots.operands[0].append(value_190)
                                                return (value_190,)
                                        _forwarded = value_188()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                    value_191 = None
                                    try:
                                        value_193 = local_t2p_l13_7c5e0b83ce_165
                                        if value_193 is None:
                                            raise PortableFault(1, None)
                                        value_194 = value_193.get()
                                        _stmt_stack[-1].append(value_194)
                                        value_192 = value_194
                                    except PortableFault as value_195:
                                        value_191 = value_195
                                        value_192 = None
                                    value_196 = _Cell("get crypto")
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell("function get crypto() { [native code] }")
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell(False)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(True)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = local_t2p_l3_4724bf89c3_1.get()
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = local_t2p_l8_73d7c64049_36
                                    value_204 = _Cell(value_203)
                                    _stmt_stack[-1].append(value_204)
                                    def value_205(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f569881b2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_206 = capture0.get()
                                            value_207 = _storage._copy_e18b50ad06c684(value_206, True)
                                            value_208 = _Cell(value_207)
                                            value_209 = capture1.get()
                                            value_210 = _storage._copy_e18b50ad06c684(value_209, True)
                                            value_211 = _Cell(value_210)
                                            return value_205(value_208, value_211)
                                        return _Function(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f569881b2, invoke, clone, state._function_code(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f569881b2), (state, capture0, capture1,))
                                    value_212 = _roots.keep(value_205(value_202, value_204))
                                    value_213 = _Cell(value_212)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_196, value_197, value_198, value_199, value_200, value_213)
                                    _stmt_stack[-1].append(value_214)
                                    if value_191 is not None:
                                        raise value_191
                                    value_192._cell(2).value = value_214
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
                                    value_215 = None
                                    try:
                                        value_217 = local_t2p_l13_7c5e0b83ce_165
                                        if value_217 is None:
                                            raise PortableFault(1, None)
                                        value_218 = value_217.get()
                                        value_216 = value_218
                                    except PortableFault as value_219:
                                        value_215 = value_219
                                        value_216 = None
                                    if value_215 is not None:
                                        raise value_215
                                    value_216._cell(8).value = ""
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_220 = local_t2p_l4_683efe3e44_12
                                    _roots.operands[0].append(value_220)
                                    return value_220
                                finally:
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
                                value_221 = local_t2p_l12_ce5cecb714_144
                                value_222 = value_221 + 1.0
                                local_t2p_l12_ce5cecb714_144 = value_222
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
                value_223 = _Cell("t2p: missing Window crypto accessor")
                _stmt_stack[-1].append(value_223)
                value_224 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_223)
                _stmt_stack[-1].append(value_224)
                _roots.operands[0].append(value_224)
                return value_224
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

_linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_b3b1741f62 = False
def fn_t2p_rt_browser_document_owner_ts_jsBrows_b3b1741f62(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_jsBrows_b3b1741f62"
    global _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_b3b1741f62, unit_4e0e3de72375, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_b3b1741f62:
        from pcc_web.runtime.units.runtime_source import browser_media_c10fec1b50 as unit_4e0e3de72375
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_b3b1741f62 = True
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                value_10 = value_9 != 0.0
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("t2p: browser media environment is already installed")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_11)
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
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l47_e24738c294_1.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4e0e3de72375.fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e(state, value_16, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l48_6e13c3f6c3_19 = value_19
                _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_19)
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
                value_21 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[6].get() if value_22._addressed & (1 << 6) else value_22._fields[6])
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l48_6e13c3f6c3_19
                value_26 = value_24.capacity
                try:
                    value_24.cells.append(_Cell(value_25))
                    value_27 = len(value_24.cells)
                    value_24.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                    if value_24.capacity != value_26:
                        value_24.owner = object()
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
            try:
                value_28 = local_t2p_l48_6e13c3f6c3_19
                _roots.operands[0].append(value_28)
                return value_28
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

_linked_fn_t2p_rt_browser_document_owner_ts_mutatio_4de2262e29 = False
def fn_t2p_rt_browser_document_owner_ts_mutatio_4de2262e29(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_mutatio_4de2262e29"
    global _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_4de2262e29, unit_01f1acaed127, unit_0f728021a670, unit_1b146fe98089, unit_1d66af220867, unit_3e8550d7330a, unit_5178b0ef0274, unit_53e69988cd49, unit_557cc4ea44b0, unit_d79bc5f7d0bd, unit_e5b6bd546569
    if not _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_4de2262e29:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_f as unit_01f1acaed127
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_0 as unit_0f728021a670
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_d as unit_1d66af220867
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_2 as unit_5178b0ef0274
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_7 as unit_53e69988cd49
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_b as unit_e5b6bd546569
        _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_4de2262e29 = True
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("MutationObserver")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_4, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l72_8a8b358134_7 = value_7
                _roots.scopes[-1].append(local_t2p_l72_8a8b358134_7)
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
                value_9 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("MutationObserver")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_10, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l73_0c46b7f83c_13 = value_13
                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_13)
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
                value_15 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("MutationRecord")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_16, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l74_dfd2936577_19 = value_19
                _roots.scopes[-1].append(local_t2p_l74_dfd2936577_19)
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
                        value_21 = _Vector([], 0)
                        local_t2p_l75_8904cfc5f1_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l75_8904cfc5f1_21)
                    value_24 = value_23
                local_t2p_l76_7abea40ec6_24 = value_24
                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_24)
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
                value_26 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l77_93acd82ba8_26 = value_26
                _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_26)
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
                        value_28 = _Vector([], 0)
                        local_t2p_l78_74f2c69a00_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l78_74f2c69a00_28)
                    value_31 = value_30
                local_t2p_l79_e582939d8a_31 = _roots.bind(_Cell(value_31))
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
                local_t2p_l80_57d75c6e32_32 = _roots.bind(_Cell(False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l81_ac80d6242e_33 = _roots.bind(_Cell(False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l76_7abea40ec6_24
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_document_owner_ts_t2p_sta_9404ade739(state, capture0, _Cell(argument1))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _Cell(value_38)
                        return value_37(value_39)
                    return _Function(fn_t2p_rt_browser_document_owner_ts_t2p_sta_9404ade739, invoke, clone, state._function_code(fn_t2p_rt_browser_document_owner_ts_t2p_sta_9404ade739), (state, capture0,))
                value_40 = _roots.keep(value_37(value_36))
                local_t2p_l82_620cd159b2_40 = value_40
                _roots.scopes[-1].append(local_t2p_l82_620cd159b2_40)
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
                def value_42():
                    def invoke(argument0):
                        return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_877d74e354(state, _Cell(argument0))
                    def clone():
                        return value_42()
                    return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_877d74e354, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_877d74e354), (state, ))
                value_43 = _roots.keep(value_42())
                local_t2p_l83_8862fa430a_43 = value_43
                _roots.scopes[-1].append(local_t2p_l83_8862fa430a_43)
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
                value_45 = local_t2p_l71_410ee583b3_1.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _roots.keep(local_t2p_l79_e582939d8a_31)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _roots.keep(local_t2p_l80_57d75c6e32_32)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _roots.keep(local_t2p_l81_ac80d6242e_33)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l83_8862fa430a_43
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2, capture3, capture4):
                    def invoke():
                        return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d00c16b7d6(state, capture0, capture1, capture2, capture3, capture4)
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture2.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture3.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture4.get()
                        value_65 = value_64.clone() if value_64 is not None else None
                        value_66 = _Cell(value_65)
                        return value_55(value_57, value_59, value_61, value_63, value_66)
                    return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d00c16b7d6, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d00c16b7d6), (state, capture0, capture1, capture2, capture3, capture4,))
                value_67 = _roots.keep(value_55(value_46, value_48, value_50, value_52, value_54))
                local_t2p_l84_b80febd6a6_67 = value_67
                _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_67)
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
                value_69 = _roots.keep(local_t2p_l79_e582939d8a_31)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _roots.keep(local_t2p_l80_57d75c6e32_32)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l84_b80febd6a6_67
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                def value_75(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_browser_document_owner_ts_t2p_sta_2225e2cd68(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_76 = capture0.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture1.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture2.get()
                        value_81 = value_80.clone() if value_80 is not None else None
                        value_82 = _Cell(value_81)
                        return value_75(value_77, value_79, value_82)
                    return _Function(fn_t2p_rt_browser_document_owner_ts_t2p_sta_2225e2cd68, invoke, clone, state._function_code(fn_t2p_rt_browser_document_owner_ts_t2p_sta_2225e2cd68), (state, capture0, capture1, capture2,))
                value_83 = _roots.keep(value_75(value_70, value_72, value_74))
                local_t2p_l85_d19e62c43f_83 = value_83
                _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_83)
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
                value_85 = local_t2p_l72_8a8b358134_7
                value_86 = value_85.tag
                value_87 = value_86 == 7
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = None
                        try:
                            value_90 = local_t2p_l72_8a8b358134_7
                            if value_90.tag != 7:
                                raise PortableFault(1, None)
                            value_91 = value_90._read(0)
                            _stmt_stack[-1].append(value_91)
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91.get()
                            _stmt_stack[-1].append(value_92)
                            value_89 = value_92
                        except PortableFault as value_93:
                            value_88 = value_93
                            value_89 = None
                        value_94 = _Cell("MutationObserver")
                        _stmt_stack[-1].append(value_94)
                        def value_95():
                            def invoke(argument0, argument1):
                                return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_415493dbe3(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_95()
                            return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_415493dbe3, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_415493dbe3), (state, ))
                        value_96 = _roots.keep(value_95())
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l76_7abea40ec6_24
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        def value_100(capture0):
                            def invoke(argument1, argument2):
                                return unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9b70a2b65c(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_101 = capture0.get()
                                value_102 = _Cell(value_101)
                                return value_100(value_102)
                            return _Function(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9b70a2b65c, invoke, clone, state._function_code(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9b70a2b65c), (state, capture0,))
                        value_103 = _roots.keep(value_100(value_99))
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("MutationObserver")
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_eb6345e9da(state, value_105)
                        _stmt_stack[-1].append(value_106)
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106.get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = (value_107._fields[2].get() if value_107._addressed & (1 << 2) else value_107._fields[2])
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_94, value_97, value_104, value_109])
                        _stmt_stack[-1].append(value_110)
                        if value_88 is not None:
                            raise value_88
                        value_89._cell(5).value = _storage._store_1ace6f09ebc9cd(value_89._cell(5).value, value_110)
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
                value_111 = local_t2p_l73_0c46b7f83c_13
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("MutationObserver.prototype")
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell("observe")
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("value")
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l82_620cd159b2_40
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                def value_120(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_404388031b(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_121 = capture0.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture1.get()
                        value_124 = value_123.clone() if value_123 is not None else None
                        value_125 = _Cell(value_124)
                        return value_120(value_122, value_125)
                    return _Function(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_404388031b, invoke, clone, state._function_code(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_404388031b), (state, capture0, capture1,))
                value_126 = _roots.keep(value_120(value_117, value_119))
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_112, value_113, value_114, value_115, value_127)
                _stmt_stack[-1].append(value_128)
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
                value_129 = local_t2p_l73_0c46b7f83c_13
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell("MutationObserver.prototype")
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell("takeRecords")
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell("value")
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l82_620cd159b2_40
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l83_8862fa430a_43
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                def value_138(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8750a37f8c(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_139 = capture0.get()
                        value_140 = value_139.clone() if value_139 is not None else None
                        value_141 = _Cell(value_140)
                        value_142 = capture1.get()
                        value_143 = value_142.clone() if value_142 is not None else None
                        value_144 = _Cell(value_143)
                        return value_138(value_141, value_144)
                    return _Function(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8750a37f8c, invoke, clone, state._function_code(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8750a37f8c), (state, capture0, capture1,))
                value_145 = _roots.keep(value_138(value_135, value_137))
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_130, value_131, value_132, value_133, value_146)
                _stmt_stack[-1].append(value_147)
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
                value_148 = local_t2p_l73_0c46b7f83c_13
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell("MutationObserver.prototype")
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell("disconnect")
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell("value")
                _stmt_stack[-1].append(value_152)
                value_153 = local_t2p_l82_620cd159b2_40
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                def value_155(capture0):
                    def invoke(argument1, argument2):
                        return unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad991d65f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_156 = capture0.get()
                        value_157 = value_156.clone() if value_156 is not None else None
                        value_158 = _Cell(value_157)
                        return value_155(value_158)
                    return _Function(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad991d65f, invoke, clone, state._function_code(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad991d65f), (state, capture0,))
                value_159 = _roots.keep(value_155(value_154))
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_149, value_150, value_151, value_152, value_160)
                _stmt_stack[-1].append(value_161)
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
                        value_162 = [_Cell(item) for item in ("type", "target", "addedNodes", "removedNodes", "previousSibling", "nextSibling", "attributeName", "attributeNamespace", "oldValue",)]
                        value_163 = _Vector(value_162, 9)
                        local_t2p_l86_e42fdd540d_163 = _roots.bind(_Cell(value_163))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_165 = _roots.keep(local_t2p_l86_e42fdd540d_163)
                    value_166 = value_165
                local_t2p_l87_b8501ed3b0_166 = value_166
                _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_166)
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
                    local_t2p_l88_53a4f681e3_167 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_169 = local_t2p_l88_53a4f681e3_167
                            value_170 = local_t2p_l87_b8501ed3b0_166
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
                            try:
                                value_177 = local_t2p_l87_b8501ed3b0_166
                                if value_177 is None:
                                    raise PortableFault(1, None)
                                value_178 = value_177.get()
                                value_179 = local_t2p_l88_53a4f681e3_167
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
                                local_t2p_l89_8ab40717a2_182 = value_182
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_184 = local_t2p_l74_dfd2936577_19
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = _Cell("MutationRecord.prototype")
                                _stmt_stack[-1].append(value_186)
                                value_187 = local_t2p_l89_8ab40717a2_182
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell("get")
                                _stmt_stack[-1].append(value_189)
                                value_190 = local_t2p_l70_df915044d4_0.get()
                                _stmt_stack[-1].append(value_190)
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = local_t2p_l77_93acd82ba8_26
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = local_t2p_l89_8ab40717a2_182
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                def value_196(capture0, capture1, capture2):
                                    def invoke(argument3, argument4):
                                        return unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5f259e6310(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_197 = capture0.get()
                                        value_198 = _Cell(value_197)
                                        value_199 = capture1.get()
                                        value_200 = _Cell(value_199)
                                        value_201 = capture2.get()
                                        value_202 = _Cell(value_201)
                                        return value_196(value_198, value_200, value_202)
                                    return _Function(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5f259e6310, invoke, clone, state._function_code(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5f259e6310), (state, capture0, capture1, capture2,))
                                value_203 = _roots.keep(value_196(value_191, value_193, value_195))
                                value_204 = _Cell(value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_185, value_186, value_188, value_189, value_204)
                                _stmt_stack[-1].append(value_205)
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
                                value_206 = local_t2p_l88_53a4f681e3_167
                                value_207 = value_206 + 1.0
                                local_t2p_l88_53a4f681e3_167 = value_207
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
                value_208 = None
                try:
                    value_210 = local_t2p_l70_df915044d4_0.get()
                    _stmt_stack[-1].append(value_210)
                    if value_210 is None:
                        raise PortableFault(1, None)
                    value_211 = value_210.get()
                    _stmt_stack[-1].append(value_211)
                    value_212 = (value_211._fields[0].get() if value_211._addressed & (1 << 0) else value_211._fields[0])
                    _stmt_stack[-1].append(value_212)
                    if value_212 is None:
                        raise PortableFault(1, None)
                    value_213 = value_212.get()
                    _stmt_stack[-1].append(value_213)
                    value_209 = value_213
                except PortableFault as value_214:
                    value_208 = value_214
                    value_209 = None
                value_215 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = local_t2p_l74_dfd2936577_19
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = local_t2p_l76_7abea40ec6_24
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = local_t2p_l77_93acd82ba8_26
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = local_t2p_l85_d19e62c43f_83
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                def value_225(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cc7bf25e8(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_226 = capture0.get()
                        value_227 = _Cell(value_226)
                        value_228 = capture1.get()
                        value_229 = _storage._copy_e18b50ad06c684(value_228, True)
                        value_230 = _Cell(value_229)
                        value_231 = capture2.get()
                        value_232 = _Cell(value_231)
                        value_233 = capture3.get()
                        value_234 = _Cell(value_233)
                        value_235 = capture4.get()
                        value_236 = value_235.clone() if value_235 is not None else None
                        value_237 = _Cell(value_236)
                        return value_225(value_227, value_230, value_232, value_234, value_237)
                    return _Function(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cc7bf25e8, invoke, clone, state._function_code(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cc7bf25e8), (state, capture0, capture1, capture2, capture3, capture4,))
                value_238 = _roots.keep(value_225(value_216, value_218, value_220, value_222, value_224))
                if value_208 is not None:
                    raise value_208
                value_209._cell(0).value = value_238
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
                value_239 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = _roots.keep(local_t2p_l79_e582939d8a_31)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = _roots.keep(local_t2p_l81_ac80d6242e_33)
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                def value_245(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_browser_document_owner_ts_t2p_sta_158eaa47de(state, capture0, capture1, capture2)
                    def clone():
                        value_246 = capture0.get()
                        value_247 = _Cell(value_246)
                        value_248 = capture1.get()
                        value_249 = _Cell(value_248)
                        value_250 = capture2.get()
                        value_251 = _Cell(value_250)
                        return value_245(value_247, value_249, value_251)
                    return _Function(fn_t2p_rt_browser_document_owner_ts_t2p_sta_158eaa47de, invoke, clone, state._function_code(fn_t2p_rt_browser_document_owner_ts_t2p_sta_158eaa47de), (state, capture0, capture1, capture2,))
                value_252 = _roots.keep(value_245(value_240, value_242, value_244))
                _roots.operands[0].append(value_252)
                return value_252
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_9404ade739 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_9404ade739(state, local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_9404ade739"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_9404ade739, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_9404ade739:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_9404ade739 = True
    with state._heap.frame(state, (local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l235_26c22d455c_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l235_26c22d455c_2
                            value_5 = local_t2p_l233_e0ea624ee3_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l234_99f8724dff_1.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l233_e0ea624ee3_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l235_26c22d455c_2
                                value_17 = value_16
                                if math.isnan(value_17):
                                    value_17 = 0
                                elif math.isinf(value_17):
                                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                                else:
                                    value_17 = int(value_17)
                                value_18 = int(value_17) & ((1 << 64) - 1)
                                if value_18 < 0 or value_18 >= len(value_15.cells):
                                    raise PortableFault(1, None)
                                value_19 = value_15.cells[value_18].get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_13, value_22)
                                if value_23:
                                    try:
                                        value_24 = local_t2p_l233_e0ea624ee3_0.get()
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_26 = local_t2p_l235_26c22d455c_2
                                        value_27 = value_26
                                        if math.isnan(value_27):
                                            value_27 = 0
                                        elif math.isinf(value_27):
                                            value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                        else:
                                            value_27 = int(value_27)
                                        value_28 = int(value_27) & ((1 << 64) - 1)
                                        if value_28 < 0 or value_28 >= len(value_25.cells):
                                            raise PortableFault(1, None)
                                        value_29 = value_25.cells[value_28].get()
                                        _roots.operands[0].append(value_29)
                                        return value_29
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_30 = local_t2p_l235_26c22d455c_2
                                value_31 = value_30 + 1.0
                                local_t2p_l235_26c22d455c_2 = value_31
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
                value_32 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_32)
                _stmt_stack[-1].append(value_33)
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
                value_34 = local_t2p_l233_e0ea624ee3_0.get()
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                value_36 = 0.0
                if math.isnan(value_36):
                    value_36 = 0
                elif math.isinf(value_36):
                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                else:
                    value_36 = int(value_36)
                value_37 = int(value_36) & ((1 << 64) - 1)
                if value_37 < 0 or value_37 >= len(value_35.cells):
                    raise PortableFault(1, None)
                value_38 = value_35.cells[value_37].get()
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2225e2cd68 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_2225e2cd68(state, local_t2p_l256_f6bd75e590_0, local_t2p_l257_5f50f1db47_1, local_t2p_l258_e93f55970c_2, local_t2p_l259_a965fa378c_3) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_2225e2cd68"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2225e2cd68, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2225e2cd68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2225e2cd68 = True
    with state._heap.frame(state, (local_t2p_l256_f6bd75e590_0, local_t2p_l257_5f50f1db47_1, local_t2p_l258_e93f55970c_2, local_t2p_l259_a965fa378c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l259_a965fa378c_3.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[4].get() if value_6._addressed & (1 << 4) else value_6._fields[4])
                value_8 = not (value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l256_f6bd75e590_0.get()
                        _stmt_stack[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l259_a965fa378c_3.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = value_11.capacity
                        try:
                            value_11.cells.append(_Cell(value_12))
                            value_14 = len(value_11.cells)
                            value_11.capacity = value_13 if value_14 <= value_13 else max(value_14, max(1, value_13 * 2))
                            if value_11.capacity != value_13:
                                value_11.owner = object()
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
                    try:
                        value_15 = None
                        try:
                            value_17 = local_t2p_l259_a965fa378c_3.get()
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_16 = value_18
                        except PortableFault as value_19:
                            value_15 = value_19
                            value_16 = None
                        if value_15 is not None:
                            raise value_15
                        value_16._cell(4).value = True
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
                value_20 = local_t2p_l257_5f50f1db47_1.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = not (value_21)
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l257_5f50f1db47_1.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_23.value = True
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
                        value_24 = local_t2p_l258_e93f55970c_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsEnqueueJob_402290____06319bc7e7(state, value_25)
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_158eaa47de = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_158eaa47de(state, local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_158eaa47de"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_158eaa47de, unit_0f728021a670
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_158eaa47de:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_0 as unit_0f728021a670
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_158eaa47de = True
    with state._heap.frame(state, (local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l322_de35ee4485_2.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_4.value = True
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
                value_5 = local_t2p_l321_fbd27d887b_1.get()
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l323_ed570822ba_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l323_ed570822ba_6)
                    value_9 = value_8
                if value_5 is None:
                    raise PortableFault(1, None)
                value_5.value = value_9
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
                value_10 = None
                try:
                    value_12 = local_t2p_l320_011cf9de93_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_11 = value_15
                except PortableFault as value_16:
                    value_10 = value_16
                    value_11 = None
                def value_17():
                    def invoke(argument0):
                        return unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_dfc3209286(state, _Cell(argument0))
                    def clone():
                        return value_17()
                    return _Function(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_dfc3209286, invoke, clone, state._function_code(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_dfc3209286), (state, ))
                value_18 = _roots.keep(value_17())
                if value_10 is not None:
                    raise value_10
                value_11._cell(0).value = value_18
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfc8f07517 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfc8f07517(state, local_t2p_l382_eec980ca0d_0, local_t2p_l383_c3ad26a57c_1, local_t2p_l384_0b8bfe78f7_2, local_t2p_l385_56d5c46ce1_3, local_t2p_l386_24bcf44e94_4, local_t2p_l387_4172b1a838_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfc8f07517"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfc8f07517, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfc8f07517:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfc8f07517 = True
    with state._heap.frame(state, (local_t2p_l382_eec980ca0d_0, local_t2p_l383_c3ad26a57c_1, local_t2p_l384_0b8bfe78f7_2, local_t2p_l385_56d5c46ce1_3, local_t2p_l386_24bcf44e94_4, local_t2p_l387_4172b1a838_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l382_eec980ca0d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l386_24bcf44e94_4.get()
                _stmt_stack[-1].append(value_8)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_9 = value_7.invoke(value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l388_6f31287587_9 = value_9
                _roots.scopes[-1].append(local_t2p_l388_6f31287587_9)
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
                value_11 = local_t2p_l385_56d5c46ce1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l387_4172b1a838_5.get()
                _stmt_stack[-1].append(value_12)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_13 = value_11.invoke("unobserve", value_12)
                local_t2p_l389_3da7494dc8_13 = value_13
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
                    local_t2p_l390_a7b6cdc305_14 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l390_a7b6cdc305_14
                            value_17 = local_t2p_l388_6f31287587_9
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = len(value_20.cells)
                            value_22 = int(value_21) & ((1 << 64) - 1)
                            value_23 = float(value_22)
                            value_24 = value_16 < value_23
                            value_25 = value_24
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_25:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l388_6f31287587_9
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                                _stmt_stack[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l390_a7b6cdc305_14
                                value_31 = value_30
                                if math.isnan(value_31):
                                    value_31 = 0
                                elif math.isinf(value_31):
                                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                                else:
                                    value_31 = int(value_31)
                                value_32 = int(value_31) & ((1 << 64) - 1)
                                if value_32 < 0 or value_32 >= len(value_29.cells):
                                    raise PortableFault(1, None)
                                value_33 = value_29.cells[value_32].get()
                                _stmt_stack[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                                value_36 = local_t2p_l389_3da7494dc8_13
                                value_37 = value_35 == value_36
                                if value_37:
                                    with _roots.heap.statement_context:
                                        value_38 = local_t2p_l384_0b8bfe78f7_2.get()
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = local_t2p_l388_6f31287587_9
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l390_a7b6cdc305_14
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_38.invoke(value_41, value_42)
                                    with _roots.heap.statement_context:
                                        raise _Break()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_44 = local_t2p_l390_a7b6cdc305_14
                                value_45 = value_44 + 1.0
                                local_t2p_l390_a7b6cdc305_14 = value_45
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
                value_46 = local_t2p_l388_6f31287587_9
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                _stmt_stack[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = len(value_49.cells)
                value_51 = int(value_50) & ((1 << 64) - 1)
                value_52 = float(value_51)
                value_53 = value_52 == 0.0
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l383_c3ad26a57c_1.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l388_6f31287587_9
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_56 = value_54.invoke(value_55)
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
                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_57)
                _roots.operands[0].append(value_57)
                return value_57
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfb16fb39e = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfb16fb39e(state, local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1, local_t2p_l422_e0d8907585_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfb16fb39e"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfb16fb39e, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfb16fb39e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfb16fb39e = True
    with state._heap.frame(state, (local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1, local_t2p_l422_e0d8907585_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l420_2323411c5e_0.get()
                value_5 = "Failed to construct '" + value_4
                value_6 = value_5 + "': Please use the 'new' operator, this DOM object constructor cannot be called as a function."
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_7)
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff647027f9 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff647027f9(state, local_t2p_l512_06d1e42187_0, local_t2p_l513_e75f8ec5d5_1, local_t2p_l514_a1b60fd3d9_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff647027f9"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff647027f9, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff647027f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff647027f9 = True
    with state._heap.frame(state, (local_t2p_l512_06d1e42187_0, local_t2p_l513_e75f8ec5d5_1, local_t2p_l514_a1b60fd3d9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l512_06d1e42187_0.get()
                        _stmt_stack[-1].append(value_4)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_5 = local_t2p_l513_e75f8ec5d5_1.get()
                                value_6 = _Cell(value_5)
                                _stmt_stack[-1].append(value_6)
                                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = local_t2p_l514_a1b60fd3d9_2.get()
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = _roots.keep(_Vector([value_8, value_12], 2))
                                local_t2p_l515_5a7553e71f_13 = _roots.bind(_Cell(value_13))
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
                            value_15 = _roots.keep(local_t2p_l515_5a7553e71f_13)
                            value_16 = value_15
                        if value_4 is None:
                            raise PortableFault(1, None)
                        value_17 = value_4.invoke(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(_Vector([value_18], 1))
                        local_t2p_l516_ae30b01bc5_19 = _roots.bind(_Cell(value_19))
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
                    value_21 = _roots.keep(local_t2p_l516_ae30b01bc5_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l517_0d317d136f_24 = value_24
                _roots.scopes[-1].append(local_t2p_l517_0d317d136f_24)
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
                value_26 = local_t2p_l517_0d317d136f_24
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsArrayFreeze_62734____27703d89c4(state, value_27)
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
                value_29 = local_t2p_l517_0d317d136f_24
                _roots.operands[0].append(value_29)
                return value_29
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
