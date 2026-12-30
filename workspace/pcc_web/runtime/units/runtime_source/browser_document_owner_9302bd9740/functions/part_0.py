# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_scrollG_4f4ed928f5 = False
def fn_t2p_rt_browser_document_owner_ts_scrollG_4f4ed928f5(state, local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_scrollG_4f4ed928f5"
    if not _by_value:
        local_t2p_l107_4e12ac27c8_0 = local_t2p_l107_4e12ac27c8_0._value if not local_t2p_l107_4e12ac27c8_0._state else local_t2p_l107_4e12ac27c8_0.get()
        local_t2p_l108_d9cd7b3475_1 = local_t2p_l108_d9cd7b3475_1._value if not local_t2p_l108_d9cd7b3475_1._state else local_t2p_l108_d9cd7b3475_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_scrollG_4f4ed928f5, unit_0aa4b586337d, unit_1b146fe98089, unit_1d66af220867, unit_5178b0ef0274, unit_557cc4ea44b0, unit_7c4329879645, unit_8a5ee0abde68
    if not _linked_fn_t2p_rt_browser_document_owner_ts_scrollG_4f4ed928f5:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_5 as unit_0aa4b586337d
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_d as unit_1d66af220867
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_2 as unit_5178b0ef0274
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_6 as unit_7c4329879645
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_a as unit_8a5ee0abde68
        _linked_fn_t2p_rt_browser_document_owner_ts_scrollG_4f4ed928f5 = True
    try:
        value_3 = local_t2p_l107_4e12ac27c8_0
        value_4 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_3, "Element", True, True)
        local_t2p_l109_9cb708f1bd_4 = value_4
        value_6 = local_t2p_l107_4e12ac27c8_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l108_d9cd7b3475_1
        value_9 = _Cell(value_8)
        def value_10(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f462389dc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _Cell(value_13)
                return value_10(value_12, value_14)
            return _Function(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f462389dc, invoke, clone, state._function_code(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2f462389dc), (state, capture0, capture1,))
        value_15 = value_10(value_7, value_9)
        local_t2p_l110_ea352cdc7a_15 = value_15
        value_17 = local_t2p_l108_d9cd7b3475_1
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l110_ea352cdc7a_15
        value_20 = _Cell(value_19)
        def value_21(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8125d0915c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = value_24.clone() if value_24 is not None else None
                value_26 = _Cell(value_25)
                return value_21(value_23, value_26)
            return _Function(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8125d0915c, invoke, clone, state._function_code(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8125d0915c), (state, capture0, capture1,))
        value_27 = value_21(value_18, value_20)
        local_t2p_l111_90fcc95819_27 = value_27
        def value_29():
            def invoke(argument0):
                return unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_da7daca424(state, _Cell(argument0))
            def clone():
                return value_29()
            return _Function(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_da7daca424, invoke, clone, state._function_code(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_da7daca424), (state, ))
        value_30 = value_29()
        local_t2p_l112_d2555c70f0_30 = value_30
        value_32 = [_Cell(item) for item in ("scrollWidth", "scrollHeight", "scrollLeft", "scrollTop",)]
        value_33 = _Vector(value_32, 4)
        local_t2p_l113_2af19f2002_33 = _Cell(value_33)
        value_35 = local_t2p_l113_2af19f2002_33
        value_36 = value_35
        local_t2p_l114_c1b047f1d0_36 = value_36
        local_t2p_l115_7d3eede67d_37 = 0.0
        while True:
            value_39 = local_t2p_l115_7d3eede67d_37
            value_40 = local_t2p_l114_c1b047f1d0_36
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = len(value_41.cells)
            value_43 = int(value_42) & ((1 << 64) - 1)
            value_44 = float(value_43)
            value_45 = value_39 < value_44
            value_46 = value_45
            if not value_46:
                break
            try:
                value_47 = local_t2p_l114_c1b047f1d0_36
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = local_t2p_l115_7d3eede67d_37
                value_50 = value_49
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 64) - 1)
                if value_51 < 0 or value_51 >= len(value_48.cells):
                    raise PortableFault(1, None)
                value_52 = value_48.cells[value_51]
                value_52 = value_52._value if not value_52._state else value_52.get()
                local_t2p_l116_1b5eaeac14_52 = value_52
                value_54 = local_t2p_l115_7d3eede67d_37
                local_t2p_l117_eddef7ff3e_54 = value_54
                value_56 = local_t2p_l109_9cb708f1bd_4
                value_57 = local_t2p_l116_1b5eaeac14_52
                value_58 = local_t2p_l107_4e12ac27c8_0
                value_59 = _Cell(value_58)
                value_60 = local_t2p_l110_ea352cdc7a_15
                value_61 = _Cell(value_60)
                value_62 = local_t2p_l117_eddef7ff3e_54
                value_63 = _Cell(value_62)
                def value_64(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2b7abafd(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_65 = capture0._value if not capture0._state else capture0.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture1._value if not capture1._state else capture1.get()
                        value_68 = value_67.clone() if value_67 is not None else None
                        value_69 = _Cell(value_68)
                        value_70 = capture2._value if not capture2._state else capture2.get()
                        value_71 = _Cell(value_70)
                        return value_64(value_66, value_69, value_71)
                    return _Function(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2b7abafd, invoke, clone, state._function_code(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2b7abafd), (state, capture0, capture1, capture2,))
                value_72 = value_64(value_59, value_61, value_63)
                value_73 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_56, "Element.prototype", value_57, "get", value_72, True)
                value_74 = local_t2p_l117_eddef7ff3e_54
                value_75 = value_74 >= 2.0
                if value_75:
                    value_76 = local_t2p_l109_9cb708f1bd_4
                    value_77 = local_t2p_l116_1b5eaeac14_52
                    value_78 = local_t2p_l107_4e12ac27c8_0
                    value_79 = _Cell(value_78)
                    value_80 = local_t2p_l111_90fcc95819_27
                    value_81 = _Cell(value_80)
                    value_82 = local_t2p_l112_d2555c70f0_30
                    value_83 = _Cell(value_82)
                    value_84 = local_t2p_l117_eddef7ff3e_54
                    value_85 = _Cell(value_84)
                    def value_86(capture0, capture1, capture2, capture3):
                        def invoke(argument4, argument5):
                            return unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7babdf4b3(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                        def clone():
                            value_87 = capture0._value if not capture0._state else capture0.get()
                            value_88 = _Cell(value_87)
                            value_89 = capture1._value if not capture1._state else capture1.get()
                            value_90 = value_89.clone() if value_89 is not None else None
                            value_91 = _Cell(value_90)
                            value_92 = capture2._value if not capture2._state else capture2.get()
                            value_93 = value_92.clone() if value_92 is not None else None
                            value_94 = _Cell(value_93)
                            value_95 = capture3._value if not capture3._state else capture3.get()
                            value_96 = _Cell(value_95)
                            return value_86(value_88, value_91, value_94, value_96)
                        return _Function(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7babdf4b3, invoke, clone, state._function_code(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7babdf4b3), (state, capture0, capture1, capture2, capture3,))
                    value_97 = value_86(value_79, value_81, value_83, value_85)
                    value_98 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_76, "Element.prototype", value_77, "set", value_97, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_99 = local_t2p_l115_7d3eede67d_37
                value_100 = value_99 + 1.0
                local_t2p_l115_7d3eede67d_37 = value_100
            except _Continue:
                continue
            except _Break:
                break
        value_101 = _Cell("scroll")
        value_102 = _Cell("scrollTo")
        value_103 = _Cell("scrollBy")
        value_104 = _Vector([value_101, value_102, value_103], 3)
        local_t2p_l118_0f6ac37989_104 = _Cell(value_104)
        value_106 = local_t2p_l118_0f6ac37989_104
        value_107 = value_106
        local_t2p_l119_ee62bc8e3f_107 = value_107
        local_t2p_l120_83e9545801_108 = 0.0
        while True:
            value_110 = local_t2p_l120_83e9545801_108
            value_111 = local_t2p_l119_ee62bc8e3f_107
            if value_111 is None:
                raise PortableFault(1, None)
            value_112 = value_111._value if not value_111._state else value_111.get()
            value_113 = len(value_112.cells)
            value_114 = int(value_113) & ((1 << 64) - 1)
            value_115 = float(value_114)
            value_116 = value_110 < value_115
            value_117 = value_116
            if not value_117:
                break
            try:
                value_118 = local_t2p_l119_ee62bc8e3f_107
                if value_118 is None:
                    raise PortableFault(1, None)
                value_119 = value_118._value if not value_118._state else value_118.get()
                value_120 = local_t2p_l120_83e9545801_108
                value_121 = value_120
                if math.isnan(value_121):
                    value_121 = 0
                elif math.isinf(value_121):
                    value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                else:
                    value_121 = int(value_121)
                value_122 = int(value_121) & ((1 << 64) - 1)
                if value_122 < 0 or value_122 >= len(value_119.cells):
                    raise PortableFault(1, None)
                value_123 = value_119.cells[value_122]
                value_123 = value_123._value if not value_123._state else value_123.get()
                local_t2p_l121_e79894b9e9_123 = value_123
                value_125 = local_t2p_l109_9cb708f1bd_4
                value_126 = local_t2p_l121_e79894b9e9_123
                value_127 = local_t2p_l107_4e12ac27c8_0
                value_128 = _Cell(value_127)
                value_129 = local_t2p_l110_ea352cdc7a_15
                value_130 = _Cell(value_129)
                value_131 = local_t2p_l111_90fcc95819_27
                value_132 = _Cell(value_131)
                value_133 = local_t2p_l112_d2555c70f0_30
                value_134 = _Cell(value_133)
                value_135 = local_t2p_l121_e79894b9e9_123
                value_136 = _Cell(value_135)
                def value_137(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_51963d9dfd(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_138 = capture0._value if not capture0._state else capture0.get()
                        value_139 = _Cell(value_138)
                        value_140 = capture1._value if not capture1._state else capture1.get()
                        value_141 = value_140.clone() if value_140 is not None else None
                        value_142 = _Cell(value_141)
                        value_143 = capture2._value if not capture2._state else capture2.get()
                        value_144 = value_143.clone() if value_143 is not None else None
                        value_145 = _Cell(value_144)
                        value_146 = capture3._value if not capture3._state else capture3.get()
                        value_147 = value_146.clone() if value_146 is not None else None
                        value_148 = _Cell(value_147)
                        value_149 = capture4._value if not capture4._state else capture4.get()
                        value_150 = _Cell(value_149)
                        return value_137(value_139, value_142, value_145, value_148, value_150)
                    return _Function(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_51963d9dfd, invoke, clone, state._function_code(unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_t2p_sta_51963d9dfd), (state, capture0, capture1, capture2, capture3, capture4,))
                value_151 = value_137(value_128, value_130, value_132, value_134, value_136)
                value_152 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_125, "Element.prototype", value_126, "value", value_151, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_153 = local_t2p_l120_83e9545801_108
                value_154 = value_153 + 1.0
                local_t2p_l120_83e9545801_108 = value_154
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8912e3749e = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_8912e3749e(state, local_t2p_l285_2425caa580_0, local_t2p_l286_8dc26dbca8_1, local_t2p_l287_01dde00aec_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_8912e3749e"
    if not _by_value:
        local_t2p_l285_2425caa580_0 = local_t2p_l285_2425caa580_0._value if not local_t2p_l285_2425caa580_0._state else local_t2p_l285_2425caa580_0.get()
        local_t2p_l286_8dc26dbca8_1 = local_t2p_l286_8dc26dbca8_1._value if not local_t2p_l286_8dc26dbca8_1._state else local_t2p_l286_8dc26dbca8_1.get()
        local_t2p_l287_01dde00aec_2 = local_t2p_l287_01dde00aec_2._value if not local_t2p_l287_01dde00aec_2._state else local_t2p_l287_01dde00aec_2.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8912e3749e, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8912e3749e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8912e3749e = True
    try:
        value_4 = local_t2p_l287_01dde00aec_2
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        local_t2p_l288_8122bdc4d3_5 = value_5
        value_7 = local_t2p_l288_8122bdc4d3_5
        value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_7, True)
        value_9 = not (value_8)
        if value_9:
            value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'MutationObserver': parameter 1 is not of type 'Function'.", True)
            return value_10
        else:
            pass
        value_11 = local_t2p_l286_8dc26dbca8_1
        value_12 = value_11.tag
        value_13 = value_12 == 7
        if value_13:
            value_14 = None
            try:
                value_16 = local_t2p_l286_8dc26dbca8_1
                if value_16.tag != 7:
                    raise PortableFault(1, None)
                value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_15 = value_18
            except PortableFault as value_19:
                value_14 = value_19
                value_15 = None
            if value_14 is not None:
                raise value_14
            value_15._cell(10).value = True
        else:
            pass
        value_20 = local_t2p_l285_2425caa580_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = local_t2p_l286_8dc26dbca8_1
        value_23 = local_t2p_l288_8122bdc4d3_5
        value_24 = _Vector([], 0)
        local_t2p_l289_4cb4af9464_24 = _Cell(value_24)
        value_26 = local_t2p_l289_4cb4af9464_24
        value_27 = value_26
        value_28 = _Vector([], 0)
        local_t2p_l290_3751000242_28 = _Cell(value_28)
        value_30 = local_t2p_l290_3751000242_28
        value_31 = value_30
        value_32 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_Observe_99b8f16b6b(value_22, value_23, value_27, value_31, False)
        local_t2p_l291_5809a249c8_32 = _Cell(value_32)
        value_34 = local_t2p_l291_5809a249c8_32
        value_35 = value_34
        value_36 = value_21.capacity
        try:
            value_21.cells.append(_Cell(value_35))
            value_37 = len(value_21.cells)
            value_21.capacity = value_36 if value_37 <= value_36 else max(value_37, max(1, value_36 * 2))
            if value_21.capacity != value_36:
                value_21.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_38 = local_t2p_l286_8dc26dbca8_1
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b47151ee04 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_b47151ee04(state, local_t2p_l535_ce7ac7303c_0, local_t2p_l536_9efe786c56_1, local_t2p_l537_b6bbef3564_2, local_t2p_l538_5b7157ca52_3, local_t2p_l539_8d81df9e6d_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_b47151ee04"
    if not _by_value:
        local_t2p_l535_ce7ac7303c_0 = local_t2p_l535_ce7ac7303c_0._value if not local_t2p_l535_ce7ac7303c_0._state else local_t2p_l535_ce7ac7303c_0.get()
        local_t2p_l536_9efe786c56_1 = local_t2p_l536_9efe786c56_1._value if not local_t2p_l536_9efe786c56_1._state else local_t2p_l536_9efe786c56_1.get()
        local_t2p_l537_b6bbef3564_2 = local_t2p_l537_b6bbef3564_2._value if not local_t2p_l537_b6bbef3564_2._state else local_t2p_l537_b6bbef3564_2.get()
        local_t2p_l538_5b7157ca52_3 = local_t2p_l538_5b7157ca52_3._value if not local_t2p_l538_5b7157ca52_3._state else local_t2p_l538_5b7157ca52_3.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b47151ee04, unit_232313f05355, unit_7b3fe7ddb961, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b47151ee04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b47151ee04 = True
    try:
        value_6 = local_t2p_l536_9efe786c56_1
        value_7 = local_t2p_l538_5b7157ca52_3
        if value_6 is None:
            raise PortableFault(1, None)
        value_8 = value_6.invoke(value_7, False)
        local_t2p_l540_bee0969299_8 = value_8
        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l541_21c83f85b0_10 = value_10
        local_t2p_l542_38d677de85_11 = 0.0
        while True:
            value_13 = local_t2p_l542_38d677de85_11
            value_14 = local_t2p_l535_ce7ac7303c_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l541_21c83f85b0_10
                value_22 = local_t2p_l535_ce7ac7303c_0
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l542_38d677de85_11
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_27 = value_23.cells[value_26]
                value_27 = value_27._value if not value_27._state else value_27.get()
                value_28 = local_t2p_l537_b6bbef3564_2
                value_29 = local_t2p_l540_bee0969299_8
                value_30 = local_t2p_l542_38d677de85_11
                if value_28 is None:
                    raise PortableFault(1, None)
                value_31 = value_28.invoke(value_29, value_30)
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_31, True)
                value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, value_27, value_32, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_34 = local_t2p_l542_38d677de85_11
                value_35 = value_34 + 1.0
                local_t2p_l542_38d677de85_11 = value_35
            except _Continue:
                continue
            except _Break:
                break
        value_36 = local_t2p_l541_21c83f85b0_10
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0f43d46bb4 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_0f43d46bb4(state, local_t2p_l618_d76d2823e2_0, local_t2p_l619_1075a75d17_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_0f43d46bb4"
    if not _by_value:
        local_t2p_l618_d76d2823e2_0 = local_t2p_l618_d76d2823e2_0._value if not local_t2p_l618_d76d2823e2_0._state else local_t2p_l618_d76d2823e2_0.get()
        local_t2p_l619_1075a75d17_1 = local_t2p_l619_1075a75d17_1._value if not local_t2p_l619_1075a75d17_1._state else local_t2p_l619_1075a75d17_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0f43d46bb4, unit_51fda80c043a, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0f43d46bb4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0f43d46bb4 = True
    try:
        value_3 = local_t2p_l619_1075a75d17_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        value_6 = local_t2p_l619_1075a75d17_1
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = local_t2p_l618_d76d2823e2_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_11, True)
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l619_1075a75d17_1
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
        value_17 = _Cell(value_16)
        value_18 = _Vector([value_13, value_17], 2)
        local_t2p_l620_e3a4465859_18 = _Cell(value_18)
        value_20 = local_t2p_l620_e3a4465859_18
        value_21 = value_20
        value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_5, value_8, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value
