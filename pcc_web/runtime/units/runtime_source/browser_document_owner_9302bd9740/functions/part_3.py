# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_resizeO_8b376636b5 = False
def fn_t2p_rt_browser_document_owner_ts_resizeO_8b376636b5(state, local_t2p_l11027_c7d14b940a_0, local_t2p_l11028_9ac98024a3_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_resizeO_8b376636b5"
    global _linked_fn_t2p_rt_browser_document_owner_ts_resizeO_8b376636b5, unit_01f1acaed127, unit_0aa4b586337d, unit_0d29f8aebc7c, unit_1b146fe98089, unit_1d66af220867, unit_3e8550d7330a, unit_5573b240bfc1, unit_557cc4ea44b0, unit_8a5ee0abde68, unit_d79bc5f7d0bd, unit_f0520b472821, unit_f1690520dd71
    if not _linked_fn_t2p_rt_browser_document_owner_ts_resizeO_8b376636b5:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_f as unit_01f1acaed127
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_5 as unit_0aa4b586337d
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_e as unit_0d29f8aebc7c
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_d as unit_1d66af220867
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_4 as unit_5573b240bfc1
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_a as unit_8a5ee0abde68
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_9 as unit_f1690520dd71
        _linked_fn_t2p_rt_browser_document_owner_ts_resizeO_8b376636b5 = True
    with state._heap.frame(state, (local_t2p_l11027_c7d14b940a_0, local_t2p_l11028_9ac98024a3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11027_c7d14b940a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("ResizeObserver")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_4, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l11029_a9b6e51ea5_7 = value_7
                _roots.scopes[-1].append(local_t2p_l11029_a9b6e51ea5_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l11027_c7d14b940a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("ResizeObserver")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_10, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l11030_9fca7bb1ab_13 = value_13
                _roots.scopes[-1].append(local_t2p_l11030_9fca7bb1ab_13)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = _Vector([], 0)
                        local_t2p_l11031_40f780b354_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l11031_40f780b354_15)
                    value_18 = value_17
                local_t2p_l11032_d72dbcd204_18 = value_18
                _roots.scopes[-1].append(local_t2p_l11032_d72dbcd204_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l11033_ded8274292_20 = value_20
                _roots.scopes[-1].append(local_t2p_l11033_ded8274292_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l11033_ded8274292_20
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0):
                    def invoke(argument1):
                        return unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_897a3d0228(state, capture0, _Cell(argument1))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        return value_24(value_26)
                    return _Function(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_897a3d0228, invoke, clone, state._function_code(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_897a3d0228), (state, capture0,))
                value_27 = _roots.keep(value_24(value_23))
                local_t2p_l11034_0421611666_27 = value_27
                _roots.scopes[-1].append(local_t2p_l11034_0421611666_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l11032_d72dbcd204_18
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0):
                    def invoke(argument1):
                        return unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_956bdee7ef(state, capture0, _Cell(argument1))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_956bdee7ef, invoke, clone, state._function_code(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_956bdee7ef), (state, capture0,))
                value_34 = _roots.keep(value_31(value_30))
                local_t2p_l11035_88de7a28ec_34 = value_34
                _roots.scopes[-1].append(local_t2p_l11035_88de7a28ec_34)
            except (_Return, _Thrown) as _stmt_error:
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
                def value_36():
                    def invoke(argument0, argument1):
                        return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e096b2c98a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_36()
                    return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e096b2c98a, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e096b2c98a), (state, ))
                value_37 = _roots.keep(value_36())
                local_t2p_l11036_3a4614711d_37 = value_37
                _roots.scopes[-1].append(local_t2p_l11036_3a4614711d_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l11027_c7d14b940a_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0):
                    def invoke(argument1, argument2):
                        return unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a2f0e911a7(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        return value_41(value_43)
                    return _Function(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a2f0e911a7, invoke, clone, state._function_code(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a2f0e911a7), (state, capture0,))
                value_44 = _roots.keep(value_41(value_40))
                local_t2p_l11037_8159bb323f_44 = value_44
                _roots.scopes[-1].append(local_t2p_l11037_8159bb323f_44)
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l11029_a9b6e51ea5_7
                value_47 = _storage._read_tag_722c8d56560652(value_46, _roots.operands[-1])
                value_48 = value_47 == 7
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = None
                        try:
                            value_51 = local_t2p_l11029_a9b6e51ea5_7
                            if value_51.tag != 7:
                                raise PortableFault(1, None)
                            value_52 = value_51._read(0)
                            _stmt_stack[-1].append(value_52)
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            _stmt_stack[-1].append(value_53)
                            value_50 = value_53
                        except PortableFault as value_54:
                            value_49 = value_54
                            value_50 = None
                        value_55 = "ResizeObserver"
                        def value_56():
                            def invoke(argument0, argument1):
                                return unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_635209906c(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_56()
                            return _Function(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_635209906c, invoke, clone, state._function_code(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_635209906c), (state, ))
                        value_57 = _roots.keep(value_56())
                        value_58 = value_57
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l11033_ded8274292_20
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        def value_61(capture0):
                            def invoke(argument1, argument2):
                                return unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1eb3f54fc6(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_62 = capture0.get()
                                value_63 = _Cell(value_62)
                                return value_61(value_63)
                            return _Function(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1eb3f54fc6, invoke, clone, state._function_code(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1eb3f54fc6), (state, capture0,))
                        value_64 = _roots.keep(value_61(value_60))
                        value_65 = value_64
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("ResizeObserver")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, value_66)
                        _stmt_stack[-1].append(value_67)
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = (value_68._fields[2].get() if value_68._addressed & (1 << 2) else value_68._fields[2])
                        value_70 = value_69
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_55, value_58, value_65, value_70,))
                        _stmt_stack[-1].append(value_71)
                        if value_49 is not None:
                            raise value_49
                        value_50._cell(6).value = _storage._store_bd2038ed2e069f(value_50._cell(6).value, value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_72 = local_t2p_l11030_9fca7bb1ab_13
                value_73 = _storage._copy_722c8d56560652(value_72, False)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("ResizeObserver.prototype")
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("observe")
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("value")
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l11032_d72dbcd204_18
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l11034_0421611666_27
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l11035_88de7a28ec_34
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l11036_3a4614711d_37
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l11037_8159bb323f_44
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                def value_88(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_100a5fe1bb(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_89 = capture0.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture1.get()
                        value_92 = value_91.clone() if value_91 is not None else None
                        value_93 = _Cell(value_92)
                        value_94 = capture2.get()
                        value_95 = value_94.clone() if value_94 is not None else None
                        value_96 = _Cell(value_95)
                        value_97 = capture3.get()
                        value_98 = value_97.clone() if value_97 is not None else None
                        value_99 = _Cell(value_98)
                        value_100 = capture4.get()
                        value_101 = value_100.clone() if value_100 is not None else None
                        value_102 = _Cell(value_101)
                        return value_88(value_90, value_93, value_96, value_99, value_102)
                    return _Function(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_100a5fe1bb, invoke, clone, state._function_code(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_100a5fe1bb), (state, capture0, capture1, capture2, capture3, capture4,))
                value_103 = _roots.keep(value_88(value_79, value_81, value_83, value_85, value_87))
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_74, value_75, value_76, value_77, value_104)
                _stmt_stack[-1].append(value_105)
            except (_Return, _Thrown) as _stmt_error:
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
                value_106 = local_t2p_l11030_9fca7bb1ab_13
                value_107 = _storage._copy_722c8d56560652(value_106, False)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("ResizeObserver.prototype")
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell("unobserve")
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell("value")
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l11034_0421611666_27
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l11035_88de7a28ec_34
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l11036_3a4614711d_37
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l11037_8159bb323f_44
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                def value_120(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1139dbf6f(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_121 = capture0.get()
                        value_122 = value_121.clone() if value_121 is not None else None
                        value_123 = _Cell(value_122)
                        value_124 = capture1.get()
                        value_125 = value_124.clone() if value_124 is not None else None
                        value_126 = _Cell(value_125)
                        value_127 = capture2.get()
                        value_128 = value_127.clone() if value_127 is not None else None
                        value_129 = _Cell(value_128)
                        value_130 = capture3.get()
                        value_131 = value_130.clone() if value_130 is not None else None
                        value_132 = _Cell(value_131)
                        return value_120(value_123, value_126, value_129, value_132)
                    return _Function(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1139dbf6f, invoke, clone, state._function_code(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1139dbf6f), (state, capture0, capture1, capture2, capture3,))
                value_133 = _roots.keep(value_120(value_113, value_115, value_117, value_119))
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_108, value_109, value_110, value_111, value_134)
                _stmt_stack[-1].append(value_135)
            except (_Return, _Thrown) as _stmt_error:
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
                value_136 = local_t2p_l11030_9fca7bb1ab_13
                value_137 = _storage._copy_722c8d56560652(value_136, False)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("ResizeObserver.prototype")
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell("disconnect")
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("value")
                _stmt_stack[-1].append(value_141)
                value_142 = local_t2p_l11034_0421611666_27
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = local_t2p_l11035_88de7a28ec_34
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                def value_146(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1c0aaa1abc(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_147 = capture0.get()
                        value_148 = value_147.clone() if value_147 is not None else None
                        value_149 = _Cell(value_148)
                        value_150 = capture1.get()
                        value_151 = value_150.clone() if value_150 is not None else None
                        value_152 = _Cell(value_151)
                        return value_146(value_149, value_152)
                    return _Function(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1c0aaa1abc, invoke, clone, state._function_code(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1c0aaa1abc), (state, capture0, capture1,))
                value_153 = _roots.keep(value_146(value_143, value_145))
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_138, value_139, value_140, value_141, value_154)
                _stmt_stack[-1].append(value_155)
            except (_Return, _Thrown) as _stmt_error:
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
                value_156 = local_t2p_l11027_c7d14b940a_0.get()
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = local_t2p_l11028_9ac98024a3_1.get()
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_resizeE_8242e88b84(state, value_157, value_159)
                _stmt_stack[-1].append(value_160)
                local_t2p_l11038_0c7829fa62_160 = value_160
                _roots.scopes[-1].append(local_t2p_l11038_0c7829fa62_160)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_162 = local_t2p_l11032_d72dbcd204_18
                        value_163 = local_t2p_l11038_0c7829fa62_160
                        value_164 = local_t2p_l11032_d72dbcd204_18
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        def value_166(capture0):
                            def invoke():
                                return unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b1edbcf87c(state, capture0)
                            def clone():
                                value_167 = capture0.get()
                                value_168 = _Cell(value_167)
                                return value_166(value_168)
                            return _Function(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b1edbcf87c, invoke, clone, state._function_code(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b1edbcf87c), (state, capture0,))
                        value_169 = _roots.keep(value_166(value_165))
                        value_170 = _roots.keep(unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_JsBrows_a776b0074f(value_162, value_163, value_169))
                        local_t2p_l11039_9a98a6e633_170 = _roots.bind(_Cell(value_170))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_172 = _roots.keep(local_t2p_l11039_9a98a6e633_170)
                    value_173 = value_172
                _roots.operands[0].append(value_173)
                return value_173
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_0e66499fa6(state, local_t2p_l11173_5d3c11fe67_0, local_t2p_l11174_d1656c43ee_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_0e66499fa6"
    with state._heap.frame(state, (local_t2p_l11173_5d3c11fe67_0, local_t2p_l11174_d1656c43ee_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11173_5d3c11fe67_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.invoke()
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l11173_5d3c11fe67_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l11174_d1656c43ee_1.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_11 = value_9.invoke(value_10)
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4637a86a70 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_4637a86a70(state, local_t2p_l11175_8d69a409d8_0, local_t2p_l11176_b7273e441c_1, local_t2p_l11177_7ba04127aa_2, local_t2p_l11178_df3b6d75b1_3, local_t2p_l11179_12157e9c19_4, local_t2p_l11180_52cacbbb13_5, local_t2p_l11181_cc2a7215ea_6, local_t2p_l11182_a015e00c25_7, local_t2p_l11183_1be047e5dc_8, local_t2p_l11184_60e1c33cf0_9, local_t2p_l11185_4063e984dc_10, local_t2p_l11186_96c6b1b43c_11, local_t2p_l11187_2ddbd020fd_12, local_t2p_l11188_5101ae3b50_13, local_t2p_l11189_e1bbf56155_14) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_4637a86a70"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4637a86a70, unit_1724ceb56ad6, unit_4e0e3de72375, unit_5194114b9483, unit_58fc1b143dd3, unit_6035fb4eccae, unit_6ae9d39a37b1, unit_bc7c2d5d6e50, unit_c5355aa02fa6, unit_c5fed1039dd5, unit_e90ebee151f7, unit_e956c8cc423e, unit_ec3a391ded23
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4637a86a70:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_web.runtime.units.runtime_source import browser_media_c10fec1b50 as unit_4e0e3de72375
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source import browser_images_7984f087ec as unit_58fc1b143dd3
        from pcc_web.runtime.units.runtime_source import browser_inputs_fe08f3d5e5 as unit_6035fb4eccae
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_abort_3d53a5b540 as unit_bc7c2d5d6e50
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
        from pcc_web.runtime.units.runtime_source import browser_handlers_00d7e8a2c6 as unit_e956c8cc423e
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4637a86a70 = True
    with state._heap.frame(state, (local_t2p_l11175_8d69a409d8_0, local_t2p_l11176_b7273e441c_1, local_t2p_l11177_7ba04127aa_2, local_t2p_l11178_df3b6d75b1_3, local_t2p_l11179_12157e9c19_4, local_t2p_l11180_52cacbbb13_5, local_t2p_l11181_cc2a7215ea_6, local_t2p_l11182_a015e00c25_7, local_t2p_l11183_1be047e5dc_8, local_t2p_l11184_60e1c33cf0_9, local_t2p_l11185_4063e984dc_10, local_t2p_l11186_96c6b1b43c_11, local_t2p_l11187_2ddbd020fd_12, local_t2p_l11188_5101ae3b50_13, local_t2p_l11189_e1bbf56155_14,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l11187_2ddbd020fd_12.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.invoke()
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l11186_96c6b1b43c_11.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.invoke()
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l11185_4063e984dc_10.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b(state, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = None
                try:
                    value_27 = local_t2p_l11175_8d69a409d8_0.get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _stmt_stack[-1].append(value_29)
                    value_26 = value_29
                except PortableFault as value_30:
                    value_25 = value_30
                    value_26 = None
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                _stmt_stack[-1].append(value_31)
                if value_25 is not None:
                    raise value_25
                value_26._cell(6).value = _storage._store_722c8d56560652(value_26._cell(6).value, value_31)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l11190_759efc6a9b_31 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_33 = local_t2p_l11190_759efc6a9b_31
                            value_34 = local_t2p_l11189_e1bbf56155_14.get()
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            value_36 = len(value_35.cells)
                            value_37 = int(value_36) & ((1 << 64) - 1)
                            value_38 = float(value_37)
                            value_39 = value_33 < value_38
                            value_40 = value_39
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_40:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_41 = None
                                try:
                                    value_43 = local_t2p_l11189_e1bbf56155_14.get()
                                    _stmt_stack[-1].append(value_43)
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l11190_759efc6a9b_31
                                    value_46 = value_45
                                    if math.isnan(value_46):
                                        value_46 = 0
                                    elif math.isinf(value_46):
                                        value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                    else:
                                        value_46 = int(value_46)
                                    value_47 = int(value_46) & ((1 << 64) - 1)
                                    if value_47 < 0 or value_47 >= len(value_44.cells):
                                        raise PortableFault(1, None)
                                    value_48 = value_44.cells[value_47].get()
                                    _stmt_stack[-1].append(value_48)
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_42 = value_49
                                except PortableFault as value_50:
                                    value_41 = value_50
                                    value_42 = None
                                with _roots.heap.scope_context:
                                    try:
                                        value_51 = _Vector([], 0)
                                        local_t2p_l11191_2fa0bad42b_51 = _roots.bind(_Cell(value_51))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_53 = _roots.keep(local_t2p_l11191_2fa0bad42b_51)
                                    value_54 = value_53
                                if value_41 is not None:
                                    raise value_41
                                value_42._cell(3).value = value_54
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_55 = local_t2p_l11190_759efc6a9b_31
                                value_56 = value_55 + 1.0
                                local_t2p_l11190_759efc6a9b_31 = value_56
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
                value_57 = local_t2p_l11182_a015e00c25_7.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsBrow_343abe02d4(state, value_58)
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l11180_52cacbbb13_5.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocusRe_cf01e48816(state, value_61)
            except (_Return, _Thrown) as _stmt_error:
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
                value_63 = local_t2p_l11179_12157e9c19_4.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_e956c8cc423e.fn_t2p_rt_browser_handlers_ts_jsBrowserHand_03507f5611(state, value_64)
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l11178_df3b6d75b1_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_6035fb4eccae.fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_6040b962a5(state, value_67)
            except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l11176_b7273e441c_1.get()
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImages_9baaf076e7(state, value_71)
            except (_Return, _Thrown) as _stmt_error:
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
                value_73 = local_t2p_l11183_1be047e5dc_8.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_jsBrowserPortsRe_13253882a4(state, value_74)
            except (_Return, _Thrown) as _stmt_error:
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
                value_76 = local_t2p_l11184_60e1c33cf0_9.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_jsBrowserStylesR_d95ef3a9b3(state, value_77)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l11192_edf545c8b9_78 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_80 = local_t2p_l11192_edf545c8b9_78
                            value_81 = local_t2p_l11188_5101ae3b50_13.get()
                            if value_81 is None:
                                raise PortableFault(1, None)
                            value_82 = value_81.get()
                            value_83 = len(value_82.cells)
                            value_84 = int(value_83) & ((1 << 64) - 1)
                            value_85 = float(value_84)
                            value_86 = value_80 < value_85
                            value_87 = value_86
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_87:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_88 = local_t2p_l11188_5101ae3b50_13.get()
                                _stmt_stack[-1].append(value_88)
                                if value_88 is None:
                                    raise PortableFault(1, None)
                                value_89 = value_88.get()
                                _stmt_stack[-1].append(value_89)
                                value_90 = local_t2p_l11192_edf545c8b9_78
                                value_91 = value_90
                                if math.isnan(value_91):
                                    value_91 = 0
                                elif math.isinf(value_91):
                                    value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                else:
                                    value_91 = int(value_91)
                                value_92 = int(value_91) & ((1 << 64) - 1)
                                if value_92 < 0 or value_92 >= len(value_89.cells):
                                    raise PortableFault(1, None)
                                value_93 = value_89.cells[value_92].get()
                                _stmt_stack[-1].append(value_93)
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_4e0e3de72375.fn_t2p_rt_browser_media_ts_jsBrowserMediaRe_bdb79ba1fb(state, value_94)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_96 = local_t2p_l11192_edf545c8b9_78
                                value_97 = value_96 + 1.0
                                local_t2p_l11192_edf545c8b9_78 = value_97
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
                value_98 = local_t2p_l11181_cc2a7215ea_6.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_bc7c2d5d6e50.fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b(state, value_99)
            except (_Return, _Thrown) as _stmt_error:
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
                value_101 = local_t2p_l11177_7ba04127aa_2.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad(state, value_102)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_dd560c596e = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_dd560c596e(state, local_t2p_l11247_d80a1fc36a_0, local_t2p_l11248_e20fff5caa_1, local_t2p_l11249_bc80ec4f6b_2, local_t2p_l11250_2b167ee5e0_3, local_t2p_l11251_034eb6382c_4):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_dd560c596e"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_dd560c596e, unit_557cc4ea44b0, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_dd560c596e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_dd560c596e = True
    with state._heap.frame(state, (local_t2p_l11247_d80a1fc36a_0, local_t2p_l11248_e20fff5caa_1, local_t2p_l11249_bc80ec4f6b_2, local_t2p_l11250_2b167ee5e0_3, local_t2p_l11251_034eb6382c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l11252_b742e9b8f3_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l11252_b742e9b8f3_6)
                    value_9 = value_8
                local_t2p_l11253_696b91baf1_9 = value_9
                _roots.scopes[-1].append(local_t2p_l11253_696b91baf1_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l11250_2b167ee5e0_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                value_13 = value_12 == 7
                if value_13:
                    value_15 = local_t2p_l11248_e20fff5caa_1.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = local_t2p_l11250_2b167ee5e0_3.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16.tag != 7:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l11253_696b91baf1_9
                    if not isinstance(value_15, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_15.check(state._heap, value_17, 1, "t2p: invalid weak-table handle")
                    value_19 = _roots.keep(value_15.entries.get(id(value_17)))
                    if value_19 is None:
                        value_20 = value_18
                    else:
                        value_20 = value_19[1]
                    value_21 = _roots.keep(value_20)
                    value_14 = value_21
                else:
                    value_22 = local_t2p_l11253_696b91baf1_9
                    value_14 = value_22
                local_t2p_l11254_93d805b7cc_22 = value_14
                _roots.scopes[-1].append(local_t2p_l11254_93d805b7cc_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l11254_93d805b7cc_22
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = len(value_25.cells)
                value_27 = int(value_26) & ((1 << 64) - 1)
                value_28 = float(value_27)
                value_29 = value_28 == 0.0
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        _roots.operands[0].append(value_31)
                        return value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l11254_93d805b7cc_22
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = 0.0
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_36 = value_33.cells[value_35].get()
                local_t2p_l11255_f7e51760dc_36 = value_36
                _roots.scopes[-1].append(local_t2p_l11255_f7e51760dc_36)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_38 = local_t2p_l11255_f7e51760dc_36
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                local_t2p_l11256_e2021c914b_40 = value_40
                _roots.scopes[-1].append(local_t2p_l11256_e2021c914b_40)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l11249_bc80ec4f6b_2.get()
                value_43 = value_42 == "type"
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l11256_e2021c914b_40
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_47)
                        _stmt_stack[-1].append(value_48)
                        _roots.operands[0].append(value_48)
                        return value_48
                    except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l11249_bc80ec4f6b_2.get()
                value_50 = value_49 == "target"
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l11247_d80a1fc36a_0.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l11256_e2021c914b_40
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_52, value_56)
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
                value_58 = local_t2p_l11249_bc80ec4f6b_2.get()
                value_59 = value_58 == "addedNodes"
                if value_59:
                    try:
                        value_60 = local_t2p_l11255_f7e51760dc_36
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                        value_63 = _storage._copy_722c8d56560652(value_62, False)
                        _roots.operands[0].append(value_63)
                        return value_63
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
                value_64 = local_t2p_l11249_bc80ec4f6b_2.get()
                value_65 = value_64 == "removedNodes"
                if value_65:
                    try:
                        value_66 = local_t2p_l11255_f7e51760dc_36
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66.get()
                        value_68 = (value_67._fields[2].get() if value_67._addressed & (1 << 2) else value_67._fields[2])
                        value_69 = _storage._copy_722c8d56560652(value_68, False)
                        _roots.operands[0].append(value_69)
                        return value_69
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
                value_70 = local_t2p_l11249_bc80ec4f6b_2.get()
                value_71 = value_70 == "previousSibling"
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l11247_d80a1fc36a_0.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l11256_e2021c914b_40
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = (value_75._fields[6].get() if value_75._addressed & (1 << 6) else value_75._fields[6])
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_73, value_77)
                        _stmt_stack[-1].append(value_78)
                        _roots.operands[0].append(value_78)
                        return value_78
                    except (_Return, _Thrown) as _stmt_error:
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
                value_79 = local_t2p_l11249_bc80ec4f6b_2.get()
                value_80 = value_79 == "nextSibling"
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l11247_d80a1fc36a_0.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l11256_e2021c914b_40
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = (value_84._fields[7].get() if value_84._addressed & (1 << 7) else value_84._fields[7])
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_82, value_86)
                        _stmt_stack[-1].append(value_87)
                        _roots.operands[0].append(value_87)
                        return value_87
                    except (_Return, _Thrown) as _stmt_error:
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
                value_88 = local_t2p_l11249_bc80ec4f6b_2.get()
                value_89 = value_88 == "attributeName"
                value_90 = value_89
                if value_89:
                    value_91 = local_t2p_l11256_e2021c914b_40
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91.get()
                    _stmt_stack[-1].append(value_92)
                    value_93 = (value_92._fields[1].get() if value_92._addressed & (1 << 1) else value_92._fields[1])
                    value_94 = value_93 == "attributes"
                    value_90 = value_94
                if value_90:
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l11256_e2021c914b_40
                        if value_95 is None:
                            raise PortableFault(1, None)
                        value_96 = value_95.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = (value_96._fields[2].get() if value_96._addressed & (1 << 2) else value_96._fields[2])
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_98)
                        _stmt_stack[-1].append(value_99)
                        _roots.operands[0].append(value_99)
                        return value_99
                    except (_Return, _Thrown) as _stmt_error:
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
                value_100 = local_t2p_l11249_bc80ec4f6b_2.get()
                value_101 = value_100 == "oldValue"
                if value_101:
                    try:
                        value_102 = local_t2p_l11255_f7e51760dc_36
                        if value_102 is None:
                            raise PortableFault(1, None)
                        value_103 = value_102.get()
                        value_104 = (value_103._fields[3].get() if value_103._addressed & (1 << 3) else value_103._fields[3])
                        value_105 = _storage._copy_722c8d56560652(value_104, False)
                        _roots.operands[0].append(value_105)
                        return value_105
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
                value_106 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                _stmt_stack[-1].append(value_106)
                _roots.operands[0].append(value_106)
                return value_106
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ccbaa61194 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_ccbaa61194(state, local_t2p_l11289_014e0ef734_0, local_t2p_l11290_2348a1205f_1, local_t2p_l11291_ef75367132_2, local_t2p_l11292_4d329fb47f_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_ccbaa61194"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ccbaa61194, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_c5fed1039dd5, unit_e4b3e2c7752e
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ccbaa61194:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_namespace_379bd08760 as unit_e4b3e2c7752e
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ccbaa61194 = True
    with state._heap.frame(state, (local_t2p_l11289_014e0ef734_0, local_t2p_l11290_2348a1205f_1, local_t2p_l11291_ef75367132_2, local_t2p_l11292_4d329fb47f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l11291_ef75367132_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 != 7
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l11290_2348a1205f_1.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = local_t2p_l11291_ef75367132_2.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10.tag != 7:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _stmt_stack[-1].append(value_11)
                    if not isinstance(value_9, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
                    value_12 = _roots.keep(value_9.entries.get(id(value_11)))
                    if value_12 is None:
                        value_13 = False
                    else:
                        value_13 = value_12[1]
                    value_14 = _roots.keep(value_13)
                    value_15 = not (value_14)
                    value_8 = value_15
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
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
                value_18 = local_t2p_l11292_4d329fb47f_3.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = len(value_19.cells)
                value_21 = int(value_20) & ((1 << 64) - 1)
                value_22 = float(value_21)
                value_23 = value_22 < 2.0
                if value_23:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_24 = local_t2p_l11292_4d329fb47f_3.get()
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                value_26 = len(value_25.cells)
                                value_27 = int(value_26) & ((1 << 64) - 1)
                                value_28 = float(value_27)
                                local_t2p_l11293_f8060cc944_28 = value_28
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = local_t2p_l11293_f8060cc944_28
                            value_31 = value_30 == 0.0
                            if value_31:
                                value_32 = "0"
                            else:
                                value_33 = local_t2p_l11293_f8060cc944_28
                                value_34 = _roots.keep(_t2p_float_text(value_33, 64, "Decimal"))
                                value_32 = value_34
                            value_35 = _roots.keep(value_32)
                        value_36 = "Failed to execute 'parseFromString' on 'DOMParser': 2 arguments required, but only " + value_35
                        value_37 = value_36 + " present."
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_38)
                        _stmt_stack[-1].append(value_39)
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
                value_40 = local_t2p_l11292_4d329fb47f_3.get()
                _stmt_stack[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = 0.0
                if math.isnan(value_42):
                    value_42 = 0
                elif math.isinf(value_42):
                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                else:
                    value_42 = int(value_42)
                value_43 = int(value_42) & ((1 << 64) - 1)
                if value_43 < 0 or value_43 >= len(value_41.cells):
                    raise PortableFault(1, None)
                value_44 = value_41.cells[value_43].get()
                _stmt_stack[-1].append(value_44)
                value_45 = _storage._copy_722c8d56560652(value_44, False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_46)
                local_t2p_l11294_34a05e1223_47 = value_47
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l11292_4d329fb47f_3.get()
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = 1.0
                if math.isnan(value_51):
                    value_51 = 0
                elif math.isinf(value_51):
                    value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                else:
                    value_51 = int(value_51)
                value_52 = int(value_51) & ((1 << 64) - 1)
                if value_52 < 0 or value_52 >= len(value_50.cells):
                    raise PortableFault(1, None)
                value_53 = value_50.cells[value_52].get()
                _stmt_stack[-1].append(value_53)
                value_54 = _storage._copy_722c8d56560652(value_53, False)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_55)
                local_t2p_l11295_ce006c1563_56 = value_56
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l11295_ce006c1563_56
                value_59 = value_58 != "image/svg+xml"
                if value_59:
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l11295_ce006c1563_56
                        value_61 = "t2p: DOMParser needs its selected document type: " + value_60
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_62)
                        _stmt_stack[-1].append(value_63)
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
                value_64 = local_t2p_l11289_014e0ef734_0.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserXmlDocume_dd6b626e42(state, value_65)
                _stmt_stack[-1].append(value_66)
                local_t2p_l11296_7e618e5fb6_66 = value_66
                _roots.scopes[-1].append(local_t2p_l11296_7e618e5fb6_66)
            except (_Return, _Thrown) as _stmt_error:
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
                value_68 = local_t2p_l11296_7e618e5fb6_66
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l11294_34a05e1223_47
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_e4b3e2c7752e.fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0(state, value_71, value_73)
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = local_t2p_l11296_7e618e5fb6_66
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(0.0)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_76, value_77)
                _stmt_stack[-1].append(value_78)
                _roots.operands[0].append(value_78)
                return value_78
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_7734096c46 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_7734096c46(state, local_t2p_l11397_6b9f7a7766_0, local_t2p_l11398_6ea7255893_1, local_t2p_l11399_c36aecb04f_2, local_t2p_l11400_46c2c1a639_3, local_t2p_l11401_97f7182935_4, local_t2p_l11402_417363da26_5, local_t2p_l11403_3d1182043a_6):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_7734096c46"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_7734096c46, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_7734096c46:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_7734096c46 = True
    with state._heap.frame(state, (local_t2p_l11397_6b9f7a7766_0, local_t2p_l11398_6ea7255893_1, local_t2p_l11399_c36aecb04f_2, local_t2p_l11400_46c2c1a639_3, local_t2p_l11401_97f7182935_4, local_t2p_l11402_417363da26_5, local_t2p_l11403_3d1182043a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11397_6b9f7a7766_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l11402_417363da26_5.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("Element")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_9, value_12, value_13)
                local_t2p_l11404_3a768356ce_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l11405_de34cb2591_15 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l11406_323ae2ae51_16 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l11407_f60798182a_17 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_19 = local_t2p_l11403_3d1182043a_6.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_23 >= 2.0
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l11400_46c2c1a639_3.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l11403_3d1182043a_6.get()
                        _stmt_stack[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = 0.0
                        if math.isnan(value_28):
                            value_28 = 0
                        elif math.isinf(value_28):
                            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                        else:
                            value_28 = int(value_28)
                        value_29 = int(value_28) & ((1 << 64) - 1)
                        if value_29 < 0 or value_29 >= len(value_27.cells):
                            raise PortableFault(1, None)
                        value_30 = value_27.cells[value_29].get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_32 = value_25.invoke(value_31)
                        local_t2p_l11405_de34cb2591_15 = value_32
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_33 = local_t2p_l11400_46c2c1a639_3.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l11403_3d1182043a_6.get()
                        _stmt_stack[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = 1.0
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
                        _stmt_stack[-1].append(value_38)
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_40 = value_33.invoke(value_39)
                        local_t2p_l11406_323ae2ae51_16 = value_40
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l11407_f60798182a_17 = 3.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_41 = local_t2p_l11403_3d1182043a_6.get()
                        _stmt_stack[-1].append(value_41)
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = len(value_42.cells)
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        value_45 = float(value_44)
                        value_46 = value_45 == 1.0
                        value_47 = value_46
                        if value_46:
                            value_48 = local_t2p_l11403_3d1182043a_6.get()
                            _stmt_stack[-1].append(value_48)
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = 0.0
                            if math.isnan(value_50):
                                value_50 = 0
                            elif math.isinf(value_50):
                                value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                            else:
                                value_50 = int(value_50)
                            value_51 = int(value_50) & ((1 << 64) - 1)
                            if value_51 < 0 or value_51 >= len(value_49.cells):
                                raise PortableFault(1, None)
                            value_52 = value_49.cells[value_51].get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = _storage._read_tag_722c8d56560652(value_52, _roots.operands[-1])
                            value_54 = value_53 != 0
                            value_47 = value_54
                        value_55 = value_47
                        if value_47:
                            value_56 = local_t2p_l11403_3d1182043a_6.get()
                            _stmt_stack[-1].append(value_56)
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = 0.0
                            if math.isnan(value_58):
                                value_58 = 0
                            elif math.isinf(value_58):
                                value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                            else:
                                value_58 = int(value_58)
                            value_59 = int(value_58) & ((1 << 64) - 1)
                            if value_59 < 0 or value_59 >= len(value_57.cells):
                                raise PortableFault(1, None)
                            value_60 = value_57.cells[value_59].get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = _storage._read_tag_722c8d56560652(value_60, _roots.operands[-1])
                            value_62 = value_61 != 1
                            value_55 = value_62
                        if value_55:
                            with _roots.heap.scope_context:
                                try:
                                    value_63 = local_t2p_l11403_3d1182043a_6.get()
                                    if value_63 is None:
                                        raise PortableFault(1, None)
                                    value_64 = value_63.get()
                                    value_65 = 0.0
                                    if math.isnan(value_65):
                                        value_65 = 0
                                    elif math.isinf(value_65):
                                        value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                                    else:
                                        value_65 = int(value_65)
                                    value_66 = int(value_65) & ((1 << 64) - 1)
                                    if value_66 < 0 or value_66 >= len(value_64.cells):
                                        raise PortableFault(1, None)
                                    value_67 = value_64.cells[value_66].get()
                                    value_68 = _storage._copy_722c8d56560652(value_67, False)
                                    local_t2p_l11408_98f52de291_68 = value_68
                                    _roots.scopes[-1].append(local_t2p_l11408_98f52de291_68)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_70 = local_t2p_l11408_98f52de291_68
                                    value_71 = _storage._read_tag_722c8d56560652(value_70, _roots.operands[-1])
                                    value_72 = value_71 != 7
                                    if value_72:
                                        def value_73():
                                            nonlocal local_t2p_l11404_3a768356ce_14, local_t2p_l11405_de34cb2591_15, local_t2p_l11406_323ae2ae51_16, local_t2p_l11407_f60798182a_17
                                            _stmt_stack.append([])
                                            try:
                                                value_74 = _Cell("Element")
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = local_t2p_l11401_97f7182935_4.get()
                                                value_76 = _Cell(value_75)
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_74, value_76)
                                                value_78 = value_77 + "Expected a dictionary."
                                                value_79 = _Cell(value_78)
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_79)
                                                _stmt_stack[-1].append(value_80)
                                                _roots.operands[0].append(value_80)
                                                return (value_80,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_73()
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
                                    value_81 = local_t2p_l11408_98f52de291_68
                                    value_82 = _storage._copy_722c8d56560652(value_81, False)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell("behavior")
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, value_84)
                                    _stmt_stack[-1].append(value_85)
                                    local_t2p_l11409_d6b7edb2e0_85 = _roots.bind(_Cell(value_85))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_87 = local_t2p_l11409_d6b7edb2e0_85.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _storage._read_tag_722c8d56560652(value_87, _roots.operands[-1])
                                    value_89 = value_88 != 0
                                    if value_89:
                                        def value_90():
                                            nonlocal local_t2p_l11404_3a768356ce_14, local_t2p_l11405_de34cb2591_15, local_t2p_l11406_323ae2ae51_16, local_t2p_l11407_f60798182a_17
                                            _stmt_stack.append([])
                                            try:
                                                value_91 = local_t2p_l11409_d6b7edb2e0_85.get()
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = _storage._copy_722c8d56560652(value_91, False)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = _Cell(value_92)
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = _Cell("Element")
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = local_t2p_l11401_97f7182935_4.get()
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_94, value_96)
                                                value_98 = _Cell(value_97)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_93, value_98)
                                                local_t2p_l11410_8d42576503_99 = value_99
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_101 = local_t2p_l11410_8d42576503_99
                                                value_102 = value_101 == "smooth"
                                                if value_102:
                                                    with _roots.heap.statement_context:
                                                        value_103 = _Cell("t2p: smooth scrolling requires a native animation timeline")
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        _roots.operands[0].append(value_104)
                                                        return (value_104,)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_105 = local_t2p_l11410_8d42576503_99
                                                value_106 = value_105 != "auto"
                                                value_107 = value_106
                                                if value_106:
                                                    value_108 = local_t2p_l11410_8d42576503_99
                                                    value_109 = value_108 != "instant"
                                                    value_107 = value_109
                                                if value_107:
                                                    with _roots.heap.statement_context:
                                                        value_110 = _Cell("Invalid ScrollBehavior")
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        _roots.operands[0].append(value_111)
                                                        return (value_111,)
                                                else:
                                                    pass
                                        _forwarded = value_90()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_112 = local_t2p_l11408_98f52de291_68
                                    value_113 = _storage._copy_722c8d56560652(value_112, False)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell("left")
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, value_115)
                                    _stmt_stack[-1].append(value_116)
                                    local_t2p_l11411_8f225752a6_116 = _roots.bind(_Cell(value_116))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_118 = local_t2p_l11411_8f225752a6_116.get()
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _storage._read_tag_722c8d56560652(value_118, _roots.operands[-1])
                                    value_120 = value_119 != 0
                                    if value_120:
                                        def value_121():
                                            nonlocal local_t2p_l11404_3a768356ce_14, local_t2p_l11405_de34cb2591_15, local_t2p_l11406_323ae2ae51_16, local_t2p_l11407_f60798182a_17
                                            _stmt_stack.append([])
                                            try:
                                                value_122 = local_t2p_l11400_46c2c1a639_3.get()
                                                _stmt_stack[-1].append(value_122)
                                                value_123 = local_t2p_l11411_8f225752a6_116.get()
                                                _stmt_stack[-1].append(value_123)
                                                value_124 = _storage._copy_722c8d56560652(value_123, False)
                                                _stmt_stack[-1].append(value_124)
                                                if value_122 is None:
                                                    raise PortableFault(1, None)
                                                value_125 = value_122.invoke(value_124)
                                                local_t2p_l11405_de34cb2591_15 = value_125
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                local_t2p_l11407_f60798182a_17 = 1.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_121()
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
                                    value_126 = local_t2p_l11408_98f52de291_68
                                    value_127 = _storage._copy_722c8d56560652(value_126, False)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell("top")
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_128, value_129)
                                    _stmt_stack[-1].append(value_130)
                                    local_t2p_l11412_7869846321_130 = _roots.bind(_Cell(value_130))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_132 = local_t2p_l11412_7869846321_130.get()
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _storage._read_tag_722c8d56560652(value_132, _roots.operands[-1])
                                    value_134 = value_133 != 0
                                    if value_134:
                                        def value_135():
                                            nonlocal local_t2p_l11404_3a768356ce_14, local_t2p_l11405_de34cb2591_15, local_t2p_l11406_323ae2ae51_16, local_t2p_l11407_f60798182a_17
                                            _stmt_stack.append([])
                                            try:
                                                value_136 = local_t2p_l11400_46c2c1a639_3.get()
                                                _stmt_stack[-1].append(value_136)
                                                value_137 = local_t2p_l11412_7869846321_130.get()
                                                _stmt_stack[-1].append(value_137)
                                                value_138 = _storage._copy_722c8d56560652(value_137, False)
                                                _stmt_stack[-1].append(value_138)
                                                if value_136 is None:
                                                    raise PortableFault(1, None)
                                                value_139 = value_136.invoke(value_138)
                                                local_t2p_l11406_323ae2ae51_16 = value_139
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_140 = local_t2p_l11407_f60798182a_17
                                                value_141 = value_140 + 2.0
                                                local_t2p_l11407_f60798182a_17 = value_141
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_135()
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
            _stmt_stack.append([])
            try:
                value_142 = local_t2p_l11407_f60798182a_17
                value_143 = value_142 != 0.0
                if value_143:
                    _stmt_stack.append([])
                    try:
                        value_144 = local_t2p_l11401_97f7182935_4.get()
                        value_145 = value_144 == "scrollBy"
                        if value_145:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_146 = local_t2p_l11398_6ea7255893_1.get()
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = local_t2p_l11404_3a768356ce_14
                                    if value_146 is None:
                                        raise PortableFault(1, None)
                                    value_148 = value_146.invoke(value_147, 0.0, 0.0, 0.0, True)
                                    _stmt_stack[-1].append(value_148)
                                    local_t2p_l11413_ddd052e3c6_148 = value_148
                                    _roots.scopes[-1].append(local_t2p_l11413_ddd052e3c6_148)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_150 = local_t2p_l11405_de34cb2591_15
                                    value_151 = local_t2p_l11413_ddd052e3c6_148
                                    if value_151 is None:
                                        raise PortableFault(1, None)
                                    value_152 = value_151.get()
                                    value_153 = 0.0
                                    if math.isnan(value_153):
                                        value_153 = 0
                                    elif math.isinf(value_153):
                                        value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                                    else:
                                        value_153 = int(value_153)
                                    value_154 = int(value_153) & ((1 << 64) - 1)
                                    if value_154 < 0 or value_154 >= len(value_152.cells):
                                        raise PortableFault(1, None)
                                    value_155 = value_152.cells[value_154].get()
                                    value_156 = value_150 + value_155
                                    local_t2p_l11405_de34cb2591_15 = value_156
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_157 = local_t2p_l11406_323ae2ae51_16
                                    value_158 = local_t2p_l11413_ddd052e3c6_148
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158.get()
                                    value_160 = 1.0
                                    if math.isnan(value_160):
                                        value_160 = 0
                                    elif math.isinf(value_160):
                                        value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                                    else:
                                        value_160 = int(value_160)
                                    value_161 = int(value_160) & ((1 << 64) - 1)
                                    if value_161 < 0 or value_161 >= len(value_159.cells):
                                        raise PortableFault(1, None)
                                    value_162 = value_159.cells[value_161].get()
                                    value_163 = value_157 + value_162
                                    local_t2p_l11406_323ae2ae51_16 = value_163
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
                        value_164 = local_t2p_l11399_c36aecb04f_2.get()
                        _stmt_stack[-1].append(value_164)
                        value_165 = local_t2p_l11404_3a768356ce_14
                        value_166 = local_t2p_l11407_f60798182a_17
                        value_167 = local_t2p_l11405_de34cb2591_15
                        value_168 = local_t2p_l11406_323ae2ae51_16
                        if value_164 is None:
                            raise PortableFault(1, None)
                        value_169 = value_164.invoke(value_165, value_166, value_167, value_168)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_170 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_170)
                _roots.operands[0].append(value_170)
                return value_170
            except (_Return, _Thrown) as _stmt_error:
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
