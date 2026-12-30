# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_mutatio_2cde1a4412 = False
def fn_t2p_rt_browser_document_owner_ts_mutatio_2cde1a4412(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_mutatio_2cde1a4412"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
        local_t2p_l71_410ee583b3_1 = local_t2p_l71_410ee583b3_1._value if not local_t2p_l71_410ee583b3_1._state else local_t2p_l71_410ee583b3_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_2cde1a4412, unit_09f79c5009ca, unit_0f728021a670, unit_1b146fe98089, unit_3e8550d7330a, unit_4736b2670bbc, unit_5178b0ef0274, unit_5573b240bfc1, unit_557cc4ea44b0, unit_8a5ee0abde68, unit_cc821871b314, unit_d79bc5f7d0bd, unit_e5b6bd546569, unit_f1690520dd71
    if not _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_2cde1a4412:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_0 as unit_0f728021a670
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_3 as unit_4736b2670bbc
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_2 as unit_5178b0ef0274
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_4 as unit_5573b240bfc1
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_a as unit_8a5ee0abde68
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_8 as unit_cc821871b314
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_b as unit_e5b6bd546569
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_9 as unit_f1690520dd71
        _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_2cde1a4412 = True
    try:
        value_3 = local_t2p_l70_df915044d4_0
        value_4 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_3, "MutationObserver", False, True)
        local_t2p_l72_8a8b358134_4 = value_4
        value_6 = local_t2p_l70_df915044d4_0
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_6, "MutationObserver", True, True)
        local_t2p_l73_0c46b7f83c_7 = value_7
        value_9 = local_t2p_l70_df915044d4_0
        value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_9, "MutationRecord", True, True)
        local_t2p_l74_dfd2936577_10 = value_10
        value_12 = _Vector([], 0)
        local_t2p_l75_8904cfc5f1_12 = _Cell(value_12)
        value_14 = local_t2p_l75_8904cfc5f1_12
        value_15 = value_14
        local_t2p_l76_7abea40ec6_15 = value_15
        value_17 = _WeakMap(state._heap)
        local_t2p_l77_93acd82ba8_17 = value_17
        value_19 = _Vector([], 0)
        local_t2p_l78_74f2c69a00_19 = _Cell(value_19)
        value_21 = local_t2p_l78_74f2c69a00_19
        value_22 = value_21
        local_t2p_l79_e582939d8a_22 = _Cell(value_22)
        local_t2p_l80_57d75c6e32_23 = _Cell(False)
        local_t2p_l81_ac80d6242e_24 = _Cell(False)
        value_26 = local_t2p_l76_7abea40ec6_15
        value_27 = _Cell(value_26)
        def value_28(capture0):
            def invoke(argument1):
                return unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a00571756f(state, capture0, _Cell(argument1))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _Cell(value_29)
                return value_28(value_30)
            return _Function(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a00571756f, invoke, clone, state._function_code(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a00571756f), (state, capture0,))
        value_31 = value_28(value_27)
        local_t2p_l82_620cd159b2_31 = value_31
        def value_33():
            def invoke(argument0):
                return unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1a27f0c0e2(state, _Cell(argument0))
            def clone():
                return value_33()
            return _Function(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1a27f0c0e2, invoke, clone, state._function_code(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1a27f0c0e2), (state, ))
        value_34 = value_33()
        local_t2p_l83_8862fa430a_34 = value_34
        value_36 = local_t2p_l71_410ee583b3_1
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l79_e582939d8a_22
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l80_57d75c6e32_23
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l81_ac80d6242e_24
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l83_8862fa430a_34
        value_45 = _Cell(value_44)
        def value_46(capture0, capture1, capture2, capture3, capture4):
            def invoke():
                return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cf34b6b3fc(state, capture0, capture1, capture2, capture3, capture4)
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _Cell(value_47)
                value_49 = capture1._value if not capture1._state else capture1.get()
                value_50 = _Cell(value_49)
                value_51 = capture2._value if not capture2._state else capture2.get()
                value_52 = _Cell(value_51)
                value_53 = capture3._value if not capture3._state else capture3.get()
                value_54 = _Cell(value_53)
                value_55 = capture4._value if not capture4._state else capture4.get()
                value_56 = value_55.clone() if value_55 is not None else None
                value_57 = _Cell(value_56)
                return value_46(value_48, value_50, value_52, value_54, value_57)
            return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cf34b6b3fc, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cf34b6b3fc), (state, capture0, capture1, capture2, capture3, capture4,))
        value_58 = value_46(value_37, value_39, value_41, value_43, value_45)
        local_t2p_l84_b80febd6a6_58 = value_58
        value_60 = local_t2p_l79_e582939d8a_22
        value_61 = _Cell(value_60)
        value_62 = local_t2p_l80_57d75c6e32_23
        value_63 = _Cell(value_62)
        value_64 = local_t2p_l84_b80febd6a6_58
        value_65 = _Cell(value_64)
        def value_66(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6db9b7528c(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_67 = capture0._value if not capture0._state else capture0.get()
                value_68 = _Cell(value_67)
                value_69 = capture1._value if not capture1._state else capture1.get()
                value_70 = _Cell(value_69)
                value_71 = capture2._value if not capture2._state else capture2.get()
                value_72 = value_71.clone() if value_71 is not None else None
                value_73 = _Cell(value_72)
                return value_66(value_68, value_70, value_73)
            return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6db9b7528c, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6db9b7528c), (state, capture0, capture1, capture2,))
        value_74 = value_66(value_61, value_63, value_65)
        local_t2p_l85_d19e62c43f_74 = value_74
        value_76 = local_t2p_l72_8a8b358134_4
        value_77 = value_76.tag
        value_78 = value_77 == 7
        if value_78:
            value_79 = None
            try:
                value_81 = local_t2p_l72_8a8b358134_4
                if value_81.tag != 7:
                    raise PortableFault(1, None)
                value_82 = (value_81._payload[0] if type(value_81._payload) is tuple else value_81._payload[0].get())
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82._value if not value_82._state else value_82.get()
                value_80 = value_83
            except PortableFault as value_84:
                value_79 = value_84
                value_80 = None
            value_85 = "MutationObserver"
            def value_86():
                def invoke(argument0, argument1):
                    return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b6d93f3154(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_86()
                return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b6d93f3154, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b6d93f3154), (state, ))
            value_87 = value_86()
            value_88 = value_87
            value_89 = local_t2p_l76_7abea40ec6_15
            value_90 = _Cell(value_89)
            def value_91(capture0):
                def invoke(argument1, argument2):
                    return unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8912e3749e(state, capture0, _Cell(argument1), _Cell(argument2))
                def clone():
                    value_92 = capture0._value if not capture0._state else capture0.get()
                    value_93 = _Cell(value_92)
                    return value_91(value_93)
                return _Function(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8912e3749e, invoke, clone, state._function_code(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8912e3749e), (state, capture0,))
            value_94 = value_91(value_90)
            value_95 = value_94
            value_96 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, "MutationObserver", True)
            if value_96 is None:
                raise PortableFault(1, None)
            value_97 = value_96._value if not value_96._state else value_96.get()
            value_98 = (value_97._fields[2].get() if value_97._addressed & (1 << 2) else value_97._fields[2])
            value_99 = value_98
            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_85, value_88, value_95, value_99,))
            if value_79 is not None:
                raise value_79
            value_80._cell(6).value = _storage._store_f170232bf178d6(value_80._cell(6).value, value_100)
        else:
            pass
        value_101 = local_t2p_l73_0c46b7f83c_7
        value_102 = local_t2p_l70_df915044d4_0
        value_103 = _Cell(value_102)
        value_104 = local_t2p_l82_620cd159b2_31
        value_105 = _Cell(value_104)
        def value_106(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff6bcaaa3a(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_107 = capture0._value if not capture0._state else capture0.get()
                value_108 = _Cell(value_107)
                value_109 = capture1._value if not capture1._state else capture1.get()
                value_110 = value_109.clone() if value_109 is not None else None
                value_111 = _Cell(value_110)
                return value_106(value_108, value_111)
            return _Function(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff6bcaaa3a, invoke, clone, state._function_code(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff6bcaaa3a), (state, capture0, capture1,))
        value_112 = value_106(value_103, value_105)
        value_113 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_101, "MutationObserver.prototype", "observe", "value", value_112, True)
        value_114 = local_t2p_l73_0c46b7f83c_7
        value_115 = local_t2p_l82_620cd159b2_31
        value_116 = _Cell(value_115)
        value_117 = local_t2p_l83_8862fa430a_34
        value_118 = _Cell(value_117)
        def value_119(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3af80b6d18(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_120 = capture0._value if not capture0._state else capture0.get()
                value_121 = value_120.clone() if value_120 is not None else None
                value_122 = _Cell(value_121)
                value_123 = capture1._value if not capture1._state else capture1.get()
                value_124 = value_123.clone() if value_123 is not None else None
                value_125 = _Cell(value_124)
                return value_119(value_122, value_125)
            return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3af80b6d18, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3af80b6d18), (state, capture0, capture1,))
        value_126 = value_119(value_116, value_118)
        value_127 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_114, "MutationObserver.prototype", "takeRecords", "value", value_126, True)
        value_128 = local_t2p_l73_0c46b7f83c_7
        value_129 = local_t2p_l82_620cd159b2_31
        value_130 = _Cell(value_129)
        def value_131(capture0):
            def invoke(argument1, argument2):
                return unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_190b48d398(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_132 = capture0._value if not capture0._state else capture0.get()
                value_133 = value_132.clone() if value_132 is not None else None
                value_134 = _Cell(value_133)
                return value_131(value_134)
            return _Function(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_190b48d398, invoke, clone, state._function_code(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_190b48d398), (state, capture0,))
        value_135 = value_131(value_130)
        value_136 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_128, "MutationObserver.prototype", "disconnect", "value", value_135, True)
        value_137 = [_Cell(item) for item in ("type", "target", "addedNodes", "removedNodes", "previousSibling", "nextSibling", "attributeName", "attributeNamespace", "oldValue",)]
        value_138 = _Vector(value_137, 9)
        local_t2p_l86_e42fdd540d_138 = _Cell(value_138)
        value_140 = local_t2p_l86_e42fdd540d_138
        value_141 = value_140
        local_t2p_l87_b8501ed3b0_141 = value_141
        local_t2p_l88_53a4f681e3_142 = 0.0
        while True:
            value_144 = local_t2p_l88_53a4f681e3_142
            value_145 = local_t2p_l87_b8501ed3b0_141
            if value_145 is None:
                raise PortableFault(1, None)
            value_146 = value_145._value if not value_145._state else value_145.get()
            value_147 = len(value_146.cells)
            value_148 = int(value_147) & ((1 << 64) - 1)
            value_149 = float(value_148)
            value_150 = value_144 < value_149
            value_151 = value_150
            if not value_151:
                break
            try:
                value_152 = local_t2p_l87_b8501ed3b0_141
                if value_152 is None:
                    raise PortableFault(1, None)
                value_153 = value_152._value if not value_152._state else value_152.get()
                value_154 = local_t2p_l88_53a4f681e3_142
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
                local_t2p_l89_8ab40717a2_157 = value_157
                value_159 = local_t2p_l74_dfd2936577_10
                value_160 = local_t2p_l89_8ab40717a2_157
                value_161 = local_t2p_l70_df915044d4_0
                value_162 = _Cell(value_161)
                value_163 = local_t2p_l77_93acd82ba8_17
                value_164 = _Cell(value_163)
                value_165 = local_t2p_l89_8ab40717a2_157
                value_166 = _Cell(value_165)
                def value_167(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_c9a4e5b763(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_168 = capture0._value if not capture0._state else capture0.get()
                        value_169 = _Cell(value_168)
                        value_170 = capture1._value if not capture1._state else capture1.get()
                        value_171 = _Cell(value_170)
                        value_172 = capture2._value if not capture2._state else capture2.get()
                        value_173 = _Cell(value_172)
                        return value_167(value_169, value_171, value_173)
                    return _Function(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_c9a4e5b763, invoke, clone, state._function_code(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_c9a4e5b763), (state, capture0, capture1, capture2,))
                value_174 = value_167(value_162, value_164, value_166)
                value_175 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_159, "MutationRecord.prototype", value_160, "get", value_174, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_176 = local_t2p_l88_53a4f681e3_142
                value_177 = value_176 + 1.0
                local_t2p_l88_53a4f681e3_142 = value_177
            except _Continue:
                continue
            except _Break:
                break
        value_178 = None
        try:
            value_180 = local_t2p_l70_df915044d4_0
            if value_180 is None:
                raise PortableFault(1, None)
            value_181 = value_180._value if not value_180._state else value_180.get()
            value_182 = (value_181._fields[0].get() if value_181._addressed & (1 << 0) else value_181._fields[0])
            if value_182 is None:
                raise PortableFault(1, None)
            value_183 = value_182._value if not value_182._state else value_182.get()
            value_179 = value_183
        except PortableFault as value_184:
            value_178 = value_184
            value_179 = None
        value_185 = local_t2p_l70_df915044d4_0
        value_186 = _Cell(value_185)
        value_187 = local_t2p_l74_dfd2936577_10
        value_188 = _Cell(value_187)
        value_189 = local_t2p_l76_7abea40ec6_15
        value_190 = _Cell(value_189)
        value_191 = local_t2p_l77_93acd82ba8_17
        value_192 = _Cell(value_191)
        value_193 = local_t2p_l85_d19e62c43f_74
        value_194 = _Cell(value_193)
        def value_195(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_18dee56b2d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_196 = capture0._value if not capture0._state else capture0.get()
                value_197 = _Cell(value_196)
                value_198 = capture1._value if not capture1._state else capture1.get()
                value_199 = _storage._copy_e18b50ad06c684(value_198, True)
                value_200 = _Cell(value_199)
                value_201 = capture2._value if not capture2._state else capture2.get()
                value_202 = _Cell(value_201)
                value_203 = capture3._value if not capture3._state else capture3.get()
                value_204 = _Cell(value_203)
                value_205 = capture4._value if not capture4._state else capture4.get()
                value_206 = value_205.clone() if value_205 is not None else None
                value_207 = _Cell(value_206)
                return value_195(value_197, value_200, value_202, value_204, value_207)
            return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_18dee56b2d, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_18dee56b2d), (state, capture0, capture1, capture2, capture3, capture4,))
        value_208 = value_195(value_186, value_188, value_190, value_192, value_194)
        if value_178 is not None:
            raise value_178
        value_179._cell(0).value = value_208
        value_209 = local_t2p_l70_df915044d4_0
        value_210 = _Cell(value_209)
        value_211 = local_t2p_l79_e582939d8a_22
        value_212 = _Cell(value_211)
        value_213 = local_t2p_l81_ac80d6242e_24
        value_214 = _Cell(value_213)
        def value_215(capture0, capture1, capture2):
            def invoke():
                return unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a976d87d06(state, capture0, capture1, capture2)
            def clone():
                value_216 = capture0._value if not capture0._state else capture0.get()
                value_217 = _Cell(value_216)
                value_218 = capture1._value if not capture1._state else capture1.get()
                value_219 = _Cell(value_218)
                value_220 = capture2._value if not capture2._state else capture2.get()
                value_221 = _Cell(value_220)
                return value_215(value_217, value_219, value_221)
            return _Function(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a976d87d06, invoke, clone, state._function_code(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_a976d87d06), (state, capture0, capture1, capture2,))
        value_222 = value_215(value_210, value_212, value_214)
        return value_222
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_browser_a5bb2e7e66 = False
def fn_t2p_rt_browser_document_owner_ts_browser_a5bb2e7e66(state, local_t2p_l127_ca7e0756c7_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_browser_a5bb2e7e66"
    if not _by_value:
        local_t2p_l127_ca7e0756c7_0 = local_t2p_l127_ca7e0756c7_0._value if not local_t2p_l127_ca7e0756c7_0._state else local_t2p_l127_ca7e0756c7_0.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_browser_a5bb2e7e66, unit_09f79c5009ca, unit_0aa4b586337d, unit_0d29f8aebc7c, unit_0f728021a670, unit_1b146fe98089, unit_1d66af220867, unit_3e8550d7330a, unit_4736b2670bbc, unit_557cc4ea44b0, unit_7c4329879645, unit_8a5ee0abde68, unit_d79bc5f7d0bd, unit_e40210403328, unit_e5b6bd546569, unit_f0520b472821, unit_f1690520dd71
    if not _linked_fn_t2p_rt_browser_document_owner_ts_browser_a5bb2e7e66:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_5 as unit_0aa4b586337d
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_e as unit_0d29f8aebc7c
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_0 as unit_0f728021a670
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_d as unit_1d66af220867
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_3 as unit_4736b2670bbc
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_6 as unit_7c4329879645
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_a as unit_8a5ee0abde68
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_b as unit_e5b6bd546569
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_9 as unit_f1690520dd71
        _linked_fn_t2p_rt_browser_document_owner_ts_browser_a5bb2e7e66 = True
    try:
        value_2 = [_Cell(item) for item in ("x", "y", "width", "height", "top", "right", "bottom", "left",)]
        value_3 = _Vector(value_2, 8)
        local_t2p_l128_3a025aedb1_3 = _Cell(value_3)
        value_5 = local_t2p_l128_3a025aedb1_3
        value_6 = value_5
        local_t2p_l129_56603719a4_6 = value_6
        value_8 = _WeakMap(state._heap)
        local_t2p_l130_57da4bd172_8 = value_8
        value_10 = local_t2p_l130_57da4bd172_8
        value_11 = _Cell(value_10)
        def value_12(capture0):
            def invoke(argument1, argument2):
                return unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e9927896c3(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                return value_12(value_14)
            return _Function(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e9927896c3, invoke, clone, state._function_code(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e9927896c3), (state, capture0,))
        value_15 = value_12(value_11)
        local_t2p_l131_8161343142_15 = value_15
        def value_17():
            def invoke(argument0, argument1):
                return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_560af734f5(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_17()
            return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_560af734f5, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_560af734f5), (state, ))
        value_18 = value_17()
        local_t2p_l132_5f21fb8a24_18 = value_18
        def value_20():
            def invoke(argument0):
                return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_da22c2ff48(state, _Cell(argument0))
            def clone():
                return value_20()
            return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_da22c2ff48, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_da22c2ff48), (state, ))
        value_21 = value_20()
        local_t2p_l133_93c8fd8dd5_21 = value_21
        value_23 = local_t2p_l127_ca7e0756c7_0
        value_24 = _Cell(value_23)
        def value_25(capture0):
            def invoke(argument1, argument2, argument3, argument4, argument5):
                return unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_210efb826a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_26 = capture0._value if not capture0._state else capture0.get()
                value_27 = _Cell(value_26)
                return value_25(value_27)
            return _Function(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_210efb826a, invoke, clone, state._function_code(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_210efb826a), (state, capture0,))
        value_28 = value_25(value_24)
        local_t2p_l134_a802cd0be7_28 = value_28
        local_t2p_l135_096085a258_29 = 0.0
        while True:
            value_31 = local_t2p_l135_096085a258_29
            value_32 = value_31 < 2.0
            value_33 = value_32
            if not value_33:
                break
            try:
                value_34 = local_t2p_l135_096085a258_29
                value_35 = value_34 == 1.0
                local_t2p_l136_ae846fa7aa_35 = value_35
                value_37 = local_t2p_l136_ae846fa7aa_35
                if value_37:
                    value_38 = "DOMRect"
                else:
                    value_38 = "DOMRectReadOnly"
                local_t2p_l137_81d478ef98_38 = value_38
                value_40 = local_t2p_l127_ca7e0756c7_0
                value_41 = local_t2p_l137_81d478ef98_38
                value_42 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_40, value_41, False, True)
                local_t2p_l138_ca7e7b6362_42 = value_42
                value_44 = local_t2p_l127_ca7e0756c7_0
                value_45 = local_t2p_l137_81d478ef98_38
                value_46 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_44, value_45, True, True)
                local_t2p_l139_5521bc3a57_46 = value_46
                value_48 = local_t2p_l138_ca7e7b6362_42
                value_49 = value_48.tag
                value_50 = value_49 == 7
                if value_50:
                    value_51 = None
                    try:
                        value_53 = local_t2p_l138_ca7e7b6362_42
                        if value_53.tag != 7:
                            raise PortableFault(1, None)
                        value_54 = (value_53._payload[0] if type(value_53._payload) is tuple else value_53._payload[0].get())
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54._value if not value_54._state else value_54.get()
                        value_52 = value_55
                    except PortableFault as value_56:
                        value_51 = value_56
                        value_52 = None
                    value_57 = local_t2p_l137_81d478ef98_38
                    value_58 = value_57
                    value_59 = local_t2p_l137_81d478ef98_38
                    value_60 = _Cell(value_59)
                    def value_61(capture0):
                        def invoke(argument1, argument2):
                            return fn_t2p_rt_browser_document_owner_ts_t2p_sta_d5eda204d6(state, capture0, _Cell(argument1), _Cell(argument2))
                        def clone():
                            value_62 = capture0._value if not capture0._state else capture0.get()
                            value_63 = _Cell(value_62)
                            return value_61(value_63)
                        return _Function(fn_t2p_rt_browser_document_owner_ts_t2p_sta_d5eda204d6, invoke, clone, state._function_code(fn_t2p_rt_browser_document_owner_ts_t2p_sta_d5eda204d6), (state, capture0,))
                    value_64 = value_61(value_60)
                    value_65 = value_64
                    value_66 = local_t2p_l130_57da4bd172_8
                    value_67 = _Cell(value_66)
                    value_68 = local_t2p_l133_93c8fd8dd5_21
                    value_69 = _Cell(value_68)
                    value_70 = local_t2p_l136_ae846fa7aa_35
                    value_71 = _Cell(value_70)
                    def value_72(capture0, capture1, capture2):
                        def invoke(argument3, argument4):
                            return fn_t2p_rt_browser_document_owner_ts_t2p_sta_0b1c769ee0(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                        def clone():
                            value_73 = capture0._value if not capture0._state else capture0.get()
                            value_74 = _Cell(value_73)
                            value_75 = capture1._value if not capture1._state else capture1.get()
                            value_76 = value_75.clone() if value_75 is not None else None
                            value_77 = _Cell(value_76)
                            value_78 = capture2._value if not capture2._state else capture2.get()
                            value_79 = _Cell(value_78)
                            return value_72(value_74, value_77, value_79)
                        return _Function(fn_t2p_rt_browser_document_owner_ts_t2p_sta_0b1c769ee0, invoke, clone, state._function_code(fn_t2p_rt_browser_document_owner_ts_t2p_sta_0b1c769ee0), (state, capture0, capture1, capture2,))
                    value_80 = value_72(value_67, value_69, value_71)
                    value_81 = value_80
                    value_82 = local_t2p_l137_81d478ef98_38
                    value_83 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, value_82, True)
                    if value_83 is None:
                        raise PortableFault(1, None)
                    value_84 = value_83._value if not value_83._state else value_83.get()
                    value_85 = (value_84._fields[2].get() if value_84._addressed & (1 << 2) else value_84._fields[2])
                    value_86 = value_85
                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_58, value_65, value_81, value_86,))
                    if value_51 is not None:
                        raise value_51
                    value_52._cell(6).value = _storage._store_f170232bf178d6(value_52._cell(6).value, value_87)
                else:
                    pass
                value_88 = local_t2p_l138_ca7e7b6362_42
                value_89 = local_t2p_l137_81d478ef98_38
                value_90 = value_89 + ".constructor"
                value_91 = local_t2p_l129_56603719a4_6
                value_92 = _Cell(value_91)
                value_93 = local_t2p_l133_93c8fd8dd5_21
                value_94 = _Cell(value_93)
                value_95 = local_t2p_l134_a802cd0be7_28
                value_96 = _Cell(value_95)
                value_97 = local_t2p_l136_ae846fa7aa_35
                value_98 = _Cell(value_97)
                value_99 = local_t2p_l137_81d478ef98_38
                value_100 = _Cell(value_99)
                def value_101(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_f5410e3dfb(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_102 = capture0._value if not capture0._state else capture0.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture1._value if not capture1._state else capture1.get()
                        value_105 = value_104.clone() if value_104 is not None else None
                        value_106 = _Cell(value_105)
                        value_107 = capture2._value if not capture2._state else capture2.get()
                        value_108 = value_107.clone() if value_107 is not None else None
                        value_109 = _Cell(value_108)
                        value_110 = capture3._value if not capture3._state else capture3.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture4._value if not capture4._state else capture4.get()
                        value_113 = _Cell(value_112)
                        return value_101(value_103, value_106, value_109, value_111, value_113)
                    return _Function(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_f5410e3dfb, invoke, clone, state._function_code(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_f5410e3dfb), (state, capture0, capture1, capture2, capture3, capture4,))
                value_114 = value_101(value_92, value_94, value_96, value_98, value_100)
                value_115 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_88, value_90, "fromRect", "value", value_114, True)
                local_t2p_l140_e536a2cffc_115 = 0.0
                while True:
                    value_117 = local_t2p_l140_e536a2cffc_115
                    value_118 = local_t2p_l136_ae846fa7aa_35
                    if value_118:
                        value_119 = 4.0
                    else:
                        value_119 = 8.0
                    value_120 = value_117 < value_119
                    value_121 = value_120
                    if not value_121:
                        break
                    try:
                        value_122 = local_t2p_l140_e536a2cffc_115
                        local_t2p_l141_870182163f_122 = value_122
                        value_124 = local_t2p_l139_5521bc3a57_46
                        value_125 = local_t2p_l137_81d478ef98_38
                        value_126 = value_125 + ".prototype"
                        value_127 = local_t2p_l129_56603719a4_6
                        if value_127 is None:
                            raise PortableFault(1, None)
                        value_128 = value_127._value if not value_127._state else value_127.get()
                        value_129 = local_t2p_l141_870182163f_122
                        value_130 = value_129
                        if math.isnan(value_130):
                            value_130 = 0
                        elif math.isinf(value_130):
                            value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                        else:
                            value_130 = int(value_130)
                        value_131 = int(value_130) & ((1 << 64) - 1)
                        if value_131 < 0 or value_131 >= len(value_128.cells):
                            raise PortableFault(1, None)
                        value_132 = value_128.cells[value_131]
                        value_132 = value_132._value if not value_132._state else value_132.get()
                        value_133 = local_t2p_l131_8161343142_15
                        value_134 = _Cell(value_133)
                        value_135 = local_t2p_l132_5f21fb8a24_18
                        value_136 = _Cell(value_135)
                        value_137 = local_t2p_l136_ae846fa7aa_35
                        value_138 = _Cell(value_137)
                        value_139 = local_t2p_l141_870182163f_122
                        value_140 = _Cell(value_139)
                        def value_141(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_51bc1d4467(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_142 = capture0._value if not capture0._state else capture0.get()
                                value_143 = value_142.clone() if value_142 is not None else None
                                value_144 = _Cell(value_143)
                                value_145 = capture1._value if not capture1._state else capture1.get()
                                value_146 = value_145.clone() if value_145 is not None else None
                                value_147 = _Cell(value_146)
                                value_148 = capture2._value if not capture2._state else capture2.get()
                                value_149 = _Cell(value_148)
                                value_150 = capture3._value if not capture3._state else capture3.get()
                                value_151 = _Cell(value_150)
                                return value_141(value_144, value_147, value_149, value_151)
                            return _Function(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_51bc1d4467, invoke, clone, state._function_code(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_51bc1d4467), (state, capture0, capture1, capture2, capture3,))
                        value_152 = value_141(value_134, value_136, value_138, value_140)
                        value_153 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_124, value_126, value_132, "get", value_152, True)
                        value_154 = local_t2p_l136_ae846fa7aa_35
                        if value_154:
                            value_155 = local_t2p_l139_5521bc3a57_46
                            value_156 = local_t2p_l137_81d478ef98_38
                            value_157 = value_156 + ".prototype"
                            value_158 = local_t2p_l129_56603719a4_6
                            if value_158 is None:
                                raise PortableFault(1, None)
                            value_159 = value_158._value if not value_158._state else value_158.get()
                            value_160 = local_t2p_l141_870182163f_122
                            value_161 = value_160
                            if math.isnan(value_161):
                                value_161 = 0
                            elif math.isinf(value_161):
                                value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
                            else:
                                value_161 = int(value_161)
                            value_162 = int(value_161) & ((1 << 64) - 1)
                            if value_162 < 0 or value_162 >= len(value_159.cells):
                                raise PortableFault(1, None)
                            value_163 = value_159.cells[value_162]
                            value_163 = value_163._value if not value_163._state else value_163.get()
                            value_164 = local_t2p_l131_8161343142_15
                            value_165 = _Cell(value_164)
                            value_166 = local_t2p_l141_870182163f_122
                            value_167 = _Cell(value_166)
                            def value_168(capture0, capture1):
                                def invoke(argument2, argument3):
                                    return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8008eae983(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                def clone():
                                    value_169 = capture0._value if not capture0._state else capture0.get()
                                    value_170 = value_169.clone() if value_169 is not None else None
                                    value_171 = _Cell(value_170)
                                    value_172 = capture1._value if not capture1._state else capture1.get()
                                    value_173 = _Cell(value_172)
                                    return value_168(value_171, value_173)
                                return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8008eae983, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8008eae983), (state, capture0, capture1,))
                            value_174 = value_168(value_165, value_167)
                            value_175 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_155, value_157, value_163, "set", value_174, True)
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_176 = local_t2p_l140_e536a2cffc_115
                        value_177 = value_176 + 1.0
                        local_t2p_l140_e536a2cffc_115 = value_177
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_178 = local_t2p_l136_ae846fa7aa_35
                value_179 = not (value_178)
                if value_179:
                    value_180 = local_t2p_l139_5521bc3a57_46
                    value_181 = local_t2p_l137_81d478ef98_38
                    value_182 = value_181 + ".prototype"
                    value_183 = local_t2p_l129_56603719a4_6
                    value_184 = _Cell(value_183)
                    value_185 = local_t2p_l131_8161343142_15
                    value_186 = _Cell(value_185)
                    value_187 = local_t2p_l132_5f21fb8a24_18
                    value_188 = _Cell(value_187)
                    def value_189(capture0, capture1, capture2):
                        def invoke(argument3, argument4):
                            return unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b47151ee04(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                        def clone():
                            value_190 = capture0._value if not capture0._state else capture0.get()
                            value_191 = _Cell(value_190)
                            value_192 = capture1._value if not capture1._state else capture1.get()
                            value_193 = value_192.clone() if value_192 is not None else None
                            value_194 = _Cell(value_193)
                            value_195 = capture2._value if not capture2._state else capture2.get()
                            value_196 = value_195.clone() if value_195 is not None else None
                            value_197 = _Cell(value_196)
                            return value_189(value_191, value_194, value_197)
                        return _Function(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b47151ee04, invoke, clone, state._function_code(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b47151ee04), (state, capture0, capture1, capture2,))
                    value_198 = value_189(value_184, value_186, value_188)
                    value_199 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_180, value_182, "toJSON", "value", value_198, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_200 = local_t2p_l135_096085a258_29
                value_201 = value_200 + 1.0
                local_t2p_l135_096085a258_29 = value_201
            except _Continue:
                continue
            except _Break:
                break
        value_202 = local_t2p_l134_a802cd0be7_28
        def value_203():
            def invoke():
                return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ad6227e689(state)
            def clone():
                return value_203()
            return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ad6227e689, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ad6227e689), (state, ))
        value_204 = value_203()
        def value_205():
            def invoke(argument0):
                return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9b249098d6(state, _Cell(argument0))
            def clone():
                return value_205()
            return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9b249098d6, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9b249098d6), (state, ))
        value_206 = value_205()
        def value_207():
            def invoke(argument0, argument1, argument2):
                return unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc64f1d686(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
            def clone():
                return value_207()
            return _Function(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc64f1d686, invoke, clone, state._function_code(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc64f1d686), (state, ))
        value_208 = value_207()
        value_209 = _Vector([], 0)
        local_t2p_l142_7614050236_209 = _Cell(value_209)
        value_211 = local_t2p_l142_7614050236_209
        value_212 = value_211
        def value_213():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_af011c2f88(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_213()
            return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_af011c2f88, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_af011c2f88), (state, ))
        value_214 = value_213()
        value_215 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_JsBrows_d6172120d3(value_204, value_206, value_208, value_214, value_212, value_202)
        local_t2p_l143_6d81c35155_215 = _Cell(value_215)
        value_217 = local_t2p_l143_6d81c35155_215
        value_218 = value_217
        local_t2p_l144_afba9a0f90_218 = value_218
        value_220 = local_t2p_l127_ca7e0756c7_0
        value_221 = local_t2p_l144_afba9a0f90_218
        value_222 = unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_scrollG_4f4ed928f5(state, value_220, value_221, True)
        value_223 = local_t2p_l127_ca7e0756c7_0
        value_224 = local_t2p_l134_a802cd0be7_28
        value_225 = _Cell(value_224)
        value_226 = local_t2p_l144_afba9a0f90_218
        value_227 = _Cell(value_226)
        def value_228(capture0, capture1):
            def invoke(argument2, argument3, argument4):
                return unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d6d043fb77(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_229 = capture0._value if not capture0._state else capture0.get()
                value_230 = value_229.clone() if value_229 is not None else None
                value_231 = _Cell(value_230)
                value_232 = capture1._value if not capture1._state else capture1.get()
                value_233 = _Cell(value_232)
                return value_228(value_231, value_233)
            return _Function(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d6d043fb77, invoke, clone, state._function_code(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d6d043fb77), (state, capture0, capture1,))
        value_234 = value_228(value_225, value_227)
        value_235 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserRang_a3945ee1cc(state, value_223, value_234, True)
        value_236 = local_t2p_l127_ca7e0756c7_0
        value_237 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_236, "Element", True, True)
        value_238 = local_t2p_l127_ca7e0756c7_0
        value_239 = _Cell(value_238)
        value_240 = local_t2p_l134_a802cd0be7_28
        value_241 = _Cell(value_240)
        value_242 = local_t2p_l144_afba9a0f90_218
        value_243 = _Cell(value_242)
        def value_244(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_78449c43fa(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_245 = capture0._value if not capture0._state else capture0.get()
                value_246 = _Cell(value_245)
                value_247 = capture1._value if not capture1._state else capture1.get()
                value_248 = value_247.clone() if value_247 is not None else None
                value_249 = _Cell(value_248)
                value_250 = capture2._value if not capture2._state else capture2.get()
                value_251 = _Cell(value_250)
                return value_244(value_246, value_249, value_251)
            return _Function(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_78449c43fa, invoke, clone, state._function_code(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_78449c43fa), (state, capture0, capture1, capture2,))
        value_252 = value_244(value_239, value_241, value_243)
        value_253 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_237, "Element.prototype", "getBoundingClientRect", "value", value_252, True)
        value_254 = [_Cell(item) for item in ("clientWidth", "clientHeight", "offsetWidth", "offsetHeight",)]
        value_255 = _Vector(value_254, 4)
        local_t2p_l145_0cd52f4c23_255 = _Cell(value_255)
        value_257 = local_t2p_l145_0cd52f4c23_255
        value_258 = value_257
        local_t2p_l146_e0c98ecf34_258 = value_258
        local_t2p_l147_f90dc91665_259 = 0.0
        while True:
            value_261 = local_t2p_l147_f90dc91665_259
            value_262 = local_t2p_l146_e0c98ecf34_258
            if value_262 is None:
                raise PortableFault(1, None)
            value_263 = value_262._value if not value_262._state else value_262.get()
            value_264 = len(value_263.cells)
            value_265 = int(value_264) & ((1 << 64) - 1)
            value_266 = float(value_265)
            value_267 = value_261 < value_266
            value_268 = value_267
            if not value_268:
                break
            try:
                value_269 = local_t2p_l146_e0c98ecf34_258
                if value_269 is None:
                    raise PortableFault(1, None)
                value_270 = value_269._value if not value_269._state else value_269.get()
                value_271 = local_t2p_l147_f90dc91665_259
                value_272 = value_271
                if math.isnan(value_272):
                    value_272 = 0
                elif math.isinf(value_272):
                    value_272 = ((1 << 64) - 1) if value_272 > 0 else 0
                else:
                    value_272 = int(value_272)
                value_273 = int(value_272) & ((1 << 64) - 1)
                if value_273 < 0 or value_273 >= len(value_270.cells):
                    raise PortableFault(1, None)
                value_274 = value_270.cells[value_273]
                value_274 = value_274._value if not value_274._state else value_274.get()
                local_t2p_l148_6d4368a803_274 = value_274
                value_276 = local_t2p_l147_f90dc91665_259
                value_277 = value_276 >= 2.0
                local_t2p_l149_a3697c3e83_277 = value_277
                value_279 = local_t2p_l147_f90dc91665_259
                if 2.0 == 0.0:
                    value_280 = float('nan')
                else:
                    try:
                        value_280 = math.fmod(value_279, 2.0)
                    except ValueError:
                        value_280 = float('nan')
                value_281 = value_280 == 0.0
                local_t2p_l150_e87f8ce08f_281 = value_281
                value_283 = local_t2p_l149_a3697c3e83_277
                if value_283:
                    value_284 = "HTMLElement"
                else:
                    value_284 = "Element"
                local_t2p_l151_9fc4f6207a_284 = value_284
                value_286 = local_t2p_l127_ca7e0756c7_0
                value_287 = local_t2p_l151_9fc4f6207a_284
                value_288 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_286, value_287, True, True)
                value_289 = local_t2p_l151_9fc4f6207a_284
                value_290 = value_289 + ".prototype"
                value_291 = local_t2p_l148_6d4368a803_274
                value_292 = local_t2p_l127_ca7e0756c7_0
                value_293 = _Cell(value_292)
                value_294 = local_t2p_l144_afba9a0f90_218
                value_295 = _Cell(value_294)
                value_296 = local_t2p_l148_6d4368a803_274
                value_297 = _Cell(value_296)
                value_298 = local_t2p_l149_a3697c3e83_277
                value_299 = _Cell(value_298)
                value_300 = local_t2p_l150_e87f8ce08f_281
                value_301 = _Cell(value_300)
                def value_302(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1a4e9003b(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_303 = capture0._value if not capture0._state else capture0.get()
                        value_304 = _Cell(value_303)
                        value_305 = capture1._value if not capture1._state else capture1.get()
                        value_306 = _Cell(value_305)
                        value_307 = capture2._value if not capture2._state else capture2.get()
                        value_308 = _Cell(value_307)
                        value_309 = capture3._value if not capture3._state else capture3.get()
                        value_310 = _Cell(value_309)
                        value_311 = capture4._value if not capture4._state else capture4.get()
                        value_312 = _Cell(value_311)
                        return value_302(value_304, value_306, value_308, value_310, value_312)
                    return _Function(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1a4e9003b, invoke, clone, state._function_code(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1a4e9003b), (state, capture0, capture1, capture2, capture3, capture4,))
                value_313 = value_302(value_293, value_295, value_297, value_299, value_301)
                value_314 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_288, value_290, value_291, "get", value_313, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_315 = local_t2p_l147_f90dc91665_259
                value_316 = value_315 + 1.0
                local_t2p_l147_f90dc91665_259 = value_316
            except _Continue:
                continue
            except _Break:
                break
        value_317 = local_t2p_l144_afba9a0f90_218
        return value_317
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_bbe34f00e9 = False
def fn_t2p_rt_browser_document_owner_ts_jsBrows_bbe34f00e9(state, local_t2p_l160_dba3228c45_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_jsBrows_bbe34f00e9"
    if not _by_value:
        local_t2p_l160_dba3228c45_0 = local_t2p_l160_dba3228c45_0._value if not local_t2p_l160_dba3228c45_0._state else local_t2p_l160_dba3228c45_0.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_bbe34f00e9, unit_0f728021a670, unit_978244ecfe9e, unit_bc6bfd611a40, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_bbe34f00e9:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_0 as unit_0f728021a670
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_bbe34f00e9 = True
    try:
        value_2 = local_t2p_l160_dba3228c45_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[14].get() if value_3._addressed & (1 << 14) else value_3._fields[14])
        local_t2p_l161_56399994a4_4 = value_4
        value_6 = _Vector([], 0)
        local_t2p_l162_8080691cd2_6 = _Cell(value_6)
        value_8 = local_t2p_l162_8080691cd2_6
        value_9 = value_8
        local_t2p_l163_2b47db7f96_9 = value_9
        value_11 = local_t2p_l160_dba3228c45_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[13].get() if value_12._addressed & (1 << 13) else value_12._fields[13])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[7].get() if value_14._addressed & (1 << 7) else value_14._fields[7])
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l161_56399994a4_4
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_23 == 0.0
            value_16 = value_24
        if value_16:
            raise _Return(None)
        else:
            pass
        value_25 = local_t2p_l160_dba3228c45_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[15].get() if value_26._addressed & (1 << 15) else value_26._fields[15])
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29.invoke()
        local_t2p_l164_eedf7b2887_30 = 0.0
        while True:
            value_32 = local_t2p_l164_eedf7b2887_30
            value_33 = local_t2p_l161_56399994a4_4
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = len(value_36.cells)
            value_38 = int(value_37) & ((1 << 64) - 1)
            value_39 = float(value_38)
            value_40 = value_32 < value_39
            value_41 = value_40
            if not value_41:
                break
            try:
                value_42 = local_t2p_l161_56399994a4_4
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = local_t2p_l164_eedf7b2887_30
                value_47 = value_46
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 64) - 1)
                if value_48 < 0 or value_48 >= len(value_45.cells):
                    raise PortableFault(1, None)
                value_49 = value_45.cells[value_48]
                value_49 = value_49._value if not value_49._state else value_49.get()
                local_t2p_l165_e9f40e69ab_49 = value_49
                value_51 = _Vector([], 0)
                local_t2p_l166_17780fbaaa_51 = _Cell(value_51)
                value_53 = local_t2p_l166_17780fbaaa_51
                value_54 = value_53
                local_t2p_l167_539316a31d_54 = value_54
                local_t2p_l168_b0cb593167_55 = 0.0
                while True:
                    value_57 = local_t2p_l168_b0cb593167_55
                    value_58 = local_t2p_l165_e9f40e69ab_49
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58._value if not value_58._state else value_58.get()
                    value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = len(value_61.cells)
                    value_63 = int(value_62) & ((1 << 64) - 1)
                    value_64 = float(value_63)
                    value_65 = value_57 < value_64
                    value_66 = value_65
                    if not value_66:
                        break
                    try:
                        def value_67():
                            nonlocal local_t2p_l160_dba3228c45_0, local_t2p_l164_eedf7b2887_30, local_t2p_l168_b0cb593167_55
                            value_68 = local_t2p_l165_e9f40e69ab_49
                            if value_68 is None:
                                raise PortableFault(1, None)
                            value_69 = value_68._value if not value_68._state else value_68.get()
                            value_70 = (value_69._fields[2].get() if value_69._addressed & (1 << 2) else value_69._fields[2])
                            if value_70 is None:
                                raise PortableFault(1, None)
                            value_71 = value_70._value if not value_70._state else value_70.get()
                            value_72 = local_t2p_l168_b0cb593167_55
                            value_73 = value_72
                            if math.isnan(value_73):
                                value_73 = 0
                            elif math.isinf(value_73):
                                value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                            else:
                                value_73 = int(value_73)
                            value_74 = int(value_73) & ((1 << 64) - 1)
                            if value_74 < 0 or value_74 >= len(value_71.cells):
                                raise PortableFault(1, None)
                            value_75 = value_71.cells[value_74]
                            value_75 = value_75._value if not value_75._state else value_75.get()
                            local_t2p_l169_cfb1510321_75 = value_75
                            value_77 = local_t2p_l160_dba3228c45_0
                            if value_77 is None:
                                raise PortableFault(1, None)
                            value_78 = value_77._value if not value_77._state else value_77.get()
                            value_79 = (value_78._fields[15].get() if value_78._addressed & (1 << 15) else value_78._fields[15])
                            if value_79 is None:
                                raise PortableFault(1, None)
                            value_80 = value_79._value if not value_79._state else value_79.get()
                            value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                            value_82 = local_t2p_l169_cfb1510321_75
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82._value if not value_82._state else value_82.get()
                            value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                            if value_81 is None:
                                raise PortableFault(1, None)
                            value_85 = value_81.invoke(value_84)
                            local_t2p_l170_ee05324780_85 = value_85
                            value_87 = local_t2p_l170_ee05324780_85
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_88 = value_87._value if not value_87._state else value_87.get()
                            value_89 = len(value_88.cells)
                            value_90 = int(value_89) & ((1 << 64) - 1)
                            value_91 = float(value_90)
                            value_92 = value_91 != 1.0
                            if value_92:
                                value_93 = local_t2p_l160_dba3228c45_0
                                if value_93 is None:
                                    raise PortableFault(1, None)
                                value_94 = value_93._value if not value_93._state else value_93.get()
                                value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                                if value_95 is None:
                                    raise PortableFault(1, None)
                                value_96 = value_95._value if not value_95._state else value_95.get()
                                value_97 = (value_96._fields[0].get() if value_96._addressed & (1 << 0) else value_96._fields[0])
                                value_98 = local_t2p_l169_cfb1510321_75
                                if value_98 is None:
                                    raise PortableFault(1, None)
                                value_99 = value_98._value if not value_98._state else value_98.get()
                                value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
                                value_101 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_97, value_100, True)
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101._value if not value_101._state else value_101.get()
                                value_103 = (value_102._fields[2].get() if value_102._addressed & (1 << 2) else value_102._fields[2])
                                value_104 = "t2p: resize target requires measured CSS boxes: " + value_103
                                value_105 = value_104 + " at "
                                value_106 = local_t2p_l169_cfb1510321_75
                                if value_106 is None:
                                    raise PortableFault(1, None)
                                value_107 = value_106._value if not value_106._state else value_106.get()
                                value_108 = (value_107._fields[0].get() if value_107._addressed & (1 << 0) else value_107._fields[0])
                                local_t2p_l171_a234491217_108 = value_108
                                value_110 = local_t2p_l171_a234491217_108
                                value_111 = value_110 == 0.0
                                if value_111:
                                    value_112 = "0"
                                else:
                                    value_113 = local_t2p_l171_a234491217_108
                                    value_114 = _t2p_float_text(value_113, 64, "Decimal")
                                    value_112 = value_114
                                value_115 = value_112
                                value_116 = value_105 + value_115
                                value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_116, True)
                                raise _Return(None)
                            else:
                                pass
                            value_118 = local_t2p_l170_ee05324780_85
                            if value_118 is None:
                                raise PortableFault(1, None)
                            value_119 = value_118._value if not value_118._state else value_118.get()
                            value_120 = 0.0
                            if math.isnan(value_120):
                                value_120 = 0
                            elif math.isinf(value_120):
                                value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
                            else:
                                value_120 = int(value_120)
                            value_121 = int(value_120) & ((1 << 64) - 1)
                            if value_121 < 0 or value_121 >= len(value_119.cells):
                                raise PortableFault(1, None)
                            value_122 = value_119.cells[value_121]
                            value_122 = value_122._value if not value_122._state else value_122.get()
                            local_t2p_l172_329f1406cf_122 = value_122
                            value_124 = local_t2p_l169_cfb1510321_75
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124._value if not value_124._state else value_124.get()
                            value_126 = (value_125._fields[1].get() if value_125._addressed & (1 << 1) else value_125._fields[1])
                            value_127 = value_126 == "border-box"
                            local_t2p_l173_06567c6827_127 = value_127
                            value_129 = local_t2p_l169_cfb1510321_75
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129._value if not value_129._state else value_129.get()
                            value_131 = (value_130._fields[1].get() if value_130._addressed & (1 << 1) else value_130._fields[1])
                            value_132 = value_131 == "device-pixel-content-box"
                            local_t2p_l174_40543aba3e_132 = value_132
                            value_134 = local_t2p_l173_06567c6827_127
                            if value_134:
                                value_136 = local_t2p_l172_329f1406cf_122
                                if value_136 is None:
                                    raise PortableFault(1, None)
                                value_137 = value_136._value if not value_136._state else value_136.get()
                                value_138 = (value_137._fields[2].get() if value_137._addressed & (1 << 2) else value_137._fields[2])
                                value_135 = value_138
                            else:
                                value_139 = local_t2p_l174_40543aba3e_132
                                if value_139:
                                    value_141 = local_t2p_l172_329f1406cf_122
                                    if value_141 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_141._value if not value_141._state else value_141.get()
                                    value_143 = (value_142._fields[13].get() if value_142._addressed & (1 << 13) else value_142._fields[13])
                                    value_140 = value_143
                                else:
                                    value_144 = local_t2p_l172_329f1406cf_122
                                    if value_144 is None:
                                        raise PortableFault(1, None)
                                    value_145 = value_144._value if not value_144._state else value_144.get()
                                    value_146 = (value_145._fields[9].get() if value_145._addressed & (1 << 9) else value_145._fields[9])
                                    value_140 = value_146
                                value_135 = value_140
                            local_t2p_l175_9a4619eb6b_146 = value_135
                            value_148 = local_t2p_l173_06567c6827_127
                            if value_148:
                                value_150 = local_t2p_l172_329f1406cf_122
                                if value_150 is None:
                                    raise PortableFault(1, None)
                                value_151 = value_150._value if not value_150._state else value_150.get()
                                value_152 = (value_151._fields[3].get() if value_151._addressed & (1 << 3) else value_151._fields[3])
                                value_149 = value_152
                            else:
                                value_153 = local_t2p_l174_40543aba3e_132
                                if value_153:
                                    value_155 = local_t2p_l172_329f1406cf_122
                                    if value_155 is None:
                                        raise PortableFault(1, None)
                                    value_156 = value_155._value if not value_155._state else value_155.get()
                                    value_157 = (value_156._fields[14].get() if value_156._addressed & (1 << 14) else value_156._fields[14])
                                    value_154 = value_157
                                else:
                                    value_158 = local_t2p_l172_329f1406cf_122
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158._value if not value_158._state else value_158.get()
                                    value_160 = (value_159._fields[10].get() if value_159._addressed & (1 << 10) else value_159._fields[10])
                                    value_154 = value_160
                                value_149 = value_154
                            local_t2p_l176_e12fe5541c_160 = value_149
                            value_162 = local_t2p_l175_9a4619eb6b_146
                            value_163 = local_t2p_l169_cfb1510321_75
                            if value_163 is None:
                                raise PortableFault(1, None)
                            value_164 = value_163._value if not value_163._state else value_163.get()
                            value_165 = (value_164._fields[2].get() if value_164._addressed & (1 << 2) else value_164._fields[2])
                            value_166 = value_162 == value_165
                            value_167 = value_166
                            if value_166:
                                value_168 = local_t2p_l176_e12fe5541c_160
                                value_169 = local_t2p_l169_cfb1510321_75
                                if value_169 is None:
                                    raise PortableFault(1, None)
                                value_170 = value_169._value if not value_169._state else value_169.get()
                                value_171 = (value_170._fields[3].get() if value_170._addressed & (1 << 3) else value_170._fields[3])
                                value_172 = value_168 == value_171
                                value_167 = value_172
                            if value_167:
                                raise _Continue()
                            else:
                                pass
                            value_173 = None
                            try:
                                value_175 = local_t2p_l169_cfb1510321_75
                                if value_175 is None:
                                    raise PortableFault(1, None)
                                value_176 = value_175._value if not value_175._state else value_175.get()
                                value_174 = value_176
                            except PortableFault as value_177:
                                value_173 = value_177
                                value_174 = None
                            value_178 = local_t2p_l175_9a4619eb6b_146
                            if value_173 is not None:
                                raise value_173
                            value_174._cell(2).value = value_178
                            value_179 = None
                            try:
                                value_181 = local_t2p_l169_cfb1510321_75
                                if value_181 is None:
                                    raise PortableFault(1, None)
                                value_182 = value_181._value if not value_181._state else value_181.get()
                                value_180 = value_182
                            except PortableFault as value_183:
                                value_179 = value_183
                                value_180 = None
                            value_184 = local_t2p_l176_e12fe5541c_160
                            if value_179 is not None:
                                raise value_179
                            value_180._cell(3).value = value_184
                            value_185 = local_t2p_l167_539316a31d_54
                            if value_185 is None:
                                raise PortableFault(1, None)
                            value_186 = value_185._value if not value_185._state else value_185.get()
                            value_187 = local_t2p_l161_56399994a4_4
                            if value_187 is None:
                                raise PortableFault(1, None)
                            value_188 = value_187._value if not value_187._state else value_187.get()
                            value_189 = (value_188._fields[1].get() if value_188._addressed & (1 << 1) else value_188._fields[1])
                            value_190 = local_t2p_l169_cfb1510321_75
                            if value_190 is None:
                                raise PortableFault(1, None)
                            value_191 = value_190._value if not value_190._state else value_190.get()
                            value_192 = (value_191._fields[0].get() if value_191._addressed & (1 << 0) else value_191._fields[0])
                            value_193 = local_t2p_l172_329f1406cf_122
                            if value_189 is None:
                                raise PortableFault(1, None)
                            value_194 = value_189.invoke(value_192, value_193)
                            value_195 = value_186.capacity
                            try:
                                value_186.cells.append(_Cell(value_194))
                                value_196 = len(value_186.cells)
                                value_186.capacity = value_195 if value_196 <= value_195 else max(value_196, max(1, value_195 * 2))
                                if value_186.capacity != value_195:
                                    value_186.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        value_67()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_197():
                            nonlocal local_t2p_l160_dba3228c45_0, local_t2p_l164_eedf7b2887_30, local_t2p_l168_b0cb593167_55
                            value_198 = local_t2p_l168_b0cb593167_55
                            value_199 = value_198 + 1.0
                            local_t2p_l168_b0cb593167_55 = value_199
                        value_197()
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_200 = local_t2p_l167_539316a31d_54
                if value_200 is None:
                    raise PortableFault(1, None)
                value_201 = value_200._value if not value_200._state else value_200.get()
                value_202 = len(value_201.cells)
                value_203 = int(value_202) & ((1 << 64) - 1)
                value_204 = float(value_203)
                value_205 = value_204 > 0.0
                if value_205:
                    def value_206():
                        nonlocal local_t2p_l160_dba3228c45_0, local_t2p_l164_eedf7b2887_30
                        value_207 = local_t2p_l163_2b47db7f96_9
                        if value_207 is None:
                            raise PortableFault(1, None)
                        value_208 = value_207._value if not value_207._state else value_207.get()
                        value_209 = local_t2p_l165_e9f40e69ab_49
                        value_210 = local_t2p_l167_539316a31d_54
                        value_211 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_ResizeD_6aa23cf080(value_209, value_210)
                        local_t2p_l177_6943ff4e80_211 = _Cell(value_211)
                        value_213 = local_t2p_l177_6943ff4e80_211
                        value_214 = value_213
                        value_215 = value_208.capacity
                        try:
                            value_208.cells.append(_Cell(value_214))
                            value_216 = len(value_208.cells)
                            value_208.capacity = value_215 if value_216 <= value_215 else max(value_216, max(1, value_215 * 2))
                            if value_208.capacity != value_215:
                                value_208.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    value_206()
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_217 = local_t2p_l164_eedf7b2887_30
                value_218 = value_217 + 1.0
                local_t2p_l164_eedf7b2887_30 = value_218
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l178_3fae759af4_218 = 0.0
        while True:
            value_220 = local_t2p_l178_3fae759af4_218
            value_221 = local_t2p_l163_2b47db7f96_9
            if value_221 is None:
                raise PortableFault(1, None)
            value_222 = value_221._value if not value_221._state else value_221.get()
            value_223 = len(value_222.cells)
            value_224 = int(value_223) & ((1 << 64) - 1)
            value_225 = float(value_224)
            value_226 = value_220 < value_225
            value_227 = value_226
            if value_226:
                value_228 = local_t2p_l160_dba3228c45_0
                if value_228 is None:
                    raise PortableFault(1, None)
                value_229 = value_228._value if not value_228._state else value_228.get()
                value_230 = (value_229._fields[13].get() if value_229._addressed & (1 << 13) else value_229._fields[13])
                if value_230 is None:
                    raise PortableFault(1, None)
                value_231 = value_230._value if not value_230._state else value_230.get()
                value_232 = (value_231._fields[7].get() if value_231._addressed & (1 << 7) else value_231._fields[7])
                value_233 = not (value_232)
                value_227 = value_233
            value_234 = value_227
            if not value_234:
                break
            try:
                value_235 = local_t2p_l163_2b47db7f96_9
                if value_235 is None:
                    raise PortableFault(1, None)
                value_236 = value_235._value if not value_235._state else value_235.get()
                value_237 = local_t2p_l178_3fae759af4_218
                value_238 = value_237
                if math.isnan(value_238):
                    value_238 = 0
                elif math.isinf(value_238):
                    value_238 = ((1 << 64) - 1) if value_238 > 0 else 0
                else:
                    value_238 = int(value_238)
                value_239 = int(value_238) & ((1 << 64) - 1)
                if value_239 < 0 or value_239 >= len(value_236.cells):
                    raise PortableFault(1, None)
                value_240 = value_236.cells[value_239]
                value_240 = value_240._value if not value_240._state else value_240.get()
                local_t2p_l179_3f91bb9e57_240 = value_240
                value_242 = local_t2p_l179_3f91bb9e57_240
                if value_242 is None:
                    raise PortableFault(1, None)
                value_243 = value_242._value if not value_242._state else value_242.get()
                value_244 = (value_243._fields[0].get() if value_243._addressed & (1 << 0) else value_243._fields[0])
                local_t2p_l180_1b5db7117d_244 = value_244
                value_246 = None
                try:
                    try:
                        def value_248():
                            nonlocal local_t2p_l160_dba3228c45_0, local_t2p_l178_3fae759af4_218
                            value_249 = local_t2p_l160_dba3228c45_0
                            if value_249 is None:
                                raise PortableFault(1, None)
                            value_250 = value_249._value if not value_249._state else value_249.get()
                            value_251 = (value_250._fields[3].get() if value_250._addressed & (1 << 3) else value_250._fields[3])
                            if value_251 is None:
                                raise PortableFault(1, None)
                            value_252 = value_251._value if not value_251._state else value_251.get()
                            value_253 = (value_252._fields[6].get() if value_252._addressed & (1 << 6) else value_252._fields[6])
                            value_254 = local_t2p_l179_3f91bb9e57_240
                            value_255 = _Cell(value_254)
                            value_256 = local_t2p_l180_1b5db7117d_244
                            value_257 = _Cell(value_256)
                            def value_258(capture0, capture1):
                                def invoke():
                                    return unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0f43d46bb4(state, capture0, capture1)
                                def clone():
                                    value_259 = capture0._value if not capture0._state else capture0.get()
                                    value_260 = _Cell(value_259)
                                    value_261 = capture1._value if not capture1._state else capture1.get()
                                    value_262 = _Cell(value_261)
                                    return value_258(value_260, value_262)
                                return _Function(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0f43d46bb4, invoke, clone, state._function_code(unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0f43d46bb4), (state, capture0, capture1,))
                            value_263 = value_258(value_255, value_257)
                            if value_253 is None:
                                raise PortableFault(1, None)
                            value_264 = value_253.invoke(value_263)
                        value_248()
                    except _Thrown as value_247:
                        if value_247.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l181_d33c509333_264 = _Cell(value_247.value)
                            value_266 = local_t2p_l160_dba3228c45_0
                            if value_266 is None:
                                raise PortableFault(1, None)
                            value_267 = value_266._value if not value_266._state else value_266.get()
                            value_268 = (value_267._fields[3].get() if value_267._addressed & (1 << 3) else value_267._fields[3])
                            if value_268 is None:
                                raise PortableFault(1, None)
                            value_269 = value_268._value if not value_268._state else value_268.get()
                            value_270 = (value_269._fields[5].get() if value_269._addressed & (1 << 5) else value_269._fields[5])
                            value_271 = local_t2p_l181_d33c509333_264._value if not local_t2p_l181_d33c509333_264._state else local_t2p_l181_d33c509333_264.get()
                            if value_270 is None:
                                raise PortableFault(1, None)
                            value_272 = value_270.invoke(value_271)
                        else:
                            raise
                except BaseException as value_247:
                    value_246 = value_247
                if not isinstance(value_246, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_246):
                            pass
                    except BaseException as value_247:
                        value_246 = value_247
                if value_246 is not None:
                    raise value_246
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_273 = local_t2p_l178_3fae759af4_218
                value_274 = value_273 + 1.0
                local_t2p_l178_3fae759af4_218 = value_274
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d5eda204d6 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_d5eda204d6(state, local_t2p_l496_5b2a6fdfe1_0, local_t2p_l497_ae6655a79d_1, local_t2p_l498_469f77a78e_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_d5eda204d6"
    if not _by_value:
        local_t2p_l496_5b2a6fdfe1_0 = local_t2p_l496_5b2a6fdfe1_0._value if not local_t2p_l496_5b2a6fdfe1_0._state else local_t2p_l496_5b2a6fdfe1_0.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d5eda204d6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d5eda204d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d5eda204d6 = True
    try:
        value_4 = local_t2p_l496_5b2a6fdfe1_0
        value_5 = "Failed to construct '" + value_4
        value_6 = value_5 + "': Please use the 'new' operator, this DOM object constructor cannot be called as a function."
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0b1c769ee0 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_0b1c769ee0(state, local_t2p_l499_e1383f4d52_0, local_t2p_l500_93817ce5d7_1, local_t2p_l501_1fb8749e80_2, local_t2p_l502_99e128b1e4_3, local_t2p_l503_ed16e6bea3_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_0b1c769ee0"
    if not _by_value:
        local_t2p_l499_e1383f4d52_0 = local_t2p_l499_e1383f4d52_0._value if not local_t2p_l499_e1383f4d52_0._state else local_t2p_l499_e1383f4d52_0.get()
        local_t2p_l500_93817ce5d7_1 = local_t2p_l500_93817ce5d7_1._value if not local_t2p_l500_93817ce5d7_1._state else local_t2p_l500_93817ce5d7_1.get()
        local_t2p_l501_1fb8749e80_2 = local_t2p_l501_1fb8749e80_2._value if not local_t2p_l501_1fb8749e80_2._state else local_t2p_l501_1fb8749e80_2.get()
        local_t2p_l502_99e128b1e4_3 = local_t2p_l502_99e128b1e4_3._value if not local_t2p_l502_99e128b1e4_3._state else local_t2p_l502_99e128b1e4_3.get()
        local_t2p_l503_ed16e6bea3_4 = local_t2p_l503_ed16e6bea3_4._value if not local_t2p_l503_ed16e6bea3_4._state else local_t2p_l503_ed16e6bea3_4.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0b1c769ee0, unit_51fda80c043a, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0b1c769ee0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0b1c769ee0 = True
    try:
        value_6 = _Vector([], 0)
        local_t2p_l504_6040cb87d3_6 = _Cell(value_6)
        value_8 = local_t2p_l504_6040cb87d3_6
        value_9 = value_8
        local_t2p_l505_c54c4e8bce_9 = value_9
        local_t2p_l506_edb8dfdf9f_10 = 0.0
        while True:
            value_12 = local_t2p_l506_edb8dfdf9f_10
            value_13 = value_12 < 4.0
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l505_c54c4e8bce_9
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = local_t2p_l500_93817ce5d7_1
                value_18 = local_t2p_l503_ed16e6bea3_4
                value_19 = local_t2p_l506_edb8dfdf9f_10
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19, True)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_21 = value_17.invoke(value_20)
                value_22 = value_16.capacity
                try:
                    value_16.cells.append(_Cell(value_21))
                    value_23 = len(value_16.cells)
                    value_16.capacity = value_22 if value_23 <= value_22 else max(value_23, max(1, value_22 * 2))
                    if value_16.capacity != value_22:
                        value_16.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_24 = local_t2p_l506_edb8dfdf9f_10
                value_25 = value_24 + 1.0
                local_t2p_l506_edb8dfdf9f_10 = value_25
            except _Continue:
                continue
            except _Break:
                break
        value_26 = local_t2p_l501_1fb8749e80_2
        value_27 = local_t2p_l505_c54c4e8bce_9
        value_28 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_RectDat_a74d930364(value_26, value_27)
        local_t2p_l507_974132fc1e_28 = _Cell(value_28)
        value_30 = local_t2p_l507_974132fc1e_28
        value_31 = value_30
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l508_c00033ee7a_33 = _Cell(value_33)
        value_35 = local_t2p_l508_c00033ee7a_33
        value_36 = value_35
        local_t2p_l509_30ff9f5cf5_36 = value_36
        value_38 = local_t2p_l502_99e128b1e4_3
        value_39 = value_38.tag
        value_40 = value_39 == 7
        if value_40:
            value_41 = local_t2p_l499_e1383f4d52_0
            value_42 = local_t2p_l502_99e128b1e4_3
            if value_42.tag != 7:
                raise PortableFault(1, None)
            value_43 = (value_42._payload[0] if type(value_42._payload) is tuple else value_42._payload[0].get())
            value_44 = local_t2p_l509_30ff9f5cf5_36
            if not isinstance(value_41, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_41.check(state._heap, value_43, 1, "t2p: invalid weak-table handle")
            value_41.set_entry(value_43, value_44)
        else:
            pass
        value_45 = local_t2p_l502_99e128b1e4_3
        return value_45
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1937936a7d = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_1937936a7d(state, local_t2p_l604_5c73495b6a_0, local_t2p_l605_f3210bc4db_1, local_t2p_l606_548bfca67e_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_1937936a7d"
    if not _by_value:
        local_t2p_l604_5c73495b6a_0 = local_t2p_l604_5c73495b6a_0._value if not local_t2p_l604_5c73495b6a_0._state else local_t2p_l604_5c73495b6a_0.get()
        local_t2p_l605_f3210bc4db_1 = local_t2p_l605_f3210bc4db_1._value if not local_t2p_l605_f3210bc4db_1._state else local_t2p_l605_f3210bc4db_1.get()
        local_t2p_l606_548bfca67e_2 = local_t2p_l606_548bfca67e_2._value if not local_t2p_l606_548bfca67e_2._state else local_t2p_l606_548bfca67e_2.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1937936a7d, unit_51fda80c043a, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1937936a7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1937936a7d = True
    try:
        value_4 = local_t2p_l604_5c73495b6a_0
        value_5 = local_t2p_l605_f3210bc4db_1
        value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_5, True)
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l606_548bfca67e_2
        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_8, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_7, value_10], 2)
        local_t2p_l607_d1388aeabe_11 = _Cell(value_11)
        value_13 = local_t2p_l607_d1388aeabe_11
        value_14 = value_13
        if value_4 is None:
            raise PortableFault(1, None)
        value_15 = value_4.invoke(value_14)
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_16], 1)
        local_t2p_l608_0813a5c274_17 = _Cell(value_17)
        value_19 = local_t2p_l608_0813a5c274_17
        value_20 = value_19
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_20, True)
        local_t2p_l609_8eb6f84026_21 = value_21
        value_23 = local_t2p_l609_8eb6f84026_21
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca(state, value_23, True)
        value_25 = local_t2p_l609_8eb6f84026_21
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
