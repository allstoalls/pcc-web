# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83 = False
def fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83(state, local_t2p_l10947_3f12a48df0_0, local_t2p_l10948_f72282cabf_1, local_t2p_l10949_1ba10183fb_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83"
    global _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83, unit_01f1acaed127, unit_0aa4b586337d, unit_1b146fe98089, unit_1b75432f32d2, unit_2df50d0e8abb, unit_391e4fe6e26f, unit_4736b2670bbc, unit_5178b0ef0274, unit_5194114b9483, unit_557cc4ea44b0, unit_58fc1b143dd3, unit_59be8ace6a66, unit_6035fb4eccae, unit_6ae9d39a37b1, unit_6ffdcae5cc9e, unit_71a37082c37b, unit_9d7bd3f8a7be, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ada849b1a10f, unit_bc7c2d5d6e50, unit_c5355aa02fa6, unit_cc821871b314, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e40210403328, unit_e524ba1e0b93, unit_e5b6bd546569, unit_e90ebee151f7, unit_e956c8cc423e, unit_f0520b472821, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_f as unit_01f1acaed127
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_5 as unit_0aa4b586337d
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_1 as unit_2df50d0e8abb
        from pcc_web.runtime.units.runtime_source import browser_navigator_b6ff96c6d0 as unit_391e4fe6e26f
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_3 as unit_4736b2670bbc
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_2 as unit_5178b0ef0274
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_images_7984f087ec as unit_58fc1b143dd3
        from pcc_web.runtime.units.runtime_source import browser_animation_591d728256 as unit_59be8ace6a66
        from pcc_web.runtime.units.runtime_source import browser_inputs_fe08f3d5e5 as unit_6035fb4eccae
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_window_71fa5c7de4 as unit_6ffdcae5cc9e
        from pcc_web.runtime.units.runtime_source import browser_performance_86573b2a17 as unit_71a37082c37b
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_9 as unit_9d7bd3f8a7be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_8 as unit_ada849b1a10f
        from pcc_web.runtime.units.runtime_source import browser_abort_3d53a5b540 as unit_bc7c2d5d6e50
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_8 as unit_cc821871b314
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        from pcc_web.runtime.units.runtime_source import browser_errors_3f7897e0b9 as unit_e524ba1e0b93
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_b as unit_e5b6bd546569
        from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
        from pcc_web.runtime.units.runtime_source import browser_handlers_00d7e8a2c6 as unit_e956c8cc423e
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83 = True
    with state._heap.frame(state, (local_t2p_l10947_3f12a48df0_0, local_t2p_l10948_f72282cabf_1, local_t2p_l10949_1ba10183fb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l10950_a73436e632_3 = _roots.bind(_Cell(None, False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l10951_0f211192c0_4 = _roots.bind(_Cell(None, False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_6)
                local_t2p_l10952_264136c136_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l10953_f482536d1f_7 = _roots.bind(_Cell(None, False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l10948_f72282cabf_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10949_1ba10183fb_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _roots.keep(local_t2p_l10950_a73436e632_3)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _roots.keep(local_t2p_l10951_0f211192c0_4)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _roots.keep(local_t2p_l10952_264136c136_6)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _roots.keep(local_t2p_l10953_f482536d1f_7)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                    return _Function(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73, invoke, clone, state._function_code(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73), (state, capture0, capture1, capture2, capture3, capture4,))
                value_33 = _roots.keep(value_21(value_12, value_14, value_16, value_18, value_20))
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d(state, value_10, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l10954_9f4a77600a_35 = value_35
                _roots.scopes[-1].append(local_t2p_l10954_9f4a77600a_35)
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l10954_9f4a77600a_35
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                local_t2p_l10953_f482536d1f_7.value = _storage._store_722c8d56560652(local_t2p_l10953_f482536d1f_7.value, value_40)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l10947_3f12a48df0_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _storage._copy_722c8d56560652(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l10954_9f4a77600a_35
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                _stmt_stack[-1].append(value_46)
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_1638d5d83b(state, value_43, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l10950_a73436e632_3.value = value_49
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_e524ba1e0b93.fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8(state, value_51)
                _stmt_stack[-1].append(value_52)
                local_t2p_l10955_dc4396b00f_52 = value_52
                _roots.scopes[-1].append(local_t2p_l10955_dc4396b00f_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l10954_9f4a77600a_35
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                _stmt_stack[-1].append(value_56)
                value_57 = _storage._read_tag_722c8d56560652(value_56, _roots.operands[-1])
                value_58 = value_57 == 7
                value_59 = value_58
                if value_58:
                    value_60 = local_t2p_l10954_9f4a77600a_35
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    _stmt_stack[-1].append(value_61)
                    value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                    _stmt_stack[-1].append(value_62)
                    if value_62.tag != 7:
                        raise PortableFault(1, None)
                    value_63 = value_62._read(0)
                    _stmt_stack[-1].append(value_63)
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63.get()
                    _stmt_stack[-1].append(value_64)
                    value_65 = (value_64._fields[6].get() if value_64._addressed & (1 << 6) else value_64._fields[6])
                    _stmt_stack[-1].append(value_65)
                    value_66 = _storage._read_tag_bd2038ed2e069f(value_65, _roots.operands[-1])
                    value_67 = value_66 == 35
                    value_59 = value_67
                if value_59:
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l10954_9f4a77600a_35
                            if value_68 is None:
                                raise PortableFault(1, None)
                            value_69 = value_68.get()
                            value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                            if value_70.tag != 7:
                                raise PortableFault(1, None)
                            value_71 = value_70._read(0)
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            value_73 = (value_72._fields[6].get() if value_72._addressed & (1 << 6) else value_72._fields[6])
                            value_74 = _storage._copy_bd2038ed2e069f(value_73, False)
                            local_t2p_l10956_71cbab03a4_74 = value_74
                            _roots.scopes[-1].append(local_t2p_l10956_71cbab03a4_74)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_76 = None
                            try:
                                value_78 = local_t2p_l10954_9f4a77600a_35
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                                if value_80.tag != 7:
                                    raise PortableFault(1, None)
                                value_81 = value_80._read(0)
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81.get()
                                value_77 = value_82
                            except PortableFault as value_83:
                                value_76 = value_83
                                value_77 = None
                            value_84 = local_t2p_l10956_71cbab03a4_74
                            if value_84.tag != 35:
                                raise PortableFault(1, None)
                            value_85 = value_84._read(0)
                            value_86 = _Cell(value_85)
                            value_87 = local_t2p_l10955_dc4396b00f_52
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_88 = value_87.get()
                            value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
                            value_90 = _storage._copy_ce16abd79699d0(value_89, False)
                            value_91 = _Cell(value_90)
                            value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(35, [value_86, value_91])
                            if value_76 is not None:
                                raise value_76
                            value_77._cell(6).value = _storage._store_bd2038ed2e069f(value_77._cell(6).value, value_92)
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
                value_93 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(0.0)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_94, value_95)
                _stmt_stack[-1].append(value_96)
                local_t2p_l10957_75a51777e0_96 = value_96
                _roots.scopes[-1].append(local_t2p_l10957_75a51777e0_96)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = local_t2p_l10954_9f4a77600a_35
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100.get()
                _stmt_stack[-1].append(value_101)
                value_102 = (value_101._fields[0].get() if value_101._addressed & (1 << 0) else value_101._fields[0])
                _stmt_stack[-1].append(value_102)
                value_103 = _storage._copy_722c8d56560652(value_102, False)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_ea85e496d1(state, value_99, value_104)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_106 = local_t2p_l10954_9f4a77600a_35
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l10957_75a51777e0_96
                value_109 = _storage._copy_722c8d56560652(value_108, False)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5(state, value_107, value_110)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_112 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l10953_f482536d1f_7.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _storage._copy_722c8d56560652(value_114, False)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f(state, value_113, value_116)
                _stmt_stack[-1].append(value_117)
                local_t2p_l10952_264136c136_6.value = _storage._store_722c8d56560652(local_t2p_l10952_264136c136_6.value, value_117)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_118 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l10954_9f4a77600a_35
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120.get()
                _stmt_stack[-1].append(value_121)
                value_122 = (value_121._fields[0].get() if value_121._addressed & (1 << 0) else value_121._fields[0])
                _stmt_stack[-1].append(value_122)
                value_123 = _storage._copy_722c8d56560652(value_122, False)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = local_t2p_l10948_f72282cabf_1.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = local_t2p_l10954_9f4a77600a_35
                if value_127 is None:
                    raise PortableFault(1, None)
                value_128 = value_127.get()
                _stmt_stack[-1].append(value_128)
                value_129 = (value_128._fields[3].get() if value_128._addressed & (1 << 3) else value_128._fields[3])
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85(state, value_119, value_124, value_126, value_130)
                _stmt_stack[-1].append(value_131)
                local_t2p_l10958_0eaecca79b_131 = value_131
                _roots.scopes[-1].append(local_t2p_l10958_0eaecca79b_131)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_133 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("FontFaceSet")
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(True)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_134, value_135, value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_138, value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_142)
                _stmt_stack[-1].append(value_143)
                local_t2p_l10959_ead0babd4a_143 = value_143
                _roots.scopes[-1].append(local_t2p_l10959_ead0babd4a_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_145 = local_t2p_l10959_ead0babd4a_143
                value_146 = _storage._read_tag_722c8d56560652(value_145, _roots.operands[-1])
                value_147 = value_146 == 7
                if value_147:
                    try:
                        value_148 = None
                        try:
                            value_150 = local_t2p_l10959_ead0babd4a_143
                            if value_150.tag != 7:
                                raise PortableFault(1, None)
                            value_151 = value_150._read(0)
                            if value_151 is None:
                                raise PortableFault(1, None)
                            value_152 = value_151.get()
                            value_149 = value_152
                        except PortableFault as value_153:
                            value_148 = value_153
                            value_149 = None
                        if value_148 is not None:
                            raise value_148
                        value_149._cell(10).value = True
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
                value_154 = local_t2p_l10958_0eaecca79b_131
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = local_t2p_l10959_ead0babd4a_143
                value_157 = _storage._copy_722c8d56560652(value_156, False)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_155, value_158)
                _stmt_stack[-1].append(value_159)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_160 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell("Document")
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(True)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_161, value_162, value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell("fonts")
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell("get")
                _stmt_stack[-1].append(value_168)
                value_169 = _roots.keep(local_t2p_l10950_a73436e632_3)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = local_t2p_l10959_ead0babd4a_143
                value_172 = _storage._copy_722c8d56560652(value_171, False)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                def value_174(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_175 = capture0.get()
                        value_176 = _Cell(value_175)
                        value_177 = capture1.get()
                        value_178 = _storage._copy_722c8d56560652(value_177, True)
                        value_179 = _Cell(value_178)
                        return value_174(value_176, value_179)
                    return _Function(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5, invoke, clone, state._function_code(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5), (state, capture0, capture1,))
                value_180 = _roots.keep(value_174(value_170, value_173))
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_165, value_166, value_167, value_168, value_181)
                _stmt_stack[-1].append(value_182)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_183 = local_t2p_l10958_0eaecca79b_131
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab(state, value_184)
                _stmt_stack[-1].append(value_185)
                local_t2p_l10951_0f211192c0_4.value = value_185
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_186 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_6035fb4eccae.fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_2a79483cd5(state, value_187)
                _stmt_stack[-1].append(value_188)
                local_t2p_l10960_abe884cfb2_188 = value_188
                _roots.scopes[-1].append(local_t2p_l10960_abe884cfb2_188)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_190 = local_t2p_l10958_0eaecca79b_131
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_e956c8cc423e.fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c(state, value_191)
                _stmt_stack[-1].append(value_192)
                local_t2p_l10961_457e4c8371_192 = value_192
                _roots.scopes[-1].append(local_t2p_l10961_457e4c8371_192)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_194 = local_t2p_l10958_0eaecca79b_131
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515(state, value_195)
                _stmt_stack[-1].append(value_196)
                local_t2p_l10962_7f1a9838dc_196 = value_196
                _roots.scopes[-1].append(local_t2p_l10962_7f1a9838dc_196)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_200 = local_t2p_l10960_abe884cfb2_188
                    if value_200 is None:
                        raise PortableFault(1, None)
                    value_201 = value_200.get()
                    _stmt_stack[-1].append(value_201)
                    value_199 = value_201
                except PortableFault as value_202:
                    value_198 = value_202
                    value_199 = None
                value_203 = local_t2p_l10962_7f1a9838dc_196
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                def value_205(capture0):
                    def invoke(argument1):
                        return unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8b8e49827f(state, capture0, _Cell(argument1))
                    def clone():
                        value_206 = capture0.get()
                        value_207 = _Cell(value_206)
                        return value_205(value_207)
                    return _Function(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8b8e49827f, invoke, clone, state._function_code(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8b8e49827f), (state, capture0,))
                value_208 = _roots.keep(value_205(value_204))
                if value_198 is not None:
                    raise value_198
                value_199._cell(2).value = value_208
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_209 = None
                try:
                    value_211 = local_t2p_l10960_abe884cfb2_188
                    if value_211 is None:
                        raise PortableFault(1, None)
                    value_212 = value_211.get()
                    _stmt_stack[-1].append(value_212)
                    value_210 = value_212
                except PortableFault as value_213:
                    value_209 = value_213
                    value_210 = None
                value_214 = local_t2p_l10962_7f1a9838dc_196
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                def value_216(capture0):
                    def invoke(argument1):
                        return unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9f7ec197b0(state, capture0, _Cell(argument1))
                    def clone():
                        value_217 = capture0.get()
                        value_218 = _Cell(value_217)
                        return value_216(value_218)
                    return _Function(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9f7ec197b0, invoke, clone, state._function_code(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9f7ec197b0), (state, capture0,))
                value_219 = _roots.keep(value_216(value_215))
                if value_209 is not None:
                    raise value_209
                value_210._cell(3).value = value_219
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_220 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_220)
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221(state, value_221)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_223 = local_t2p_l10947_3f12a48df0_0.get()
                _stmt_stack[-1].append(value_223)
                value_224 = _storage._copy_722c8d56560652(value_223, False)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("images")
                _stmt_stack[-1].append(value_226)
                value_227 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_225, value_226)
                _stmt_stack[-1].append(value_227)
                local_t2p_l10963_0ee733e884_227 = value_227
                _roots.scopes[-1].append(local_t2p_l10963_0ee733e884_227)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_229 = local_t2p_l10963_0ee733e884_227
                value_230 = _storage._read_tag_722c8d56560652(value_229, _roots.operands[-1])
                value_231 = value_230 != 0
                if value_231:
                    _stmt_stack.append([])
                    try:
                        value_232 = local_t2p_l10951_0f211192c0_4.get()
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = local_t2p_l10963_0ee733e884_227
                        value_235 = _storage._copy_722c8d56560652(value_234, False)
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImageC_480e39a651(state, value_233, value_236)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_238 = local_t2p_l10958_0eaecca79b_131
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = unit_bc7c2d5d6e50.fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4(state, value_239)
                _stmt_stack[-1].append(value_240)
                local_t2p_l10964_573bc28662_240 = value_240
                _roots.scopes[-1].append(local_t2p_l10964_573bc28662_240)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_242 = local_t2p_l10958_0eaecca79b_131
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = unit_71a37082c37b.fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c(state, value_243)
                _stmt_stack[-1].append(value_244)
                local_t2p_l10965_8221dadab7_244 = value_244
                _roots.scopes[-1].append(local_t2p_l10965_8221dadab7_244)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_246 = local_t2p_l10965_8221dadab7_244
                value_247 = _storage._copy_722c8d56560652(value_246, False)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell("now")
                _stmt_stack[-1].append(value_249)
                value_250 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_248, value_249)
                _stmt_stack[-1].append(value_250)
                local_t2p_l10966_df2a2d54e1_250 = value_250
                _roots.scopes[-1].append(local_t2p_l10966_df2a2d54e1_250)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_252 = local_t2p_l10958_0eaecca79b_131
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = unit_59be8ace6a66.fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0(state, value_253)
                _stmt_stack[-1].append(value_254)
                local_t2p_l10967_477632d4fe_254 = value_254
                _roots.scopes[-1].append(local_t2p_l10967_477632d4fe_254)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_256 = None
                try:
                    value_258 = local_t2p_l10967_477632d4fe_254
                    if value_258 is None:
                        raise PortableFault(1, None)
                    value_259 = value_258.get()
                    _stmt_stack[-1].append(value_259)
                    value_257 = value_259
                except PortableFault as value_260:
                    value_256 = value_260
                    value_257 = None
                value_261 = local_t2p_l10965_8221dadab7_244
                value_262 = _storage._copy_722c8d56560652(value_261, False)
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell(value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = local_t2p_l10966_df2a2d54e1_250
                value_265 = _storage._copy_722c8d56560652(value_264, False)
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                def value_267(capture0, capture1):
                    def invoke():
                        return unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ed07b07a43(state, capture0, capture1)
                    def clone():
                        value_268 = capture0.get()
                        value_269 = _storage._copy_722c8d56560652(value_268, True)
                        value_270 = _Cell(value_269)
                        value_271 = capture1.get()
                        value_272 = _storage._copy_722c8d56560652(value_271, True)
                        value_273 = _Cell(value_272)
                        return value_267(value_270, value_273)
                    return _Function(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ed07b07a43, invoke, clone, state._function_code(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ed07b07a43), (state, capture0, capture1,))
                value_274 = _roots.keep(value_267(value_263, value_266))
                if value_256 is not None:
                    raise value_256
                value_257._cell(6).value = value_274
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_275 = local_t2p_l10958_0eaecca79b_131
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = unit_391e4fe6e26f.fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda(state, value_276)
                _stmt_stack[-1].append(value_277)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_278 = local_t2p_l10958_0eaecca79b_131
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641(state, value_279)
                _stmt_stack[-1].append(value_280)
                local_t2p_l10968_6a74e495af_280 = value_280
                _roots.scopes[-1].append(local_t2p_l10968_6a74e495af_280)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_282 = local_t2p_l10958_0eaecca79b_131
                value_283 = _Cell(value_282)
                _stmt_stack[-1].append(value_283)
                value_284 = unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4(state, value_283)
                _stmt_stack[-1].append(value_284)
                local_t2p_l10969_f927b9b55b_284 = value_284
                _roots.scopes[-1].append(local_t2p_l10969_f927b9b55b_284)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_286 = local_t2p_l10954_9f4a77600a_35
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = local_t2p_l10958_0eaecca79b_131
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5(state, value_287, value_289)
                _stmt_stack[-1].append(value_290)
                local_t2p_l10970_1990701354_290 = value_290
                _roots.scopes[-1].append(local_t2p_l10970_1990701354_290)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_292 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_292)
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_xmlPars_7c88480eb2(state, value_293)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_295 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_295)
                value_296 = _Cell(value_295)
                _stmt_stack[-1].append(value_296)
                value_297 = local_t2p_l10958_0eaecca79b_131
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_mutatio_fe48285389(state, value_296, value_298)
                _stmt_stack[-1].append(value_299)
                local_t2p_l10971_a19199d422_299 = value_299
                _roots.scopes[-1].append(local_t2p_l10971_a19199d422_299)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_301 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_301)
                value_302 = _Cell(value_301)
                _stmt_stack[-1].append(value_302)
                value_303 = local_t2p_l10962_7f1a9838dc_196
                value_304 = _Cell(value_303)
                _stmt_stack[-1].append(value_304)
                def value_305(capture0):
                    def invoke(argument1):
                        return unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad15d4670(state, capture0, _Cell(argument1))
                    def clone():
                        value_306 = capture0.get()
                        value_307 = _Cell(value_306)
                        return value_305(value_307)
                    return _Function(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad15d4670, invoke, clone, state._function_code(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad15d4670), (state, capture0,))
                value_308 = _roots.keep(value_305(value_304))
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890(state, value_302, value_309)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_311 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell(value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_browser_833f207818(state, value_312)
                _stmt_stack[-1].append(value_313)
                local_t2p_l10972_9ad71b7c8c_313 = value_313
                _roots.scopes[-1].append(local_t2p_l10972_9ad71b7c8c_313)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_315 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_315)
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = local_t2p_l10972_9ad71b7c8c_313
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_resizeO_8b376636b5(state, value_316, value_318)
                _stmt_stack[-1].append(value_319)
                local_t2p_l10973_0295534820_319 = value_319
                _roots.scopes[-1].append(local_t2p_l10973_0295534820_319)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_321 = _Vector([], 0)
                        local_t2p_l10974_1b2aace083_321 = _roots.bind(_Cell(value_321))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_323 = _roots.keep(local_t2p_l10974_1b2aace083_321)
                    value_324 = value_323
                local_t2p_l10975_5a95fe33d1_324 = value_324
                _roots.scopes[-1].append(local_t2p_l10975_5a95fe33d1_324)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_326 = _Vector([], 0)
                        local_t2p_l10976_6f00eced28_326 = _roots.bind(_Cell(value_326))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_328 = _roots.keep(local_t2p_l10976_6f00eced28_326)
                    value_329 = value_328
                local_t2p_l10977_a08e4aa478_329 = value_329
                _roots.scopes[-1].append(local_t2p_l10977_a08e4aa478_329)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_331 = local_t2p_l10958_0eaecca79b_131
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = local_t2p_l10977_a08e4aa478_329
                value_334 = _Cell(value_333)
                _stmt_stack[-1].append(value_334)
                value_335 = local_t2p_l10972_9ad71b7c8c_313
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                def value_337(capture0):
                    def invoke(argument1):
                        return unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0e66499fa6(state, capture0, _Cell(argument1))
                    def clone():
                        value_338 = capture0.get()
                        value_339 = _Cell(value_338)
                        return value_337(value_339)
                    return _Function(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0e66499fa6, invoke, clone, state._function_code(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0e66499fa6), (state, capture0,))
                value_340 = _roots.keep(value_337(value_336))
                value_341 = _Cell(value_340)
                _stmt_stack[-1].append(value_341)
                value_342 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289(state, value_332, value_334, value_341)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_343 = None
                try:
                    value_345 = local_t2p_l10972_9ad71b7c8c_313
                    if value_345 is None:
                        raise PortableFault(1, None)
                    value_346 = value_345.get()
                    _stmt_stack[-1].append(value_346)
                    value_344 = value_346
                except PortableFault as value_347:
                    value_343 = value_347
                    value_344 = None
                value_348 = local_t2p_l10950_a73436e632_3.get()
                _stmt_stack[-1].append(value_348)
                if value_348 is None:
                    raise PortableFault(1, None)
                value_349 = value_348.get()
                _stmt_stack[-1].append(value_349)
                value_350 = (value_349._fields[0].get() if value_349._addressed & (1 << 0) else value_349._fields[0])
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell(value_350)
                _stmt_stack[-1].append(value_351)
                value_352 = local_t2p_l10977_a08e4aa478_329
                value_353 = _Cell(value_352)
                _stmt_stack[-1].append(value_353)
                value_354 = local_t2p_l10954_9f4a77600a_35
                value_355 = _Cell(value_354)
                _stmt_stack[-1].append(value_355)
                value_356 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4(state, value_351, value_353, value_355)
                _stmt_stack[-1].append(value_356)
                if value_343 is not None:
                    raise value_343
                value_344._cell(1).value = value_356
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_357 = local_t2p_l10954_9f4a77600a_35
                        value_358 = local_t2p_l10950_a73436e632_3.get()
                        _stmt_stack[-1].append(value_358)
                        value_359 = local_t2p_l10957_75a51777e0_96
                        value_360 = _storage._copy_722c8d56560652(value_359, False)
                        _stmt_stack[-1].append(value_360)
                        value_361 = local_t2p_l10958_0eaecca79b_131
                        value_362 = local_t2p_l10955_dc4396b00f_52
                        value_363 = local_t2p_l10968_6a74e495af_280
                        value_364 = local_t2p_l10975_5a95fe33d1_324
                        value_365 = local_t2p_l10951_0f211192c0_4.get()
                        _stmt_stack[-1].append(value_365)
                        value_366 = local_t2p_l10960_abe884cfb2_188
                        value_367 = local_t2p_l10961_457e4c8371_192
                        value_368 = local_t2p_l10962_7f1a9838dc_196
                        value_369 = local_t2p_l10967_477632d4fe_254
                        value_370 = local_t2p_l10977_a08e4aa478_329
                        value_371 = local_t2p_l10970_1990701354_290
                        value_372 = local_t2p_l10973_0295534820_319
                        value_373 = local_t2p_l10972_9ad71b7c8c_313
                        value_374 = _roots.keep(local_t2p_l10950_a73436e632_3)
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = _roots.keep(local_t2p_l10951_0f211192c0_4)
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = local_t2p_l10958_0eaecca79b_131
                        value_379 = _Cell(value_378)
                        _stmt_stack[-1].append(value_379)
                        value_380 = local_t2p_l10960_abe884cfb2_188
                        value_381 = _Cell(value_380)
                        _stmt_stack[-1].append(value_381)
                        value_382 = local_t2p_l10961_457e4c8371_192
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = local_t2p_l10962_7f1a9838dc_196
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = local_t2p_l10964_573bc28662_240
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = local_t2p_l10967_477632d4fe_254
                        value_389 = _Cell(value_388)
                        _stmt_stack[-1].append(value_389)
                        value_390 = local_t2p_l10968_6a74e495af_280
                        value_391 = _Cell(value_390)
                        _stmt_stack[-1].append(value_391)
                        value_392 = local_t2p_l10969_f927b9b55b_284
                        value_393 = _Cell(value_392)
                        _stmt_stack[-1].append(value_393)
                        value_394 = local_t2p_l10970_1990701354_290
                        value_395 = _Cell(value_394)
                        _stmt_stack[-1].append(value_395)
                        value_396 = local_t2p_l10971_a19199d422_299
                        value_397 = _Cell(value_396)
                        _stmt_stack[-1].append(value_397)
                        value_398 = local_t2p_l10973_0295534820_319
                        value_399 = _Cell(value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = local_t2p_l10975_5a95fe33d1_324
                        value_401 = _Cell(value_400)
                        _stmt_stack[-1].append(value_401)
                        value_402 = local_t2p_l10977_a08e4aa478_329
                        value_403 = _Cell(value_402)
                        _stmt_stack[-1].append(value_403)
                        def value_404(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14):
                            def invoke():
                                return unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4637a86a70(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14)
                            def clone():
                                value_405 = capture0.get()
                                value_406 = _Cell(value_405)
                                value_407 = capture1.get()
                                value_408 = _Cell(value_407)
                                value_409 = capture2.get()
                                value_410 = _Cell(value_409)
                                value_411 = capture3.get()
                                value_412 = _Cell(value_411)
                                value_413 = capture4.get()
                                value_414 = _Cell(value_413)
                                value_415 = capture5.get()
                                value_416 = _Cell(value_415)
                                value_417 = capture6.get()
                                value_418 = _Cell(value_417)
                                value_419 = capture7.get()
                                value_420 = _Cell(value_419)
                                value_421 = capture8.get()
                                value_422 = _Cell(value_421)
                                value_423 = capture9.get()
                                value_424 = _Cell(value_423)
                                value_425 = capture10.get()
                                value_426 = _Cell(value_425)
                                value_427 = capture11.get()
                                value_428 = value_427.clone() if value_427 is not None else None
                                value_429 = _Cell(value_428)
                                value_430 = capture12.get()
                                value_431 = _Cell(value_430)
                                value_432 = capture13.get()
                                value_433 = _Cell(value_432)
                                value_434 = capture14.get()
                                value_435 = _Cell(value_434)
                                return value_404(value_406, value_408, value_410, value_412, value_414, value_416, value_418, value_420, value_422, value_424, value_426, value_429, value_431, value_433, value_435)
                            return _Function(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4637a86a70, invoke, clone, state._function_code(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4637a86a70), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14,))
                        value_436 = _roots.keep(value_404(value_375, value_377, value_379, value_381, value_383, value_385, value_387, value_389, value_391, value_393, value_395, value_397, value_399, value_401, value_403))
                        value_437 = _roots.keep(unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_JsBrows_f929129fb3(value_357, value_358, value_360, value_361, value_362, value_363, value_364, value_365, value_366, value_367, value_368, value_369, value_370, value_371, value_372, value_373, value_436))
                        local_t2p_l10978_23c942749e_437 = _roots.bind(_Cell(value_437))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_439 = _roots.keep(local_t2p_l10978_23c942749e_437)
                    value_440 = value_439
                _roots.operands[0].append(value_440)
                return value_440
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_document_owner_ts_scrollG_85c668f6b3 = False
def fn_t2p_rt_browser_document_owner_ts_scrollG_85c668f6b3(state, local_t2p_l11040_077d0e86d2_0, local_t2p_l11041_00b1f4dcf1_1) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_scrollG_85c668f6b3"
    global _linked_fn_t2p_rt_browser_document_owner_ts_scrollG_85c668f6b3, unit_0d29f8aebc7c, unit_0f728021a670, unit_1b146fe98089, unit_4736b2670bbc, unit_53e69988cd49, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_document_owner_ts_scrollG_85c668f6b3:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_e as unit_0d29f8aebc7c
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_0 as unit_0f728021a670
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_3 as unit_4736b2670bbc
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_7 as unit_53e69988cd49
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_document_owner_ts_scrollG_85c668f6b3 = True
    with state._heap.frame(state, (local_t2p_l11040_077d0e86d2_0, local_t2p_l11041_00b1f4dcf1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11040_077d0e86d2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("Element")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_4, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l11042_2173e317d3_7 = value_7
                _roots.scopes[-1].append(local_t2p_l11042_2173e317d3_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l11040_077d0e86d2_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l11041_00b1f4dcf1_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5, argument6):
                        return unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_bae0cbf74e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        return value_13(value_15, value_17)
                    return _Function(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_bae0cbf74e, invoke, clone, state._function_code(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_bae0cbf74e), (state, capture0, capture1,))
                value_18 = _roots.keep(value_13(value_10, value_12))
                local_t2p_l11043_62a38fe542_18 = value_18
                _roots.scopes[-1].append(local_t2p_l11043_62a38fe542_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l11041_00b1f4dcf1_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11043_62a38fe542_18
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d0ad0498c9(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = value_27.clone() if value_27 is not None else None
                        value_29 = _Cell(value_28)
                        return value_24(value_26, value_29)
                    return _Function(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d0ad0498c9, invoke, clone, state._function_code(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d0ad0498c9), (state, capture0, capture1,))
                value_30 = _roots.keep(value_24(value_21, value_23))
                local_t2p_l11044_5ea79c2e49_30 = value_30
                _roots.scopes[-1].append(local_t2p_l11044_5ea79c2e49_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                def value_32():
                    def invoke(argument0):
                        return unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_51a7e47609(state, _Cell(argument0))
                    def clone():
                        return value_32()
                    return _Function(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_51a7e47609, invoke, clone, state._function_code(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_51a7e47609), (state, ))
                value_33 = _roots.keep(value_32())
                local_t2p_l11045_398a1ff2a4_33 = value_33
                _roots.scopes[-1].append(local_t2p_l11045_398a1ff2a4_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_35 = [_Cell(item) for item in ("scrollWidth", "scrollHeight", "scrollLeft", "scrollTop",)]
                        value_36 = _Vector(value_35, 4)
                        local_t2p_l11046_ff36e0e75d_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l11046_ff36e0e75d_36)
                    value_39 = value_38
                local_t2p_l11047_22ce669dfa_39 = value_39
                _roots.scopes[-1].append(local_t2p_l11047_22ce669dfa_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l11048_6cfbc75815_40 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_42 = local_t2p_l11048_6cfbc75815_40
                            value_43 = local_t2p_l11047_22ce669dfa_39
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            value_45 = len(value_44.cells)
                            value_46 = int(value_45) & ((1 << 64) - 1)
                            value_47 = float(value_46)
                            value_48 = value_42 < value_47
                            value_49 = value_48
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_49:
                            break
                        try:
                            try:
                                value_50 = local_t2p_l11047_22ce669dfa_39
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                value_52 = local_t2p_l11048_6cfbc75815_40
                                value_53 = value_52
                                if math.isnan(value_53):
                                    value_53 = 0
                                elif math.isinf(value_53):
                                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                else:
                                    value_53 = int(value_53)
                                value_54 = int(value_53) & ((1 << 64) - 1)
                                if value_54 < 0 or value_54 >= len(value_51.cells):
                                    raise PortableFault(1, None)
                                value_55 = value_51.cells[value_54].get()
                                local_t2p_l11049_ecdd931622_55 = value_55
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_57 = local_t2p_l11048_6cfbc75815_40
                                local_t2p_l11050_0208f6a64c_57 = value_57
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_59 = local_t2p_l11042_2173e317d3_7
                                value_60 = _storage._copy_722c8d56560652(value_59, False)
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell("Element.prototype")
                                _stmt_stack[-1].append(value_62)
                                value_63 = local_t2p_l11049_ecdd931622_55
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell("get")
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l11040_077d0e86d2_0.get()
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = local_t2p_l11043_62a38fe542_18
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = local_t2p_l11050_0208f6a64c_57
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                def value_72(capture0, capture1, capture2):
                                    def invoke(argument3, argument4):
                                        return unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_19da39b32c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_73 = capture0.get()
                                        value_74 = _Cell(value_73)
                                        value_75 = capture1.get()
                                        value_76 = value_75.clone() if value_75 is not None else None
                                        value_77 = _Cell(value_76)
                                        value_78 = capture2.get()
                                        value_79 = _Cell(value_78)
                                        return value_72(value_74, value_77, value_79)
                                    return _Function(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_19da39b32c, invoke, clone, state._function_code(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_19da39b32c), (state, capture0, capture1, capture2,))
                                value_80 = _roots.keep(value_72(value_67, value_69, value_71))
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_61, value_62, value_64, value_65, value_81)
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
                                value_83 = local_t2p_l11050_0208f6a64c_57
                                value_84 = value_83 >= 2.0
                                if value_84:
                                    with _roots.heap.statement_context:
                                        value_85 = local_t2p_l11042_2173e317d3_7
                                        value_86 = _storage._copy_722c8d56560652(value_85, False)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = _Cell("Element.prototype")
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = local_t2p_l11049_ecdd931622_55
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell("set")
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = local_t2p_l11040_077d0e86d2_0.get()
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = _Cell(value_92)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = local_t2p_l11044_5ea79c2e49_30
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = local_t2p_l11045_398a1ff2a4_33
                                        value_97 = _Cell(value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = local_t2p_l11050_0208f6a64c_57
                                        value_99 = _Cell(value_98)
                                        _stmt_stack[-1].append(value_99)
                                        def value_100(capture0, capture1, capture2, capture3):
                                            def invoke(argument4, argument5):
                                                return unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0bdb1a178a(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_101 = capture0.get()
                                                value_102 = _Cell(value_101)
                                                value_103 = capture1.get()
                                                value_104 = value_103.clone() if value_103 is not None else None
                                                value_105 = _Cell(value_104)
                                                value_106 = capture2.get()
                                                value_107 = value_106.clone() if value_106 is not None else None
                                                value_108 = _Cell(value_107)
                                                value_109 = capture3.get()
                                                value_110 = _Cell(value_109)
                                                return value_100(value_102, value_105, value_108, value_110)
                                            return _Function(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0bdb1a178a, invoke, clone, state._function_code(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0bdb1a178a), (state, capture0, capture1, capture2, capture3,))
                                        value_111 = _roots.keep(value_100(value_93, value_95, value_97, value_99))
                                        value_112 = _Cell(value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_87, value_88, value_90, value_91, value_112)
                                        _stmt_stack[-1].append(value_113)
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
                                value_114 = local_t2p_l11048_6cfbc75815_40
                                value_115 = value_114 + 1.0
                                local_t2p_l11048_6cfbc75815_40 = value_115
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
                    try:
                        value_116 = _Cell("scroll")
                        value_117 = _Cell("scrollTo")
                        value_118 = _Cell("scrollBy")
                        value_119 = _Vector([value_116, value_117, value_118], 3)
                        local_t2p_l11051_20fda4b4b6_119 = _roots.bind(_Cell(value_119))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_121 = _roots.keep(local_t2p_l11051_20fda4b4b6_119)
                    value_122 = value_121
                local_t2p_l11052_84227bc009_122 = value_122
                _roots.scopes[-1].append(local_t2p_l11052_84227bc009_122)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l11053_c863253c3e_123 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_125 = local_t2p_l11053_c863253c3e_123
                            value_126 = local_t2p_l11052_84227bc009_122
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126.get()
                            value_128 = len(value_127.cells)
                            value_129 = int(value_128) & ((1 << 64) - 1)
                            value_130 = float(value_129)
                            value_131 = value_125 < value_130
                            value_132 = value_131
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_132:
                            break
                        try:
                            try:
                                value_133 = local_t2p_l11052_84227bc009_122
                                if value_133 is None:
                                    raise PortableFault(1, None)
                                value_134 = value_133.get()
                                value_135 = local_t2p_l11053_c863253c3e_123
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
                                local_t2p_l11054_cbeb9b5e04_138 = value_138
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_140 = local_t2p_l11042_2173e317d3_7
                                value_141 = _storage._copy_722c8d56560652(value_140, False)
                                _stmt_stack[-1].append(value_141)
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell("Element.prototype")
                                _stmt_stack[-1].append(value_143)
                                value_144 = local_t2p_l11054_cbeb9b5e04_138
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell("value")
                                _stmt_stack[-1].append(value_146)
                                value_147 = local_t2p_l11040_077d0e86d2_0.get()
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = local_t2p_l11043_62a38fe542_18
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = local_t2p_l11044_5ea79c2e49_30
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = local_t2p_l11045_398a1ff2a4_33
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = local_t2p_l11054_cbeb9b5e04_138
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                def value_157(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_7734096c46(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_158 = capture0.get()
                                        value_159 = _Cell(value_158)
                                        value_160 = capture1.get()
                                        value_161 = value_160.clone() if value_160 is not None else None
                                        value_162 = _Cell(value_161)
                                        value_163 = capture2.get()
                                        value_164 = value_163.clone() if value_163 is not None else None
                                        value_165 = _Cell(value_164)
                                        value_166 = capture3.get()
                                        value_167 = value_166.clone() if value_166 is not None else None
                                        value_168 = _Cell(value_167)
                                        value_169 = capture4.get()
                                        value_170 = _Cell(value_169)
                                        return value_157(value_159, value_162, value_165, value_168, value_170)
                                    return _Function(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_7734096c46, invoke, clone, state._function_code(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_7734096c46), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_171 = _roots.keep(value_157(value_148, value_150, value_152, value_154, value_156))
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_142, value_143, value_145, value_146, value_172)
                                _stmt_stack[-1].append(value_173)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_174 = local_t2p_l11053_c863253c3e_123
                                value_175 = value_174 + 1.0
                                local_t2p_l11053_c863253c3e_123 = value_175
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26(state, local_t2p_l11124_decbe62d8a_0, local_t2p_l11125_ea7cf4aa06_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26 = True
    with state._heap.frame(state, (local_t2p_l11124_decbe62d8a_0, local_t2p_l11125_ea7cf4aa06_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Illegal constructor")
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27(state, local_t2p_l11128_6d0316f0d6_0, local_t2p_l11129_9b9db56cd1_1, local_t2p_l11130_e99792c043_2, local_t2p_l11131_eef26b5965_3, local_t2p_l11132_dda90254ea_4, local_t2p_l11133_b416b5559e_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27, unit_3c889f07539d, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27:
        from pcc_js.runtime.units.runtime_source import host_entropy_c305c098f9 as unit_3c889f07539d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27 = True
    with state._heap.frame(state, (local_t2p_l11128_6d0316f0d6_0, local_t2p_l11129_9b9db56cd1_1, local_t2p_l11130_e99792c043_2, local_t2p_l11131_eef26b5965_3, local_t2p_l11132_dda90254ea_4, local_t2p_l11133_b416b5559e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11132_dda90254ea_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l11129_9b9db56cd1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_9, value_12)
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        raise _Return(value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l11134_117de8db41_16 = "Failed to execute 'getRandomValues' on 'Crypto': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l11133_b416b5559e_5.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = len(value_19.cells)
                value_21 = int(value_20) & ((1 << 64) - 1)
                value_22 = float(value_21)
                value_23 = value_22 == 0.0
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l11134_117de8db41_16
                        value_25 = value_24 + "1 argument required, but only 0 present."
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_26)
                        _stmt_stack[-1].append(value_27)
                        raise _Return(value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l11133_b416b5559e_5.get()
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = 0.0
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                if value_31 < 0 or value_31 >= len(value_29.cells):
                    raise PortableFault(1, None)
                value_32 = value_29.cells[value_31].get()
                value_33 = _storage._copy_722c8d56560652(value_32, False)
                local_t2p_l11135_cfd6bbe7ff_33 = value_33
                _roots.scopes[-1].append(local_t2p_l11135_cfd6bbe7ff_33)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l11135_cfd6bbe7ff_33
                value_36 = _storage._read_tag_722c8d56560652(value_35, _roots.operands[-1])
                value_37 = value_36 != 7
                value_38 = value_37
                if not value_37:
                    value_39 = local_t2p_l11135_cfd6bbe7ff_33
                    if value_39.tag != 7:
                        raise PortableFault(1, None)
                    value_40 = value_39._read(0)
                    _stmt_stack[-1].append(value_40)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = (value_41._fields[6].get() if value_41._addressed & (1 << 6) else value_41._fields[6])
                    _stmt_stack[-1].append(value_42)
                    value_43 = _storage._read_tag_bd2038ed2e069f(value_42, _roots.operands[-1])
                    value_44 = value_43 != 33
                    value_38 = value_44
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l11134_117de8db41_16
                        value_46 = value_45 + "parameter 1 is not of type 'ArrayBufferView'."
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_47)
                        _stmt_stack[-1].append(value_48)
                        raise _Return(value_48)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l11135_cfd6bbe7ff_33
                if value_49.tag != 7:
                    raise PortableFault(1, None)
                value_50 = value_49._read(0)
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                value_52 = (value_51._fields[6].get() if value_51._addressed & (1 << 6) else value_51._fields[6])
                if value_52.tag != 33:
                    raise PortableFault(1, None)
                value_53 = value_52._read(0)
                local_t2p_l11136_0f8fab7478_53 = value_53
                _roots.scopes[-1].append(local_t2p_l11136_0f8fab7478_53)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l11136_0f8fab7478_53
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _stmt_stack[-1].append(value_56)
                value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                value_58 = value_57 == 3.0
                if value_58:
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l11128_6d0316f0d6_0.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell("TypeMismatchError")
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l11134_117de8db41_16
                        value_63 = value_62 + "The provided ArrayBufferView is of type 'Float64', which is not an integer array type."
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_60, value_61, value_64)
                        _stmt_stack[-1].append(value_65)
                        raise _Thrown("_exception_722c8d56560652", value_65, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l11136_0f8fab7478_53
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = (value_67._fields[2].get() if value_67._addressed & (1 << 2) else value_67._fields[2])
                value_69 = local_t2p_l11136_0f8fab7478_53
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[3].get() if value_70._addressed & (1 << 3) else value_70._fields[3])
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypedElementSize_53290__0194a8fb65(state, value_72)
                value_74 = value_68 * value_73
                local_t2p_l11137_7f5bdd8a6b_74 = value_74
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = local_t2p_l11137_7f5bdd8a6b_74
                value_77 = value_76 > 65536.0
                if value_77:
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l11128_6d0316f0d6_0.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("QuotaExceededError")
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l11134_117de8db41_16
                        value_82 = value_81 + "The ArrayBufferView's byte length ("
                        value_83 = local_t2p_l11137_7f5bdd8a6b_74
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_86)
                        value_88 = value_82 + value_87
                        value_89 = value_88 + ") exceeds the number of bytes of entropy available via this API (65536)."
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_79, value_80, value_90)
                        _stmt_stack[-1].append(value_91)
                        raise _Thrown("_exception_722c8d56560652", value_91, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_92 = _Vector([], 0)
                        local_t2p_l11138_6242ee867f_92 = _roots.bind(_Cell(value_92))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_94 = _roots.keep(local_t2p_l11138_6242ee867f_92)
                    value_95 = value_94
                local_t2p_l11139_84766e5a58_95 = _roots.bind(_Cell(value_95))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_97 = local_t2p_l11139_84766e5a58_95.get()
                        if value_97 is None:
                            raise PortableFault(1, None)
                        value_98 = value_97.get()
                        value_99 = len(value_98.cells)
                        value_100 = int(value_99) & ((1 << 64) - 1)
                        value_101 = float(value_100)
                        value_102 = local_t2p_l11137_7f5bdd8a6b_74
                        value_103 = value_101 < value_102
                        value_104 = value_103
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_104:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_105 = local_t2p_l11137_7f5bdd8a6b_74
                                value_106 = local_t2p_l11139_84766e5a58_95.get()
                                if value_106 is None:
                                    raise PortableFault(1, None)
                                value_107 = value_106.get()
                                value_108 = len(value_107.cells)
                                value_109 = int(value_108) & ((1 << 64) - 1)
                                value_110 = float(value_109)
                                value_111 = value_105 - value_110
                                local_t2p_l11140_c77a1e552e_111 = value_111
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_113 = local_t2p_l11140_c77a1e552e_111
                                value_114 = value_113 > 4096.0
                                if value_114:
                                    value_115 = 4096.0
                                else:
                                    value_116 = local_t2p_l11140_c77a1e552e_111
                                    value_115 = value_116
                                local_t2p_l11141_3f1f179f97_116 = value_115
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_118 = local_t2p_l11141_3f1f179f97_116
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_3c889f07539d.fn_t2p_rt_host_entropy_ts_hostEntropyBytes__e25d50a2a6(state, value_119)
                                _stmt_stack[-1].append(value_120)
                                local_t2p_l11142_168b1bd864_120 = _roots.bind(_Cell(value_120))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_122 = local_t2p_l11142_168b1bd864_120.get()
                                _stmt_stack[-1].append(value_122)
                                if value_122 is None:
                                    raise PortableFault(1, None)
                                value_123 = value_122.get()
                                _stmt_stack[-1].append(value_123)
                                value_124 = len(value_123.cells)
                                value_125 = int(value_124) & ((1 << 64) - 1)
                                value_126 = float(value_125)
                                value_127 = local_t2p_l11141_3f1f179f97_116
                                value_128 = value_126 != value_127
                                if value_128:
                                    _stmt_stack.append([])
                                    try:
                                        value_129 = _Cell("t2p: incomplete host entropy read")
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_129)
                                        _stmt_stack[-1].append(value_130)
                                        raise _Return(value_130)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l11143_292cfa50c6_130 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_132 = local_t2p_l11143_292cfa50c6_130
                                            value_133 = local_t2p_l11141_3f1f179f97_116
                                            value_134 = value_132 < value_133
                                            value_135 = value_134
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_135:
                                            break
                                        try:
                                            def value_136():
                                                nonlocal local_t2p_l11134_117de8db41_16, local_t2p_l11137_7f5bdd8a6b_74, local_t2p_l11140_c77a1e552e_111, local_t2p_l11141_3f1f179f97_116, local_t2p_l11143_292cfa50c6_130
                                                with _roots.heap.statement_context:
                                                    value_137 = local_t2p_l11139_84766e5a58_95.get()
                                                    _stmt_stack[-1].append(value_137)
                                                    if value_137 is None:
                                                        raise PortableFault(1, None)
                                                    value_138 = value_137.get()
                                                    _stmt_stack[-1].append(value_138)
                                                    value_139 = local_t2p_l11142_168b1bd864_120.get()
                                                    _stmt_stack[-1].append(value_139)
                                                    if value_139 is None:
                                                        raise PortableFault(1, None)
                                                    value_140 = value_139.get()
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = local_t2p_l11143_292cfa50c6_130
                                                    value_142 = value_141
                                                    if math.isnan(value_142):
                                                        value_142 = 0
                                                    elif math.isinf(value_142):
                                                        value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                                                    else:
                                                        value_142 = int(value_142)
                                                    value_143 = int(value_142) & ((1 << 64) - 1)
                                                    if value_143 < 0 or value_143 >= len(value_140.cells):
                                                        raise PortableFault(1, None)
                                                    value_144 = value_140.cells[value_143].get()
                                                    value_145 = value_138.capacity
                                                    try:
                                                        value_138.cells.append(_Cell(value_144))
                                                        value_146 = len(value_138.cells)
                                                        value_138.capacity = value_145 if value_146 <= value_145 else max(value_146, max(1, value_145 * 2))
                                                        if value_138.capacity != value_145:
                                                            value_138.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_136()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_147():
                                                nonlocal local_t2p_l11134_117de8db41_16, local_t2p_l11137_7f5bdd8a6b_74, local_t2p_l11140_c77a1e552e_111, local_t2p_l11141_3f1f179f97_116, local_t2p_l11143_292cfa50c6_130
                                                try:
                                                    value_148 = local_t2p_l11143_292cfa50c6_130
                                                    value_149 = value_148 + 1.0
                                                    local_t2p_l11143_292cfa50c6_130 = value_149
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_147()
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
                    local_t2p_l11144_553219f0e6_149 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_151 = local_t2p_l11144_553219f0e6_149
                            value_152 = local_t2p_l11137_7f5bdd8a6b_74
                            value_153 = value_151 < value_152
                            value_154 = value_153
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_154:
                            break
                        try:
                            try:
                                value_155 = None
                                try:
                                    value_157 = local_t2p_l11136_0f8fab7478_53
                                    if value_157 is None:
                                        raise PortableFault(1, None)
                                    value_158 = value_157.get()
                                    value_159 = (value_158._fields[0].get() if value_158._addressed & (1 << 0) else value_158._fields[0])
                                    if value_159 is None:
                                        raise PortableFault(1, None)
                                    value_160 = value_159.get()
                                    value_161 = (value_160._fields[0].get() if value_160._addressed & (1 << 0) else value_160._fields[0])
                                    if value_161 is None:
                                        raise PortableFault(1, None)
                                    value_162 = value_161.get()
                                    value_156 = value_162
                                except PortableFault as value_163:
                                    value_155 = value_163
                                    value_156 = None
                                value_164 = local_t2p_l11136_0f8fab7478_53
                                if value_164 is None:
                                    raise PortableFault(1, None)
                                value_165 = value_164.get()
                                value_166 = (value_165._fields[1].get() if value_165._addressed & (1 << 1) else value_165._fields[1])
                                value_167 = local_t2p_l11144_553219f0e6_149
                                value_168 = value_166 + value_167
                                value_169 = value_168
                                if math.isnan(value_169):
                                    value_169 = 0
                                elif math.isinf(value_169):
                                    value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                                else:
                                    value_169 = int(value_169)
                                value_170 = int(value_169) & ((1 << 64) - 1)
                                value_171 = local_t2p_l11139_84766e5a58_95.get()
                                if value_171 is None:
                                    raise PortableFault(1, None)
                                value_172 = value_171.get()
                                value_173 = local_t2p_l11144_553219f0e6_149
                                value_174 = value_173
                                if math.isnan(value_174):
                                    value_174 = 0
                                elif math.isinf(value_174):
                                    value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                                else:
                                    value_174 = int(value_174)
                                value_175 = int(value_174) & ((1 << 64) - 1)
                                if value_175 < 0 or value_175 >= len(value_172.cells):
                                    raise PortableFault(1, None)
                                value_176 = value_172.cells[value_175].get()
                                if value_155 is not None:
                                    raise value_155
                                if value_170 < 0 or value_170 >= len(value_156.cells):
                                    raise PortableFault(1, None)
                                value_156.cells[value_170].value = value_176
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
                                value_177 = local_t2p_l11144_553219f0e6_149
                                value_178 = value_177 + 1.0
                                local_t2p_l11144_553219f0e6_149 = value_178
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
                value_179 = local_t2p_l11135_cfd6bbe7ff_33
                value_180 = _storage._copy_722c8d56560652(value_179, False)
                _stmt_stack[-1].append(value_180)
                raise _Return(value_180)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_72fbd16d1b(state, local_t2p_l11279_d352437ee1_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_72fbd16d1b"
    with state._heap.frame(state, (local_t2p_l11279_d352437ee1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d2b5389954 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_d2b5389954(state, local_t2p_l11470_bee50e7fcc_0, local_t2p_l11471_d063579b65_1, local_t2p_l11472_81b7d41666_2, local_t2p_l11473_efa7b42650_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_d2b5389954"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d2b5389954, unit_51fda80c043a, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d2b5389954:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d2b5389954 = True
    with state._heap.frame(state, (local_t2p_l11470_bee50e7fcc_0, local_t2p_l11471_d063579b65_1, local_t2p_l11472_81b7d41666_2, local_t2p_l11473_efa7b42650_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l11470_bee50e7fcc_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l11472_81b7d41666_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_7, True)
                _stmt_stack[-1].append(value_8)
                local_t2p_l11474_1affa1b3e5_8 = value_8
                _roots.scopes[-1].append(local_t2p_l11474_1affa1b3e5_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_12 = local_t2p_l11474_1affa1b3e5_8
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                value_15 = local_t2p_l11471_d063579b65_1.get()
                value_16 = value_15
                if math.isnan(value_16):
                    value_16 = 0
                elif math.isinf(value_16):
                    value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                else:
                    value_16 = int(value_16)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = local_t2p_l11473_efa7b42650_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(0.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_22)
                if value_10 is not None:
                    raise value_10
                if value_17 < 0 or value_17 >= len(value_11.cells):
                    raise PortableFault(1, None)
                value_11.cells[value_17].value = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_3123c368c9(state) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_3123c368c9"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
