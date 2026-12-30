# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_7e7c484f8d = False
def fn_t2p_rt_browser_document_owner_ts_jsBrows_7e7c484f8d(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_jsBrows_7e7c484f8d"
    global _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_7e7c484f8d, unit_09f79c5009ca, unit_0d29f8aebc7c, unit_0f728021a670, unit_1b146fe98089, unit_1d66af220867, unit_232313f05355, unit_391e4fe6e26f, unit_42b3f9be1e8e, unit_4736b2670bbc, unit_5178b0ef0274, unit_5194114b9483, unit_53e69988cd49, unit_557cc4ea44b0, unit_58fc1b143dd3, unit_59be8ace6a66, unit_6035fb4eccae, unit_6ae9d39a37b1, unit_6ffdcae5cc9e, unit_71a37082c37b, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_ada849b1a10f, unit_bc7c2d5d6e50, unit_c5355aa02fa6, unit_cc821871b314, unit_d79bc5f7d0bd, unit_e40210403328, unit_e524ba1e0b93, unit_e90ebee151f7, unit_e956c8cc423e, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_7e7c484f8d:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_e as unit_0d29f8aebc7c
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_0 as unit_0f728021a670
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_d as unit_1d66af220867
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_navigator_b6ff96c6d0 as unit_391e4fe6e26f
        from pcc_web.runtime.units.runtime_source import browser_style_8e3493ecee as unit_42b3f9be1e8e
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_3 as unit_4736b2670bbc
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_2 as unit_5178b0ef0274
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_7 as unit_53e69988cd49
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_images_7984f087ec as unit_58fc1b143dd3
        from pcc_web.runtime.units.runtime_source import browser_animation_591d728256 as unit_59be8ace6a66
        from pcc_web.runtime.units.runtime_source import browser_inputs_fe08f3d5e5 as unit_6035fb4eccae
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_window_71fa5c7de4 as unit_6ffdcae5cc9e
        from pcc_web.runtime.units.runtime_source import browser_performance_86573b2a17 as unit_71a37082c37b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_8 as unit_ada849b1a10f
        from pcc_web.runtime.units.runtime_source import browser_abort_3d53a5b540 as unit_bc7c2d5d6e50
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_8 as unit_cc821871b314
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        from pcc_web.runtime.units.runtime_source import browser_errors_3f7897e0b9 as unit_e524ba1e0b93
        from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
        from pcc_web.runtime.units.runtime_source import browser_handlers_00d7e8a2c6 as unit_e956c8cc423e
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_7e7c484f8d = True
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l17_abcbcd630c_3 = _roots.bind(_Cell(None, False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l18_8601e4b9fd_4 = _roots.bind(_Cell(None, False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_6)
                local_t2p_l19_4c1a73dcb3_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l20_414de710bd_7 = _roots.bind(_Cell(None, False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l15_c11a0aeb31_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l16_0ee134e0ea_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _roots.keep(local_t2p_l17_abcbcd630c_3)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _roots.keep(local_t2p_l18_8601e4b9fd_4)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _roots.keep(local_t2p_l19_4c1a73dcb3_6)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _roots.keep(local_t2p_l20_414de710bd_7)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7e3f1c209(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = value_22.clone() if value_22 is not None else None
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture3.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture4.get()
                        value_32 = _Cell(value_31)
                        return value_21(value_24, value_26, value_28, value_30, value_32)
                    return _Function(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7e3f1c209, invoke, clone, state._function_code(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7e3f1c209), (state, capture0, capture1, capture2, capture3, capture4,))
                value_33 = _roots.keep(value_21(value_12, value_14, value_16, value_18, value_20))
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_556cfd0cb4(state, value_10, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l21_5df930dc86_35 = value_35
                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_35)
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l21_5df930dc86_35
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                local_t2p_l20_414de710bd_7.value = value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l21_5df930dc86_35
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_56904f91cf(state, value_41, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l17_abcbcd630c_3.value = value_46
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_e524ba1e0b93.fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8(state, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l22_ac72df1520_49 = value_49
                _roots.scopes[-1].append(local_t2p_l22_ac72df1520_49)
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l21_5df930dc86_35
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _stmt_stack[-1].append(value_52)
                value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                _stmt_stack[-1].append(value_53)
                value_54 = value_53.tag
                value_55 = value_54 == 7
                value_56 = value_55
                if value_55:
                    value_57 = local_t2p_l21_5df930dc86_35
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
                    _stmt_stack[-1].append(value_59)
                    if value_59.tag != 7:
                        raise PortableFault(1, None)
                    value_60 = value_59._read(0)
                    _stmt_stack[-1].append(value_60)
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    _stmt_stack[-1].append(value_61)
                    value_62 = (value_61._fields[5].get() if value_61._addressed & (1 << 5) else value_61._fields[5])
                    _stmt_stack[-1].append(value_62)
                    value_63 = _storage._read_tag_1ace6f09ebc9cd(value_62, _roots.operands[-1])
                    value_64 = value_63 == 35
                    value_56 = value_64
                if value_56:
                    with _roots.heap.scope_context:
                        try:
                            value_65 = local_t2p_l21_5df930dc86_35
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                            if value_67.tag != 7:
                                raise PortableFault(1, None)
                            value_68 = value_67._read(0)
                            if value_68 is None:
                                raise PortableFault(1, None)
                            value_69 = value_68.get()
                            value_70 = (value_69._fields[5].get() if value_69._addressed & (1 << 5) else value_69._fields[5])
                            value_71 = _storage._copy_1ace6f09ebc9cd(value_70, False)
                            local_t2p_l23_70c7383ef8_71 = value_71
                            _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_71)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_73 = None
                            try:
                                value_75 = local_t2p_l21_5df930dc86_35
                                if value_75 is None:
                                    raise PortableFault(1, None)
                                value_76 = value_75.get()
                                value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                if value_77.tag != 7:
                                    raise PortableFault(1, None)
                                value_78 = value_77._read(0)
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                value_74 = value_79
                            except PortableFault as value_80:
                                value_73 = value_80
                                value_74 = None
                            value_81 = local_t2p_l23_70c7383ef8_71
                            if value_81.tag != 35:
                                raise PortableFault(1, None)
                            value_82 = value_81.cells[0].get()
                            value_83 = _Cell(value_82)
                            value_84 = local_t2p_l22_ac72df1520_49
                            if value_84 is None:
                                raise PortableFault(1, None)
                            value_85 = value_84.get()
                            value_86 = (value_85._fields[0].get() if value_85._addressed & (1 << 0) else value_85._fields[0])
                            value_87 = _Cell(value_86)
                            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(35, [value_83, value_87])
                            if value_73 is not None:
                                raise value_73
                            value_74._cell(5).value = _storage._store_1ace6f09ebc9cd(value_74._cell(5).value, value_88)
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
                value_89 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(0.0)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_90, value_91)
                _stmt_stack[-1].append(value_92)
                local_t2p_l24_80c640f929_92 = value_92
                _roots.scopes[-1].append(local_t2p_l24_80c640f929_92)
            except (_Return, _Thrown) as _stmt_error:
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
                value_94 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l21_5df930dc86_35
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96.get()
                _stmt_stack[-1].append(value_97)
                value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_6cfa3070cd(state, value_95, value_99)
            except (_Return, _Thrown) as _stmt_error:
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
                value_101 = local_t2p_l21_5df930dc86_35
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l24_80c640f929_92
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_84f06b8a61(state, value_102, value_104)
            except (_Return, _Thrown) as _stmt_error:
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
                value_106 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l20_414de710bd_7.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_windowC_0afb7a8692(state, value_107, value_109)
                _stmt_stack[-1].append(value_110)
                local_t2p_l19_4c1a73dcb3_6.value = value_110
            except (_Return, _Thrown) as _stmt_error:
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
                value_111 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l21_5df930dc86_35
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113.get()
                _stmt_stack[-1].append(value_114)
                value_115 = (value_114._fields[0].get() if value_114._addressed & (1 << 0) else value_114._fields[0])
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l15_c11a0aeb31_1.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = local_t2p_l21_5df930dc86_35
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                _stmt_stack[-1].append(value_120)
                value_121 = (value_120._fields[3].get() if value_120._addressed & (1 << 3) else value_120._fields[3])
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85(state, value_112, value_116, value_118, value_122)
                _stmt_stack[-1].append(value_123)
                local_t2p_l25_e68f9c066f_123 = value_123
                _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_123)
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell("FontFaceSet")
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(True)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_126, value_127, value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_130, value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_134)
                _stmt_stack[-1].append(value_135)
                local_t2p_l26_3953cfda15_135 = value_135
                _roots.scopes[-1].append(local_t2p_l26_3953cfda15_135)
            except (_Return, _Thrown) as _stmt_error:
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
                value_137 = local_t2p_l26_3953cfda15_135
                value_138 = value_137.tag
                value_139 = value_138 == 7
                if value_139:
                    try:
                        value_140 = None
                        try:
                            value_142 = local_t2p_l26_3953cfda15_135
                            if value_142.tag != 7:
                                raise PortableFault(1, None)
                            value_143 = value_142._read(0)
                            if value_143 is None:
                                raise PortableFault(1, None)
                            value_144 = value_143.get()
                            value_141 = value_144
                        except PortableFault as value_145:
                            value_140 = value_145
                            value_141 = None
                        if value_140 is not None:
                            raise value_140
                        value_141._cell(9).value = True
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
                value_146 = local_t2p_l25_e68f9c066f_123
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = local_t2p_l26_3953cfda15_135
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_147, value_149)
                _stmt_stack[-1].append(value_150)
            except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("Document")
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(True)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_152, value_153, value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell("fonts")
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("get")
                _stmt_stack[-1].append(value_159)
                value_160 = _roots.keep(local_t2p_l17_abcbcd630c_3)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l26_3953cfda15_135
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                def value_164(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0fda3f8080(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_165 = capture0.get()
                        value_166 = _Cell(value_165)
                        value_167 = capture1.get()
                        value_168 = _storage._copy_e18b50ad06c684(value_167, True)
                        value_169 = _Cell(value_168)
                        return value_164(value_166, value_169)
                    return _Function(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0fda3f8080, invoke, clone, state._function_code(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0fda3f8080), (state, capture0, capture1,))
                value_170 = _roots.keep(value_164(value_161, value_163))
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_156, value_157, value_158, value_159, value_171)
                _stmt_stack[-1].append(value_172)
            except (_Return, _Thrown) as _stmt_error:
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
                value_173 = local_t2p_l25_e68f9c066f_123
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab(state, value_174)
                _stmt_stack[-1].append(value_175)
                local_t2p_l18_8601e4b9fd_4.value = value_175
            except (_Return, _Thrown) as _stmt_error:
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
                value_176 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = unit_6035fb4eccae.fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_6b10a2081f(state, value_177)
                _stmt_stack[-1].append(value_178)
                local_t2p_l27_bbe1d21ecf_178 = value_178
                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_178)
            except (_Return, _Thrown) as _stmt_error:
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
                value_180 = local_t2p_l25_e68f9c066f_123
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_e956c8cc423e.fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c(state, value_181)
                _stmt_stack[-1].append(value_182)
                local_t2p_l28_fa5f01525c_182 = value_182
                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_182)
            except (_Return, _Thrown) as _stmt_error:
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
                value_184 = local_t2p_l25_e68f9c066f_123
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_0db9a9301e(state, value_185)
                _stmt_stack[-1].append(value_186)
                local_t2p_l29_4c5d1997b2_186 = value_186
                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_186)
            except (_Return, _Thrown) as _stmt_error:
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
                value_188 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEdit_2d70538e06(state, value_189)
            except (_Return, _Thrown) as _stmt_error:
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
                value_191 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221(state, value_192)
            except (_Return, _Thrown) as _stmt_error:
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
                value_194 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell("images")
                _stmt_stack[-1].append(value_196)
                value_197 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_195, value_196)
                _stmt_stack[-1].append(value_197)
                local_t2p_l30_f4b3324412_197 = value_197
                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_197)
            except (_Return, _Thrown) as _stmt_error:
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
                value_199 = local_t2p_l30_f4b3324412_197
                value_200 = value_199.tag
                value_201 = value_200 != 0
                if value_201:
                    _stmt_stack.append([])
                    try:
                        value_202 = local_t2p_l18_8601e4b9fd_4.get()
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = local_t2p_l30_f4b3324412_197
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImageC_480e39a651(state, value_203, value_205)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_207 = local_t2p_l25_e68f9c066f_123
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = unit_bc7c2d5d6e50.fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4(state, value_208)
                _stmt_stack[-1].append(value_209)
                local_t2p_l31_c45a39a612_209 = value_209
                _roots.scopes[-1].append(local_t2p_l31_c45a39a612_209)
            except (_Return, _Thrown) as _stmt_error:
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
                value_211 = local_t2p_l25_e68f9c066f_123
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = unit_71a37082c37b.fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c(state, value_212)
                _stmt_stack[-1].append(value_213)
                local_t2p_l32_adacdc6612_213 = value_213
                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_213)
            except (_Return, _Thrown) as _stmt_error:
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
                value_215 = local_t2p_l32_adacdc6612_213
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("now")
                _stmt_stack[-1].append(value_217)
                value_218 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_216, value_217)
                _stmt_stack[-1].append(value_218)
                local_t2p_l33_2273933e52_218 = value_218
                _roots.scopes[-1].append(local_t2p_l33_2273933e52_218)
            except (_Return, _Thrown) as _stmt_error:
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
                value_220 = local_t2p_l25_e68f9c066f_123
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_59be8ace6a66.fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0(state, value_221)
                _stmt_stack[-1].append(value_222)
                local_t2p_l34_ff37ecc8ca_222 = value_222
                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_222)
            except (_Return, _Thrown) as _stmt_error:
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
                value_224 = None
                try:
                    value_226 = local_t2p_l34_ff37ecc8ca_222
                    if value_226 is None:
                        raise PortableFault(1, None)
                    value_227 = value_226.get()
                    _stmt_stack[-1].append(value_227)
                    value_225 = value_227
                except PortableFault as value_228:
                    value_224 = value_228
                    value_225 = None
                value_229 = local_t2p_l32_adacdc6612_213
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = local_t2p_l33_2273933e52_218
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                def value_233(capture0, capture1):
                    def invoke():
                        return unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_67e8a1381e(state, capture0, capture1)
                    def clone():
                        value_234 = capture0.get()
                        value_235 = _storage._copy_e18b50ad06c684(value_234, True)
                        value_236 = _Cell(value_235)
                        value_237 = capture1.get()
                        value_238 = _storage._copy_e18b50ad06c684(value_237, True)
                        value_239 = _Cell(value_238)
                        return value_233(value_236, value_239)
                    return _Function(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_67e8a1381e, invoke, clone, state._function_code(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_67e8a1381e), (state, capture0, capture1,))
                value_240 = _roots.keep(value_233(value_230, value_232))
                if value_224 is not None:
                    raise value_224
                value_225._cell(6).value = value_240
            except (_Return, _Thrown) as _stmt_error:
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
                value_241 = local_t2p_l25_e68f9c066f_123
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = unit_391e4fe6e26f.fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda(state, value_242)
                _stmt_stack[-1].append(value_243)
            except (_Return, _Thrown) as _stmt_error:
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
                value_244 = local_t2p_l25_e68f9c066f_123
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641(state, value_245)
                _stmt_stack[-1].append(value_246)
                local_t2p_l35_b2aa569bbd_246 = value_246
                _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_246)
            except (_Return, _Thrown) as _stmt_error:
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
                value_248 = local_t2p_l25_e68f9c066f_123
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = unit_42b3f9be1e8e.fn_t2p_rt_browser_style_ts_jsBrowserStyles__9c979c95c4(state, value_249)
                _stmt_stack[-1].append(value_250)
                local_t2p_l36_817f2a98e4_250 = value_250
                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_250)
            except (_Return, _Thrown) as _stmt_error:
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
                value_252 = local_t2p_l21_5df930dc86_35
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = local_t2p_l25_e68f9c066f_123
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5(state, value_253, value_255)
                _stmt_stack[-1].append(value_256)
                local_t2p_l37_91a9f6584d_256 = value_256
                _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_256)
            except (_Return, _Thrown) as _stmt_error:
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
                value_258 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_xmlPars_a16bdb64e7(state, value_259)
            except (_Return, _Thrown) as _stmt_error:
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
                value_261 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = local_t2p_l25_e68f9c066f_123
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_mutatio_4de2262e29(state, value_262, value_264)
                _stmt_stack[-1].append(value_265)
                local_t2p_l38_1ba6fabe56_265 = value_265
                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_265)
            except (_Return, _Thrown) as _stmt_error:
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
                value_267 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_267)
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_browser_97fd142931(state, value_268)
                _stmt_stack[-1].append(value_269)
                local_t2p_l39_f5e4bdac94_269 = value_269
                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_269)
            except (_Return, _Thrown) as _stmt_error:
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
                value_271 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = local_t2p_l39_f5e4bdac94_269
                value_274 = _Cell(value_273)
                _stmt_stack[-1].append(value_274)
                value_275 = unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_resizeO_51b2d9e874(state, value_272, value_274)
                _stmt_stack[-1].append(value_275)
                local_t2p_l40_8779ef86a9_275 = value_275
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_275)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_277 = _Vector([], 0)
                        local_t2p_l41_2e65edf862_277 = _roots.bind(_Cell(value_277))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_279 = _roots.keep(local_t2p_l41_2e65edf862_277)
                    value_280 = value_279
                local_t2p_l42_cf6373f4d7_280 = value_280
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_280)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_282 = _Vector([], 0)
                        local_t2p_l43_afdf41e8b9_282 = _roots.bind(_Cell(value_282))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_284 = _roots.keep(local_t2p_l43_afdf41e8b9_282)
                    value_285 = value_284
                local_t2p_l44_98e87f3811_285 = value_285
                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_285)
            except (_Return, _Thrown) as _stmt_error:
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
                value_287 = local_t2p_l25_e68f9c066f_123
                value_288 = _Cell(value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = local_t2p_l44_98e87f3811_285
                value_290 = _Cell(value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = local_t2p_l39_f5e4bdac94_269
                value_292 = _Cell(value_291)
                _stmt_stack[-1].append(value_292)
                def value_293(capture0):
                    def invoke(argument1):
                        return unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_621c48ae6e(state, capture0, _Cell(argument1))
                    def clone():
                        value_294 = capture0.get()
                        value_295 = _Cell(value_294)
                        return value_293(value_295)
                    return _Function(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_621c48ae6e, invoke, clone, state._function_code(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_621c48ae6e), (state, capture0,))
                value_296 = _roots.keep(value_293(value_292))
                value_297 = _Cell(value_296)
                _stmt_stack[-1].append(value_297)
                value_298 = unit_42b3f9be1e8e.fn_t2p_rt_browser_style_ts_jsBrowserCompute_49ee5ae5d8(state, value_288, value_290, value_297)
            except (_Return, _Thrown) as _stmt_error:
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
                value_299 = None
                try:
                    value_301 = local_t2p_l39_f5e4bdac94_269
                    if value_301 is None:
                        raise PortableFault(1, None)
                    value_302 = value_301.get()
                    _stmt_stack[-1].append(value_302)
                    value_300 = value_302
                except PortableFault as value_303:
                    value_299 = value_303
                    value_300 = None
                value_304 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_304)
                if value_304 is None:
                    raise PortableFault(1, None)
                value_305 = value_304.get()
                _stmt_stack[-1].append(value_305)
                value_306 = (value_305._fields[0].get() if value_305._addressed & (1 << 0) else value_305._fields[0])
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell(value_306)
                _stmt_stack[-1].append(value_307)
                value_308 = local_t2p_l44_98e87f3811_285
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = local_t2p_l21_5df930dc86_35
                value_311 = _Cell(value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = unit_42b3f9be1e8e.fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_c5a84b6184(state, value_307, value_309, value_311)
                _stmt_stack[-1].append(value_312)
                if value_299 is not None:
                    raise value_299
                value_300._cell(1).value = value_312
            except (_Return, _Thrown) as _stmt_error:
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
                        value_313 = local_t2p_l21_5df930dc86_35
                        value_314 = local_t2p_l17_abcbcd630c_3.get()
                        _stmt_stack[-1].append(value_314)
                        value_315 = local_t2p_l24_80c640f929_92
                        value_316 = local_t2p_l25_e68f9c066f_123
                        value_317 = local_t2p_l22_ac72df1520_49
                        value_318 = local_t2p_l35_b2aa569bbd_246
                        value_319 = local_t2p_l42_cf6373f4d7_280
                        value_320 = local_t2p_l18_8601e4b9fd_4.get()
                        _stmt_stack[-1].append(value_320)
                        value_321 = local_t2p_l27_bbe1d21ecf_178
                        value_322 = local_t2p_l28_fa5f01525c_182
                        value_323 = local_t2p_l29_4c5d1997b2_186
                        value_324 = local_t2p_l34_ff37ecc8ca_222
                        value_325 = local_t2p_l44_98e87f3811_285
                        value_326 = local_t2p_l37_91a9f6584d_256
                        value_327 = local_t2p_l40_8779ef86a9_275
                        value_328 = local_t2p_l39_f5e4bdac94_269
                        value_329 = _roots.keep(local_t2p_l17_abcbcd630c_3)
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = _roots.keep(local_t2p_l18_8601e4b9fd_4)
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = local_t2p_l25_e68f9c066f_123
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = local_t2p_l27_bbe1d21ecf_178
                        value_336 = _Cell(value_335)
                        _stmt_stack[-1].append(value_336)
                        value_337 = local_t2p_l28_fa5f01525c_182
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = local_t2p_l29_4c5d1997b2_186
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = local_t2p_l31_c45a39a612_209
                        value_342 = _Cell(value_341)
                        _stmt_stack[-1].append(value_342)
                        value_343 = local_t2p_l34_ff37ecc8ca_222
                        value_344 = _Cell(value_343)
                        _stmt_stack[-1].append(value_344)
                        value_345 = local_t2p_l35_b2aa569bbd_246
                        value_346 = _Cell(value_345)
                        _stmt_stack[-1].append(value_346)
                        value_347 = local_t2p_l36_817f2a98e4_250
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = local_t2p_l37_91a9f6584d_256
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        value_351 = local_t2p_l38_1ba6fabe56_265
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = local_t2p_l40_8779ef86a9_275
                        value_354 = _Cell(value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = local_t2p_l42_cf6373f4d7_280
                        value_356 = _Cell(value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = local_t2p_l44_98e87f3811_285
                        value_358 = _Cell(value_357)
                        _stmt_stack[-1].append(value_358)
                        def value_359(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14):
                            def invoke():
                                return unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8bc3779ffc(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14)
                            def clone():
                                value_360 = capture0.get()
                                value_361 = _Cell(value_360)
                                value_362 = capture1.get()
                                value_363 = _Cell(value_362)
                                value_364 = capture2.get()
                                value_365 = _Cell(value_364)
                                value_366 = capture3.get()
                                value_367 = _Cell(value_366)
                                value_368 = capture4.get()
                                value_369 = _Cell(value_368)
                                value_370 = capture5.get()
                                value_371 = _Cell(value_370)
                                value_372 = capture6.get()
                                value_373 = _Cell(value_372)
                                value_374 = capture7.get()
                                value_375 = _Cell(value_374)
                                value_376 = capture8.get()
                                value_377 = _Cell(value_376)
                                value_378 = capture9.get()
                                value_379 = _Cell(value_378)
                                value_380 = capture10.get()
                                value_381 = _Cell(value_380)
                                value_382 = capture11.get()
                                value_383 = value_382.clone() if value_382 is not None else None
                                value_384 = _Cell(value_383)
                                value_385 = capture12.get()
                                value_386 = _Cell(value_385)
                                value_387 = capture13.get()
                                value_388 = _Cell(value_387)
                                value_389 = capture14.get()
                                value_390 = _Cell(value_389)
                                return value_359(value_361, value_363, value_365, value_367, value_369, value_371, value_373, value_375, value_377, value_379, value_381, value_384, value_386, value_388, value_390)
                            return _Function(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8bc3779ffc, invoke, clone, state._function_code(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8bc3779ffc), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14,))
                        value_391 = _roots.keep(value_359(value_330, value_332, value_334, value_336, value_338, value_340, value_342, value_344, value_346, value_348, value_350, value_352, value_354, value_356, value_358))
                        value_392 = _roots.keep(unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_JsBrows_95f2537624(value_313, value_314, value_315, value_316, value_317, value_318, value_319, value_320, value_321, value_322, value_323, value_324, value_325, value_326, value_327, value_328, value_391))
                        local_t2p_l45_43479e4ff3_392 = _roots.bind(_Cell(value_392))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_394 = _roots.keep(local_t2p_l45_43479e4ff3_392)
                    value_395 = value_394
                _roots.operands[0].append(value_395)
                return value_395
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_resizeE_e7a01e4d2d = False
def fn_t2p_rt_browser_document_owner_ts_resizeE_e7a01e4d2d(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_resizeE_e7a01e4d2d"
    global _linked_fn_t2p_rt_browser_document_owner_ts_resizeE_e7a01e4d2d, unit_09f79c5009ca, unit_5573b240bfc1
    if not _linked_fn_t2p_rt_browser_document_owner_ts_resizeE_e7a01e4d2d:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_4 as unit_5573b240bfc1
        _linked_fn_t2p_rt_browser_document_owner_ts_resizeE_e7a01e4d2d = True
    with state._heap.frame(state, (local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l131_8161343142_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                def value_5(capture0):
                    def invoke(argument1, argument2):
                        return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a370525013(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_6 = capture0.get()
                        value_7 = _Cell(value_6)
                        return value_5(value_7)
                    return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a370525013, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a370525013), (state, capture0,))
                value_8 = _roots.keep(value_5(value_4))
                local_t2p_l133_93c8fd8dd5_8 = value_8
                _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l133_93c8fd8dd5_8
                with _roots.heap.scope_context:
                    try:
                        value_11 = [_Cell(item) for item in ("target", "contentRect", "contentBoxSize", "borderBoxSize", "devicePixelContentBoxSize",)]
                        value_12 = _Vector(value_11, 5)
                        local_t2p_l134_a802cd0be7_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l134_a802cd0be7_12)
                    value_15 = value_14
                if value_10 is None:
                    raise PortableFault(1, None)
                value_16 = value_10.invoke("ResizeObserverEntry", value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l135_096085a258_16 = value_16
                _roots.scopes[-1].append(local_t2p_l135_096085a258_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l133_93c8fd8dd5_8
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Cell("inlineSize")
                        value_20 = _Cell("blockSize")
                        value_21 = _Vector([value_19, value_20], 2)
                        local_t2p_l136_ae846fa7aa_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l136_ae846fa7aa_21)
                    value_24 = value_23
                if value_18 is None:
                    raise PortableFault(1, None)
                value_25 = value_18.invoke("ResizeObserverSize", value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l137_81d478ef98_25 = value_25
                _roots.scopes[-1].append(local_t2p_l137_81d478ef98_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l137_81d478ef98_25
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1, argument2):
                        return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff647027f9(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = value_30.clone() if value_30 is not None else None
                        value_32 = _Cell(value_31)
                        return value_29(value_32)
                    return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff647027f9, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff647027f9), (state, capture0,))
                value_33 = _roots.keep(value_29(value_28))
                local_t2p_l138_ca7e7b6362_33 = value_33
                _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l131_8161343142_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l132_5f21fb8a24_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l135_096085a258_16
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l138_ca7e7b6362_33
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_602ab30f8d(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture1.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture2.get()
                        value_49 = value_48.clone() if value_48 is not None else None
                        value_50 = _Cell(value_49)
                        value_51 = capture3.get()
                        value_52 = value_51.clone() if value_51 is not None else None
                        value_53 = _Cell(value_52)
                        return value_43(value_45, value_47, value_50, value_53)
                    return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_602ab30f8d, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_602ab30f8d), (state, capture0, capture1, capture2, capture3,))
                value_54 = _roots.keep(value_43(value_36, value_38, value_40, value_42))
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_7dbdb3b022 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_7dbdb3b022(state, local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_7dbdb3b022"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_7dbdb3b022, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_7dbdb3b022:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_7dbdb3b022 = True
    with state._heap.frame(state, (local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'Crypto': Illegal constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_486a6d8840 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_486a6d8840(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, local_t2p_l176_e12fe5541c_2, local_t2p_l177_6943ff4e80_3, local_t2p_l178_3fae759af4_4, local_t2p_l179_3f91bb9e57_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_486a6d8840"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_486a6d8840, unit_232313f05355, unit_3c889f07539d, unit_557cc4ea44b0, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_486a6d8840:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import host_entropy_c305c098f9 as unit_3c889f07539d
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_486a6d8840 = True
    with state._heap.frame(state, (local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, local_t2p_l176_e12fe5541c_2, local_t2p_l177_6943ff4e80_3, local_t2p_l178_3fae759af4_4, local_t2p_l179_3f91bb9e57_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l178_3fae759af4_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l175_9a4619eb6b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_8, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        raise _Return(value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l180_1b5db7117d_14 = "Failed to execute 'getRandomValues' on 'Crypto': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l179_3f91bb9e57_5.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = value_20 == 0.0
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l180_1b5db7117d_14
                        value_23 = value_22 + "1 argument required, but only 0 present."
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        raise _Return(value_25)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l179_3f91bb9e57_5.get()
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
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
                local_t2p_l181_d33c509333_30 = value_30
                _roots.scopes[-1].append(local_t2p_l181_d33c509333_30)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l181_d33c509333_30
                value_33 = value_32.tag
                value_34 = value_33 != 7
                value_35 = value_34
                if not value_34:
                    value_36 = local_t2p_l181_d33c509333_30
                    if value_36.tag != 7:
                        raise PortableFault(1, None)
                    value_37 = value_36._read(0)
                    _stmt_stack[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = (value_38._fields[5].get() if value_38._addressed & (1 << 5) else value_38._fields[5])
                    _stmt_stack[-1].append(value_39)
                    value_40 = _storage._read_tag_1ace6f09ebc9cd(value_39, _roots.operands[-1])
                    value_41 = value_40 != 33
                    value_35 = value_41
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l180_1b5db7117d_14
                        value_43 = value_42 + "parameter 1 is not of type 'ArrayBufferView'."
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_44)
                        _stmt_stack[-1].append(value_45)
                        raise _Return(value_45)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l181_d33c509333_30
                if value_46.tag != 7:
                    raise PortableFault(1, None)
                value_47 = value_46._read(0)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                value_49 = (value_48._fields[5].get() if value_48._addressed & (1 << 5) else value_48._fields[5])
                if value_49.tag != 33:
                    raise PortableFault(1, None)
                value_50 = value_49.cells[0].get()
                local_t2p_l182_cadb927072_50 = value_50
                _roots.scopes[-1].append(local_t2p_l182_cadb927072_50)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l182_cadb927072_50
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _stmt_stack[-1].append(value_53)
                value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
                value_55 = value_54 == 3.0
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l174_40543aba3e_0.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("TypeMismatchError")
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l180_1b5db7117d_14
                        value_60 = value_59 + "The provided ArrayBufferView is of type 'Float64', which is not an integer array type."
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1ed7532854(state, value_57, value_58, value_61)
                        _stmt_stack[-1].append(value_62)
                        raise _Thrown("_exception_e18b50ad06c684", value_62, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_63 = local_t2p_l182_cadb927072_50
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _stmt_stack[-1].append(value_64)
                value_65 = (value_64._fields[2].get() if value_64._addressed & (1 << 2) else value_64._fields[2])
                value_66 = local_t2p_l182_cadb927072_50
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = (value_67._fields[3].get() if value_67._addressed & (1 << 3) else value_67._fields[3])
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTypedElementSize_53078__7a53f9ecd9(state, value_69)
                value_71 = value_65 * value_70
                local_t2p_l183_c8ce4b4dfb_71 = value_71
            except (_Return, _Thrown) as _stmt_error:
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
                value_73 = local_t2p_l183_c8ce4b4dfb_71
                value_74 = value_73 > 65536.0
                if value_74:
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l174_40543aba3e_0.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("QuotaExceededError")
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l180_1b5db7117d_14
                        value_79 = value_78 + "The ArrayBufferView's byte length ("
                        value_80 = local_t2p_l183_c8ce4b4dfb_71
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_83)
                        value_85 = value_79 + value_84
                        value_86 = value_85 + ") exceeds the number of bytes of entropy available via this API (65536)."
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1ed7532854(state, value_76, value_77, value_87)
                        _stmt_stack[-1].append(value_88)
                        raise _Thrown("_exception_e18b50ad06c684", value_88, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        value_89 = _Vector([], 0)
                        local_t2p_l184_b59a86a168_89 = _roots.bind(_Cell(value_89))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_91 = _roots.keep(local_t2p_l184_b59a86a168_89)
                    value_92 = value_91
                local_t2p_l185_cf50a3ed13_92 = _roots.bind(_Cell(value_92))
            except (_Return, _Thrown) as _stmt_error:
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
                while True:
                    try:
                        value_94 = local_t2p_l185_cf50a3ed13_92.get()
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_95 = value_94.get()
                        value_96 = len(value_95.cells)
                        value_97 = int(value_96) & ((1 << 64) - 1)
                        value_98 = float(value_97)
                        value_99 = local_t2p_l183_c8ce4b4dfb_71
                        value_100 = value_98 < value_99
                        value_101 = value_100
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_101:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_102 = local_t2p_l183_c8ce4b4dfb_71
                                value_103 = local_t2p_l185_cf50a3ed13_92.get()
                                if value_103 is None:
                                    raise PortableFault(1, None)
                                value_104 = value_103.get()
                                value_105 = len(value_104.cells)
                                value_106 = int(value_105) & ((1 << 64) - 1)
                                value_107 = float(value_106)
                                value_108 = value_102 - value_107
                                local_t2p_l186_9ff616a9ae_108 = value_108
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_110 = local_t2p_l186_9ff616a9ae_108
                                value_111 = value_110 > 4096.0
                                if value_111:
                                    value_112 = 4096.0
                                else:
                                    value_113 = local_t2p_l186_9ff616a9ae_108
                                    value_112 = value_113
                                local_t2p_l187_a8ac76b31e_113 = value_112
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_115 = local_t2p_l187_a8ac76b31e_113
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_3c889f07539d.fn_t2p_rt_host_entropy_ts_hostEntropyBytes__e25d50a2a6(state, value_116)
                                _stmt_stack[-1].append(value_117)
                                local_t2p_l188_42f5e9db0d_117 = _roots.bind(_Cell(value_117))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_119 = local_t2p_l188_42f5e9db0d_117.get()
                                _stmt_stack[-1].append(value_119)
                                if value_119 is None:
                                    raise PortableFault(1, None)
                                value_120 = value_119.get()
                                _stmt_stack[-1].append(value_120)
                                value_121 = len(value_120.cells)
                                value_122 = int(value_121) & ((1 << 64) - 1)
                                value_123 = float(value_122)
                                value_124 = local_t2p_l187_a8ac76b31e_113
                                value_125 = value_123 != value_124
                                if value_125:
                                    _stmt_stack.append([])
                                    try:
                                        value_126 = _Cell("t2p: incomplete host entropy read")
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_126)
                                        _stmt_stack[-1].append(value_127)
                                        raise _Return(value_127)
                                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l189_8a5c294126_127 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_129 = local_t2p_l189_8a5c294126_127
                                            value_130 = local_t2p_l187_a8ac76b31e_113
                                            value_131 = value_129 < value_130
                                            value_132 = value_131
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_132:
                                            break
                                        try:
                                            def value_133():
                                                nonlocal local_t2p_l180_1b5db7117d_14, local_t2p_l183_c8ce4b4dfb_71, local_t2p_l186_9ff616a9ae_108, local_t2p_l187_a8ac76b31e_113, local_t2p_l189_8a5c294126_127
                                                with _roots.heap.statement_context:
                                                    value_134 = local_t2p_l185_cf50a3ed13_92.get()
                                                    _stmt_stack[-1].append(value_134)
                                                    if value_134 is None:
                                                        raise PortableFault(1, None)
                                                    value_135 = value_134.get()
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = local_t2p_l188_42f5e9db0d_117.get()
                                                    _stmt_stack[-1].append(value_136)
                                                    if value_136 is None:
                                                        raise PortableFault(1, None)
                                                    value_137 = value_136.get()
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = local_t2p_l189_8a5c294126_127
                                                    value_139 = value_138
                                                    if math.isnan(value_139):
                                                        value_139 = 0
                                                    elif math.isinf(value_139):
                                                        value_139 = ((1 << 64) - 1) if value_139 > 0 else 0
                                                    else:
                                                        value_139 = int(value_139)
                                                    value_140 = int(value_139) & ((1 << 64) - 1)
                                                    if value_140 < 0 or value_140 >= len(value_137.cells):
                                                        raise PortableFault(1, None)
                                                    value_141 = value_137.cells[value_140].get()
                                                    value_142 = value_135.capacity
                                                    try:
                                                        value_135.cells.append(_Cell(value_141))
                                                        value_143 = len(value_135.cells)
                                                        value_135.capacity = value_142 if value_143 <= value_142 else max(value_143, max(1, value_142 * 2))
                                                        if value_135.capacity != value_142:
                                                            value_135.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_133()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_144():
                                                nonlocal local_t2p_l180_1b5db7117d_14, local_t2p_l183_c8ce4b4dfb_71, local_t2p_l186_9ff616a9ae_108, local_t2p_l187_a8ac76b31e_113, local_t2p_l189_8a5c294126_127
                                                try:
                                                    value_145 = local_t2p_l189_8a5c294126_127
                                                    value_146 = value_145 + 1.0
                                                    local_t2p_l189_8a5c294126_127 = value_146
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_144()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l190_f685e4f0ec_146 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_148 = local_t2p_l190_f685e4f0ec_146
                            value_149 = local_t2p_l183_c8ce4b4dfb_71
                            value_150 = value_148 < value_149
                            value_151 = value_150
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_151:
                            break
                        try:
                            try:
                                value_152 = None
                                try:
                                    value_154 = local_t2p_l182_cadb927072_50
                                    if value_154 is None:
                                        raise PortableFault(1, None)
                                    value_155 = value_154.get()
                                    value_156 = (value_155._fields[0].get() if value_155._addressed & (1 << 0) else value_155._fields[0])
                                    if value_156 is None:
                                        raise PortableFault(1, None)
                                    value_157 = value_156.get()
                                    value_158 = (value_157._fields[0].get() if value_157._addressed & (1 << 0) else value_157._fields[0])
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158.get()
                                    value_153 = value_159
                                except PortableFault as value_160:
                                    value_152 = value_160
                                    value_153 = None
                                value_161 = local_t2p_l182_cadb927072_50
                                if value_161 is None:
                                    raise PortableFault(1, None)
                                value_162 = value_161.get()
                                value_163 = (value_162._fields[1].get() if value_162._addressed & (1 << 1) else value_162._fields[1])
                                value_164 = local_t2p_l190_f685e4f0ec_146
                                value_165 = value_163 + value_164
                                value_166 = value_165
                                if math.isnan(value_166):
                                    value_166 = 0
                                elif math.isinf(value_166):
                                    value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                                else:
                                    value_166 = int(value_166)
                                value_167 = int(value_166) & ((1 << 64) - 1)
                                value_168 = local_t2p_l185_cf50a3ed13_92.get()
                                if value_168 is None:
                                    raise PortableFault(1, None)
                                value_169 = value_168.get()
                                value_170 = local_t2p_l190_f685e4f0ec_146
                                value_171 = value_170
                                if math.isnan(value_171):
                                    value_171 = 0
                                elif math.isinf(value_171):
                                    value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
                                else:
                                    value_171 = int(value_171)
                                value_172 = int(value_171) & ((1 << 64) - 1)
                                if value_172 < 0 or value_172 >= len(value_169.cells):
                                    raise PortableFault(1, None)
                                value_173 = value_169.cells[value_172].get()
                                if value_152 is not None:
                                    raise value_152
                                if value_167 < 0 or value_167 >= len(value_153.cells):
                                    raise PortableFault(1, None)
                                value_153.cells[value_167].value = value_173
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
                                value_174 = local_t2p_l190_f685e4f0ec_146
                                value_175 = value_174 + 1.0
                                local_t2p_l190_f685e4f0ec_146 = value_175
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
                value_176 = local_t2p_l181_d33c509333_30
                raise _Return(value_176)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_b868219490(state, local_t2p_l395_a63f6b0a08_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_b868219490"
    with state._heap.frame(state, (local_t2p_l395_a63f6b0a08_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l396_9ca710b6bd_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l396_9ca710b6bd_1
                            value_4 = local_t2p_l395_a63f6b0a08_0.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_11 = None
                                try:
                                    value_13 = local_t2p_l395_a63f6b0a08_0.get()
                                    _stmt_stack[-1].append(value_13)
                                    if value_13 is None:
                                        raise PortableFault(1, None)
                                    value_14 = value_13.get()
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = local_t2p_l396_9ca710b6bd_1
                                    value_16 = value_15
                                    if math.isnan(value_16):
                                        value_16 = 0
                                    elif math.isinf(value_16):
                                        value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                                    else:
                                        value_16 = int(value_16)
                                    value_17 = int(value_16) & ((1 << 64) - 1)
                                    if value_17 < 0 or value_17 >= len(value_14.cells):
                                        raise PortableFault(1, None)
                                    value_18 = value_14.cells[value_17].get()
                                    _stmt_stack[-1].append(value_18)
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_12 = value_19
                                except PortableFault as value_20:
                                    value_11 = value_20
                                    value_12 = None
                                with _roots.heap.scope_context:
                                    try:
                                        value_21 = _Vector([], 0)
                                        local_t2p_l397_42544d1d8d_21 = _roots.bind(_Cell(value_21))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_23 = _roots.keep(local_t2p_l397_42544d1d8d_21)
                                    value_24 = value_23
                                if value_11 is not None:
                                    raise value_11
                                value_12._cell(2).value = value_24
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_25 = local_t2p_l396_9ca710b6bd_1
                                value_26 = value_25 + 1.0
                                local_t2p_l396_9ca710b6bd_1 = value_26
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
                while True:
                    try:
                        value_27 = local_t2p_l395_a63f6b0a08_0.get()
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        value_29 = len(value_28.cells)
                        value_30 = int(value_29) & ((1 << 64) - 1)
                        value_31 = float(value_30)
                        value_32 = value_31 > 0.0
                        value_33 = value_32
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_33:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l395_a63f6b0a08_0.get()
                            _stmt_stack[-1].append(value_34)
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = len(value_35.cells)
                            value_37 = int(value_36) & ((1 << 64) - 1)
                            value_38 = value_37 > 0
                            if value_38:
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l395_a63f6b0a08_0.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l395_a63f6b0a08_0.get()
                                    _stmt_stack[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = len(value_41.cells)
                                    value_43 = int(value_42) & ((1 << 64) - 1)
                                    value_44 = value_43 - 1
                                    value_45 = int(value_44) & ((1 << 64) - 1)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_46 = value_39.get()
                                    _stmt_stack[-1].append(value_46)
                                    if value_45 < 0 or value_45 > len(value_46.cells):
                                        raise PortableFault(1, None)
                                    for value_47 in value_46.cells[value_45:]:
                                        value_47.clear()
                                    del value_46.cells[value_45:]
                                except (_Return, _Thrown) as _stmt_error:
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
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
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
            return None
        except _Return as returned:
            return returned.value
