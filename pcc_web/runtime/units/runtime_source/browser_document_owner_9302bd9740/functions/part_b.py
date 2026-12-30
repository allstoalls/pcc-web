# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_mutatio_fe48285389 = False
def fn_t2p_rt_browser_document_owner_ts_mutatio_fe48285389(state, local_t2p_l11003_d7ce5a58dd_0, local_t2p_l11004_5d8375a6b9_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_mutatio_fe48285389"
    global _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_fe48285389, unit_01f1acaed127, unit_0d29f8aebc7c, unit_0f728021a670, unit_1b146fe98089, unit_3e8550d7330a, unit_4736b2670bbc, unit_5178b0ef0274, unit_5573b240bfc1, unit_557cc4ea44b0, unit_cc821871b314, unit_d79bc5f7d0bd, unit_f1690520dd71
    if not _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_fe48285389:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_f as unit_01f1acaed127
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_e as unit_0d29f8aebc7c
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_0 as unit_0f728021a670
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_3 as unit_4736b2670bbc
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_2 as unit_5178b0ef0274
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_4 as unit_5573b240bfc1
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_8 as unit_cc821871b314
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_9 as unit_f1690520dd71
        _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_fe48285389 = True
    with state._heap.frame(state, (local_t2p_l11003_d7ce5a58dd_0, local_t2p_l11004_5d8375a6b9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11003_d7ce5a58dd_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("MutationObserver")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_4, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l11005_dee5a66a2b_7 = value_7
                _roots.scopes[-1].append(local_t2p_l11005_dee5a66a2b_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l11003_d7ce5a58dd_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("MutationObserver")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_10, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l11006_5e6e416ddb_13 = value_13
                _roots.scopes[-1].append(local_t2p_l11006_5e6e416ddb_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l11003_d7ce5a58dd_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("MutationRecord")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_16, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l11007_3ac8785889_19 = value_19
                _roots.scopes[-1].append(local_t2p_l11007_3ac8785889_19)
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l11008_ee962d6653_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l11008_ee962d6653_21)
                    value_24 = value_23
                local_t2p_l11009_8f2b4f3fd8_24 = value_24
                _roots.scopes[-1].append(local_t2p_l11009_8f2b4f3fd8_24)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l11010_cece93e078_26 = value_26
                _roots.scopes[-1].append(local_t2p_l11010_cece93e078_26)
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l11011_f2e504417f_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l11011_f2e504417f_28)
                    value_31 = value_30
                local_t2p_l11012_8eb7089f3d_31 = _roots.bind(_Cell(value_31))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l11013_f151bb8c90_32 = _roots.bind(_Cell(False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l11014_822f3e3f23_33 = _roots.bind(_Cell(False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l11009_8f2b4f3fd8_24
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0):
                    def invoke(argument1):
                        return unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb04668955(state, capture0, _Cell(argument1))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _Cell(value_38)
                        return value_37(value_39)
                    return _Function(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb04668955, invoke, clone, state._function_code(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb04668955), (state, capture0,))
                value_40 = _roots.keep(value_37(value_36))
                local_t2p_l11015_925ba8b1d7_40 = value_40
                _roots.scopes[-1].append(local_t2p_l11015_925ba8b1d7_40)
            except (_Return, _Thrown) as _stmt_error:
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
                        return unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_31741cf663(state, _Cell(argument0))
                    def clone():
                        return value_42()
                    return _Function(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_31741cf663, invoke, clone, state._function_code(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_31741cf663), (state, ))
                value_43 = _roots.keep(value_42())
                local_t2p_l11016_08314a8eaf_43 = value_43
                _roots.scopes[-1].append(local_t2p_l11016_08314a8eaf_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l11004_5d8375a6b9_1.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _roots.keep(local_t2p_l11012_8eb7089f3d_31)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _roots.keep(local_t2p_l11013_f151bb8c90_32)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _roots.keep(local_t2p_l11014_822f3e3f23_33)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l11016_08314a8eaf_43
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2, capture3, capture4):
                    def invoke():
                        return unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b30785a692(state, capture0, capture1, capture2, capture3, capture4)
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
                    return _Function(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b30785a692, invoke, clone, state._function_code(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b30785a692), (state, capture0, capture1, capture2, capture3, capture4,))
                value_67 = _roots.keep(value_55(value_46, value_48, value_50, value_52, value_54))
                local_t2p_l11017_874a6bd48f_67 = value_67
                _roots.scopes[-1].append(local_t2p_l11017_874a6bd48f_67)
            except (_Return, _Thrown) as _stmt_error:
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
                value_69 = _roots.keep(local_t2p_l11012_8eb7089f3d_31)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _roots.keep(local_t2p_l11013_f151bb8c90_32)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l11017_874a6bd48f_67
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                def value_75(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_34d7aeee06(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_76 = capture0.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture1.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture2.get()
                        value_81 = value_80.clone() if value_80 is not None else None
                        value_82 = _Cell(value_81)
                        return value_75(value_77, value_79, value_82)
                    return _Function(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_34d7aeee06, invoke, clone, state._function_code(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_34d7aeee06), (state, capture0, capture1, capture2,))
                value_83 = _roots.keep(value_75(value_70, value_72, value_74))
                local_t2p_l11018_834ac59921_83 = value_83
                _roots.scopes[-1].append(local_t2p_l11018_834ac59921_83)
            except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l11005_dee5a66a2b_7
                value_86 = _storage._read_tag_722c8d56560652(value_85, _roots.operands[-1])
                value_87 = value_86 == 7
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = None
                        try:
                            value_90 = local_t2p_l11005_dee5a66a2b_7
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
                        value_94 = "MutationObserver"
                        def value_95():
                            def invoke(argument0, argument1):
                                return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_917fb6c249(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_95()
                            return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_917fb6c249, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_917fb6c249), (state, ))
                        value_96 = _roots.keep(value_95())
                        value_97 = value_96
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l11009_8f2b4f3fd8_24
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        def value_100(capture0):
                            def invoke(argument1, argument2):
                                return unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3bdda9052a(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_101 = capture0.get()
                                value_102 = _Cell(value_101)
                                return value_100(value_102)
                            return _Function(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3bdda9052a, invoke, clone, state._function_code(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3bdda9052a), (state, capture0,))
                        value_103 = _roots.keep(value_100(value_99))
                        value_104 = value_103
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("MutationObserver")
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, value_105)
                        _stmt_stack[-1].append(value_106)
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106.get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = (value_107._fields[2].get() if value_107._addressed & (1 << 2) else value_107._fields[2])
                        value_109 = value_108
                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_94, value_97, value_104, value_109,))
                        _stmt_stack[-1].append(value_110)
                        if value_88 is not None:
                            raise value_88
                        value_89._cell(6).value = _storage._store_bd2038ed2e069f(value_89._cell(6).value, value_110)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_111 = local_t2p_l11006_5e6e416ddb_13
                value_112 = _storage._copy_722c8d56560652(value_111, False)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell("MutationObserver.prototype")
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("observe")
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell("value")
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l11003_d7ce5a58dd_0.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = local_t2p_l11015_925ba8b1d7_40
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                def value_121(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f28545bcf(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_122 = capture0.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture1.get()
                        value_125 = value_124.clone() if value_124 is not None else None
                        value_126 = _Cell(value_125)
                        return value_121(value_123, value_126)
                    return _Function(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f28545bcf, invoke, clone, state._function_code(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f28545bcf), (state, capture0, capture1,))
                value_127 = _roots.keep(value_121(value_118, value_120))
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_113, value_114, value_115, value_116, value_128)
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
            _stmt_stack.append([])
            try:
                value_130 = local_t2p_l11006_5e6e416ddb_13
                value_131 = _storage._copy_722c8d56560652(value_130, False)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell("MutationObserver.prototype")
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("takeRecords")
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("value")
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l11015_925ba8b1d7_40
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = local_t2p_l11016_08314a8eaf_43
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                def value_140(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_423aa98406(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_141 = capture0.get()
                        value_142 = value_141.clone() if value_141 is not None else None
                        value_143 = _Cell(value_142)
                        value_144 = capture1.get()
                        value_145 = value_144.clone() if value_144 is not None else None
                        value_146 = _Cell(value_145)
                        return value_140(value_143, value_146)
                    return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_423aa98406, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_423aa98406), (state, capture0, capture1,))
                value_147 = _roots.keep(value_140(value_137, value_139))
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_132, value_133, value_134, value_135, value_148)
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
            _stmt_stack.append([])
            try:
                value_150 = local_t2p_l11006_5e6e416ddb_13
                value_151 = _storage._copy_722c8d56560652(value_150, False)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("MutationObserver.prototype")
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("disconnect")
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell("value")
                _stmt_stack[-1].append(value_155)
                value_156 = local_t2p_l11015_925ba8b1d7_40
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                def value_158(capture0):
                    def invoke(argument1, argument2):
                        return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_35d4f9c002(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_159 = capture0.get()
                        value_160 = value_159.clone() if value_159 is not None else None
                        value_161 = _Cell(value_160)
                        return value_158(value_161)
                    return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_35d4f9c002, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_35d4f9c002), (state, capture0,))
                value_162 = _roots.keep(value_158(value_157))
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_152, value_153, value_154, value_155, value_163)
                _stmt_stack[-1].append(value_164)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_165 = [_Cell(item) for item in ("type", "target", "addedNodes", "removedNodes", "previousSibling", "nextSibling", "attributeName", "attributeNamespace", "oldValue",)]
                        value_166 = _Vector(value_165, 9)
                        local_t2p_l11019_df498a28db_166 = _roots.bind(_Cell(value_166))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_168 = _roots.keep(local_t2p_l11019_df498a28db_166)
                    value_169 = value_168
                local_t2p_l11020_1017808586_169 = value_169
                _roots.scopes[-1].append(local_t2p_l11020_1017808586_169)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l11021_18da7ada2a_170 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_172 = local_t2p_l11021_18da7ada2a_170
                            value_173 = local_t2p_l11020_1017808586_169
                            if value_173 is None:
                                raise PortableFault(1, None)
                            value_174 = value_173.get()
                            value_175 = len(value_174.cells)
                            value_176 = int(value_175) & ((1 << 64) - 1)
                            value_177 = float(value_176)
                            value_178 = value_172 < value_177
                            value_179 = value_178
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_179:
                            break
                        try:
                            try:
                                value_180 = local_t2p_l11020_1017808586_169
                                if value_180 is None:
                                    raise PortableFault(1, None)
                                value_181 = value_180.get()
                                value_182 = local_t2p_l11021_18da7ada2a_170
                                value_183 = value_182
                                if math.isnan(value_183):
                                    value_183 = 0
                                elif math.isinf(value_183):
                                    value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                                else:
                                    value_183 = int(value_183)
                                value_184 = int(value_183) & ((1 << 64) - 1)
                                if value_184 < 0 or value_184 >= len(value_181.cells):
                                    raise PortableFault(1, None)
                                value_185 = value_181.cells[value_184].get()
                                local_t2p_l11022_5d6ecfea38_185 = value_185
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_187 = local_t2p_l11007_3ac8785889_19
                                value_188 = _storage._copy_722c8d56560652(value_187, False)
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = _Cell("MutationRecord.prototype")
                                _stmt_stack[-1].append(value_190)
                                value_191 = local_t2p_l11022_5d6ecfea38_185
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = _Cell("get")
                                _stmt_stack[-1].append(value_193)
                                value_194 = local_t2p_l11003_d7ce5a58dd_0.get()
                                _stmt_stack[-1].append(value_194)
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = local_t2p_l11010_cece93e078_26
                                value_197 = _Cell(value_196)
                                _stmt_stack[-1].append(value_197)
                                value_198 = local_t2p_l11022_5d6ecfea38_185
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                def value_200(capture0, capture1, capture2):
                                    def invoke(argument3, argument4):
                                        return unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_dd560c596e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_201 = capture0.get()
                                        value_202 = _Cell(value_201)
                                        value_203 = capture1.get()
                                        value_204 = _Cell(value_203)
                                        value_205 = capture2.get()
                                        value_206 = _Cell(value_205)
                                        return value_200(value_202, value_204, value_206)
                                    return _Function(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_dd560c596e, invoke, clone, state._function_code(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_dd560c596e), (state, capture0, capture1, capture2,))
                                value_207 = _roots.keep(value_200(value_195, value_197, value_199))
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_189, value_190, value_192, value_193, value_208)
                                _stmt_stack[-1].append(value_209)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_210 = local_t2p_l11021_18da7ada2a_170
                                value_211 = value_210 + 1.0
                                local_t2p_l11021_18da7ada2a_170 = value_211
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
                value_212 = None
                try:
                    value_214 = local_t2p_l11003_d7ce5a58dd_0.get()
                    _stmt_stack[-1].append(value_214)
                    if value_214 is None:
                        raise PortableFault(1, None)
                    value_215 = value_214.get()
                    _stmt_stack[-1].append(value_215)
                    value_216 = (value_215._fields[0].get() if value_215._addressed & (1 << 0) else value_215._fields[0])
                    _stmt_stack[-1].append(value_216)
                    if value_216 is None:
                        raise PortableFault(1, None)
                    value_217 = value_216.get()
                    _stmt_stack[-1].append(value_217)
                    value_213 = value_217
                except PortableFault as value_218:
                    value_212 = value_218
                    value_213 = None
                value_219 = local_t2p_l11003_d7ce5a58dd_0.get()
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = local_t2p_l11007_3ac8785889_19
                value_222 = _storage._copy_722c8d56560652(value_221, False)
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = local_t2p_l11009_8f2b4f3fd8_24
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = local_t2p_l11010_cece93e078_26
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = local_t2p_l11018_834ac59921_83
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                def value_230(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_fe6f323d3b(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_231 = capture0.get()
                        value_232 = _Cell(value_231)
                        value_233 = capture1.get()
                        value_234 = _storage._copy_722c8d56560652(value_233, True)
                        value_235 = _Cell(value_234)
                        value_236 = capture2.get()
                        value_237 = _Cell(value_236)
                        value_238 = capture3.get()
                        value_239 = _Cell(value_238)
                        value_240 = capture4.get()
                        value_241 = value_240.clone() if value_240 is not None else None
                        value_242 = _Cell(value_241)
                        return value_230(value_232, value_235, value_237, value_239, value_242)
                    return _Function(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_fe6f323d3b, invoke, clone, state._function_code(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_fe6f323d3b), (state, capture0, capture1, capture2, capture3, capture4,))
                value_243 = _roots.keep(value_230(value_220, value_223, value_225, value_227, value_229))
                if value_212 is not None:
                    raise value_212
                value_213._cell(0).value = value_243
            except (_Return, _Thrown) as _stmt_error:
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
                value_244 = local_t2p_l11003_d7ce5a58dd_0.get()
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = _roots.keep(local_t2p_l11012_8eb7089f3d_31)
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = _roots.keep(local_t2p_l11014_822f3e3f23_33)
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                def value_250(capture0, capture1, capture2):
                    def invoke():
                        return unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_388448f36b(state, capture0, capture1, capture2)
                    def clone():
                        value_251 = capture0.get()
                        value_252 = _Cell(value_251)
                        value_253 = capture1.get()
                        value_254 = _Cell(value_253)
                        value_255 = capture2.get()
                        value_256 = _Cell(value_255)
                        return value_250(value_252, value_254, value_256)
                    return _Function(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_388448f36b, invoke, clone, state._function_code(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_388448f36b), (state, capture0, capture1, capture2,))
                value_257 = _roots.keep(value_250(value_245, value_247, value_249))
                _roots.operands[0].append(value_257)
                return value_257
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c(state, local_t2p_l11126_bd43716a6e_0, local_t2p_l11127_bc21121017_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c = True
    with state._heap.frame(state, (local_t2p_l11126_bd43716a6e_0, local_t2p_l11127_bc21121017_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'Crypto': Illegal constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ce593ebf1f = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_ce593ebf1f(state, local_t2p_l11533_045e832745_0, local_t2p_l11534_79018303e1_1, local_t2p_l11535_5b0f739e66_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_ce593ebf1f"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ce593ebf1f, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ce593ebf1f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ce593ebf1f = True
    with state._heap.frame(state, (local_t2p_l11533_045e832745_0, local_t2p_l11534_79018303e1_1, local_t2p_l11535_5b0f739e66_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l11533_045e832745_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l11536_e4c1e87048_9 = value_9
                _roots.scopes[-1].append(local_t2p_l11536_e4c1e87048_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = None
                try:
                    value_13 = local_t2p_l11536_e4c1e87048_9
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                if value_11 is not None:
                    raise value_11
                value_12._cell(10).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l11534_79018303e1_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l11536_e4c1e87048_9
                value_18 = local_t2p_l11535_5b0f739e66_2.get()
                _stmt_stack[-1].append(value_18)
                if not isinstance(value_16, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_16.check(state._heap, value_17, 1, "t2p: invalid weak-table handle")
                value_16.set_entry(value_17, value_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l11536_e4c1e87048_9
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_20)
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
