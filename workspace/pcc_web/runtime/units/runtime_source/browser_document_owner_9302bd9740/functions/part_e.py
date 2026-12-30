# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_browser_97fd142931 = False
def fn_t2p_rt_browser_document_owner_ts_browser_97fd142931(state, local_t2p_l107_4e12ac27c8_0):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_browser_97fd142931"
    global _linked_fn_t2p_rt_browser_document_owner_ts_browser_97fd142931, unit_01f1acaed127, unit_09f79c5009ca, unit_0f728021a670, unit_1b146fe98089, unit_1d66af220867, unit_2df50d0e8abb, unit_3e8550d7330a, unit_5573b240bfc1, unit_557cc4ea44b0, unit_8a5ee0abde68, unit_cc821871b314, unit_d79bc5f7d0bd, unit_e5b6bd546569, unit_f0520b472821, unit_f1690520dd71
    if not _linked_fn_t2p_rt_browser_document_owner_ts_browser_97fd142931:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_f as unit_01f1acaed127
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_0 as unit_0f728021a670
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_d as unit_1d66af220867
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_1 as unit_2df50d0e8abb
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_4 as unit_5573b240bfc1
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_a as unit_8a5ee0abde68
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_8 as unit_cc821871b314
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_b as unit_e5b6bd546569
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_9 as unit_f1690520dd71
        _linked_fn_t2p_rt_browser_document_owner_ts_browser_97fd142931 = True
    with state._heap.frame(state, (local_t2p_l107_4e12ac27c8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = [_Cell(item) for item in ("x", "y", "width", "height", "top", "right", "bottom", "left",)]
                        value_3 = _Vector(value_2, 8)
                        local_t2p_l108_d9cd7b3475_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l108_d9cd7b3475_3)
                    value_6 = value_5
                local_t2p_l109_9cb708f1bd_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l110_ea352cdc7a_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l110_ea352cdc7a_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0):
                    def invoke(argument1, argument2):
                        return unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cdba6fae5(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        return value_12(value_14)
                    return _Function(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cdba6fae5, invoke, clone, state._function_code(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cdba6fae5), (state, capture0,))
                value_15 = _roots.keep(value_12(value_11))
                local_t2p_l111_90fcc95819_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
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
                def value_17():
                    def invoke(argument0, argument1):
                        return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2898f118aa(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_17()
                    return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2898f118aa, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2898f118aa), (state, ))
                value_18 = _roots.keep(value_17())
                local_t2p_l112_d2555c70f0_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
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
                def value_20():
                    def invoke(argument0):
                        return unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2df778c135(state, _Cell(argument0))
                    def clone():
                        return value_20()
                    return _Function(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2df778c135, invoke, clone, state._function_code(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2df778c135), (state, ))
                value_21 = _roots.keep(value_20())
                local_t2p_l113_2af19f2002_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l107_4e12ac27c8_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0):
                    def invoke(argument1, argument2, argument3, argument4, argument5):
                        return unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_7a499c8f8b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        return value_25(value_27)
                    return _Function(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_7a499c8f8b, invoke, clone, state._function_code(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_7a499c8f8b), (state, capture0,))
                value_28 = _roots.keep(value_25(value_24))
                local_t2p_l114_c1b047f1d0_28 = value_28
                _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_28)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l115_7d3eede67d_29 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_31 = local_t2p_l115_7d3eede67d_29
                            value_32 = value_31 < 2.0
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_34 = local_t2p_l115_7d3eede67d_29
                                    value_35 = value_34 == 1.0
                                    local_t2p_l116_1b5eaeac14_35 = value_35
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l116_1b5eaeac14_35
                                    if value_37:
                                        value_38 = "DOMRect"
                                    else:
                                        value_38 = "DOMRectReadOnly"
                                    local_t2p_l117_eddef7ff3e_38 = value_38
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_40 = local_t2p_l107_4e12ac27c8_0.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l117_eddef7ff3e_38
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(False)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_41, value_43, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    local_t2p_l118_0f6ac37989_45 = _roots.bind(_Cell(value_45))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_47 = local_t2p_l107_4e12ac27c8_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l117_eddef7ff3e_38
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(True)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_48, value_50, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    local_t2p_l119_ee62bc8e3f_52 = _roots.bind(_Cell(value_52))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_54 = local_t2p_l118_0f6ac37989_45.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = value_54.tag
                                    value_56 = value_55 == 7
                                    if value_56:
                                        def value_57():
                                            nonlocal local_t2p_l115_7d3eede67d_29, local_t2p_l116_1b5eaeac14_35, local_t2p_l117_eddef7ff3e_38
                                            with _roots.heap.statement_context:
                                                value_58 = None
                                                try:
                                                    value_60 = local_t2p_l118_0f6ac37989_45.get()
                                                    _stmt_stack[-1].append(value_60)
                                                    if value_60.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_61 = value_60._read(0)
                                                    _stmt_stack[-1].append(value_61)
                                                    if value_61 is None:
                                                        raise PortableFault(1, None)
                                                    value_62 = value_61.get()
                                                    _stmt_stack[-1].append(value_62)
                                                    value_59 = value_62
                                                except PortableFault as value_63:
                                                    value_58 = value_63
                                                    value_59 = None
                                                value_64 = local_t2p_l117_eddef7ff3e_38
                                                value_65 = _Cell(value_64)
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = local_t2p_l117_eddef7ff3e_38
                                                value_67 = _Cell(value_66)
                                                _stmt_stack[-1].append(value_67)
                                                def value_68(capture0):
                                                    def invoke(argument1, argument2):
                                                        return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfb16fb39e(state, capture0, _Cell(argument1), _Cell(argument2))
                                                    def clone():
                                                        value_69 = capture0.get()
                                                        value_70 = _Cell(value_69)
                                                        return value_68(value_70)
                                                    return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfb16fb39e, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfb16fb39e), (state, capture0,))
                                                value_71 = _roots.keep(value_68(value_67))
                                                value_72 = _Cell(value_71)
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = local_t2p_l110_ea352cdc7a_8.get()
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = _Cell(value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = local_t2p_l113_2af19f2002_21.get()
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = _Cell(value_75)
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = local_t2p_l116_1b5eaeac14_35
                                                value_78 = _Cell(value_77)
                                                _stmt_stack[-1].append(value_78)
                                                def value_79(capture0, capture1, capture2):
                                                    def invoke(argument3, argument4):
                                                        return unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_07bc211a66(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                                    def clone():
                                                        value_80 = capture0.get()
                                                        value_81 = _Cell(value_80)
                                                        value_82 = capture1.get()
                                                        value_83 = value_82.clone() if value_82 is not None else None
                                                        value_84 = _Cell(value_83)
                                                        value_85 = capture2.get()
                                                        value_86 = _Cell(value_85)
                                                        return value_79(value_81, value_84, value_86)
                                                    return _Function(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_07bc211a66, invoke, clone, state._function_code(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_07bc211a66), (state, capture0, capture1, capture2,))
                                                value_87 = _roots.keep(value_79(value_74, value_76, value_78))
                                                value_88 = _Cell(value_87)
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = local_t2p_l117_eddef7ff3e_38
                                                value_90 = _Cell(value_89)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_eb6345e9da(state, value_90)
                                                _stmt_stack[-1].append(value_91)
                                                if value_91 is None:
                                                    raise PortableFault(1, None)
                                                value_92 = value_91.get()
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = (value_92._fields[2].get() if value_92._addressed & (1 << 2) else value_92._fields[2])
                                                value_94 = _Cell(value_93)
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_65, value_72, value_88, value_94])
                                                _stmt_stack[-1].append(value_95)
                                                if value_58 is not None:
                                                    raise value_58
                                                value_59._cell(5).value = _storage._store_1ace6f09ebc9cd(value_59._cell(5).value, value_95)
                                        value_57()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l118_0f6ac37989_45.get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l117_eddef7ff3e_38
                                    value_99 = value_98 + ".constructor"
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell("fromRect")
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell("value")
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = local_t2p_l109_9cb708f1bd_6.get()
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = local_t2p_l113_2af19f2002_21.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = local_t2p_l114_c1b047f1d0_28
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = local_t2p_l116_1b5eaeac14_35
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = local_t2p_l117_eddef7ff3e_38
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    def value_113(capture0, capture1, capture2, capture3, capture4):
                                        def invoke(argument5, argument6):
                                            return unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a72951b17(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_114 = capture0.get()
                                            value_115 = _Cell(value_114)
                                            value_116 = capture1.get()
                                            value_117 = value_116.clone() if value_116 is not None else None
                                            value_118 = _Cell(value_117)
                                            value_119 = capture2.get()
                                            value_120 = value_119.clone() if value_119 is not None else None
                                            value_121 = _Cell(value_120)
                                            value_122 = capture3.get()
                                            value_123 = _Cell(value_122)
                                            value_124 = capture4.get()
                                            value_125 = _Cell(value_124)
                                            return value_113(value_115, value_118, value_121, value_123, value_125)
                                        return _Function(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a72951b17, invoke, clone, state._function_code(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a72951b17), (state, capture0, capture1, capture2, capture3, capture4,))
                                    value_126 = _roots.keep(value_113(value_104, value_106, value_108, value_110, value_112))
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_97, value_100, value_101, value_102, value_127)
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
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l120_83e9545801_128 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            _stmt_stack.append([])
                                            try:
                                                value_130 = local_t2p_l120_83e9545801_128
                                                value_131 = local_t2p_l116_1b5eaeac14_35
                                                if value_131:
                                                    value_132 = 4.0
                                                else:
                                                    value_132 = 8.0
                                                value_133 = value_130 < value_132
                                                value_134 = value_133
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_134:
                                                break
                                            try:
                                                def value_135():
                                                    nonlocal local_t2p_l115_7d3eede67d_29, local_t2p_l116_1b5eaeac14_35, local_t2p_l117_eddef7ff3e_38, local_t2p_l120_83e9545801_128
                                                    try:
                                                        value_136 = local_t2p_l120_83e9545801_128
                                                        local_t2p_l121_e79894b9e9_136 = value_136
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_138 = local_t2p_l119_ee62bc8e3f_52.get()
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = _Cell(value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = local_t2p_l117_eddef7ff3e_38
                                                        value_141 = value_140 + ".prototype"
                                                        value_142 = _Cell(value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = local_t2p_l109_9cb708f1bd_6.get()
                                                        _stmt_stack[-1].append(value_143)
                                                        if value_143 is None:
                                                            raise PortableFault(1, None)
                                                        value_144 = value_143.get()
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = local_t2p_l121_e79894b9e9_136
                                                        value_146 = value_145
                                                        if math.isnan(value_146):
                                                            value_146 = 0
                                                        elif math.isinf(value_146):
                                                            value_146 = ((1 << 64) - 1) if value_146 > 0 else 0
                                                        else:
                                                            value_146 = int(value_146)
                                                        value_147 = int(value_146) & ((1 << 64) - 1)
                                                        if value_147 < 0 or value_147 >= len(value_144.cells):
                                                            raise PortableFault(1, None)
                                                        value_148 = value_144.cells[value_147].get()
                                                        value_149 = _Cell(value_148)
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = _Cell("get")
                                                        _stmt_stack[-1].append(value_150)
                                                        value_151 = local_t2p_l111_90fcc95819_15.get()
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = _Cell(value_151)
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = local_t2p_l112_d2555c70f0_18.get()
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = _Cell(value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = local_t2p_l116_1b5eaeac14_35
                                                        value_156 = _Cell(value_155)
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = local_t2p_l121_e79894b9e9_136
                                                        value_158 = _Cell(value_157)
                                                        _stmt_stack[-1].append(value_158)
                                                        def value_159(capture0, capture1, capture2, capture3):
                                                            def invoke(argument4, argument5):
                                                                return unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_130997960f(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                                            def clone():
                                                                value_160 = capture0.get()
                                                                value_161 = value_160.clone() if value_160 is not None else None
                                                                value_162 = _Cell(value_161)
                                                                value_163 = capture1.get()
                                                                value_164 = value_163.clone() if value_163 is not None else None
                                                                value_165 = _Cell(value_164)
                                                                value_166 = capture2.get()
                                                                value_167 = _Cell(value_166)
                                                                value_168 = capture3.get()
                                                                value_169 = _Cell(value_168)
                                                                return value_159(value_162, value_165, value_167, value_169)
                                                            return _Function(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_130997960f, invoke, clone, state._function_code(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_130997960f), (state, capture0, capture1, capture2, capture3,))
                                                        value_170 = _roots.keep(value_159(value_152, value_154, value_156, value_158))
                                                        value_171 = _Cell(value_170)
                                                        _stmt_stack[-1].append(value_171)
                                                        value_172 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_139, value_142, value_149, value_150, value_171)
                                                        _stmt_stack[-1].append(value_172)
                                                    with _roots.heap.statement_context:
                                                        value_173 = local_t2p_l116_1b5eaeac14_35
                                                        if value_173:
                                                            with _roots.heap.statement_context:
                                                                value_174 = local_t2p_l119_ee62bc8e3f_52.get()
                                                                _stmt_stack[-1].append(value_174)
                                                                value_175 = _Cell(value_174)
                                                                _stmt_stack[-1].append(value_175)
                                                                value_176 = local_t2p_l117_eddef7ff3e_38
                                                                value_177 = value_176 + ".prototype"
                                                                value_178 = _Cell(value_177)
                                                                _stmt_stack[-1].append(value_178)
                                                                value_179 = local_t2p_l109_9cb708f1bd_6.get()
                                                                _stmt_stack[-1].append(value_179)
                                                                if value_179 is None:
                                                                    raise PortableFault(1, None)
                                                                value_180 = value_179.get()
                                                                _stmt_stack[-1].append(value_180)
                                                                value_181 = local_t2p_l121_e79894b9e9_136
                                                                value_182 = value_181
                                                                if math.isnan(value_182):
                                                                    value_182 = 0
                                                                elif math.isinf(value_182):
                                                                    value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                                                                else:
                                                                    value_182 = int(value_182)
                                                                value_183 = int(value_182) & ((1 << 64) - 1)
                                                                if value_183 < 0 or value_183 >= len(value_180.cells):
                                                                    raise PortableFault(1, None)
                                                                value_184 = value_180.cells[value_183].get()
                                                                value_185 = _Cell(value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = _Cell("set")
                                                                _stmt_stack[-1].append(value_186)
                                                                value_187 = local_t2p_l111_90fcc95819_15.get()
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = _Cell(value_187)
                                                                _stmt_stack[-1].append(value_188)
                                                                value_189 = local_t2p_l121_e79894b9e9_136
                                                                value_190 = _Cell(value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                def value_191(capture0, capture1):
                                                                    def invoke(argument2, argument3):
                                                                        return unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc1923c329(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        value_192 = capture0.get()
                                                                        value_193 = value_192.clone() if value_192 is not None else None
                                                                        value_194 = _Cell(value_193)
                                                                        value_195 = capture1.get()
                                                                        value_196 = _Cell(value_195)
                                                                        return value_191(value_194, value_196)
                                                                    return _Function(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc1923c329, invoke, clone, state._function_code(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc1923c329), (state, capture0, capture1,))
                                                                value_197 = _roots.keep(value_191(value_188, value_190))
                                                                value_198 = _Cell(value_197)
                                                                _stmt_stack[-1].append(value_198)
                                                                value_199 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_175, value_178, value_185, value_186, value_198)
                                                                _stmt_stack[-1].append(value_199)
                                                        else:
                                                            pass
                                                value_135()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_200():
                                                    nonlocal local_t2p_l115_7d3eede67d_29, local_t2p_l116_1b5eaeac14_35, local_t2p_l117_eddef7ff3e_38, local_t2p_l120_83e9545801_128
                                                    try:
                                                        value_201 = local_t2p_l120_83e9545801_128
                                                        value_202 = value_201 + 1.0
                                                        local_t2p_l120_83e9545801_128 = value_202
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_200()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_203 = local_t2p_l116_1b5eaeac14_35
                                    value_204 = not (value_203)
                                    if value_204:
                                        def value_205():
                                            nonlocal local_t2p_l115_7d3eede67d_29, local_t2p_l116_1b5eaeac14_35, local_t2p_l117_eddef7ff3e_38
                                            with _roots.heap.statement_context:
                                                value_206 = local_t2p_l119_ee62bc8e3f_52.get()
                                                _stmt_stack[-1].append(value_206)
                                                value_207 = _Cell(value_206)
                                                _stmt_stack[-1].append(value_207)
                                                value_208 = local_t2p_l117_eddef7ff3e_38
                                                value_209 = value_208 + ".prototype"
                                                value_210 = _Cell(value_209)
                                                _stmt_stack[-1].append(value_210)
                                                value_211 = _Cell("toJSON")
                                                _stmt_stack[-1].append(value_211)
                                                value_212 = _Cell("value")
                                                _stmt_stack[-1].append(value_212)
                                                value_213 = local_t2p_l109_9cb708f1bd_6.get()
                                                _stmt_stack[-1].append(value_213)
                                                value_214 = _Cell(value_213)
                                                _stmt_stack[-1].append(value_214)
                                                value_215 = local_t2p_l111_90fcc95819_15.get()
                                                _stmt_stack[-1].append(value_215)
                                                value_216 = _Cell(value_215)
                                                _stmt_stack[-1].append(value_216)
                                                value_217 = local_t2p_l112_d2555c70f0_18.get()
                                                _stmt_stack[-1].append(value_217)
                                                value_218 = _Cell(value_217)
                                                _stmt_stack[-1].append(value_218)
                                                def value_219(capture0, capture1, capture2):
                                                    def invoke(argument3, argument4):
                                                        return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_43e3d41ea3(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                                    def clone():
                                                        value_220 = capture0.get()
                                                        value_221 = _Cell(value_220)
                                                        value_222 = capture1.get()
                                                        value_223 = value_222.clone() if value_222 is not None else None
                                                        value_224 = _Cell(value_223)
                                                        value_225 = capture2.get()
                                                        value_226 = value_225.clone() if value_225 is not None else None
                                                        value_227 = _Cell(value_226)
                                                        return value_219(value_221, value_224, value_227)
                                                    return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_43e3d41ea3, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_43e3d41ea3), (state, capture0, capture1, capture2,))
                                                value_228 = _roots.keep(value_219(value_214, value_216, value_218))
                                                value_229 = _Cell(value_228)
                                                _stmt_stack[-1].append(value_229)
                                                value_230 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_207, value_210, value_211, value_212, value_229)
                                                _stmt_stack[-1].append(value_230)
                                        value_205()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_231 = local_t2p_l115_7d3eede67d_29
                                value_232 = value_231 + 1.0
                                local_t2p_l115_7d3eede67d_29 = value_232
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_233 = local_t2p_l114_c1b047f1d0_28
                        def value_234():
                            def invoke():
                                return unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5d1f692a94(state)
                            def clone():
                                return value_234()
                            return _Function(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5d1f692a94, invoke, clone, state._function_code(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5d1f692a94), (state, ))
                        value_235 = _roots.keep(value_234())
                        def value_236():
                            def invoke(argument0):
                                return unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cd2756fccd(state, _Cell(argument0))
                            def clone():
                                return value_236()
                            return _Function(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cd2756fccd, invoke, clone, state._function_code(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cd2756fccd), (state, ))
                        value_237 = _roots.keep(value_236())
                        value_238 = _roots.keep(unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_JsBrows_070fd157ff(value_235, value_237, value_233))
                        local_t2p_l122_6062ad4e09_238 = _roots.bind(_Cell(value_238))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_240 = _roots.keep(local_t2p_l122_6062ad4e09_238)
                    value_241 = value_240
                local_t2p_l123_b768544202_241 = value_241
                _roots.scopes[-1].append(local_t2p_l123_b768544202_241)
            except (_Return, _Thrown) as _stmt_error:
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
                value_243 = local_t2p_l107_4e12ac27c8_0.get()
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell("Element")
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell(True)
                _stmt_stack[-1].append(value_246)
                value_247 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_244, value_245, value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell("Element.prototype")
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell("getBoundingClientRect")
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell("value")
                _stmt_stack[-1].append(value_251)
                value_252 = local_t2p_l107_4e12ac27c8_0.get()
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = local_t2p_l114_c1b047f1d0_28
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = local_t2p_l123_b768544202_241
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                def value_258(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_17126e6cc9(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_259 = capture0.get()
                        value_260 = _Cell(value_259)
                        value_261 = capture1.get()
                        value_262 = value_261.clone() if value_261 is not None else None
                        value_263 = _Cell(value_262)
                        value_264 = capture2.get()
                        value_265 = _Cell(value_264)
                        return value_258(value_260, value_263, value_265)
                    return _Function(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_17126e6cc9, invoke, clone, state._function_code(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_17126e6cc9), (state, capture0, capture1, capture2,))
                value_266 = _roots.keep(value_258(value_253, value_255, value_257))
                value_267 = _Cell(value_266)
                _stmt_stack[-1].append(value_267)
                value_268 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_248, value_249, value_250, value_251, value_267)
                _stmt_stack[-1].append(value_268)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_269 = [_Cell(item) for item in ("clientWidth", "clientHeight", "offsetWidth", "offsetHeight",)]
                        value_270 = _Vector(value_269, 4)
                        local_t2p_l124_90f030d837_270 = _roots.bind(_Cell(value_270))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_272 = _roots.keep(local_t2p_l124_90f030d837_270)
                    value_273 = value_272
                local_t2p_l125_dfc203f750_273 = value_273
                _roots.scopes[-1].append(local_t2p_l125_dfc203f750_273)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l126_a538c967b7_274 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_276 = local_t2p_l126_a538c967b7_274
                            value_277 = local_t2p_l125_dfc203f750_273
                            if value_277 is None:
                                raise PortableFault(1, None)
                            value_278 = value_277.get()
                            value_279 = len(value_278.cells)
                            value_280 = int(value_279) & ((1 << 64) - 1)
                            value_281 = float(value_280)
                            value_282 = value_276 < value_281
                            value_283 = value_282
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_283:
                            break
                        try:
                            try:
                                value_284 = local_t2p_l125_dfc203f750_273
                                if value_284 is None:
                                    raise PortableFault(1, None)
                                value_285 = value_284.get()
                                value_286 = local_t2p_l126_a538c967b7_274
                                value_287 = value_286
                                if math.isnan(value_287):
                                    value_287 = 0
                                elif math.isinf(value_287):
                                    value_287 = ((1 << 64) - 1) if value_287 > 0 else 0
                                else:
                                    value_287 = int(value_287)
                                value_288 = int(value_287) & ((1 << 64) - 1)
                                if value_288 < 0 or value_288 >= len(value_285.cells):
                                    raise PortableFault(1, None)
                                value_289 = value_285.cells[value_288].get()
                                local_t2p_l127_ca7e0756c7_289 = value_289
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_291 = local_t2p_l126_a538c967b7_274
                                value_292 = value_291 >= 2.0
                                local_t2p_l128_3a025aedb1_292 = value_292
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_294 = local_t2p_l126_a538c967b7_274
                                if 2.0 == 0.0:
                                    value_295 = float('nan')
                                else:
                                    try:
                                        value_295 = math.fmod(value_294, 2.0)
                                    except ValueError:
                                        value_295 = float('nan')
                                value_296 = value_295 == 0.0
                                local_t2p_l129_56603719a4_296 = value_296
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_298 = local_t2p_l128_3a025aedb1_292
                                if value_298:
                                    value_299 = "HTMLElement"
                                else:
                                    value_299 = "Element"
                                local_t2p_l130_57da4bd172_299 = value_299
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_301 = local_t2p_l107_4e12ac27c8_0.get()
                                _stmt_stack[-1].append(value_301)
                                value_302 = _Cell(value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = local_t2p_l130_57da4bd172_299
                                value_304 = _Cell(value_303)
                                _stmt_stack[-1].append(value_304)
                                value_305 = _Cell(True)
                                _stmt_stack[-1].append(value_305)
                                value_306 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_302, value_304, value_305)
                                _stmt_stack[-1].append(value_306)
                                value_307 = _Cell(value_306)
                                _stmt_stack[-1].append(value_307)
                                value_308 = local_t2p_l130_57da4bd172_299
                                value_309 = value_308 + ".prototype"
                                value_310 = _Cell(value_309)
                                _stmt_stack[-1].append(value_310)
                                value_311 = local_t2p_l127_ca7e0756c7_289
                                value_312 = _Cell(value_311)
                                _stmt_stack[-1].append(value_312)
                                value_313 = _Cell("get")
                                _stmt_stack[-1].append(value_313)
                                value_314 = local_t2p_l107_4e12ac27c8_0.get()
                                _stmt_stack[-1].append(value_314)
                                value_315 = _Cell(value_314)
                                _stmt_stack[-1].append(value_315)
                                value_316 = local_t2p_l123_b768544202_241
                                value_317 = _Cell(value_316)
                                _stmt_stack[-1].append(value_317)
                                value_318 = local_t2p_l127_ca7e0756c7_289
                                value_319 = _Cell(value_318)
                                _stmt_stack[-1].append(value_319)
                                value_320 = local_t2p_l128_3a025aedb1_292
                                value_321 = _Cell(value_320)
                                _stmt_stack[-1].append(value_321)
                                value_322 = local_t2p_l129_56603719a4_296
                                value_323 = _Cell(value_322)
                                _stmt_stack[-1].append(value_323)
                                def value_324(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6ac540ad19(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_325 = capture0.get()
                                        value_326 = _Cell(value_325)
                                        value_327 = capture1.get()
                                        value_328 = _Cell(value_327)
                                        value_329 = capture2.get()
                                        value_330 = _Cell(value_329)
                                        value_331 = capture3.get()
                                        value_332 = _Cell(value_331)
                                        value_333 = capture4.get()
                                        value_334 = _Cell(value_333)
                                        return value_324(value_326, value_328, value_330, value_332, value_334)
                                    return _Function(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6ac540ad19, invoke, clone, state._function_code(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6ac540ad19), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_335 = _roots.keep(value_324(value_315, value_317, value_319, value_321, value_323))
                                value_336 = _Cell(value_335)
                                _stmt_stack[-1].append(value_336)
                                value_337 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_307, value_310, value_312, value_313, value_336)
                                _stmt_stack[-1].append(value_337)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_338 = local_t2p_l126_a538c967b7_274
                                value_339 = value_338 + 1.0
                                local_t2p_l126_a538c967b7_274 = value_339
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
            try:
                value_340 = local_t2p_l123_b768544202_241
                _roots.operands[0].append(value_340)
                return value_340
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f569881b2 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f569881b2(state, local_t2p_l191_cb775d94fb_0, local_t2p_l192_b4c235048b_1, local_t2p_l193_447a231ebb_2, local_t2p_l194_cfeac37c04_3, local_t2p_l195_c327a541d6_4, local_t2p_l196_c7afb23433_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f569881b2"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f569881b2, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f569881b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f569881b2 = True
    with state._heap.frame(state, (local_t2p_l191_cb775d94fb_0, local_t2p_l192_b4c235048b_1, local_t2p_l193_447a231ebb_2, local_t2p_l194_cfeac37c04_3, local_t2p_l195_c327a541d6_4, local_t2p_l196_c7afb23433_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l195_c327a541d6_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l195_c327a541d6_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l195_c327a541d6_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l191_cb775d94fb_0.get()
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
                value_23 = local_t2p_l192_b4c235048b_1.get()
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8e9658e7fa = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_8e9658e7fa(state, local_t2p_l494_ab787e6efb_0, local_t2p_l495_67f356c5ec_1, local_t2p_l496_5b2a6fdfe1_2, local_t2p_l497_ae6655a79d_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_8e9658e7fa"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8e9658e7fa, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8e9658e7fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8e9658e7fa = True
    with state._heap.frame(state, (local_t2p_l494_ab787e6efb_0, local_t2p_l495_67f356c5ec_1, local_t2p_l496_5b2a6fdfe1_2, local_t2p_l497_ae6655a79d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l498_469f77a78e_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l498_469f77a78e_5)
                    value_8 = value_7
                local_t2p_l499_e1383f4d52_8 = value_8
                _roots.scopes[-1].append(local_t2p_l499_e1383f4d52_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l496_5b2a6fdfe1_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = value_10.tag
                value_12 = value_11 == 7
                if value_12:
                    value_14 = local_t2p_l494_ab787e6efb_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l496_5b2a6fdfe1_2.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15.tag != 7:
                        raise PortableFault(1, None)
                    value_16 = value_15._read(0)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l499_e1383f4d52_8
                    if not isinstance(value_14, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_14.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
                    value_18 = _roots.keep(value_14.entries.get(id(value_16)))
                    if value_18 is None:
                        value_19 = value_17
                    else:
                        value_19 = value_18[1]
                    value_20 = _roots.keep(value_19)
                    value_13 = value_20
                else:
                    value_21 = local_t2p_l499_e1383f4d52_8
                    value_13 = value_21
                local_t2p_l500_93817ce5d7_21 = value_13
                _roots.scopes[-1].append(local_t2p_l500_93817ce5d7_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l500_93817ce5d7_21
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = len(value_24.cells)
                value_26 = int(value_25) & ((1 << 64) - 1)
                value_27 = float(value_26)
                value_28 = value_27 == 0.0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        _roots.operands[0].append(value_30)
                        return value_30
                    except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l500_93817ce5d7_21
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = local_t2p_l495_67f356c5ec_1.get()
                value_34 = value_33
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_36 = value_32.cells[value_35].get()
                _roots.operands[0].append(value_36)
                return value_36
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
