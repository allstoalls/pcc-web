# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_resizeO_51b2d9e874 = False
def fn_t2p_rt_browser_document_owner_ts_resizeO_51b2d9e874(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_resizeO_51b2d9e874"
    global _linked_fn_t2p_rt_browser_document_owner_ts_resizeO_51b2d9e874, unit_01f1acaed127, unit_09f79c5009ca, unit_1b146fe98089, unit_2df50d0e8abb, unit_3e8550d7330a, unit_4736b2670bbc, unit_5573b240bfc1, unit_557cc4ea44b0, unit_7c4329879645, unit_d79bc5f7d0bd, unit_e5b6bd546569, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_resizeO_51b2d9e874:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_f as unit_01f1acaed127
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_1 as unit_2df50d0e8abb
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_3 as unit_4736b2670bbc
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_4 as unit_5573b240bfc1
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_6 as unit_7c4329879645
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_b as unit_e5b6bd546569
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_resizeO_51b2d9e874 = True
    with state._heap.frame(state, (local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l94_457d2acd90_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("ResizeObserver")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_4, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l96_15cb31a92e_7 = value_7
                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l94_457d2acd90_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("ResizeObserver")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_10, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l97_710aa6b62f_13 = value_13
                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_13)
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l98_fb80d8a83a_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l98_fb80d8a83a_15)
                    value_18 = value_17
                local_t2p_l99_92f082e013_18 = value_18
                _roots.scopes[-1].append(local_t2p_l99_92f082e013_18)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l100_b145b592de_20 = value_20
                _roots.scopes[-1].append(local_t2p_l100_b145b592de_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l100_b145b592de_20
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0):
                    def invoke(argument1):
                        return unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_79a539e5b9(state, capture0, _Cell(argument1))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        return value_24(value_26)
                    return _Function(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_79a539e5b9, invoke, clone, state._function_code(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_79a539e5b9), (state, capture0,))
                value_27 = _roots.keep(value_24(value_23))
                local_t2p_l101_11840e347f_27 = value_27
                _roots.scopes[-1].append(local_t2p_l101_11840e347f_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l99_92f082e013_18
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0):
                    def invoke(argument1):
                        return unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_308f575125(state, capture0, _Cell(argument1))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_308f575125, invoke, clone, state._function_code(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_308f575125), (state, capture0,))
                value_34 = _roots.keep(value_31(value_30))
                local_t2p_l102_cfdbf1cea5_34 = value_34
                _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_34)
            except (_Return, _Thrown) as _stmt_error:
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
                        return unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1a001a8747(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_36()
                    return _Function(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1a001a8747, invoke, clone, state._function_code(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1a001a8747), (state, ))
                value_37 = _roots.keep(value_36())
                local_t2p_l103_c6600a5705_37 = value_37
                _roots.scopes[-1].append(local_t2p_l103_c6600a5705_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l94_457d2acd90_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c1fc19cc7(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        return value_41(value_43)
                    return _Function(fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c1fc19cc7, invoke, clone, state._function_code(fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c1fc19cc7), (state, capture0,))
                value_44 = _roots.keep(value_41(value_40))
                local_t2p_l104_7e36effbcb_44 = value_44
                _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_44)
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l96_15cb31a92e_7
                value_47 = value_46.tag
                value_48 = value_47 == 7
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = None
                        try:
                            value_51 = local_t2p_l96_15cb31a92e_7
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
                        value_55 = _Cell("ResizeObserver")
                        _stmt_stack[-1].append(value_55)
                        def value_56():
                            def invoke(argument0, argument1):
                                return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_618771e491(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_56()
                            return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_618771e491, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_618771e491), (state, ))
                        value_57 = _roots.keep(value_56())
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l100_b145b592de_20
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        def value_61(capture0):
                            def invoke(argument1, argument2):
                                return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_62 = capture0.get()
                                value_63 = _Cell(value_62)
                                return value_61(value_63)
                            return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881), (state, capture0,))
                        value_64 = _roots.keep(value_61(value_60))
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("ResizeObserver")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_eb6345e9da(state, value_66)
                        _stmt_stack[-1].append(value_67)
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = (value_68._fields[2].get() if value_68._addressed & (1 << 2) else value_68._fields[2])
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_55, value_58, value_65, value_70])
                        _stmt_stack[-1].append(value_71)
                        if value_49 is not None:
                            raise value_49
                        value_50._cell(5).value = _storage._store_1ace6f09ebc9cd(value_50._cell(5).value, value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_72 = local_t2p_l97_710aa6b62f_13
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("ResizeObserver.prototype")
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("observe")
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("value")
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l99_92f082e013_18
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l101_11840e347f_27
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l102_cfdbf1cea5_34
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l103_c6600a5705_37
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l104_7e36effbcb_44
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                def value_87(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fbb38d417(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_88 = capture0.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture1.get()
                        value_91 = value_90.clone() if value_90 is not None else None
                        value_92 = _Cell(value_91)
                        value_93 = capture2.get()
                        value_94 = value_93.clone() if value_93 is not None else None
                        value_95 = _Cell(value_94)
                        value_96 = capture3.get()
                        value_97 = value_96.clone() if value_96 is not None else None
                        value_98 = _Cell(value_97)
                        value_99 = capture4.get()
                        value_100 = value_99.clone() if value_99 is not None else None
                        value_101 = _Cell(value_100)
                        return value_87(value_89, value_92, value_95, value_98, value_101)
                    return _Function(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fbb38d417, invoke, clone, state._function_code(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fbb38d417), (state, capture0, capture1, capture2, capture3, capture4,))
                value_102 = _roots.keep(value_87(value_78, value_80, value_82, value_84, value_86))
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_73, value_74, value_75, value_76, value_103)
                _stmt_stack[-1].append(value_104)
            except (_Return, _Thrown) as _stmt_error:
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
                value_105 = local_t2p_l97_710aa6b62f_13
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("ResizeObserver.prototype")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("unobserve")
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("value")
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l101_11840e347f_27
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l102_cfdbf1cea5_34
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l103_c6600a5705_37
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l104_7e36effbcb_44
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                def value_118(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfc8f07517(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_119 = capture0.get()
                        value_120 = value_119.clone() if value_119 is not None else None
                        value_121 = _Cell(value_120)
                        value_122 = capture1.get()
                        value_123 = value_122.clone() if value_122 is not None else None
                        value_124 = _Cell(value_123)
                        value_125 = capture2.get()
                        value_126 = value_125.clone() if value_125 is not None else None
                        value_127 = _Cell(value_126)
                        value_128 = capture3.get()
                        value_129 = value_128.clone() if value_128 is not None else None
                        value_130 = _Cell(value_129)
                        return value_118(value_121, value_124, value_127, value_130)
                    return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfc8f07517, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cfc8f07517), (state, capture0, capture1, capture2, capture3,))
                value_131 = _roots.keep(value_118(value_111, value_113, value_115, value_117))
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_106, value_107, value_108, value_109, value_132)
                _stmt_stack[-1].append(value_133)
            except (_Return, _Thrown) as _stmt_error:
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
                value_134 = local_t2p_l97_710aa6b62f_13
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("ResizeObserver.prototype")
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell("disconnect")
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell("value")
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l101_11840e347f_27
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = local_t2p_l102_cfdbf1cea5_34
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                def value_143(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_acfcaaf5ed(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_144 = capture0.get()
                        value_145 = value_144.clone() if value_144 is not None else None
                        value_146 = _Cell(value_145)
                        value_147 = capture1.get()
                        value_148 = value_147.clone() if value_147 is not None else None
                        value_149 = _Cell(value_148)
                        return value_143(value_146, value_149)
                    return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_acfcaaf5ed, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_acfcaaf5ed), (state, capture0, capture1,))
                value_150 = _roots.keep(value_143(value_140, value_142))
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_135, value_136, value_137, value_138, value_151)
                _stmt_stack[-1].append(value_152)
            except (_Return, _Thrown) as _stmt_error:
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
                value_153 = local_t2p_l94_457d2acd90_0.get()
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = local_t2p_l95_83189293b8_1.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_resizeE_e7a01e4d2d(state, value_154, value_156)
                _stmt_stack[-1].append(value_157)
                local_t2p_l105_94afa48e74_157 = value_157
                _roots.scopes[-1].append(local_t2p_l105_94afa48e74_157)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_159 = local_t2p_l99_92f082e013_18
                        value_160 = local_t2p_l105_94afa48e74_157
                        value_161 = local_t2p_l99_92f082e013_18
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        def value_163(capture0):
                            def invoke():
                                return unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b868219490(state, capture0)
                            def clone():
                                value_164 = capture0.get()
                                value_165 = _Cell(value_164)
                                return value_163(value_165)
                            return _Function(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b868219490, invoke, clone, state._function_code(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b868219490), (state, capture0,))
                        value_166 = _roots.keep(value_163(value_162))
                        value_167 = _roots.keep(unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_JsBrows_ce4248e57e(value_159, value_160, value_166))
                        local_t2p_l106_ce297db04e_167 = _roots.bind(_Cell(value_167))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_169 = _roots.keep(local_t2p_l106_ce297db04e_167)
                    value_170 = value_169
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

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_8750a37f8c(state, local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1, local_t2p_l279_6d31a1df08_2, local_t2p_l280_ccb2842d97_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_8750a37f8c"
    with state._heap.frame(state, (local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1, local_t2p_l279_6d31a1df08_2, local_t2p_l280_ccb2842d97_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l278_ed361bf816_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l277_0aa4415d08_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l279_6d31a1df08_2.get()
                _stmt_stack[-1].append(value_7)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_8 = value_6.invoke(value_7)
                _stmt_stack[-1].append(value_8)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_9 = value_5.invoke(value_8)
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c1fc19cc7 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c1fc19cc7(state, local_t2p_l350_8dda48208b_0, local_t2p_l351_b2d5fd1391_1, local_t2p_l352_a99d0414e6_2) -> float:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c1fc19cc7"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c1fc19cc7, unit_232313f05355, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c1fc19cc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c1fc19cc7 = True
    with state._heap.frame(state, (local_t2p_l350_8dda48208b_0, local_t2p_l351_b2d5fd1391_1, local_t2p_l352_a99d0414e6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("ResizeObserver")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l351_b2d5fd1391_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_4, value_6)
                local_t2p_l353_e7ab0aad91_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l352_a99d0414e6_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(1.0)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l353_e7ab0aad91_7
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_10, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l352_a99d0414e6_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l354_3cc7795cc5_18 = value_18
                _roots.scopes[-1].append(local_t2p_l354_3cc7795cc5_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l354_3cc7795cc5_18
                value_21 = value_20.tag
                value_22 = value_21 != 7
                value_23 = value_22
                if not value_22:
                    value_24 = local_t2p_l354_3cc7795cc5_18
                    if value_24.tag != 7:
                        raise PortableFault(1, None)
                    value_25 = value_24._read(0)
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
                    _stmt_stack[-1].append(value_27)
                    value_28 = _storage._read_tag_1ace6f09ebc9cd(value_27, _roots.operands[-1])
                    value_29 = value_28 != 37
                    value_23 = value_29
                value_30 = value_23
                if not value_23:
                    value_31 = local_t2p_l350_8dda48208b_0.get()
                    _stmt_stack[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l350_8dda48208b_0.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l354_3cc7795cc5_18
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell("Node")
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_36, value_38, value_39)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_34, value_41)
                    _stmt_stack[-1].append(value_42)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                    value_45 = value_44 == ""
                    value_30 = value_45
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l353_e7ab0aad91_7
                        value_47 = value_46 + "parameter 1 is not of type 'Element'."
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_48)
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
                    try:
                        value_50 = -(1.0)
                        return value_50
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
                value_51 = local_t2p_l350_8dda48208b_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l354_3cc7795cc5_18
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("Element")
                _stmt_stack[-1].append(value_55)
                value_56 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_52, value_54, value_55)
                return value_56
            except (_Return, _Thrown) as _stmt_error:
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
