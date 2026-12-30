# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83 = False
def fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
        local_t2p_l15_c11a0aeb31_1 = local_t2p_l15_c11a0aeb31_1._value if not local_t2p_l15_c11a0aeb31_1._state else local_t2p_l15_c11a0aeb31_1.get()
        local_t2p_l16_0ee134e0ea_2 = local_t2p_l16_0ee134e0ea_2._value if not local_t2p_l16_0ee134e0ea_2._state else local_t2p_l16_0ee134e0ea_2.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83, unit_0aa4b586337d, unit_0d29f8aebc7c, unit_1b146fe98089, unit_1b75432f32d2, unit_2df50d0e8abb, unit_391e4fe6e26f, unit_5194114b9483, unit_53e69988cd49, unit_557cc4ea44b0, unit_58fc1b143dd3, unit_59be8ace6a66, unit_6035fb4eccae, unit_6ae9d39a37b1, unit_6ffdcae5cc9e, unit_71a37082c37b, unit_9d7bd3f8a7be, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ada849b1a10f, unit_bc7c2d5d6e50, unit_c5355aa02fa6, unit_cc821871b314, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e40210403328, unit_e524ba1e0b93, unit_e5b6bd546569, unit_e90ebee151f7, unit_e956c8cc423e, unit_f0520b472821, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_5 as unit_0aa4b586337d
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_e as unit_0d29f8aebc7c
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_1 as unit_2df50d0e8abb
        from pcc_web.runtime.units.runtime_source import browser_navigator_b6ff96c6d0 as unit_391e4fe6e26f
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_7 as unit_53e69988cd49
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
    try:
        local_t2p_l17_abcbcd630c_3 = _Cell(None, False)
        local_t2p_l18_8601e4b9fd_4 = _Cell(None, False)
        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l19_4c1a73dcb3_6 = _Cell(value_6)
        local_t2p_l20_414de710bd_7 = _Cell(None, False)
        value_9 = local_t2p_l15_c11a0aeb31_1
        value_10 = local_t2p_l16_0ee134e0ea_2
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l17_abcbcd630c_3
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l18_8601e4b9fd_4
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l19_4c1a73dcb3_6
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l20_414de710bd_7
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = value_21.clone() if value_21 is not None else None
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                value_28 = capture3._value if not capture3._state else capture3.get()
                value_29 = _Cell(value_28)
                value_30 = capture4._value if not capture4._state else capture4.get()
                value_31 = _Cell(value_30)
                return value_20(value_23, value_25, value_27, value_29, value_31)
            return _Function(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73, invoke, clone, state._function_code(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73), (state, capture0, capture1, capture2, capture3, capture4,))
        value_32 = value_20(value_11, value_13, value_15, value_17, value_19)
        value_33 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d(state, value_9, value_32, True)
        local_t2p_l21_5df930dc86_33 = value_33
        value_35 = local_t2p_l21_5df930dc86_33
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
        local_t2p_l20_414de710bd_7._value = value_37
        local_t2p_l20_414de710bd_7._state = 0
        value_38 = local_t2p_l14_1e0578a88a_0
        value_39 = local_t2p_l21_5df930dc86_33
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
        value_42 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_1638d5d83b(state, value_38, value_41, True)
        local_t2p_l17_abcbcd630c_3._value = value_42
        local_t2p_l17_abcbcd630c_3._state = 0
        value_43 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_44 = unit_e524ba1e0b93.fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8(state, value_43, True)
        local_t2p_l22_ac72df1520_44 = value_44
        value_46 = local_t2p_l21_5df930dc86_33
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
        value_49 = value_48.tag
        value_50 = value_49 == 7
        value_51 = value_50
        if value_50:
            value_52 = local_t2p_l21_5df930dc86_33
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
            if value_54.tag != 7:
                raise PortableFault(1, None)
            value_55 = (value_54._payload[0] if type(value_54._payload) is tuple else value_54._payload[0].get())
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_57 = (value_56._fields[6].get() if value_56._addressed & (1 << 6) else value_56._fields[6])
            value_58 = _storage._read_tag_f170232bf178d6(value_57, None)
            value_59 = value_58 == 35
            value_51 = value_59
        if value_51:
            value_60 = local_t2p_l21_5df930dc86_33
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
            if value_62.tag != 7:
                raise PortableFault(1, None)
            value_63 = (value_62._payload[0] if type(value_62._payload) is tuple else value_62._payload[0].get())
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = (value_64._fields[6].get() if value_64._addressed & (1 << 6) else value_64._fields[6])
            value_66 = _storage._copy_f170232bf178d6(value_65, False)
            local_t2p_l23_70c7383ef8_66 = value_66
            value_68 = None
            try:
                value_70 = local_t2p_l21_5df930dc86_33
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70._value if not value_70._state else value_70.get()
                value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                if value_72.tag != 7:
                    raise PortableFault(1, None)
                value_73 = (value_72._payload[0] if type(value_72._payload) is tuple else value_72._payload[0].get())
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73._value if not value_73._state else value_73.get()
                value_69 = value_74
            except PortableFault as value_75:
                value_68 = value_75
                value_69 = None
            value_76 = local_t2p_l23_70c7383ef8_66
            if value_76.tag != 35:
                raise PortableFault(1, None)
            value_77 = (value_76._payload[0] if type(value_76._payload) is tuple else value_76._payload[0].get())
            value_78 = _Cell(value_77)
            value_79 = local_t2p_l22_ac72df1520_44
            if value_79 is None:
                raise PortableFault(1, None)
            value_80 = value_79._value if not value_79._state else value_79.get()
            value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
            value_82 = _Cell(value_81)
            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(35, [value_78, value_82])
            if value_68 is not None:
                raise value_68
            value_69._cell(6).value = _storage._store_f170232bf178d6(value_69._cell(6).value, value_83)
        else:
            pass
        value_84 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_85 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_84, 0.0, True)
        local_t2p_l24_80c640f929_85 = value_85
        value_87 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_88 = local_t2p_l21_5df930dc86_33
        if value_88 is None:
            raise PortableFault(1, None)
        value_89 = value_88._value if not value_88._state else value_88.get()
        value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
        value_91 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_ea85e496d1(state, value_87, value_90, True)
        value_92 = local_t2p_l21_5df930dc86_33
        value_93 = local_t2p_l24_80c640f929_85
        value_94 = unit_6ffdcae5cc9e.fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5(state, value_92, value_93, True)
        value_95 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_96 = local_t2p_l20_414de710bd_7._value if not local_t2p_l20_414de710bd_7._state else local_t2p_l20_414de710bd_7.get()
        value_97 = unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f(state, value_95, value_96, True)
        local_t2p_l19_4c1a73dcb3_6._value = value_97
        local_t2p_l19_4c1a73dcb3_6._state = 0
        value_98 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_99 = local_t2p_l21_5df930dc86_33
        if value_99 is None:
            raise PortableFault(1, None)
        value_100 = value_99._value if not value_99._state else value_99.get()
        value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
        value_102 = local_t2p_l15_c11a0aeb31_1
        value_103 = local_t2p_l21_5df930dc86_33
        if value_103 is None:
            raise PortableFault(1, None)
        value_104 = value_103._value if not value_103._state else value_103.get()
        value_105 = (value_104._fields[3].get() if value_104._addressed & (1 << 3) else value_104._fields[3])
        value_106 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85(state, value_98, value_101, value_102, value_105, True)
        local_t2p_l25_e68f9c066f_106 = value_106
        value_108 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_109 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_108, "FontFaceSet", True, True)
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_109, value_110, True)
        value_112 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_111, True)
        local_t2p_l26_3953cfda15_112 = value_112
        value_114 = local_t2p_l26_3953cfda15_112
        value_115 = value_114.tag
        value_116 = value_115 == 7
        if value_116:
            value_117 = None
            try:
                value_119 = local_t2p_l26_3953cfda15_112
                if value_119.tag != 7:
                    raise PortableFault(1, None)
                value_120 = (value_119._payload[0] if type(value_119._payload) is tuple else value_119._payload[0].get())
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120._value if not value_120._state else value_120.get()
                value_118 = value_121
            except PortableFault as value_122:
                value_117 = value_122
                value_118 = None
            if value_117 is not None:
                raise value_117
            value_118._cell(10).value = True
        else:
            pass
        value_123 = local_t2p_l25_e68f9c066f_106
        value_124 = local_t2p_l26_3953cfda15_112
        value_125 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_123, value_124, True)
        value_126 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_127 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_126, "Document", True, True)
        value_128 = local_t2p_l17_abcbcd630c_3
        value_129 = _Cell(value_128)
        value_130 = local_t2p_l26_3953cfda15_112
        value_131 = _Cell(value_130)
        def value_132(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_133 = capture0._value if not capture0._state else capture0.get()
                value_134 = _Cell(value_133)
                value_135 = capture1._value if not capture1._state else capture1.get()
                value_136 = _storage._copy_e18b50ad06c684(value_135, True)
                value_137 = _Cell(value_136)
                return value_132(value_134, value_137)
            return _Function(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5, invoke, clone, state._function_code(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5), (state, capture0, capture1,))
        value_138 = value_132(value_129, value_131)
        value_139 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_127, "Document.prototype", "fonts", "get", value_138, True)
        value_140 = local_t2p_l25_e68f9c066f_106
        value_141 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab(state, value_140, True)
        local_t2p_l18_8601e4b9fd_4._value = value_141
        local_t2p_l18_8601e4b9fd_4._state = 0
        value_142 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_143 = unit_6035fb4eccae.fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_6b10a2081f(state, value_142, True)
        local_t2p_l27_bbe1d21ecf_143 = value_143
        value_145 = local_t2p_l25_e68f9c066f_106
        value_146 = unit_e956c8cc423e.fn_t2p_rt_browser_handlers_ts_jsBrowserHand_396070230c(state, value_145, True)
        local_t2p_l28_fa5f01525c_146 = value_146
        value_148 = local_t2p_l25_e68f9c066f_106
        value_149 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515(state, value_148, True)
        local_t2p_l29_4c5d1997b2_149 = value_149
        value_151 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_152 = unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221(state, value_151, True)
        value_153 = local_t2p_l14_1e0578a88a_0
        value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_153, "images", True)
        local_t2p_l30_f4b3324412_154 = value_154
        value_156 = local_t2p_l30_f4b3324412_154
        value_157 = value_156.tag
        value_158 = value_157 != 0
        if value_158:
            value_159 = local_t2p_l18_8601e4b9fd_4._value if not local_t2p_l18_8601e4b9fd_4._state else local_t2p_l18_8601e4b9fd_4.get()
            value_160 = local_t2p_l30_f4b3324412_154
            value_161 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImageC_480e39a651(state, value_159, value_160, True)
        else:
            pass
        value_162 = local_t2p_l25_e68f9c066f_106
        value_163 = unit_bc7c2d5d6e50.fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4(state, value_162, True)
        local_t2p_l31_c45a39a612_163 = value_163
        value_165 = local_t2p_l25_e68f9c066f_106
        value_166 = unit_71a37082c37b.fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c(state, value_165, True)
        local_t2p_l32_adacdc6612_166 = value_166
        value_168 = local_t2p_l32_adacdc6612_166
        value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_168, "now", True)
        local_t2p_l33_2273933e52_169 = value_169
        value_171 = local_t2p_l25_e68f9c066f_106
        value_172 = unit_59be8ace6a66.fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0(state, value_171, True)
        local_t2p_l34_ff37ecc8ca_172 = value_172
        value_174 = None
        try:
            value_176 = local_t2p_l34_ff37ecc8ca_172
            if value_176 is None:
                raise PortableFault(1, None)
            value_177 = value_176._value if not value_176._state else value_176.get()
            value_175 = value_177
        except PortableFault as value_178:
            value_174 = value_178
            value_175 = None
        value_179 = local_t2p_l32_adacdc6612_166
        value_180 = _Cell(value_179)
        value_181 = local_t2p_l33_2273933e52_169
        value_182 = _Cell(value_181)
        def value_183(capture0, capture1):
            def invoke():
                return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d59932d109(state, capture0, capture1)
            def clone():
                value_184 = capture0._value if not capture0._state else capture0.get()
                value_185 = _storage._copy_e18b50ad06c684(value_184, True)
                value_186 = _Cell(value_185)
                value_187 = capture1._value if not capture1._state else capture1.get()
                value_188 = _storage._copy_e18b50ad06c684(value_187, True)
                value_189 = _Cell(value_188)
                return value_183(value_186, value_189)
            return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d59932d109, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d59932d109), (state, capture0, capture1,))
        value_190 = value_183(value_180, value_182)
        if value_174 is not None:
            raise value_174
        value_175._cell(6).value = value_190
        value_191 = local_t2p_l25_e68f9c066f_106
        value_192 = unit_391e4fe6e26f.fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda(state, value_191, True)
        value_193 = local_t2p_l25_e68f9c066f_106
        value_194 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641(state, value_193, True)
        local_t2p_l35_b2aa569bbd_194 = value_194
        value_196 = local_t2p_l25_e68f9c066f_106
        value_197 = unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4(state, value_196, True)
        local_t2p_l36_817f2a98e4_197 = value_197
        value_199 = local_t2p_l21_5df930dc86_33
        value_200 = local_t2p_l25_e68f9c066f_106
        value_201 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5(state, value_199, value_200, True)
        local_t2p_l37_91a9f6584d_201 = value_201
        value_203 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_204 = unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_xmlPars_e2e531e0ce(state, value_203, True)
        value_205 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_206 = local_t2p_l25_e68f9c066f_106
        value_207 = unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_mutatio_2cde1a4412(state, value_205, value_206, True)
        local_t2p_l38_1ba6fabe56_207 = value_207
        value_209 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_210 = local_t2p_l29_4c5d1997b2_149
        value_211 = _Cell(value_210)
        def value_212(capture0):
            def invoke(argument1):
                return unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2768143a(state, capture0, _Cell(argument1))
            def clone():
                value_213 = capture0._value if not capture0._state else capture0.get()
                value_214 = _Cell(value_213)
                return value_212(value_214)
            return _Function(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2768143a, invoke, clone, state._function_code(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2768143a), (state, capture0,))
        value_215 = value_212(value_211)
        value_216 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890(state, value_209, value_215, True)
        value_217 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_218 = unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_browser_a5bb2e7e66(state, value_217, True)
        local_t2p_l39_f5e4bdac94_218 = value_218
        value_220 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_221 = local_t2p_l39_f5e4bdac94_218
        value_222 = unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_resizeO_3def6582a4(state, value_220, value_221, True)
        local_t2p_l40_8779ef86a9_222 = value_222
        value_224 = _Vector([], 0)
        local_t2p_l41_2e65edf862_224 = _Cell(value_224)
        value_226 = local_t2p_l41_2e65edf862_224
        value_227 = value_226
        local_t2p_l42_cf6373f4d7_227 = value_227
        value_229 = _Vector([], 0)
        local_t2p_l43_afdf41e8b9_229 = _Cell(value_229)
        value_231 = local_t2p_l43_afdf41e8b9_229
        value_232 = value_231
        local_t2p_l44_98e87f3811_232 = value_232
        value_234 = local_t2p_l25_e68f9c066f_106
        value_235 = local_t2p_l44_98e87f3811_232
        value_236 = local_t2p_l39_f5e4bdac94_218
        value_237 = _Cell(value_236)
        def value_238(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_document_owner_ts_t2p_sta_50b7fb3032(state, capture0, _Cell(argument1))
            def clone():
                value_239 = capture0._value if not capture0._state else capture0.get()
                value_240 = _Cell(value_239)
                return value_238(value_240)
            return _Function(fn_t2p_rt_browser_document_owner_ts_t2p_sta_50b7fb3032, invoke, clone, state._function_code(fn_t2p_rt_browser_document_owner_ts_t2p_sta_50b7fb3032), (state, capture0,))
        value_241 = value_238(value_237)
        value_242 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289(state, value_234, value_235, value_241, True)
        value_243 = None
        try:
            value_245 = local_t2p_l39_f5e4bdac94_218
            if value_245 is None:
                raise PortableFault(1, None)
            value_246 = value_245._value if not value_245._state else value_245.get()
            value_244 = value_246
        except PortableFault as value_247:
            value_243 = value_247
            value_244 = None
        value_248 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        if value_248 is None:
            raise PortableFault(1, None)
        value_249 = value_248._value if not value_248._state else value_248.get()
        value_250 = (value_249._fields[0].get() if value_249._addressed & (1 << 0) else value_249._fields[0])
        value_251 = local_t2p_l44_98e87f3811_232
        value_252 = local_t2p_l21_5df930dc86_33
        value_253 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4(state, value_250, value_251, value_252, True)
        if value_243 is not None:
            raise value_243
        value_244._cell(1).value = value_253
        value_254 = local_t2p_l21_5df930dc86_33
        value_255 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        value_256 = local_t2p_l24_80c640f929_85
        value_257 = local_t2p_l25_e68f9c066f_106
        value_258 = local_t2p_l22_ac72df1520_44
        value_259 = local_t2p_l35_b2aa569bbd_194
        value_260 = local_t2p_l42_cf6373f4d7_227
        value_261 = local_t2p_l18_8601e4b9fd_4._value if not local_t2p_l18_8601e4b9fd_4._state else local_t2p_l18_8601e4b9fd_4.get()
        value_262 = local_t2p_l27_bbe1d21ecf_143
        value_263 = local_t2p_l28_fa5f01525c_146
        value_264 = local_t2p_l29_4c5d1997b2_149
        value_265 = local_t2p_l34_ff37ecc8ca_172
        value_266 = local_t2p_l44_98e87f3811_232
        value_267 = local_t2p_l37_91a9f6584d_201
        value_268 = local_t2p_l40_8779ef86a9_222
        value_269 = local_t2p_l39_f5e4bdac94_218
        value_270 = local_t2p_l17_abcbcd630c_3
        value_271 = _Cell(value_270)
        value_272 = local_t2p_l18_8601e4b9fd_4
        value_273 = _Cell(value_272)
        value_274 = local_t2p_l25_e68f9c066f_106
        value_275 = _Cell(value_274)
        value_276 = local_t2p_l27_bbe1d21ecf_143
        value_277 = _Cell(value_276)
        value_278 = local_t2p_l28_fa5f01525c_146
        value_279 = _Cell(value_278)
        value_280 = local_t2p_l29_4c5d1997b2_149
        value_281 = _Cell(value_280)
        value_282 = local_t2p_l31_c45a39a612_163
        value_283 = _Cell(value_282)
        value_284 = local_t2p_l34_ff37ecc8ca_172
        value_285 = _Cell(value_284)
        value_286 = local_t2p_l35_b2aa569bbd_194
        value_287 = _Cell(value_286)
        value_288 = local_t2p_l36_817f2a98e4_197
        value_289 = _Cell(value_288)
        value_290 = local_t2p_l37_91a9f6584d_201
        value_291 = _Cell(value_290)
        value_292 = local_t2p_l38_1ba6fabe56_207
        value_293 = _Cell(value_292)
        value_294 = local_t2p_l40_8779ef86a9_222
        value_295 = _Cell(value_294)
        value_296 = local_t2p_l42_cf6373f4d7_227
        value_297 = _Cell(value_296)
        value_298 = local_t2p_l44_98e87f3811_232
        value_299 = _Cell(value_298)
        def value_300(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14):
            def invoke():
                return unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4a548b3d3e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14)
            def clone():
                value_301 = capture0._value if not capture0._state else capture0.get()
                value_302 = _Cell(value_301)
                value_303 = capture1._value if not capture1._state else capture1.get()
                value_304 = _Cell(value_303)
                value_305 = capture2._value if not capture2._state else capture2.get()
                value_306 = _Cell(value_305)
                value_307 = capture3._value if not capture3._state else capture3.get()
                value_308 = _Cell(value_307)
                value_309 = capture4._value if not capture4._state else capture4.get()
                value_310 = _Cell(value_309)
                value_311 = capture5._value if not capture5._state else capture5.get()
                value_312 = _Cell(value_311)
                value_313 = capture6._value if not capture6._state else capture6.get()
                value_314 = _Cell(value_313)
                value_315 = capture7._value if not capture7._state else capture7.get()
                value_316 = _Cell(value_315)
                value_317 = capture8._value if not capture8._state else capture8.get()
                value_318 = _Cell(value_317)
                value_319 = capture9._value if not capture9._state else capture9.get()
                value_320 = _Cell(value_319)
                value_321 = capture10._value if not capture10._state else capture10.get()
                value_322 = _Cell(value_321)
                value_323 = capture11._value if not capture11._state else capture11.get()
                value_324 = value_323.clone() if value_323 is not None else None
                value_325 = _Cell(value_324)
                value_326 = capture12._value if not capture12._state else capture12.get()
                value_327 = _Cell(value_326)
                value_328 = capture13._value if not capture13._state else capture13.get()
                value_329 = _Cell(value_328)
                value_330 = capture14._value if not capture14._state else capture14.get()
                value_331 = _Cell(value_330)
                return value_300(value_302, value_304, value_306, value_308, value_310, value_312, value_314, value_316, value_318, value_320, value_322, value_325, value_327, value_329, value_331)
            return _Function(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4a548b3d3e, invoke, clone, state._function_code(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4a548b3d3e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14,))
        value_332 = value_300(value_271, value_273, value_275, value_277, value_279, value_281, value_283, value_285, value_287, value_289, value_291, value_293, value_295, value_297, value_299)
        value_333 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_JsBrows_f929129fb3(value_254, value_255, value_256, value_257, value_258, value_259, value_260, value_261, value_262, value_263, value_264, value_265, value_266, value_267, value_268, value_269, value_332)
        local_t2p_l45_43479e4ff3_333 = _Cell(value_333)
        value_335 = local_t2p_l45_43479e4ff3_333
        value_336 = value_335
        return value_336
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26(state, local_t2p_l191_cb775d94fb_0, local_t2p_l192_b4c235048b_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal constructor", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27(state, local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2, local_t2p_l198_da5bf2b888_3, local_t2p_l199_7c77063e68_4, local_t2p_l200_41909c15b8_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27"
    if not _by_value:
        local_t2p_l195_c327a541d6_0 = local_t2p_l195_c327a541d6_0._value if not local_t2p_l195_c327a541d6_0._state else local_t2p_l195_c327a541d6_0.get()
        local_t2p_l196_c7afb23433_1 = local_t2p_l196_c7afb23433_1._value if not local_t2p_l196_c7afb23433_1._state else local_t2p_l196_c7afb23433_1.get()
        local_t2p_l199_7c77063e68_4 = local_t2p_l199_7c77063e68_4._value if not local_t2p_l199_7c77063e68_4._state else local_t2p_l199_7c77063e68_4.get()
        local_t2p_l200_41909c15b8_5 = local_t2p_l200_41909c15b8_5._value if not local_t2p_l200_41909c15b8_5._state else local_t2p_l200_41909c15b8_5.get()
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
    try:
        value_7 = local_t2p_l199_7c77063e68_4
        value_8 = local_t2p_l196_c7afb23433_1
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_8, True)
        value_10 = not (value_9)
        if value_10:
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            raise _Return(value_11)
        else:
            pass
        local_t2p_l201_6cec617665_11 = "Failed to execute 'getRandomValues' on 'Crypto': "
        value_13 = local_t2p_l200_41909c15b8_5
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = len(value_14.cells)
        value_16 = int(value_15) & ((1 << 64) - 1)
        value_17 = float(value_16)
        value_18 = value_17 == 0.0
        if value_18:
            value_19 = local_t2p_l201_6cec617665_11
            value_20 = value_19 + "1 argument required, but only 0 present."
            value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_20, True)
            raise _Return(value_21)
        else:
            pass
        value_22 = local_t2p_l200_41909c15b8_5
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = 0.0
        if math.isnan(value_24):
            value_24 = 0
        elif math.isinf(value_24):
            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
        else:
            value_24 = int(value_24)
        value_25 = int(value_24) & ((1 << 64) - 1)
        if value_25 < 0 or value_25 >= len(value_23.cells):
            raise PortableFault(1, None)
        value_26 = value_23.cells[value_25]
        value_26 = value_26._value if not value_26._state else value_26.get()
        local_t2p_l202_29620d5fd4_26 = value_26
        value_28 = local_t2p_l202_29620d5fd4_26
        value_29 = value_28.tag
        value_30 = value_29 != 7
        value_31 = value_30
        if not value_30:
            value_32 = local_t2p_l202_29620d5fd4_26
            if value_32.tag != 7:
                raise PortableFault(1, None)
            value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[6].get() if value_34._addressed & (1 << 6) else value_34._fields[6])
            value_36 = _storage._read_tag_f170232bf178d6(value_35, None)
            value_37 = value_36 != 33
            value_31 = value_37
        if value_31:
            value_38 = local_t2p_l201_6cec617665_11
            value_39 = value_38 + "parameter 1 is not of type 'ArrayBufferView'."
            value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_39, True)
            raise _Return(value_40)
        else:
            pass
        value_41 = local_t2p_l202_29620d5fd4_26
        if value_41.tag != 7:
            raise PortableFault(1, None)
        value_42 = (value_41._payload[0] if type(value_41._payload) is tuple else value_41._payload[0].get())
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = (value_43._fields[6].get() if value_43._addressed & (1 << 6) else value_43._fields[6])
        if value_44.tag != 33:
            raise PortableFault(1, None)
        value_45 = (value_44._payload[0] if type(value_44._payload) is tuple else value_44._payload[0].get())
        local_t2p_l203_4e0e49947a_45 = value_45
        value_47 = local_t2p_l203_4e0e49947a_45
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = (value_48._fields[3].get() if value_48._addressed & (1 << 3) else value_48._fields[3])
        value_50 = value_49 == 3.0
        if value_50:
            value_51 = local_t2p_l195_c327a541d6_0
            value_52 = local_t2p_l201_6cec617665_11
            value_53 = value_52 + "The provided ArrayBufferView is of type 'Float64', which is not an integer array type."
            value_54 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_51, "TypeMismatchError", value_53, True)
            raise _Thrown("_exception_e18b50ad06c684", value_54, True)
        else:
            pass
        value_55 = local_t2p_l203_4e0e49947a_45
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[2].get() if value_56._addressed & (1 << 2) else value_56._fields[2])
        value_58 = local_t2p_l203_4e0e49947a_45
        if value_58 is None:
            raise PortableFault(1, None)
        value_59 = value_58._value if not value_58._state else value_58.get()
        value_60 = (value_59._fields[3].get() if value_59._addressed & (1 << 3) else value_59._fields[3])
        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypedElementSize_53290__0194a8fb65(state, value_60, True)
        value_62 = value_57 * value_61
        local_t2p_l204_5d2babe075_62 = value_62
        value_64 = local_t2p_l204_5d2babe075_62
        value_65 = value_64 > 65536.0
        if value_65:
            value_66 = local_t2p_l195_c327a541d6_0
            value_67 = local_t2p_l201_6cec617665_11
            value_68 = value_67 + "The ArrayBufferView's byte length ("
            value_69 = local_t2p_l204_5d2babe075_62
            value_70 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_69, True)
            value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_70, True)
            value_72 = value_68 + value_71
            value_73 = value_72 + ") exceeds the number of bytes of entropy available via this API (65536)."
            value_74 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_66, "QuotaExceededError", value_73, True)
            raise _Thrown("_exception_e18b50ad06c684", value_74, True)
        else:
            pass
        value_75 = _Vector([], 0)
        local_t2p_l205_1523613f66_75 = _Cell(value_75)
        value_77 = local_t2p_l205_1523613f66_75
        value_78 = value_77
        local_t2p_l206_5d7f623191_78 = value_78
        while True:
            value_80 = local_t2p_l206_5d7f623191_78
            if value_80 is None:
                raise PortableFault(1, None)
            value_81 = value_80._value if not value_80._state else value_80.get()
            value_82 = len(value_81.cells)
            value_83 = int(value_82) & ((1 << 64) - 1)
            value_84 = float(value_83)
            value_85 = local_t2p_l204_5d2babe075_62
            value_86 = value_84 < value_85
            value_87 = value_86
            if not value_87:
                break
            try:
                value_88 = local_t2p_l204_5d2babe075_62
                value_89 = local_t2p_l206_5d7f623191_78
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89._value if not value_89._state else value_89.get()
                value_91 = len(value_90.cells)
                value_92 = int(value_91) & ((1 << 64) - 1)
                value_93 = float(value_92)
                value_94 = value_88 - value_93
                local_t2p_l207_f203ca8f52_94 = value_94
                value_96 = local_t2p_l207_f203ca8f52_94
                value_97 = value_96 > 4096.0
                if value_97:
                    value_98 = 4096.0
                else:
                    value_99 = local_t2p_l207_f203ca8f52_94
                    value_98 = value_99
                local_t2p_l208_22c452a454_99 = value_98
                value_101 = local_t2p_l208_22c452a454_99
                value_102 = unit_3c889f07539d.fn_t2p_rt_host_entropy_ts_hostEntropyBytes__e25d50a2a6(state, value_101, True)
                local_t2p_l209_724b6680cc_102 = value_102
                value_104 = local_t2p_l209_724b6680cc_102
                if value_104 is None:
                    raise PortableFault(1, None)
                value_105 = value_104._value if not value_104._state else value_104.get()
                value_106 = len(value_105.cells)
                value_107 = int(value_106) & ((1 << 64) - 1)
                value_108 = float(value_107)
                value_109 = local_t2p_l208_22c452a454_99
                value_110 = value_108 != value_109
                if value_110:
                    value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: incomplete host entropy read", True)
                    raise _Return(value_111)
                else:
                    pass
                local_t2p_l210_0f00f135c2_111 = 0.0
                while True:
                    value_113 = local_t2p_l210_0f00f135c2_111
                    value_114 = local_t2p_l208_22c452a454_99
                    value_115 = value_113 < value_114
                    value_116 = value_115
                    if not value_116:
                        break
                    try:
                        def value_117():
                            nonlocal local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l199_7c77063e68_4, local_t2p_l200_41909c15b8_5, local_t2p_l201_6cec617665_11, local_t2p_l204_5d2babe075_62, local_t2p_l207_f203ca8f52_94, local_t2p_l208_22c452a454_99, local_t2p_l210_0f00f135c2_111
                            value_118 = local_t2p_l206_5d7f623191_78
                            if value_118 is None:
                                raise PortableFault(1, None)
                            value_119 = value_118._value if not value_118._state else value_118.get()
                            value_120 = local_t2p_l209_724b6680cc_102
                            if value_120 is None:
                                raise PortableFault(1, None)
                            value_121 = value_120._value if not value_120._state else value_120.get()
                            value_122 = local_t2p_l210_0f00f135c2_111
                            value_123 = value_122
                            if math.isnan(value_123):
                                value_123 = 0
                            elif math.isinf(value_123):
                                value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                            else:
                                value_123 = int(value_123)
                            value_124 = int(value_123) & ((1 << 64) - 1)
                            if value_124 < 0 or value_124 >= len(value_121.cells):
                                raise PortableFault(1, None)
                            value_125 = value_121.cells[value_124]
                            value_125 = value_125._value if not value_125._state else value_125.get()
                            value_126 = value_119.capacity
                            try:
                                value_119.cells.append(_Cell(value_125))
                                value_127 = len(value_119.cells)
                                value_119.capacity = value_126 if value_127 <= value_126 else max(value_127, max(1, value_126 * 2))
                                if value_119.capacity != value_126:
                                    value_119.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        value_117()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_128():
                            nonlocal local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l199_7c77063e68_4, local_t2p_l200_41909c15b8_5, local_t2p_l201_6cec617665_11, local_t2p_l204_5d2babe075_62, local_t2p_l207_f203ca8f52_94, local_t2p_l208_22c452a454_99, local_t2p_l210_0f00f135c2_111
                            value_129 = local_t2p_l210_0f00f135c2_111
                            value_130 = value_129 + 1.0
                            local_t2p_l210_0f00f135c2_111 = value_130
                        value_128()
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
        local_t2p_l211_804722c2e7_130 = 0.0
        while True:
            value_132 = local_t2p_l211_804722c2e7_130
            value_133 = local_t2p_l204_5d2babe075_62
            value_134 = value_132 < value_133
            value_135 = value_134
            if not value_135:
                break
            try:
                value_136 = None
                try:
                    value_138 = local_t2p_l203_4e0e49947a_45
                    if value_138 is None:
                        raise PortableFault(1, None)
                    value_139 = value_138._value if not value_138._state else value_138.get()
                    value_140 = (value_139._fields[0].get() if value_139._addressed & (1 << 0) else value_139._fields[0])
                    if value_140 is None:
                        raise PortableFault(1, None)
                    value_141 = value_140._value if not value_140._state else value_140.get()
                    value_142 = (value_141._fields[0].get() if value_141._addressed & (1 << 0) else value_141._fields[0])
                    if value_142 is None:
                        raise PortableFault(1, None)
                    value_143 = value_142._value if not value_142._state else value_142.get()
                    value_137 = value_143
                except PortableFault as value_144:
                    value_136 = value_144
                    value_137 = None
                value_145 = local_t2p_l203_4e0e49947a_45
                if value_145 is None:
                    raise PortableFault(1, None)
                value_146 = value_145._value if not value_145._state else value_145.get()
                value_147 = (value_146._fields[1].get() if value_146._addressed & (1 << 1) else value_146._fields[1])
                value_148 = local_t2p_l211_804722c2e7_130
                value_149 = value_147 + value_148
                value_150 = value_149
                if math.isnan(value_150):
                    value_150 = 0
                elif math.isinf(value_150):
                    value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                else:
                    value_150 = int(value_150)
                value_151 = int(value_150) & ((1 << 64) - 1)
                value_152 = local_t2p_l206_5d7f623191_78
                if value_152 is None:
                    raise PortableFault(1, None)
                value_153 = value_152._value if not value_152._state else value_152.get()
                value_154 = local_t2p_l211_804722c2e7_130
                value_155 = value_154
                if math.isnan(value_155):
                    value_155 = 0
                elif math.isinf(value_155):
                    value_155 = ((1 << 64) - 1) if value_155 > 0 else 0
                else:
                    value_155 = int(value_155)
                value_156 = int(value_155) & ((1 << 64) - 1)
                if value_156 < 0 or value_156 >= len(value_153.cells):
                    raise PortableFault(1, None)
                value_157 = value_153.cells[value_156]
                value_157 = value_157._value if not value_157._state else value_157.get()
                if value_136 is not None:
                    raise value_136
                if value_151 < 0 or value_151 >= len(value_137.cells):
                    raise PortableFault(1, None)
                value_137.cells[value_151].value = value_157
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_158 = local_t2p_l211_804722c2e7_130
                value_159 = value_158 + 1.0
                local_t2p_l211_804722c2e7_130 = value_159
            except _Continue:
                continue
            except _Break:
                break
        value_160 = local_t2p_l202_29620d5fd4_26
        raise _Return(value_160)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_50b7fb3032(state, local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_50b7fb3032"
    if not _by_value:
        local_t2p_l236_fe30b3e5b5_0 = local_t2p_l236_fe30b3e5b5_0._value if not local_t2p_l236_fe30b3e5b5_0._state else local_t2p_l236_fe30b3e5b5_0.get()
        local_t2p_l237_c486ecb3d7_1 = local_t2p_l237_c486ecb3d7_1._value if not local_t2p_l237_c486ecb3d7_1._state else local_t2p_l237_c486ecb3d7_1.get()
    try:
        value_3 = local_t2p_l236_fe30b3e5b5_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5.invoke()
        value_7 = local_t2p_l236_fe30b3e5b5_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = local_t2p_l237_c486ecb3d7_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_11 = value_9.invoke(value_10)
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cf34b6b3fc = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_cf34b6b3fc(state, local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l267_652bd99482_2, local_t2p_l268_7121389634_3, local_t2p_l269_2fffba3d24_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_cf34b6b3fc"
    if not _by_value:
        local_t2p_l265_b22032509d_0 = local_t2p_l265_b22032509d_0._value if not local_t2p_l265_b22032509d_0._state else local_t2p_l265_b22032509d_0.get()
        local_t2p_l266_fee92970db_1 = local_t2p_l266_fee92970db_1._value if not local_t2p_l266_fee92970db_1._state else local_t2p_l266_fee92970db_1.get()
        local_t2p_l267_652bd99482_2 = local_t2p_l267_652bd99482_2._value if not local_t2p_l267_652bd99482_2._state else local_t2p_l267_652bd99482_2.get()
        local_t2p_l268_7121389634_3 = local_t2p_l268_7121389634_3._value if not local_t2p_l268_7121389634_3._state else local_t2p_l268_7121389634_3.get()
        local_t2p_l269_2fffba3d24_4 = local_t2p_l269_2fffba3d24_4._value if not local_t2p_l269_2fffba3d24_4._state else local_t2p_l269_2fffba3d24_4.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cf34b6b3fc, unit_f1690520dd71
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cf34b6b3fc:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_9 as unit_f1690520dd71
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cf34b6b3fc = True
    try:
        value_6 = local_t2p_l268_7121389634_3
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        if value_7:
            raise _Return(None)
        else:
            pass
        value_8 = local_t2p_l267_652bd99482_2
        if value_8 is None:
            raise PortableFault(1, None)
        value_8._value = False
        value_8._state = 0
        value_9 = local_t2p_l266_fee92970db_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        local_t2p_l270_e75ef8568a_10 = value_10
        value_12 = local_t2p_l266_fee92970db_1
        value_13 = _Vector([], 0)
        local_t2p_l271_bf8de92c10_13 = _Cell(value_13)
        value_15 = local_t2p_l271_bf8de92c10_13
        value_16 = value_15
        if value_12 is None:
            raise PortableFault(1, None)
        value_12._value = value_16
        value_12._state = 0
        local_t2p_l272_de3e04135b_16 = 0.0
        while True:
            value_18 = local_t2p_l272_de3e04135b_16
            value_19 = local_t2p_l270_e75ef8568a_10
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_18 < value_23
            value_25 = value_24
            if not value_25:
                break
            try:
                value_26 = None
                try:
                    value_28 = local_t2p_l270_e75ef8568a_10
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l272_de3e04135b_16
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
                    value_33 = value_29.cells[value_32]
                    value_33 = value_33._value if not value_33._state else value_33.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_27 = value_34
                except PortableFault as value_35:
                    value_26 = value_35
                    value_27 = None
                if value_26 is not None:
                    raise value_26
                value_27._cell(4).value = False
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l272_de3e04135b_16
                value_37 = value_36 + 1.0
                local_t2p_l272_de3e04135b_16 = value_37
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l273_599ca134c8_37 = 0.0
        while True:
            value_39 = local_t2p_l273_599ca134c8_37
            value_40 = local_t2p_l270_e75ef8568a_10
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = len(value_41.cells)
            value_43 = int(value_42) & ((1 << 64) - 1)
            value_44 = float(value_43)
            value_45 = value_39 < value_44
            value_46 = value_45
            if value_45:
                value_47 = local_t2p_l268_7121389634_3
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = not (value_48)
                value_46 = value_49
            value_50 = value_46
            if not value_50:
                break
            try:
                value_51 = local_t2p_l270_e75ef8568a_10
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = local_t2p_l273_599ca134c8_37
                value_54 = value_53
                if math.isnan(value_54):
                    value_54 = 0
                elif math.isinf(value_54):
                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                else:
                    value_54 = int(value_54)
                value_55 = int(value_54) & ((1 << 64) - 1)
                if value_55 < 0 or value_55 >= len(value_52.cells):
                    raise PortableFault(1, None)
                value_56 = value_52.cells[value_55]
                value_56 = value_56._value if not value_56._state else value_56.get()
                local_t2p_l274_814c01004e_56 = value_56
                local_t2p_l275_13f950b6f8_57 = 0.0
                while True:
                    value_59 = local_t2p_l275_13f950b6f8_57
                    value_60 = local_t2p_l274_814c01004e_56
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62._value if not value_62._state else value_62.get()
                    value_64 = len(value_63.cells)
                    value_65 = int(value_64) & ((1 << 64) - 1)
                    value_66 = float(value_65)
                    value_67 = value_59 < value_66
                    value_68 = value_67
                    if not value_68:
                        break
                    try:
                        def value_69():
                            nonlocal local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l267_652bd99482_2, local_t2p_l268_7121389634_3, local_t2p_l269_2fffba3d24_4, local_t2p_l273_599ca134c8_37, local_t2p_l275_13f950b6f8_57
                            value_70 = None
                            try:
                                value_72 = local_t2p_l274_814c01004e_56
                                if value_72 is None:
                                    raise PortableFault(1, None)
                                value_73 = value_72._value if not value_72._state else value_72.get()
                                value_74 = (value_73._fields[2].get() if value_73._addressed & (1 << 2) else value_73._fields[2])
                                if value_74 is None:
                                    raise PortableFault(1, None)
                                value_75 = value_74._value if not value_74._state else value_74.get()
                                value_76 = local_t2p_l275_13f950b6f8_57
                                value_77 = value_76
                                if math.isnan(value_77):
                                    value_77 = 0
                                elif math.isinf(value_77):
                                    value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                else:
                                    value_77 = int(value_77)
                                value_78 = int(value_77) & ((1 << 64) - 1)
                                if value_78 < 0 or value_78 >= len(value_75.cells):
                                    raise PortableFault(1, None)
                                value_79 = value_75.cells[value_78]
                                value_79 = value_79._value if not value_79._state else value_79.get()
                                if value_79 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_79._value if not value_79._state else value_79.get()
                                value_71 = value_80
                            except PortableFault as value_81:
                                value_70 = value_81
                                value_71 = None
                            value_82 = _Vector([], 0)
                            local_t2p_l276_55f02fefb6_82 = _Cell(value_82)
                            value_84 = local_t2p_l276_55f02fefb6_82
                            value_85 = value_84
                            if value_70 is not None:
                                raise value_70
                            value_71._cell(9).value = value_85
                        value_69()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_86():
                            nonlocal local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l267_652bd99482_2, local_t2p_l268_7121389634_3, local_t2p_l269_2fffba3d24_4, local_t2p_l273_599ca134c8_37, local_t2p_l275_13f950b6f8_57
                            value_87 = local_t2p_l275_13f950b6f8_57
                            value_88 = value_87 + 1.0
                            local_t2p_l275_13f950b6f8_57 = value_88
                        value_86()
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_89 = local_t2p_l274_814c01004e_56
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89._value if not value_89._state else value_89.get()
                value_91 = (value_90._fields[3].get() if value_90._addressed & (1 << 3) else value_90._fields[3])
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91._value if not value_91._state else value_91.get()
                value_93 = len(value_92.cells)
                value_94 = int(value_93) & ((1 << 64) - 1)
                value_95 = float(value_94)
                value_96 = value_95 == 0.0
                if value_96:
                    def value_97():
                        nonlocal local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l267_652bd99482_2, local_t2p_l268_7121389634_3, local_t2p_l269_2fffba3d24_4, local_t2p_l273_599ca134c8_37
                        raise _Continue()
                    value_97()
                else:
                    pass
                value_98 = local_t2p_l269_2fffba3d24_4
                value_99 = local_t2p_l274_814c01004e_56
                if value_98 is None:
                    raise PortableFault(1, None)
                value_100 = value_98.invoke(value_99)
                local_t2p_l277_0aa4415d08_100 = value_100
                value_102 = None
                try:
                    try:
                        def value_104():
                            nonlocal local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l267_652bd99482_2, local_t2p_l268_7121389634_3, local_t2p_l269_2fffba3d24_4, local_t2p_l273_599ca134c8_37
                            value_105 = local_t2p_l265_b22032509d_0
                            if value_105 is None:
                                raise PortableFault(1, None)
                            value_106 = value_105._value if not value_105._state else value_105.get()
                            value_107 = (value_106._fields[6].get() if value_106._addressed & (1 << 6) else value_106._fields[6])
                            value_108 = local_t2p_l274_814c01004e_56
                            value_109 = _Cell(value_108)
                            value_110 = local_t2p_l277_0aa4415d08_100
                            value_111 = _Cell(value_110)
                            def value_112(capture0, capture1):
                                def invoke():
                                    return unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6e690cb37f(state, capture0, capture1)
                                def clone():
                                    value_113 = capture0._value if not capture0._state else capture0.get()
                                    value_114 = _Cell(value_113)
                                    value_115 = capture1._value if not capture1._state else capture1.get()
                                    value_116 = _storage._copy_e18b50ad06c684(value_115, True)
                                    value_117 = _Cell(value_116)
                                    return value_112(value_114, value_117)
                                return _Function(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6e690cb37f, invoke, clone, state._function_code(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6e690cb37f), (state, capture0, capture1,))
                            value_118 = value_112(value_109, value_111)
                            if value_107 is None:
                                raise PortableFault(1, None)
                            value_119 = value_107.invoke(value_118)
                        value_104()
                    except _Thrown as value_103:
                        if value_103.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l278_ed361bf816_119 = _Cell(value_103.value)
                            value_121 = local_t2p_l265_b22032509d_0
                            if value_121 is None:
                                raise PortableFault(1, None)
                            value_122 = value_121._value if not value_121._state else value_121.get()
                            value_123 = (value_122._fields[5].get() if value_122._addressed & (1 << 5) else value_122._fields[5])
                            value_124 = local_t2p_l278_ed361bf816_119._value if not local_t2p_l278_ed361bf816_119._state else local_t2p_l278_ed361bf816_119.get()
                            if value_123 is None:
                                raise PortableFault(1, None)
                            value_125 = value_123.invoke(value_124)
                        else:
                            raise
                except BaseException as value_103:
                    value_102 = value_103
                if not isinstance(value_102, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_102):
                            pass
                    except BaseException as value_103:
                        value_102 = value_103
                if value_102 is not None:
                    raise value_102
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_126 = local_t2p_l273_599ca134c8_37
                value_127 = value_126 + 1.0
                local_t2p_l273_599ca134c8_37 = value_127
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b6d93f3154 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_b6d93f3154(state, local_t2p_l283_a60f7df81f_0, local_t2p_l284_dfa7d30a39_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_b6d93f3154"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b6d93f3154, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b6d93f3154:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b6d93f3154 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'MutationObserver': Please use the 'new' operator, this DOM object constructor cannot be called as a function.", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_da22c2ff48 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_da22c2ff48(state, local_t2p_l487_b0a398fc1c_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_da22c2ff48"
    if not _by_value:
        local_t2p_l487_b0a398fc1c_0 = local_t2p_l487_b0a398fc1c_0._value if not local_t2p_l487_b0a398fc1c_0._state else local_t2p_l487_b0a398fc1c_0.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_da22c2ff48, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_da22c2ff48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_da22c2ff48 = True
    try:
        value_2 = local_t2p_l487_b0a398fc1c_0
        value_3 = value_2.tag
        value_4 = value_3 == 0
        if value_4:
            value_5 = 0.0
        else:
            value_6 = local_t2p_l487_b0a398fc1c_0
            value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_6, True)
            value_5 = value_7
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_ad6227e689(state) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_ad6227e689"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_9b249098d6(state, local_t2p_l543_2f6cc98940_0):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_9b249098d6"
    try:
        value_2 = _Vector([], 0)
        local_t2p_l544_4bfd037262_2 = _Cell(value_2)
        value_4 = local_t2p_l544_4bfd037262_2
        value_5 = value_4
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_af011c2f88(state, local_t2p_l549_ee579b0f4e_0, local_t2p_l550_f2642d36b1_1, local_t2p_l551_4aa9d21e64_2, local_t2p_l552_26016538c9_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_af011c2f88"
    try:
        value_5 = _Vector([], 0)
        local_t2p_l553_2a47907632_5 = _Cell(value_5)
        value_7 = local_t2p_l553_2a47907632_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value
