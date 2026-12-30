# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_browser_833f207818 = False
def fn_t2p_rt_browser_document_owner_ts_browser_833f207818(state, local_t2p_l11060_3f68ebe36b_0):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_browser_833f207818"
    global _linked_fn_t2p_rt_browser_document_owner_ts_browser_833f207818, unit_09f79c5009ca, unit_1b146fe98089, unit_1d66af220867, unit_2df50d0e8abb, unit_3e8550d7330a, unit_5178b0ef0274, unit_5573b240bfc1, unit_557cc4ea44b0, unit_7c4329879645, unit_8a5ee0abde68, unit_d79bc5f7d0bd, unit_e40210403328, unit_f0520b472821, unit_f1690520dd71
    if not _linked_fn_t2p_rt_browser_document_owner_ts_browser_833f207818:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_d as unit_1d66af220867
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_1 as unit_2df50d0e8abb
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_2 as unit_5178b0ef0274
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_4 as unit_5573b240bfc1
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_6 as unit_7c4329879645
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_a as unit_8a5ee0abde68
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_9 as unit_f1690520dd71
        _linked_fn_t2p_rt_browser_document_owner_ts_browser_833f207818 = True
    with state._heap.frame(state, (local_t2p_l11060_3f68ebe36b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = [_Cell(item) for item in ("x", "y", "width", "height", "top", "right", "bottom", "left",)]
                        value_3 = _Vector(value_2, 8)
                        local_t2p_l11061_425866545a_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l11061_425866545a_3)
                    value_6 = value_5
                local_t2p_l11062_89edec6d10_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l11063_326150638f_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l11063_326150638f_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0):
                    def invoke(argument1, argument2):
                        return unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f54b1e536(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        return value_12(value_14)
                    return _Function(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f54b1e536, invoke, clone, state._function_code(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f54b1e536), (state, capture0,))
                value_15 = _roots.keep(value_12(value_11))
                local_t2p_l11064_6646e46f9e_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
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
                        return unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ad5b1ad1c6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_17()
                    return _Function(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ad5b1ad1c6, invoke, clone, state._function_code(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ad5b1ad1c6), (state, ))
                value_18 = _roots.keep(value_17())
                local_t2p_l11065_89f26c18f4_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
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
                        return unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_969d368a3a(state, _Cell(argument0))
                    def clone():
                        return value_20()
                    return _Function(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_969d368a3a, invoke, clone, state._function_code(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_969d368a3a), (state, ))
                value_21 = _roots.keep(value_20())
                local_t2p_l11066_ff1f4a8558_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l11060_3f68ebe36b_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0):
                    def invoke(argument1, argument2, argument3, argument4, argument5):
                        return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_7f75f5a74a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        return value_25(value_27)
                    return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_7f75f5a74a, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_7f75f5a74a), (state, capture0,))
                value_28 = _roots.keep(value_25(value_24))
                local_t2p_l11067_ba6f5f5833_28 = value_28
                _roots.scopes[-1].append(local_t2p_l11067_ba6f5f5833_28)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l11068_371db033a8_29 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_31 = local_t2p_l11068_371db033a8_29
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
                                    value_34 = local_t2p_l11068_371db033a8_29
                                    value_35 = value_34 == 1.0
                                    local_t2p_l11069_fc30b7dafd_35 = value_35
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l11069_fc30b7dafd_35
                                    if value_37:
                                        value_38 = "DOMRect"
                                    else:
                                        value_38 = "DOMRectReadOnly"
                                    local_t2p_l11070_e4c55c4495_38 = value_38
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_40 = local_t2p_l11060_3f68ebe36b_0.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l11070_e4c55c4495_38
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(False)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_41, value_43, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    local_t2p_l11071_beaf8e31ed_45 = _roots.bind(_Cell(value_45))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_47 = local_t2p_l11060_3f68ebe36b_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l11070_e4c55c4495_38
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(True)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_48, value_50, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    local_t2p_l11072_3d6a0ffabd_52 = _roots.bind(_Cell(value_52))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_54 = local_t2p_l11071_beaf8e31ed_45.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _storage._read_tag_722c8d56560652(value_54, _roots.operands[-1])
                                    value_56 = value_55 == 7
                                    if value_56:
                                        def value_57():
                                            nonlocal local_t2p_l11068_371db033a8_29, local_t2p_l11069_fc30b7dafd_35, local_t2p_l11070_e4c55c4495_38
                                            with _roots.heap.statement_context:
                                                value_58 = None
                                                try:
                                                    value_60 = local_t2p_l11071_beaf8e31ed_45.get()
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
                                                value_64 = local_t2p_l11070_e4c55c4495_38
                                                value_65 = value_64
                                                value_66 = local_t2p_l11070_e4c55c4495_38
                                                value_67 = _Cell(value_66)
                                                _stmt_stack[-1].append(value_67)
                                                def value_68(capture0):
                                                    def invoke(argument1, argument2):
                                                        return unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_55f1cf0f7a(state, capture0, _Cell(argument1), _Cell(argument2))
                                                    def clone():
                                                        value_69 = capture0.get()
                                                        value_70 = _Cell(value_69)
                                                        return value_68(value_70)
                                                    return _Function(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_55f1cf0f7a, invoke, clone, state._function_code(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_55f1cf0f7a), (state, capture0,))
                                                value_71 = _roots.keep(value_68(value_67))
                                                value_72 = value_71
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = local_t2p_l11063_326150638f_8.get()
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = _Cell(value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = local_t2p_l11066_ff1f4a8558_21.get()
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = _Cell(value_75)
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = local_t2p_l11069_fc30b7dafd_35
                                                value_78 = _Cell(value_77)
                                                _stmt_stack[-1].append(value_78)
                                                def value_79(capture0, capture1, capture2):
                                                    def invoke(argument3, argument4):
                                                        return unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4c909722d9(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                                    def clone():
                                                        value_80 = capture0.get()
                                                        value_81 = _Cell(value_80)
                                                        value_82 = capture1.get()
                                                        value_83 = value_82.clone() if value_82 is not None else None
                                                        value_84 = _Cell(value_83)
                                                        value_85 = capture2.get()
                                                        value_86 = _Cell(value_85)
                                                        return value_79(value_81, value_84, value_86)
                                                    return _Function(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4c909722d9, invoke, clone, state._function_code(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4c909722d9), (state, capture0, capture1, capture2,))
                                                value_87 = _roots.keep(value_79(value_74, value_76, value_78))
                                                value_88 = value_87
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = local_t2p_l11070_e4c55c4495_38
                                                value_90 = _Cell(value_89)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, value_90)
                                                _stmt_stack[-1].append(value_91)
                                                if value_91 is None:
                                                    raise PortableFault(1, None)
                                                value_92 = value_91.get()
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = (value_92._fields[2].get() if value_92._addressed & (1 << 2) else value_92._fields[2])
                                                value_94 = value_93
                                                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_65, value_72, value_88, value_94,))
                                                _stmt_stack[-1].append(value_95)
                                                if value_58 is not None:
                                                    raise value_58
                                                value_59._cell(6).value = _storage._store_bd2038ed2e069f(value_59._cell(6).value, value_95)
                                        value_57()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l11071_beaf8e31ed_45.get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _storage._copy_722c8d56560652(value_96, False)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = local_t2p_l11070_e4c55c4495_38
                                    value_100 = value_99 + ".constructor"
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell("fromRect")
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell("value")
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = local_t2p_l11062_89edec6d10_6.get()
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = local_t2p_l11066_ff1f4a8558_21.get()
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = local_t2p_l11067_ba6f5f5833_28
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = local_t2p_l11069_fc30b7dafd_35
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = local_t2p_l11070_e4c55c4495_38
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    def value_114(capture0, capture1, capture2, capture3, capture4):
                                        def invoke(argument5, argument6):
                                            return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_fdc5247faf(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_115 = capture0.get()
                                            value_116 = _Cell(value_115)
                                            value_117 = capture1.get()
                                            value_118 = value_117.clone() if value_117 is not None else None
                                            value_119 = _Cell(value_118)
                                            value_120 = capture2.get()
                                            value_121 = value_120.clone() if value_120 is not None else None
                                            value_122 = _Cell(value_121)
                                            value_123 = capture3.get()
                                            value_124 = _Cell(value_123)
                                            value_125 = capture4.get()
                                            value_126 = _Cell(value_125)
                                            return value_114(value_116, value_119, value_122, value_124, value_126)
                                        return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_fdc5247faf, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_fdc5247faf), (state, capture0, capture1, capture2, capture3, capture4,))
                                    value_127 = _roots.keep(value_114(value_105, value_107, value_109, value_111, value_113))
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_98, value_101, value_102, value_103, value_128)
                                    _stmt_stack[-1].append(value_129)
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l11073_7d5abc73b6_129 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            _stmt_stack.append([])
                                            try:
                                                value_131 = local_t2p_l11073_7d5abc73b6_129
                                                value_132 = local_t2p_l11069_fc30b7dafd_35
                                                if value_132:
                                                    value_133 = 4.0
                                                else:
                                                    value_133 = 8.0
                                                value_134 = value_131 < value_133
                                                value_135 = value_134
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_135:
                                                break
                                            try:
                                                def value_136():
                                                    nonlocal local_t2p_l11068_371db033a8_29, local_t2p_l11069_fc30b7dafd_35, local_t2p_l11070_e4c55c4495_38, local_t2p_l11073_7d5abc73b6_129
                                                    try:
                                                        value_137 = local_t2p_l11073_7d5abc73b6_129
                                                        local_t2p_l11074_c877d21469_137 = value_137
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_139 = local_t2p_l11072_3d6a0ffabd_52.get()
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = _storage._copy_722c8d56560652(value_139, False)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = _Cell(value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = local_t2p_l11070_e4c55c4495_38
                                                        value_143 = value_142 + ".prototype"
                                                        value_144 = _Cell(value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = local_t2p_l11062_89edec6d10_6.get()
                                                        _stmt_stack[-1].append(value_145)
                                                        if value_145 is None:
                                                            raise PortableFault(1, None)
                                                        value_146 = value_145.get()
                                                        _stmt_stack[-1].append(value_146)
                                                        value_147 = local_t2p_l11074_c877d21469_137
                                                        value_148 = value_147
                                                        if math.isnan(value_148):
                                                            value_148 = 0
                                                        elif math.isinf(value_148):
                                                            value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                                                        else:
                                                            value_148 = int(value_148)
                                                        value_149 = int(value_148) & ((1 << 64) - 1)
                                                        if value_149 < 0 or value_149 >= len(value_146.cells):
                                                            raise PortableFault(1, None)
                                                        value_150 = value_146.cells[value_149].get()
                                                        value_151 = _Cell(value_150)
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = _Cell("get")
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = local_t2p_l11064_6646e46f9e_15.get()
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = _Cell(value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = local_t2p_l11065_89f26c18f4_18.get()
                                                        _stmt_stack[-1].append(value_155)
                                                        value_156 = _Cell(value_155)
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = local_t2p_l11069_fc30b7dafd_35
                                                        value_158 = _Cell(value_157)
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = local_t2p_l11074_c877d21469_137
                                                        value_160 = _Cell(value_159)
                                                        _stmt_stack[-1].append(value_160)
                                                        def value_161(capture0, capture1, capture2, capture3):
                                                            def invoke(argument4, argument5):
                                                                return unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3e7827e200(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                                            def clone():
                                                                value_162 = capture0.get()
                                                                value_163 = value_162.clone() if value_162 is not None else None
                                                                value_164 = _Cell(value_163)
                                                                value_165 = capture1.get()
                                                                value_166 = value_165.clone() if value_165 is not None else None
                                                                value_167 = _Cell(value_166)
                                                                value_168 = capture2.get()
                                                                value_169 = _Cell(value_168)
                                                                value_170 = capture3.get()
                                                                value_171 = _Cell(value_170)
                                                                return value_161(value_164, value_167, value_169, value_171)
                                                            return _Function(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3e7827e200, invoke, clone, state._function_code(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3e7827e200), (state, capture0, capture1, capture2, capture3,))
                                                        value_172 = _roots.keep(value_161(value_154, value_156, value_158, value_160))
                                                        value_173 = _Cell(value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_141, value_144, value_151, value_152, value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                    with _roots.heap.statement_context:
                                                        value_175 = local_t2p_l11069_fc30b7dafd_35
                                                        if value_175:
                                                            with _roots.heap.statement_context:
                                                                value_176 = local_t2p_l11072_3d6a0ffabd_52.get()
                                                                _stmt_stack[-1].append(value_176)
                                                                value_177 = _storage._copy_722c8d56560652(value_176, False)
                                                                _stmt_stack[-1].append(value_177)
                                                                value_178 = _Cell(value_177)
                                                                _stmt_stack[-1].append(value_178)
                                                                value_179 = local_t2p_l11070_e4c55c4495_38
                                                                value_180 = value_179 + ".prototype"
                                                                value_181 = _Cell(value_180)
                                                                _stmt_stack[-1].append(value_181)
                                                                value_182 = local_t2p_l11062_89edec6d10_6.get()
                                                                _stmt_stack[-1].append(value_182)
                                                                if value_182 is None:
                                                                    raise PortableFault(1, None)
                                                                value_183 = value_182.get()
                                                                _stmt_stack[-1].append(value_183)
                                                                value_184 = local_t2p_l11074_c877d21469_137
                                                                value_185 = value_184
                                                                if math.isnan(value_185):
                                                                    value_185 = 0
                                                                elif math.isinf(value_185):
                                                                    value_185 = ((1 << 64) - 1) if value_185 > 0 else 0
                                                                else:
                                                                    value_185 = int(value_185)
                                                                value_186 = int(value_185) & ((1 << 64) - 1)
                                                                if value_186 < 0 or value_186 >= len(value_183.cells):
                                                                    raise PortableFault(1, None)
                                                                value_187 = value_183.cells[value_186].get()
                                                                value_188 = _Cell(value_187)
                                                                _stmt_stack[-1].append(value_188)
                                                                value_189 = _Cell("set")
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = local_t2p_l11064_6646e46f9e_15.get()
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = _Cell(value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = local_t2p_l11074_c877d21469_137
                                                                value_193 = _Cell(value_192)
                                                                _stmt_stack[-1].append(value_193)
                                                                def value_194(capture0, capture1):
                                                                    def invoke(argument2, argument3):
                                                                        return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d2b5389954(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        value_195 = capture0.get()
                                                                        value_196 = value_195.clone() if value_195 is not None else None
                                                                        value_197 = _Cell(value_196)
                                                                        value_198 = capture1.get()
                                                                        value_199 = _Cell(value_198)
                                                                        return value_194(value_197, value_199)
                                                                    return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d2b5389954, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d2b5389954), (state, capture0, capture1,))
                                                                value_200 = _roots.keep(value_194(value_191, value_193))
                                                                value_201 = _Cell(value_200)
                                                                _stmt_stack[-1].append(value_201)
                                                                value_202 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_178, value_181, value_188, value_189, value_201)
                                                                _stmt_stack[-1].append(value_202)
                                                        else:
                                                            pass
                                                value_136()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_203():
                                                    nonlocal local_t2p_l11068_371db033a8_29, local_t2p_l11069_fc30b7dafd_35, local_t2p_l11070_e4c55c4495_38, local_t2p_l11073_7d5abc73b6_129
                                                    try:
                                                        value_204 = local_t2p_l11073_7d5abc73b6_129
                                                        value_205 = value_204 + 1.0
                                                        local_t2p_l11073_7d5abc73b6_129 = value_205
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_203()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_206 = local_t2p_l11069_fc30b7dafd_35
                                    value_207 = not (value_206)
                                    if value_207:
                                        def value_208():
                                            nonlocal local_t2p_l11068_371db033a8_29, local_t2p_l11069_fc30b7dafd_35, local_t2p_l11070_e4c55c4495_38
                                            with _roots.heap.statement_context:
                                                value_209 = local_t2p_l11072_3d6a0ffabd_52.get()
                                                _stmt_stack[-1].append(value_209)
                                                value_210 = _storage._copy_722c8d56560652(value_209, False)
                                                _stmt_stack[-1].append(value_210)
                                                value_211 = _Cell(value_210)
                                                _stmt_stack[-1].append(value_211)
                                                value_212 = local_t2p_l11070_e4c55c4495_38
                                                value_213 = value_212 + ".prototype"
                                                value_214 = _Cell(value_213)
                                                _stmt_stack[-1].append(value_214)
                                                value_215 = _Cell("toJSON")
                                                _stmt_stack[-1].append(value_215)
                                                value_216 = _Cell("value")
                                                _stmt_stack[-1].append(value_216)
                                                value_217 = local_t2p_l11062_89edec6d10_6.get()
                                                _stmt_stack[-1].append(value_217)
                                                value_218 = _Cell(value_217)
                                                _stmt_stack[-1].append(value_218)
                                                value_219 = local_t2p_l11064_6646e46f9e_15.get()
                                                _stmt_stack[-1].append(value_219)
                                                value_220 = _Cell(value_219)
                                                _stmt_stack[-1].append(value_220)
                                                value_221 = local_t2p_l11065_89f26c18f4_18.get()
                                                _stmt_stack[-1].append(value_221)
                                                value_222 = _Cell(value_221)
                                                _stmt_stack[-1].append(value_222)
                                                def value_223(capture0, capture1, capture2):
                                                    def invoke(argument3, argument4):
                                                        return unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_fa23e6df13(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                                    def clone():
                                                        value_224 = capture0.get()
                                                        value_225 = _Cell(value_224)
                                                        value_226 = capture1.get()
                                                        value_227 = value_226.clone() if value_226 is not None else None
                                                        value_228 = _Cell(value_227)
                                                        value_229 = capture2.get()
                                                        value_230 = value_229.clone() if value_229 is not None else None
                                                        value_231 = _Cell(value_230)
                                                        return value_223(value_225, value_228, value_231)
                                                    return _Function(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_fa23e6df13, invoke, clone, state._function_code(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_fa23e6df13), (state, capture0, capture1, capture2,))
                                                value_232 = _roots.keep(value_223(value_218, value_220, value_222))
                                                value_233 = _Cell(value_232)
                                                _stmt_stack[-1].append(value_233)
                                                value_234 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_211, value_214, value_215, value_216, value_233)
                                                _stmt_stack[-1].append(value_234)
                                        value_208()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_235 = local_t2p_l11068_371db033a8_29
                                value_236 = value_235 + 1.0
                                local_t2p_l11068_371db033a8_29 = value_236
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
                        value_237 = local_t2p_l11067_ba6f5f5833_28
                        def value_238():
                            def invoke():
                                return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3123c368c9(state)
                            def clone():
                                return value_238()
                            return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3123c368c9, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3123c368c9), (state, ))
                        value_239 = _roots.keep(value_238())
                        def value_240():
                            def invoke(argument0):
                                return unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_64acd41abb(state, _Cell(argument0))
                            def clone():
                                return value_240()
                            return _Function(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_64acd41abb, invoke, clone, state._function_code(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_64acd41abb), (state, ))
                        value_241 = _roots.keep(value_240())
                        def value_242():
                            def invoke(argument0, argument1, argument2):
                                return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2c174f87eb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
                            def clone():
                                return value_242()
                            return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2c174f87eb, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2c174f87eb), (state, ))
                        value_243 = _roots.keep(value_242())
                        with _roots.heap.scope_context:
                            try:
                                value_244 = _Vector([], 0)
                                local_t2p_l11075_b67901f9f4_244 = _roots.bind(_Cell(value_244))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_246 = _roots.keep(local_t2p_l11075_b67901f9f4_244)
                            value_247 = value_246
                        def value_248():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a5bce581e0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_248()
                            return _Function(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a5bce581e0, invoke, clone, state._function_code(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a5bce581e0), (state, ))
                        value_249 = _roots.keep(value_248())
                        value_250 = _roots.keep(unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_JsBrows_bad4635266(value_239, value_241, value_243, value_249, value_247, value_237))
                        local_t2p_l11076_66ad71453d_250 = _roots.bind(_Cell(value_250))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_252 = _roots.keep(local_t2p_l11076_66ad71453d_250)
                    value_253 = value_252
                local_t2p_l11077_08be87e8da_253 = value_253
                _roots.scopes[-1].append(local_t2p_l11077_08be87e8da_253)
            except (_Return, _Thrown) as _stmt_error:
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
                value_255 = local_t2p_l11060_3f68ebe36b_0.get()
                _stmt_stack[-1].append(value_255)
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = local_t2p_l11077_08be87e8da_253
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_scrollG_85c668f6b3(state, value_256, value_258)
            except (_Return, _Thrown) as _stmt_error:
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
                value_260 = local_t2p_l11060_3f68ebe36b_0.get()
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = local_t2p_l11067_ba6f5f5833_28
                value_263 = _Cell(value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = local_t2p_l11077_08be87e8da_253
                value_265 = _Cell(value_264)
                _stmt_stack[-1].append(value_265)
                def value_266(capture0, capture1):
                    def invoke(argument2, argument3, argument4):
                        return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cd2967e264(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_267 = capture0.get()
                        value_268 = value_267.clone() if value_267 is not None else None
                        value_269 = _Cell(value_268)
                        value_270 = capture1.get()
                        value_271 = _Cell(value_270)
                        return value_266(value_269, value_271)
                    return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cd2967e264, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cd2967e264), (state, capture0, capture1,))
                value_272 = _roots.keep(value_266(value_263, value_265))
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserRang_a3945ee1cc(state, value_261, value_273)
            except (_Return, _Thrown) as _stmt_error:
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
                value_275 = local_t2p_l11060_3f68ebe36b_0.get()
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell("Element")
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell(True)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_276, value_277, value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                value_281 = _Cell("Element.prototype")
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell("getBoundingClientRect")
                _stmt_stack[-1].append(value_282)
                value_283 = _Cell("value")
                _stmt_stack[-1].append(value_283)
                value_284 = local_t2p_l11060_3f68ebe36b_0.get()
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = local_t2p_l11067_ba6f5f5833_28
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = local_t2p_l11077_08be87e8da_253
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                def value_290(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc292c6934(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_291 = capture0.get()
                        value_292 = _Cell(value_291)
                        value_293 = capture1.get()
                        value_294 = value_293.clone() if value_293 is not None else None
                        value_295 = _Cell(value_294)
                        value_296 = capture2.get()
                        value_297 = _Cell(value_296)
                        return value_290(value_292, value_295, value_297)
                    return _Function(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc292c6934, invoke, clone, state._function_code(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc292c6934), (state, capture0, capture1, capture2,))
                value_298 = _roots.keep(value_290(value_285, value_287, value_289))
                value_299 = _Cell(value_298)
                _stmt_stack[-1].append(value_299)
                value_300 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_280, value_281, value_282, value_283, value_299)
                _stmt_stack[-1].append(value_300)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_301 = [_Cell(item) for item in ("clientWidth", "clientHeight", "offsetWidth", "offsetHeight",)]
                        value_302 = _Vector(value_301, 4)
                        local_t2p_l11078_fe0d90b79a_302 = _roots.bind(_Cell(value_302))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_304 = _roots.keep(local_t2p_l11078_fe0d90b79a_302)
                    value_305 = value_304
                local_t2p_l11079_085adc1639_305 = value_305
                _roots.scopes[-1].append(local_t2p_l11079_085adc1639_305)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l11080_25cb45869c_306 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_308 = local_t2p_l11080_25cb45869c_306
                            value_309 = local_t2p_l11079_085adc1639_305
                            if value_309 is None:
                                raise PortableFault(1, None)
                            value_310 = value_309.get()
                            value_311 = len(value_310.cells)
                            value_312 = int(value_311) & ((1 << 64) - 1)
                            value_313 = float(value_312)
                            value_314 = value_308 < value_313
                            value_315 = value_314
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_315:
                            break
                        try:
                            try:
                                value_316 = local_t2p_l11079_085adc1639_305
                                if value_316 is None:
                                    raise PortableFault(1, None)
                                value_317 = value_316.get()
                                value_318 = local_t2p_l11080_25cb45869c_306
                                value_319 = value_318
                                if math.isnan(value_319):
                                    value_319 = 0
                                elif math.isinf(value_319):
                                    value_319 = ((1 << 64) - 1) if value_319 > 0 else 0
                                else:
                                    value_319 = int(value_319)
                                value_320 = int(value_319) & ((1 << 64) - 1)
                                if value_320 < 0 or value_320 >= len(value_317.cells):
                                    raise PortableFault(1, None)
                                value_321 = value_317.cells[value_320].get()
                                local_t2p_l11081_be37285e1b_321 = value_321
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_323 = local_t2p_l11080_25cb45869c_306
                                value_324 = value_323 >= 2.0
                                local_t2p_l11082_c2afec0379_324 = value_324
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_326 = local_t2p_l11080_25cb45869c_306
                                if 2.0 == 0.0:
                                    value_327 = float('nan')
                                else:
                                    try:
                                        value_327 = math.fmod(value_326, 2.0)
                                    except ValueError:
                                        value_327 = float('nan')
                                value_328 = value_327 == 0.0
                                local_t2p_l11083_cc0b753c61_328 = value_328
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_330 = local_t2p_l11082_c2afec0379_324
                                if value_330:
                                    value_331 = "HTMLElement"
                                else:
                                    value_331 = "Element"
                                local_t2p_l11084_3f233e93fe_331 = value_331
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_333 = local_t2p_l11060_3f68ebe36b_0.get()
                                _stmt_stack[-1].append(value_333)
                                value_334 = _Cell(value_333)
                                _stmt_stack[-1].append(value_334)
                                value_335 = local_t2p_l11084_3f233e93fe_331
                                value_336 = _Cell(value_335)
                                _stmt_stack[-1].append(value_336)
                                value_337 = _Cell(True)
                                _stmt_stack[-1].append(value_337)
                                value_338 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_334, value_336, value_337)
                                _stmt_stack[-1].append(value_338)
                                value_339 = _Cell(value_338)
                                _stmt_stack[-1].append(value_339)
                                value_340 = local_t2p_l11084_3f233e93fe_331
                                value_341 = value_340 + ".prototype"
                                value_342 = _Cell(value_341)
                                _stmt_stack[-1].append(value_342)
                                value_343 = local_t2p_l11081_be37285e1b_321
                                value_344 = _Cell(value_343)
                                _stmt_stack[-1].append(value_344)
                                value_345 = _Cell("get")
                                _stmt_stack[-1].append(value_345)
                                value_346 = local_t2p_l11060_3f68ebe36b_0.get()
                                _stmt_stack[-1].append(value_346)
                                value_347 = _Cell(value_346)
                                _stmt_stack[-1].append(value_347)
                                value_348 = local_t2p_l11077_08be87e8da_253
                                value_349 = _Cell(value_348)
                                _stmt_stack[-1].append(value_349)
                                value_350 = local_t2p_l11081_be37285e1b_321
                                value_351 = _Cell(value_350)
                                _stmt_stack[-1].append(value_351)
                                value_352 = local_t2p_l11082_c2afec0379_324
                                value_353 = _Cell(value_352)
                                _stmt_stack[-1].append(value_353)
                                value_354 = local_t2p_l11083_cc0b753c61_328
                                value_355 = _Cell(value_354)
                                _stmt_stack[-1].append(value_355)
                                def value_356(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9228dbea91(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_357 = capture0.get()
                                        value_358 = _Cell(value_357)
                                        value_359 = capture1.get()
                                        value_360 = _Cell(value_359)
                                        value_361 = capture2.get()
                                        value_362 = _Cell(value_361)
                                        value_363 = capture3.get()
                                        value_364 = _Cell(value_363)
                                        value_365 = capture4.get()
                                        value_366 = _Cell(value_365)
                                        return value_356(value_358, value_360, value_362, value_364, value_366)
                                    return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9228dbea91, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9228dbea91), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_367 = _roots.keep(value_356(value_347, value_349, value_351, value_353, value_355))
                                value_368 = _Cell(value_367)
                                _stmt_stack[-1].append(value_368)
                                value_369 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_339, value_342, value_344, value_345, value_368)
                                _stmt_stack[-1].append(value_369)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_370 = local_t2p_l11080_25cb45869c_306
                                value_371 = value_370 + 1.0
                                local_t2p_l11080_25cb45869c_306 = value_371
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
                value_372 = local_t2p_l11077_08be87e8da_253
                _roots.operands[0].append(value_372)
                return value_372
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91(state, local_t2p_l11115_927d15e627_0, local_t2p_l11116_ed33939c97_1, local_t2p_l11117_f919e2b307_2, local_t2p_l11118_8d195d6515_3, local_t2p_l11119_2d687d5e06_4, local_t2p_l11120_ca0f119896_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91, unit_15889def3e77, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91 = True
    with state._heap.frame(state, (local_t2p_l11115_927d15e627_0, local_t2p_l11116_ed33939c97_1, local_t2p_l11117_f919e2b307_2, local_t2p_l11118_8d195d6515_3, local_t2p_l11119_2d687d5e06_4, local_t2p_l11120_ca0f119896_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11119_2d687d5e06_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l11119_2d687d5e06_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l11119_2d687d5e06_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l11116_ed33939c97_1.get()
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
                        raise _Return(value_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l11121_6a23d3de3e_24 = "Failed to execute 'structuredClone' on 'Window': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l11120_ca0f119896_5.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = len(value_27.cells)
                value_29 = int(value_28) & ((1 << 64) - 1)
                value_30 = float(value_29)
                value_31 = value_30 == 0.0
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l11121_6a23d3de3e_24
                        value_33 = value_32 + "1 argument required, but only 0 present."
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_34)
                        _stmt_stack[-1].append(value_35)
                        raise _Return(value_35)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l11120_ca0f119896_5.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(1.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l11122_d4834be4c1_39 = value_39
                _roots.scopes[-1].append(local_t2p_l11122_d4834be4c1_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l11122_d4834be4c1_39
                value_42 = _storage._read_tag_722c8d56560652(value_41, _roots.operands[-1])
                value_43 = value_42 != 0
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l11122_d4834be4c1_39
                    value_46 = _storage._read_tag_722c8d56560652(value_45, _roots.operands[-1])
                    value_47 = value_46 != 1
                    value_44 = value_47
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l11122_d4834be4c1_39
                        value_49 = _storage._read_tag_722c8d56560652(value_48, _roots.operands[-1])
                        value_50 = value_49 != 7
                        if value_50:
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l11121_6a23d3de3e_24
                                value_52 = value_51 + "Options cannot be converted to a dictionary."
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_53)
                                _stmt_stack[-1].append(value_54)
                                raise _Return(value_54)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l11122_d4834be4c1_39
                        value_56 = _storage._copy_722c8d56560652(value_55, False)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("transfer")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = value_59.tag
                        value_61 = value_60 != 0
                        if value_61:
                            _stmt_stack.append([])
                            try:
                                value_62 = _Cell("t2p: Window structuredClone transfer requires transferable ownership")
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_62)
                                _stmt_stack[-1].append(value_63)
                                raise _Return(value_63)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l11120_ca0f119896_5.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(0.0)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_ef7bdcafe0(state, value_68)
                _stmt_stack[-1].append(value_69)
                local_t2p_l11123_6692c1f0d0_69 = value_69
                _roots.scopes[-1].append(local_t2p_l11123_6692c1f0d0_69)
            except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l11123_6692c1f0d0_69
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                _stmt_stack[-1].append(value_72)
                value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                value_74 = not (value_73)
                if value_74:
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l11115_927d15e627_0.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("DataCloneError")
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l11121_6a23d3de3e_24
                        value_79 = local_t2p_l11123_6692c1f0d0_69
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_80 = value_79.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = (value_80._fields[2].get() if value_80._addressed & (1 << 2) else value_80._fields[2])
                        value_82 = value_78 + value_81
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_76, value_77, value_83)
                        _stmt_stack[-1].append(value_84)
                        raise _Thrown("_exception_722c8d56560652", value_84, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l11123_6692c1f0d0_69
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                _stmt_stack[-1].append(value_86)
                value_87 = (value_86._fields[1].get() if value_86._addressed & (1 << 1) else value_86._fields[1])
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6(state, value_88)
                _stmt_stack[-1].append(value_89)
                raise _Return(value_89)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_31741cf663 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_31741cf663(state, local_t2p_l11196_91fa861320_0):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_31741cf663"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_31741cf663, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_31741cf663:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_31741cf663 = True
    with state._heap.frame(state, (local_t2p_l11196_91fa861320_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l11196_91fa861320_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                local_t2p_l11197_4138c4ba76_4 = value_4
                _roots.scopes[-1].append(local_t2p_l11197_4138c4ba76_4)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l11196_91fa861320_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l11198_66fb6da595_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l11198_66fb6da595_11)
                    value_14 = value_13
                if value_6 is not None:
                    raise value_6
                value_7._cell(3).value = value_14
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l11197_4138c4ba76_4
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3b5dcb422(state, local_t2p_l11286_bc90296495_0, local_t2p_l11287_6352ce5633_1, local_t2p_l11288_6c55b37d50_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3b5dcb422"
    with state._heap.frame(state, (local_t2p_l11286_bc90296495_0, local_t2p_l11287_6352ce5633_1, local_t2p_l11288_6c55b37d50_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l11287_6352ce5633_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 7
                if value_6:
                    try:
                        value_7 = None
                        try:
                            value_9 = local_t2p_l11287_6352ce5633_1.get()
                            if value_9.tag != 7:
                                raise PortableFault(1, None)
                            value_10 = value_9._read(0)
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_8 = value_11
                        except PortableFault as value_12:
                            value_7 = value_12
                            value_8 = None
                        if value_7 is not None:
                            raise value_7
                        value_8._cell(10).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l11286_bc90296495_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l11287_6352ce5633_1.get()
                        _stmt_stack[-1].append(value_14)
                        if value_14.tag != 7:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
                        _stmt_stack[-1].append(value_15)
                        if not isinstance(value_13, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_13.check(state._heap, value_15, 1, "t2p: invalid weak-table handle")
                        value_13.set_entry(value_15, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l11287_6352ce5633_1.get()
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_100a5fe1bb = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_100a5fe1bb(state, local_t2p_l11326_04aaf9d4d5_0, local_t2p_l11327_e8c94d0087_1, local_t2p_l11328_cd9c1ab8b8_2, local_t2p_l11329_20137b883d_3, local_t2p_l11330_79057dd0fe_4, local_t2p_l11331_c4ad04e863_5, local_t2p_l11332_231cf0f3aa_6):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_100a5fe1bb"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_100a5fe1bb, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f0520b472821, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_100a5fe1bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_100a5fe1bb = True
    with state._heap.frame(state, (local_t2p_l11326_04aaf9d4d5_0, local_t2p_l11327_e8c94d0087_1, local_t2p_l11328_cd9c1ab8b8_2, local_t2p_l11329_20137b883d_3, local_t2p_l11330_79057dd0fe_4, local_t2p_l11331_c4ad04e863_5, local_t2p_l11332_231cf0f3aa_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11327_e8c94d0087_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l11331_c4ad04e863_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_11 = value_8.invoke(value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l11333_63ff2af8cc_11 = value_11
                _roots.scopes[-1].append(local_t2p_l11333_63ff2af8cc_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l11330_79057dd0fe_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l11332_231cf0f3aa_6.get()
                _stmt_stack[-1].append(value_14)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_15 = value_13.invoke("observe", value_14)
                local_t2p_l11334_ede97ffa45_15 = value_15
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l11332_231cf0f3aa_6.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l11335_4d9dda1b57_20 = value_20
                _roots.scopes[-1].append(local_t2p_l11335_4d9dda1b57_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = _Cell("ResizeObserver")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("observe")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_22, value_23)
                local_t2p_l11336_f0b9a0452d_24 = value_24
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l11335_4d9dda1b57_20
                value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                value_28 = value_27 != 7
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l11335_4d9dda1b57_20
                    value_31 = _storage._read_tag_722c8d56560652(value_30, _roots.operands[-1])
                    value_32 = value_31 != 0
                    value_29 = value_32
                value_33 = value_29
                if value_29:
                    value_34 = local_t2p_l11335_4d9dda1b57_20
                    value_35 = _storage._read_tag_722c8d56560652(value_34, _roots.operands[-1])
                    value_36 = value_35 != 1
                    value_33 = value_36
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l11336_f0b9a0452d_24
                        value_38 = value_37 + "The provided value is not of type 'ResizeObserverOptions'."
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_39)
                        _stmt_stack[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
                    except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l11335_4d9dda1b57_20
                value_42 = _storage._read_tag_722c8d56560652(value_41, _roots.operands[-1])
                value_43 = value_42 == 7
                if value_43:
                    value_45 = local_t2p_l11335_4d9dda1b57_20
                    value_46 = _storage._copy_722c8d56560652(value_45, False)
                    _stmt_stack[-1].append(value_46)
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = _Cell("box")
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_44 = value_49
                else:
                    value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_50)
                    value_44 = value_50
                local_t2p_l11337_fa600f240c_50 = value_44
                _roots.scopes[-1].append(local_t2p_l11337_fa600f240c_50)
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l11336_f0b9a0452d_24
                value_53 = value_52 + "Failed to read the 'box' property from 'ResizeObserverOptions': "
                local_t2p_l11338_84ec8cebe6_53 = value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l11337_fa600f240c_50
                value_56 = _storage._read_tag_722c8d56560652(value_55, _roots.operands[-1])
                value_57 = value_56 == 0
                if value_57:
                    value_58 = "content-box"
                else:
                    value_59 = local_t2p_l11337_fa600f240c_50
                    value_60 = _storage._copy_722c8d56560652(value_59, False)
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = local_t2p_l11338_84ec8cebe6_53
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_61, value_63)
                    value_58 = value_64
                local_t2p_l11339_7d14ce4309_64 = value_58
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l11339_7d14ce4309_64
                value_67 = value_66 != "border-box"
                value_68 = value_67
                if value_67:
                    value_69 = local_t2p_l11339_7d14ce4309_64
                    value_70 = value_69 != "content-box"
                    value_68 = value_70
                value_71 = value_68
                if value_68:
                    value_72 = local_t2p_l11339_7d14ce4309_64
                    value_73 = value_72 != "device-pixel-content-box"
                    value_71 = value_73
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l11338_84ec8cebe6_53
                        value_75 = value_74 + "The provided value '"
                        value_76 = local_t2p_l11339_7d14ce4309_64
                        value_77 = value_75 + value_76
                        value_78 = value_77 + "' is not a valid enum value of type ResizeObserverBoxOptions."
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_79)
                        _stmt_stack[-1].append(value_80)
                        _roots.operands[0].append(value_80)
                        return value_80
                    except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l11340_c1ebb074c6_80 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_82 = local_t2p_l11340_c1ebb074c6_80
                            value_83 = local_t2p_l11333_63ff2af8cc_11
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83.get()
                            value_85 = (value_84._fields[2].get() if value_84._addressed & (1 << 2) else value_84._fields[2])
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85.get()
                            value_87 = len(value_86.cells)
                            value_88 = int(value_87) & ((1 << 64) - 1)
                            value_89 = float(value_88)
                            value_90 = value_82 < value_89
                            value_91 = value_90
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_91:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_92 = local_t2p_l11333_63ff2af8cc_11
                                if value_92 is None:
                                    raise PortableFault(1, None)
                                value_93 = value_92.get()
                                _stmt_stack[-1].append(value_93)
                                value_94 = (value_93._fields[2].get() if value_93._addressed & (1 << 2) else value_93._fields[2])
                                _stmt_stack[-1].append(value_94)
                                if value_94 is None:
                                    raise PortableFault(1, None)
                                value_95 = value_94.get()
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l11340_c1ebb074c6_80
                                value_97 = value_96
                                if math.isnan(value_97):
                                    value_97 = 0
                                elif math.isinf(value_97):
                                    value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                else:
                                    value_97 = int(value_97)
                                value_98 = int(value_97) & ((1 << 64) - 1)
                                if value_98 < 0 or value_98 >= len(value_95.cells):
                                    raise PortableFault(1, None)
                                value_99 = value_95.cells[value_98].get()
                                _stmt_stack[-1].append(value_99)
                                if value_99 is None:
                                    raise PortableFault(1, None)
                                value_100 = value_99.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                                value_102 = local_t2p_l11334_ede97ffa45_15
                                value_103 = value_101 == value_102
                                if value_103:
                                    with _roots.heap.statement_context:
                                        value_104 = local_t2p_l11333_63ff2af8cc_11
                                        if value_104 is None:
                                            raise PortableFault(1, None)
                                        value_105 = value_104.get()
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = (value_105._fields[2].get() if value_105._addressed & (1 << 2) else value_105._fields[2])
                                        _stmt_stack[-1].append(value_106)
                                        if value_106 is None:
                                            raise PortableFault(1, None)
                                        value_107 = value_106.get()
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = local_t2p_l11340_c1ebb074c6_80
                                        value_109 = value_108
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
                                        _stmt_stack[-1].append(value_111)
                                        if value_111 is None:
                                            raise PortableFault(1, None)
                                        value_112 = value_111.get()
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = (value_112._fields[1].get() if value_112._addressed & (1 << 1) else value_112._fields[1])
                                        value_114 = local_t2p_l11339_7d14ce4309_64
                                        value_115 = value_113 == value_114
                                        if value_115:
                                            def value_116():
                                                nonlocal local_t2p_l11334_ede97ffa45_15, local_t2p_l11336_f0b9a0452d_24, local_t2p_l11338_84ec8cebe6_53, local_t2p_l11339_7d14ce4309_64, local_t2p_l11340_c1ebb074c6_80
                                                with _roots.heap.statement_context:
                                                    value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                                    _stmt_stack[-1].append(value_117)
                                                    _roots.operands[0].append(value_117)
                                                    return (value_117,)
                                            _forwarded = value_116()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_118 = local_t2p_l11329_20137b883d_3.get()
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = local_t2p_l11333_63ff2af8cc_11
                                        if value_119 is None:
                                            raise PortableFault(1, None)
                                        value_120 = value_119.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = (value_120._fields[2].get() if value_120._addressed & (1 << 2) else value_120._fields[2])
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = local_t2p_l11340_c1ebb074c6_80
                                        if value_118 is None:
                                            raise PortableFault(1, None)
                                        value_123 = value_118.invoke(value_121, value_122)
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
                                value_124 = local_t2p_l11340_c1ebb074c6_80
                                value_125 = value_124 + 1.0
                                local_t2p_l11340_c1ebb074c6_80 = value_125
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
                value_126 = local_t2p_l11333_63ff2af8cc_11
                if value_126 is None:
                    raise PortableFault(1, None)
                value_127 = value_126.get()
                _stmt_stack[-1].append(value_127)
                value_128 = (value_127._fields[2].get() if value_127._addressed & (1 << 2) else value_127._fields[2])
                _stmt_stack[-1].append(value_128)
                if value_128 is None:
                    raise PortableFault(1, None)
                value_129 = value_128.get()
                _stmt_stack[-1].append(value_129)
                value_130 = len(value_129.cells)
                value_131 = int(value_130) & ((1 << 64) - 1)
                value_132 = float(value_131)
                value_133 = value_132 == 0.0
                if value_133:
                    _stmt_stack.append([])
                    try:
                        value_134 = local_t2p_l11328_cd9c1ab8b8_2.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = local_t2p_l11333_63ff2af8cc_11
                        if value_134 is None:
                            raise PortableFault(1, None)
                        value_136 = value_134.invoke(value_135)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_137 = local_t2p_l11326_04aaf9d4d5_0.get()
                        _stmt_stack[-1].append(value_137)
                        if value_137 is None:
                            raise PortableFault(1, None)
                        value_138 = value_137.get()
                        _stmt_stack[-1].append(value_138)
                        value_139 = local_t2p_l11333_63ff2af8cc_11
                        value_140 = value_138.capacity
                        try:
                            value_138.cells.append(_Cell(value_139))
                            value_141 = len(value_138.cells)
                            value_138.capacity = value_140 if value_141 <= value_140 else max(value_141, max(1, value_140 * 2))
                            if value_138.capacity != value_140:
                                value_138.owner = object()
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
                value_142 = local_t2p_l11333_63ff2af8cc_11
                if value_142 is None:
                    raise PortableFault(1, None)
                value_143 = value_142.get()
                _stmt_stack[-1].append(value_143)
                value_144 = (value_143._fields[2].get() if value_143._addressed & (1 << 2) else value_143._fields[2])
                _stmt_stack[-1].append(value_144)
                if value_144 is None:
                    raise PortableFault(1, None)
                value_145 = value_144.get()
                _stmt_stack[-1].append(value_145)
                with _roots.heap.scope_context:
                    try:
                        value_146 = local_t2p_l11334_ede97ffa45_15
                        value_147 = local_t2p_l11339_7d14ce4309_64
                        value_148 = -(1.0)
                        value_149 = -(1.0)
                        value_150 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_ResizeW_93658765ec(value_146, value_147, value_148, value_149)
                        local_t2p_l11341_f41452e8f6_150 = _roots.bind(_Cell(value_150))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_152 = _roots.keep(local_t2p_l11341_f41452e8f6_150)
                    value_153 = value_152
                value_154 = value_145.capacity
                try:
                    value_145.cells.append(_Cell(value_153))
                    value_155 = len(value_145.cells)
                    value_145.capacity = value_154 if value_155 <= value_154 else max(value_155, max(1, value_154 * 2))
                    if value_145.capacity != value_154:
                        value_145.owner = object()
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
            _stmt_stack.append([])
            try:
                value_156 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_156)
                _roots.operands[0].append(value_156)
                return value_156
            except (_Return, _Thrown) as _stmt_error:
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
