# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f = False
def fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f(state, local_t2p_l10935_ed7e52bf7a_0, local_t2p_l10936_90f31e322f_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f"
    global _linked_fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f, unit_09f79c5009ca, unit_51fda80c043a, unit_5573b240bfc1, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_e5b6bd546569, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_4 as unit_5573b240bfc1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_b as unit_e5b6bd546569
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f = True
    with state._heap.frame(state, (local_t2p_l10935_ed7e52bf7a_0, local_t2p_l10936_90f31e322f_1,)) as _roots:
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
                        return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_5()
                    return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("function Crypto() { [native code] }")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_3, value_4, value_7, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l10937_280d6c0622_12 = value_12
                _roots.scopes[-1].append(local_t2p_l10937_280d6c0622_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_15)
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
                        local_t2p_l10938_ed2fd4e1bc_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l10938_ed2fd4e1bc_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_17, value_18, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l10939_056f1383f9_26 = value_26
                _roots.scopes[-1].append(local_t2p_l10939_056f1383f9_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l10939_056f1383f9_26
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("Crypto")
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    try:
                        value_32 = _Vector([], 0)
                        local_t2p_l10940_37abf047a2_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l10940_37abf047a2_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_30, value_31, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l10941_44bf2639f2_37 = value_37
                _roots.scopes[-1].append(local_t2p_l10941_44bf2639f2_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l10937_280d6c0622_12
                value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                value_41 = value_40 != 7
                value_42 = value_41
                if not value_41:
                    value_43 = local_t2p_l10936_90f31e322f_1.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = _storage._read_tag_722c8d56560652(value_43, _roots.operands[-1])
                    value_45 = value_44 != 7
                    value_42 = value_45
                value_46 = value_42
                if not value_42:
                    value_47 = local_t2p_l10939_056f1383f9_26
                    value_48 = _storage._read_tag_722c8d56560652(value_47, _roots.operands[-1])
                    value_49 = value_48 != 7
                    value_46 = value_49
                value_50 = value_46
                if not value_46:
                    value_51 = local_t2p_l10941_44bf2639f2_37
                    value_52 = _storage._read_tag_722c8d56560652(value_51, _roots.operands[-1])
                    value_53 = value_52 != 7
                    value_50 = value_53
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_54 = _Cell("t2p: missing browser Crypto owner")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_54)
                        _stmt_stack[-1].append(value_55)
                        _roots.operands[0].append(value_55)
                        return value_55
                    except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l10939_056f1383f9_26
                value_57 = _storage._copy_722c8d56560652(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_59 = _Cell("toStringTag")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell("toPrimitive")
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _roots.keep(_Vector([value_61, value_64], 2))
                        local_t2p_l10942_2440e2d8d9_65 = _roots.bind(_Cell(value_65))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = _roots.keep(local_t2p_l10942_2440e2d8d9_65)
                    value_68 = value_67
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_58, value_69)
                _stmt_stack[-1].append(value_70)
            except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l10941_44bf2639f2_37
                value_72 = _storage._copy_722c8d56560652(value_71, False)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_74 = _Cell("toStringTag")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("toPrimitive")
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _roots.keep(_Vector([value_76, value_79], 2))
                        local_t2p_l10943_28d4f45003_80 = _roots.bind(_Cell(value_80))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = _roots.keep(local_t2p_l10943_28d4f45003_80)
                    value_83 = value_82
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_73, value_84)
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
                value_86 = local_t2p_l10937_280d6c0622_12
                if value_86.tag != 7:
                    raise PortableFault(1, None)
                value_87 = value_86._read(0)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("prototype")
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l10939_056f1383f9_26
                value_91 = _storage._copy_722c8d56560652(value_90, False)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(False)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(False)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(False)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_88, value_89, value_92, value_93, value_94, value_95)
            except (_Return, _Thrown) as _stmt_error:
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
                value_97 = local_t2p_l10939_056f1383f9_26
                if value_97.tag != 7:
                    raise PortableFault(1, None)
                value_98 = value_97._read(0)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("constructor")
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l10937_280d6c0622_12
                value_102 = _storage._copy_722c8d56560652(value_101, False)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(False)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(True)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(True)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_99, value_100, value_103, value_104, value_105, value_106)
            except (_Return, _Thrown) as _stmt_error:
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
                value_108 = local_t2p_l10939_056f1383f9_26
                if value_108.tag != 7:
                    raise PortableFault(1, None)
                value_109 = value_108._read(0)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_111)
                value_112 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell("Crypto")
                _stmt_stack[-1].append(value_114)
                value_115 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(False)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(False)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(True)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_110, value_113, value_116, value_117, value_118, value_119)
            except (_Return, _Thrown) as _stmt_error:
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
                value_121 = _Cell("getRandomValues")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(1.0)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("function getRandomValues() { [native code] }")
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(False)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(True)
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l10935_ed7e52bf7a_0.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l10941_44bf2639f2_37
                value_129 = _storage._copy_722c8d56560652(value_128, False)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                def value_131(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_132 = capture0.get()
                        value_133 = _Cell(value_132)
                        value_134 = capture1.get()
                        value_135 = _storage._copy_722c8d56560652(value_134, True)
                        value_136 = _Cell(value_135)
                        return value_131(value_133, value_136)
                    return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27), (state, capture0, capture1,))
                value_137 = _roots.keep(value_131(value_127, value_130))
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_121, value_122, value_123, value_124, value_125, value_138)
                _stmt_stack[-1].append(value_139)
                local_t2p_l10944_0772d5d5ba_139 = value_139
                _roots.scopes[-1].append(local_t2p_l10944_0772d5d5ba_139)
            except (_Return, _Thrown) as _stmt_error:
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
                value_141 = local_t2p_l10939_056f1383f9_26
                if value_141.tag != 7:
                    raise PortableFault(1, None)
                value_142 = value_141._read(0)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("getRandomValues")
                _stmt_stack[-1].append(value_144)
                value_145 = local_t2p_l10944_0772d5d5ba_139
                value_146 = _storage._copy_722c8d56560652(value_145, False)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(True)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(True)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(True)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_143, value_144, value_147, value_148, value_149, value_150)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l10945_406778face_151 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_153 = local_t2p_l10945_406778face_151
                            value_154 = local_t2p_l10936_90f31e322f_1.get()
                            if value_154.tag != 7:
                                raise PortableFault(1, None)
                            value_155 = value_154._read(0)
                            if value_155 is None:
                                raise PortableFault(1, None)
                            value_156 = value_155.get()
                            value_157 = (value_156._fields[3].get() if value_156._addressed & (1 << 3) else value_156._fields[3])
                            if value_157 is None:
                                raise PortableFault(1, None)
                            value_158 = value_157.get()
                            value_159 = len(value_158.cells)
                            value_160 = int(value_159) & ((1 << 64) - 1)
                            value_161 = float(value_160)
                            value_162 = value_153 < value_161
                            value_163 = value_162
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_163:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_164 = local_t2p_l10936_90f31e322f_1.get()
                                    if value_164.tag != 7:
                                        raise PortableFault(1, None)
                                    value_165 = value_164._read(0)
                                    if value_165 is None:
                                        raise PortableFault(1, None)
                                    value_166 = value_165.get()
                                    value_167 = (value_166._fields[3].get() if value_166._addressed & (1 << 3) else value_166._fields[3])
                                    if value_167 is None:
                                        raise PortableFault(1, None)
                                    value_168 = value_167.get()
                                    value_169 = local_t2p_l10945_406778face_151
                                    value_170 = value_169
                                    if math.isnan(value_170):
                                        value_170 = 0
                                    elif math.isinf(value_170):
                                        value_170 = ((1 << 64) - 1) if value_170 > 0 else 0
                                    else:
                                        value_170 = int(value_170)
                                    value_171 = int(value_170) & ((1 << 64) - 1)
                                    if value_171 < 0 or value_171 >= len(value_168.cells):
                                        raise PortableFault(1, None)
                                    value_172 = value_168.cells[value_171].get()
                                    local_t2p_l10946_76a60fbfc2_172 = value_172
                                    _roots.scopes[-1].append(local_t2p_l10946_76a60fbfc2_172)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_174 = local_t2p_l10946_76a60fbfc2_172
                                    if value_174 is None:
                                        raise PortableFault(1, None)
                                    value_175 = value_174.get()
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = (value_175._fields[0].get() if value_175._addressed & (1 << 0) else value_175._fields[0])
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _storage._read_tag_722c8d56560652(value_176, _roots.operands[-1])
                                    value_178 = value_177 != 4
                                    value_179 = value_178
                                    if not value_178:
                                        value_180 = local_t2p_l10946_76a60fbfc2_172
                                        if value_180 is None:
                                            raise PortableFault(1, None)
                                        value_181 = value_180.get()
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = (value_181._fields[0].get() if value_181._addressed & (1 << 0) else value_181._fields[0])
                                        _stmt_stack[-1].append(value_182)
                                        if value_182.tag != 4:
                                            raise PortableFault(1, None)
                                        value_183 = value_182._read(0)
                                        value_184 = value_183 != "crypto"
                                        value_179 = value_184
                                    if value_179:
                                        def value_185():
                                            nonlocal local_t2p_l10945_406778face_151
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_185()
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
                                    value_186 = local_t2p_l10946_76a60fbfc2_172
                                    if value_186 is None:
                                        raise PortableFault(1, None)
                                    value_187 = value_186.get()
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = (value_187._fields[4].get() if value_187._addressed & (1 << 4) else value_187._fields[4])
                                    value_189 = not (value_188)
                                    value_190 = value_189
                                    if not value_189:
                                        value_191 = local_t2p_l10946_76a60fbfc2_172
                                        if value_191 is None:
                                            raise PortableFault(1, None)
                                        value_192 = value_191.get()
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = (value_192._fields[8].get() if value_192._addressed & (1 << 8) else value_192._fields[8])
                                        value_194 = value_193 == ""
                                        value_190 = value_194
                                    if value_190:
                                        def value_195():
                                            nonlocal local_t2p_l10945_406778face_151
                                            with _roots.heap.statement_context:
                                                value_196 = _Cell("t2p: expected an unbound Window crypto accessor")
                                                _stmt_stack[-1].append(value_196)
                                                value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_196)
                                                _stmt_stack[-1].append(value_197)
                                                _roots.operands[0].append(value_197)
                                                return (value_197,)
                                        _forwarded = value_195()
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
                                    value_198 = None
                                    try:
                                        value_200 = local_t2p_l10946_76a60fbfc2_172
                                        if value_200 is None:
                                            raise PortableFault(1, None)
                                        value_201 = value_200.get()
                                        _stmt_stack[-1].append(value_201)
                                        value_199 = value_201
                                    except PortableFault as value_202:
                                        value_198 = value_202
                                        value_199 = None
                                    value_203 = _Cell("get crypto")
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell("function get crypto() { [native code] }")
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = _Cell(False)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(True)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = local_t2p_l10936_90f31e322f_1.get()
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _storage._copy_722c8d56560652(value_208, False)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = local_t2p_l10941_44bf2639f2_37
                                    value_212 = _storage._copy_722c8d56560652(value_211, False)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = _Cell(value_212)
                                    _stmt_stack[-1].append(value_213)
                                    def value_214(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_215 = capture0.get()
                                            value_216 = _storage._copy_722c8d56560652(value_215, True)
                                            value_217 = _Cell(value_216)
                                            value_218 = capture1.get()
                                            value_219 = _storage._copy_722c8d56560652(value_218, True)
                                            value_220 = _Cell(value_219)
                                            return value_214(value_217, value_220)
                                        return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b), (state, capture0, capture1,))
                                    value_221 = _roots.keep(value_214(value_210, value_213))
                                    value_222 = _Cell(value_221)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_203, value_204, value_205, value_206, value_207, value_222)
                                    _stmt_stack[-1].append(value_223)
                                    if value_198 is not None:
                                        raise value_198
                                    value_199._cell(2).value = _storage._store_722c8d56560652(value_199._cell(2).value, value_223)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_224 = None
                                    try:
                                        value_226 = local_t2p_l10946_76a60fbfc2_172
                                        if value_226 is None:
                                            raise PortableFault(1, None)
                                        value_227 = value_226.get()
                                        value_225 = value_227
                                    except PortableFault as value_228:
                                        value_224 = value_228
                                        value_225 = None
                                    if value_224 is not None:
                                        raise value_224
                                    value_225._cell(8).value = ""
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_229 = local_t2p_l10937_280d6c0622_12
                                    value_230 = _storage._copy_722c8d56560652(value_229, False)
                                    _roots.operands[0].append(value_230)
                                    return value_230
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
                                value_231 = local_t2p_l10945_406778face_151
                                value_232 = value_231 + 1.0
                                local_t2p_l10945_406778face_151 = value_232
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
                value_233 = _Cell("t2p: missing Window crypto accessor")
                _stmt_stack[-1].append(value_233)
                value_234 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_233)
                _stmt_stack[-1].append(value_234)
                _roots.operands[0].append(value_234)
                return value_234
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_xmlPars_7c88480eb2 = False
def fn_t2p_rt_browser_document_owner_ts_xmlPars_7c88480eb2(state, local_t2p_l11023_f992822062_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_xmlPars_7c88480eb2"
    global _linked_fn_t2p_rt_browser_document_owner_ts_xmlPars_7c88480eb2, unit_01f1acaed127, unit_1b146fe98089, unit_3e8550d7330a, unit_4736b2670bbc, unit_53e69988cd49, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_document_owner_ts_xmlPars_7c88480eb2:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_f as unit_01f1acaed127
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_3 as unit_4736b2670bbc
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_7 as unit_53e69988cd49
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_document_owner_ts_xmlPars_7c88480eb2 = True
    with state._heap.frame(state, (local_t2p_l11023_f992822062_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l11023_f992822062_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("DOMParser")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_3, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l11024_579286a1d7_6 = value_6
                _roots.scopes[-1].append(local_t2p_l11024_579286a1d7_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l11023_f992822062_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("DOMParser")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l11025_7c541a90cc_12 = value_12
                _roots.scopes[-1].append(local_t2p_l11025_7c541a90cc_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l11026_8745e875ea_14 = value_14
                _roots.scopes[-1].append(local_t2p_l11026_8745e875ea_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l11024_579286a1d7_6
                value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                value_18 = value_17 == 7
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = None
                        try:
                            value_21 = local_t2p_l11024_579286a1d7_6
                            if value_21.tag != 7:
                                raise PortableFault(1, None)
                            value_22 = value_21._read(0)
                            _stmt_stack[-1].append(value_22)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_20 = value_23
                        except PortableFault as value_24:
                            value_19 = value_24
                            value_20 = None
                        value_25 = "DOMParser"
                        def value_26():
                            def invoke(argument0, argument1):
                                return unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_744e4585d8(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_26()
                            return _Function(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_744e4585d8, invoke, clone, state._function_code(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_744e4585d8), (state, ))
                        value_27 = _roots.keep(value_26())
                        value_28 = value_27
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l11026_8745e875ea_14
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        def value_31(capture0):
                            def invoke(argument1, argument2):
                                return unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3b5dcb422(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_32 = capture0.get()
                                value_33 = _Cell(value_32)
                                return value_31(value_33)
                            return _Function(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3b5dcb422, invoke, clone, state._function_code(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3b5dcb422), (state, capture0,))
                        value_34 = _roots.keep(value_31(value_30))
                        value_35 = value_34
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("DOMParser")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                        value_40 = value_39
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_25, value_28, value_35, value_40,))
                        _stmt_stack[-1].append(value_41)
                        if value_19 is not None:
                            raise value_19
                        value_20._cell(6).value = _storage._store_bd2038ed2e069f(value_20._cell(6).value, value_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l11025_7c541a90cc_12
                value_43 = _storage._copy_722c8d56560652(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("DOMParser.prototype")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("parseFromString")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("value")
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l11023_f992822062_0.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l11026_8745e875ea_14
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                def value_52(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ccbaa61194(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture1.get()
                        value_56 = _Cell(value_55)
                        return value_52(value_54, value_56)
                    return _Function(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ccbaa61194, invoke, clone, state._function_code(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ccbaa61194), (state, capture0, capture1,))
                value_57 = _roots.keep(value_52(value_49, value_51))
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_44, value_45, value_46, value_47, value_58)
                _stmt_stack[-1].append(value_59)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad15d4670 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad15d4670(state, local_t2p_l11171_03c57a678b_0, local_t2p_l11172_16a4b43384_1) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad15d4670"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad15d4670, unit_5194114b9483
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad15d4670:
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad15d4670 = True
    with state._heap.frame(state, (local_t2p_l11171_03c57a678b_0, local_t2p_l11172_16a4b43384_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11171_03c57a678b_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l11171_03c57a678b_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                    value_10 = local_t2p_l11172_16a4b43384_1.get()
                    value_11 = value_9 != value_10
                    value_6 = value_11
                value_12 = value_6
                if value_6:
                    value_13 = local_t2p_l11171_03c57a678b_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[9].get() if value_14._addressed & (1 << 9) else value_14._fields[9])
                    _stmt_stack[-1].append(value_15)
                    value_16 = local_t2p_l11172_16a4b43384_1.get()
                    value_17 = -(1.0)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_18 = value_15.invoke(value_16, False, True, value_17)
                    value_12 = value_18
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l11171_03c57a678b_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l11172_16a4b43384_1.get()
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_20, value_22)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4c909722d9 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_4c909722d9(state, local_t2p_l11439_878866b3f8_0, local_t2p_l11440_d82737236f_1, local_t2p_l11441_5d6ab107d1_2, local_t2p_l11442_52f245864c_3, local_t2p_l11443_e8cf4eb460_4):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_4c909722d9"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4c909722d9, unit_51fda80c043a, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4c909722d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4c909722d9 = True
    with state._heap.frame(state, (local_t2p_l11439_878866b3f8_0, local_t2p_l11440_d82737236f_1, local_t2p_l11441_5d6ab107d1_2, local_t2p_l11442_52f245864c_3, local_t2p_l11443_e8cf4eb460_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l11444_8fe22d7150_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l11444_8fe22d7150_6)
                    value_9 = value_8
                local_t2p_l11445_903e36d25e_9 = value_9
                _roots.scopes[-1].append(local_t2p_l11445_903e36d25e_9)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l11446_d133d057c5_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l11446_d133d057c5_10
                            value_13 = value_12 < 4.0
                            value_14 = value_13
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_14:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l11445_903e36d25e_9
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l11440_d82737236f_1.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l11443_e8cf4eb460_4.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l11446_d133d057c5_10
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_17.invoke(value_22)
                                value_24 = value_16.capacity
                                try:
                                    value_16.cells.append(_Cell(value_23))
                                    value_25 = len(value_16.cells)
                                    value_16.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                                    if value_16.capacity != value_24:
                                        value_16.owner = object()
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
                                value_26 = local_t2p_l11446_d133d057c5_10
                                value_27 = value_26 + 1.0
                                local_t2p_l11446_d133d057c5_10 = value_27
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_28 = local_t2p_l11441_5d6ab107d1_2.get()
                                value_29 = local_t2p_l11445_903e36d25e_9
                                value_30 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_RectDat_64aa843577(value_28, value_29)
                                local_t2p_l11447_eaeed70a91_30 = _roots.bind(_Cell(value_30))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = _roots.keep(local_t2p_l11447_eaeed70a91_30)
                            value_33 = value_32
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _roots.keep(_Vector([value_34], 1))
                        local_t2p_l11448_a1b9aa7750_35 = _roots.bind(_Cell(value_35))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l11448_a1b9aa7750_35)
                    value_38 = value_37
                local_t2p_l11449_1a2e34dae5_38 = value_38
                _roots.scopes[-1].append(local_t2p_l11449_1a2e34dae5_38)
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l11442_52f245864c_3.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _storage._read_tag_722c8d56560652(value_40, _roots.operands[-1])
                value_42 = value_41 == 7
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l11439_878866b3f8_0.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l11442_52f245864c_3.get()
                        _stmt_stack[-1].append(value_44)
                        if value_44.tag != 7:
                            raise PortableFault(1, None)
                        value_45 = value_44._read(0)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l11449_1a2e34dae5_38
                        if not isinstance(value_43, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_43.check(state._heap, value_45, 1, "t2p: invalid weak-table handle")
                        value_43.set_entry(value_45, value_46)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l11442_52f245864c_3.get()
                value_48 = _storage._copy_722c8d56560652(value_47, False)
                _roots.operands[0].append(value_48)
                return value_48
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4d31707f6 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4d31707f6(state, local_t2p_l11537_1298b55818_0, local_t2p_l11538_34f188654a_1, local_t2p_l11539_8abb15a86b_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4d31707f6"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4d31707f6, unit_1b146fe98089, unit_5573b240bfc1, unit_557cc4ea44b0, unit_e5b6bd546569
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4d31707f6:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_4 as unit_5573b240bfc1
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_b as unit_e5b6bd546569
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4d31707f6 = True
    with state._heap.frame(state, (local_t2p_l11537_1298b55818_0, local_t2p_l11538_34f188654a_1, local_t2p_l11539_8abb15a86b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l11537_1298b55818_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l11538_34f188654a_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_5, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l11540_55e94a7b6c_9 = value_9
                _roots.scopes[-1].append(local_t2p_l11540_55e94a7b6c_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l11541_1c5bb0d99e_11 = value_11
                _roots.scopes[-1].append(local_t2p_l11541_1c5bb0d99e_11)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l11542_3fba07239f_12 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_14 = local_t2p_l11542_3fba07239f_12
                            value_15 = local_t2p_l11539_8abb15a86b_2.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = len(value_16.cells)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            value_19 = float(value_18)
                            value_20 = value_14 < value_19
                            value_21 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            try:
                                value_22 = local_t2p_l11542_3fba07239f_12
                                local_t2p_l11543_4b0e93dbd4_22 = value_22
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l11540_55e94a7b6c_9
                                value_25 = _storage._copy_722c8d56560652(value_24, False)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l11538_34f188654a_1.get()
                                value_28 = value_27 + ".prototype"
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l11539_8abb15a86b_2.get()
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l11543_4b0e93dbd4_22
                                value_33 = value_32
                                if math.isnan(value_33):
                                    value_33 = 0
                                elif math.isinf(value_33):
                                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                else:
                                    value_33 = int(value_33)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                if value_34 < 0 or value_34 >= len(value_31.cells):
                                    raise PortableFault(1, None)
                                value_35 = value_31.cells[value_34].get()
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell("get")
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l11541_1c5bb0d99e_11
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l11543_4b0e93dbd4_22
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                def value_42(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a431d6bcfc(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_43 = capture0.get()
                                        value_44 = _Cell(value_43)
                                        value_45 = capture1.get()
                                        value_46 = _Cell(value_45)
                                        return value_42(value_44, value_46)
                                    return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a431d6bcfc, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a431d6bcfc), (state, capture0, capture1,))
                                value_47 = _roots.keep(value_42(value_39, value_41))
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_26, value_29, value_36, value_37, value_48)
                                _stmt_stack[-1].append(value_49)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_50 = local_t2p_l11542_3fba07239f_12
                                value_51 = value_50 + 1.0
                                local_t2p_l11542_3fba07239f_12 = value_51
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
                value_52 = local_t2p_l11540_55e94a7b6c_9
                value_53 = _storage._copy_722c8d56560652(value_52, False)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l11541_1c5bb0d99e_11
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                def value_57(capture0, capture1):
                    def invoke(argument2):
                        return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ce593ebf1f(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _storage._copy_722c8d56560652(value_58, True)
                        value_60 = _Cell(value_59)
                        value_61 = capture1.get()
                        value_62 = _Cell(value_61)
                        return value_57(value_60, value_62)
                    return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ce593ebf1f, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ce593ebf1f), (state, capture0, capture1,))
                value_63 = _roots.keep(value_57(value_54, value_56))
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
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
