# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_resizeO_3def6582a4 = False
def fn_t2p_rt_browser_document_owner_ts_resizeO_3def6582a4(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_resizeO_3def6582a4"
    if not _by_value:
        local_t2p_l94_457d2acd90_0 = local_t2p_l94_457d2acd90_0._value if not local_t2p_l94_457d2acd90_0._state else local_t2p_l94_457d2acd90_0.get()
        local_t2p_l95_83189293b8_1 = local_t2p_l95_83189293b8_1._value if not local_t2p_l95_83189293b8_1._state else local_t2p_l95_83189293b8_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_resizeO_3def6582a4, unit_01f1acaed127, unit_1b146fe98089, unit_1d66af220867, unit_2df50d0e8abb, unit_3e8550d7330a, unit_4736b2670bbc, unit_5178b0ef0274, unit_5573b240bfc1, unit_557cc4ea44b0, unit_7c4329879645, unit_d79bc5f7d0bd, unit_e5b6bd546569, unit_f0520b472821, unit_f1690520dd71
    if not _linked_fn_t2p_rt_browser_document_owner_ts_resizeO_3def6582a4:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_f as unit_01f1acaed127
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_d as unit_1d66af220867
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_1 as unit_2df50d0e8abb
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_3 as unit_4736b2670bbc
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_2 as unit_5178b0ef0274
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_4 as unit_5573b240bfc1
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_6 as unit_7c4329879645
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_b as unit_e5b6bd546569
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_9 as unit_f1690520dd71
        _linked_fn_t2p_rt_browser_document_owner_ts_resizeO_3def6582a4 = True
    try:
        value_3 = local_t2p_l94_457d2acd90_0
        value_4 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_3, "ResizeObserver", False, True)
        local_t2p_l96_15cb31a92e_4 = value_4
        value_6 = local_t2p_l94_457d2acd90_0
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_6, "ResizeObserver", True, True)
        local_t2p_l97_710aa6b62f_7 = value_7
        value_9 = _Vector([], 0)
        local_t2p_l98_fb80d8a83a_9 = _Cell(value_9)
        value_11 = local_t2p_l98_fb80d8a83a_9
        value_12 = value_11
        local_t2p_l99_92f082e013_12 = value_12
        value_14 = _WeakMap(state._heap)
        local_t2p_l100_b145b592de_14 = value_14
        value_16 = local_t2p_l100_b145b592de_14
        value_17 = _Cell(value_16)
        def value_18(capture0):
            def invoke(argument1):
                return unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_94c14206f2(state, capture0, _Cell(argument1))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                return value_18(value_20)
            return _Function(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_94c14206f2, invoke, clone, state._function_code(unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_t2p_sta_94c14206f2), (state, capture0,))
        value_21 = value_18(value_17)
        local_t2p_l101_11840e347f_21 = value_21
        value_23 = local_t2p_l99_92f082e013_12
        value_24 = _Cell(value_23)
        def value_25(capture0):
            def invoke(argument1):
                return unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_36f9f456fd(state, capture0, _Cell(argument1))
            def clone():
                value_26 = capture0._value if not capture0._state else capture0.get()
                value_27 = _Cell(value_26)
                return value_25(value_27)
            return _Function(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_36f9f456fd, invoke, clone, state._function_code(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_36f9f456fd), (state, capture0,))
        value_28 = value_25(value_24)
        local_t2p_l102_cfdbf1cea5_28 = value_28
        def value_30():
            def invoke(argument0, argument1):
                return unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b794dfa7ce(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_30()
            return _Function(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b794dfa7ce, invoke, clone, state._function_code(unit_5178b0ef0274.fn_t2p_rt_browser_document_owner_ts_t2p_sta_b794dfa7ce), (state, ))
        value_31 = value_30()
        local_t2p_l103_c6600a5705_31 = value_31
        value_33 = local_t2p_l94_457d2acd90_0
        value_34 = _Cell(value_33)
        def value_35(capture0):
            def invoke(argument1, argument2):
                return unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_f6c29ba49b(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _Cell(value_36)
                return value_35(value_37)
            return _Function(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_f6c29ba49b, invoke, clone, state._function_code(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_f6c29ba49b), (state, capture0,))
        value_38 = value_35(value_34)
        local_t2p_l104_7e36effbcb_38 = value_38
        value_40 = local_t2p_l96_15cb31a92e_4
        value_41 = value_40.tag
        value_42 = value_41 == 7
        if value_42:
            value_43 = None
            try:
                value_45 = local_t2p_l96_15cb31a92e_4
                if value_45.tag != 7:
                    raise PortableFault(1, None)
                value_46 = (value_45._payload[0] if type(value_45._payload) is tuple else value_45._payload[0].get())
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_44 = value_47
            except PortableFault as value_48:
                value_43 = value_48
                value_44 = None
            value_49 = "ResizeObserver"
            def value_50():
                def invoke(argument0, argument1):
                    return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_50()
                return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881), (state, ))
            value_51 = value_50()
            value_52 = value_51
            value_53 = local_t2p_l100_b145b592de_14
            value_54 = _Cell(value_53)
            def value_55(capture0):
                def invoke(argument1, argument2):
                    return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f97502e65(state, capture0, _Cell(argument1), _Cell(argument2))
                def clone():
                    value_56 = capture0._value if not capture0._state else capture0.get()
                    value_57 = _Cell(value_56)
                    return value_55(value_57)
                return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f97502e65, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f97502e65), (state, capture0,))
            value_58 = value_55(value_54)
            value_59 = value_58
            value_60 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, "ResizeObserver", True)
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
            value_63 = value_62
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_49, value_52, value_59, value_63,))
            if value_43 is not None:
                raise value_43
            value_44._cell(6).value = _storage._store_f170232bf178d6(value_44._cell(6).value, value_64)
        else:
            pass
        value_65 = local_t2p_l97_710aa6b62f_7
        value_66 = local_t2p_l99_92f082e013_12
        value_67 = _Cell(value_66)
        value_68 = local_t2p_l101_11840e347f_21
        value_69 = _Cell(value_68)
        value_70 = local_t2p_l102_cfdbf1cea5_28
        value_71 = _Cell(value_70)
        value_72 = local_t2p_l103_c6600a5705_31
        value_73 = _Cell(value_72)
        value_74 = local_t2p_l104_7e36effbcb_38
        value_75 = _Cell(value_74)
        def value_76(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6):
                return unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ae647ce11(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
            def clone():
                value_77 = capture0._value if not capture0._state else capture0.get()
                value_78 = _Cell(value_77)
                value_79 = capture1._value if not capture1._state else capture1.get()
                value_80 = value_79.clone() if value_79 is not None else None
                value_81 = _Cell(value_80)
                value_82 = capture2._value if not capture2._state else capture2.get()
                value_83 = value_82.clone() if value_82 is not None else None
                value_84 = _Cell(value_83)
                value_85 = capture3._value if not capture3._state else capture3.get()
                value_86 = value_85.clone() if value_85 is not None else None
                value_87 = _Cell(value_86)
                value_88 = capture4._value if not capture4._state else capture4.get()
                value_89 = value_88.clone() if value_88 is not None else None
                value_90 = _Cell(value_89)
                return value_76(value_78, value_81, value_84, value_87, value_90)
            return _Function(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ae647ce11, invoke, clone, state._function_code(unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ae647ce11), (state, capture0, capture1, capture2, capture3, capture4,))
        value_91 = value_76(value_67, value_69, value_71, value_73, value_75)
        value_92 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_65, "ResizeObserver.prototype", "observe", "value", value_91, True)
        value_93 = local_t2p_l97_710aa6b62f_7
        value_94 = local_t2p_l101_11840e347f_21
        value_95 = _Cell(value_94)
        value_96 = local_t2p_l102_cfdbf1cea5_28
        value_97 = _Cell(value_96)
        value_98 = local_t2p_l103_c6600a5705_31
        value_99 = _Cell(value_98)
        value_100 = local_t2p_l104_7e36effbcb_38
        value_101 = _Cell(value_100)
        def value_102(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb0a217018(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_103 = capture0._value if not capture0._state else capture0.get()
                value_104 = value_103.clone() if value_103 is not None else None
                value_105 = _Cell(value_104)
                value_106 = capture1._value if not capture1._state else capture1.get()
                value_107 = value_106.clone() if value_106 is not None else None
                value_108 = _Cell(value_107)
                value_109 = capture2._value if not capture2._state else capture2.get()
                value_110 = value_109.clone() if value_109 is not None else None
                value_111 = _Cell(value_110)
                value_112 = capture3._value if not capture3._state else capture3.get()
                value_113 = value_112.clone() if value_112 is not None else None
                value_114 = _Cell(value_113)
                return value_102(value_105, value_108, value_111, value_114)
            return _Function(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb0a217018, invoke, clone, state._function_code(unit_4736b2670bbc.fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb0a217018), (state, capture0, capture1, capture2, capture3,))
        value_115 = value_102(value_95, value_97, value_99, value_101)
        value_116 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_93, "ResizeObserver.prototype", "unobserve", "value", value_115, True)
        value_117 = local_t2p_l97_710aa6b62f_7
        value_118 = local_t2p_l101_11840e347f_21
        value_119 = _Cell(value_118)
        value_120 = local_t2p_l102_cfdbf1cea5_28
        value_121 = _Cell(value_120)
        def value_122(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ffdbf2c9cc(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_123 = capture0._value if not capture0._state else capture0.get()
                value_124 = value_123.clone() if value_123 is not None else None
                value_125 = _Cell(value_124)
                value_126 = capture1._value if not capture1._state else capture1.get()
                value_127 = value_126.clone() if value_126 is not None else None
                value_128 = _Cell(value_127)
                return value_122(value_125, value_128)
            return _Function(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ffdbf2c9cc, invoke, clone, state._function_code(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ffdbf2c9cc), (state, capture0, capture1,))
        value_129 = value_122(value_119, value_121)
        value_130 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_117, "ResizeObserver.prototype", "disconnect", "value", value_129, True)
        value_131 = local_t2p_l94_457d2acd90_0
        value_132 = local_t2p_l95_83189293b8_1
        value_133 = unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_resizeE_ae9fbde499(state, value_131, value_132, True)
        local_t2p_l105_94afa48e74_133 = value_133
        value_135 = local_t2p_l99_92f082e013_12
        value_136 = local_t2p_l105_94afa48e74_133
        value_137 = local_t2p_l99_92f082e013_12
        value_138 = _Cell(value_137)
        def value_139(capture0):
            def invoke():
                return fn_t2p_rt_browser_document_owner_ts_t2p_sta_8ff9449f9f(state, capture0)
            def clone():
                value_140 = capture0._value if not capture0._state else capture0.get()
                value_141 = _Cell(value_140)
                return value_139(value_141)
            return _Function(fn_t2p_rt_browser_document_owner_ts_t2p_sta_8ff9449f9f, invoke, clone, state._function_code(fn_t2p_rt_browser_document_owner_ts_t2p_sta_8ff9449f9f), (state, capture0,))
        value_142 = value_139(value_138)
        value_143 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_JsBrows_1d668c1e09(value_135, value_136, value_142)
        local_t2p_l106_ce297db04e_143 = _Cell(value_143)
        value_145 = local_t2p_l106_ce297db04e_143
        value_146 = value_145
        return value_146
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_8ff9449f9f(state, local_t2p_l418_86f5d81ddc_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_8ff9449f9f"
    if not _by_value:
        local_t2p_l418_86f5d81ddc_0 = local_t2p_l418_86f5d81ddc_0._value if not local_t2p_l418_86f5d81ddc_0._state else local_t2p_l418_86f5d81ddc_0.get()
    try:
        local_t2p_l419_2e543eb58d_1 = 0.0
        while True:
            value_3 = local_t2p_l419_2e543eb58d_1
            value_4 = local_t2p_l418_86f5d81ddc_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_6 = len(value_5.cells)
            value_7 = int(value_6) & ((1 << 64) - 1)
            value_8 = float(value_7)
            value_9 = value_3 < value_8
            value_10 = value_9
            if not value_10:
                break
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l418_86f5d81ddc_0
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13._value if not value_13._state else value_13.get()
                    value_15 = local_t2p_l419_2e543eb58d_1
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
                    value_18 = value_14.cells[value_17]
                    value_18 = value_18._value if not value_18._state else value_18.get()
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18._value if not value_18._state else value_18.get()
                    value_12 = value_19
                except PortableFault as value_20:
                    value_11 = value_20
                    value_12 = None
                value_21 = _Vector([], 0)
                local_t2p_l420_2323411c5e_21 = _Cell(value_21)
                value_23 = local_t2p_l420_2323411c5e_21
                value_24 = value_23
                if value_11 is not None:
                    raise value_11
                value_12._cell(2).value = value_24
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_25 = local_t2p_l419_2e543eb58d_1
                value_26 = value_25 + 1.0
                local_t2p_l419_2e543eb58d_1 = value_26
            except _Continue:
                continue
            except _Break:
                break
        while True:
            value_27 = local_t2p_l418_86f5d81ddc_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = len(value_28.cells)
            value_30 = int(value_29) & ((1 << 64) - 1)
            value_31 = float(value_30)
            value_32 = value_31 > 0.0
            value_33 = value_32
            if not value_33:
                break
            try:
                value_34 = local_t2p_l418_86f5d81ddc_0
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = len(value_35.cells)
                value_37 = int(value_36) & ((1 << 64) - 1)
                value_38 = value_37 > 0
                if value_38:
                    value_39 = local_t2p_l418_86f5d81ddc_0
                    value_40 = local_t2p_l418_86f5d81ddc_0
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = len(value_41.cells)
                    value_43 = int(value_42) & ((1 << 64) - 1)
                    value_44 = value_43 - 1
                    value_45 = int(value_44) & ((1 << 64) - 1)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_46 = value_39._value if not value_39._state else value_39.get()
                    if value_45 < 0 or value_45 > len(value_46.cells):
                        raise PortableFault(1, None)
                    for value_47 in value_46.cells[value_45:]:
                        value_47.clear()
                    del value_46.cells[value_45:]
                else:
                    pass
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
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_da7daca424 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_da7daca424(state, local_t2p_l440_8d797c0d3a_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_da7daca424"
    if not _by_value:
        local_t2p_l440_8d797c0d3a_0 = local_t2p_l440_8d797c0d3a_0._value if not local_t2p_l440_8d797c0d3a_0._state else local_t2p_l440_8d797c0d3a_0.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_da7daca424, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_da7daca424:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_da7daca424 = True
    try:
        value_2 = local_t2p_l440_8d797c0d3a_0
        value_3 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_2, True)
        local_t2p_l441_8510a59661_3 = value_3
        value_5 = local_t2p_l441_8510a59661_3
        value_6 = local_t2p_l441_8510a59661_3
        value_7 = value_5 - value_6
        value_8 = value_7 == 0.0
        if value_8:
            value_10 = local_t2p_l441_8510a59661_3
            value_9 = value_10
        else:
            value_9 = 0.0
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_210efb826a = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_210efb826a(state, local_t2p_l488_78b76163f2_0, local_t2p_l489_42336b02b8_1, local_t2p_l490_58e23165ad_2, local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l493_fa8f39ed4f_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_210efb826a"
    if not _by_value:
        local_t2p_l488_78b76163f2_0 = local_t2p_l488_78b76163f2_0._value if not local_t2p_l488_78b76163f2_0._state else local_t2p_l488_78b76163f2_0.get()
        local_t2p_l489_42336b02b8_1 = local_t2p_l489_42336b02b8_1._value if not local_t2p_l489_42336b02b8_1._state else local_t2p_l489_42336b02b8_1.get()
        local_t2p_l490_58e23165ad_2 = local_t2p_l490_58e23165ad_2._value if not local_t2p_l490_58e23165ad_2._state else local_t2p_l490_58e23165ad_2.get()
        local_t2p_l491_126243e8fb_3 = local_t2p_l491_126243e8fb_3._value if not local_t2p_l491_126243e8fb_3._state else local_t2p_l491_126243e8fb_3.get()
        local_t2p_l492_e3178678e3_4 = local_t2p_l492_e3178678e3_4._value if not local_t2p_l492_e3178678e3_4._state else local_t2p_l492_e3178678e3_4.get()
        local_t2p_l493_fa8f39ed4f_5 = local_t2p_l493_fa8f39ed4f_5._value if not local_t2p_l493_fa8f39ed4f_5._state else local_t2p_l493_fa8f39ed4f_5.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_210efb826a, unit_557cc4ea44b0, unit_73e301235121, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_210efb826a:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_210efb826a = True
    try:
        value_7 = local_t2p_l488_78b76163f2_0
        value_8 = local_t2p_l489_42336b02b8_1
        if value_8:
            value_9 = "DOMRectReadOnly"
        else:
            value_9 = "DOMRect"
        value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_7, value_9, False, True)
        local_t2p_l494_ab787e6efb_10 = value_10
        value_12 = local_t2p_l494_ab787e6efb_10
        value_13 = local_t2p_l490_58e23165ad_2
        value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_13, True)
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l491_126243e8fb_3
        value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_16, True)
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l492_e3178678e3_4
        value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_19, True)
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l493_fa8f39ed4f_5
        value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_15, value_18, value_21, value_24], 4)
        local_t2p_l495_67f356c5ec_25 = _Cell(value_25)
        value_27 = local_t2p_l495_67f356c5ec_25
        value_28 = value_27
        value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_12, value_28, True)
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc64f1d686(state, local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc64f1d686"
    try:
        value_4 = _Vector([], 0)
        local_t2p_l548_ea772ff224_4 = _Cell(value_4)
        value_6 = local_t2p_l548_ea772ff224_4
        value_7 = value_6
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_84fa732965 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_84fa732965(state, local_t2p_l586_d888c7611e_0, local_t2p_l587_ef53ba7415_1, local_t2p_l588_bc059e6636_2, local_t2p_l589_4a5b73129b_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_84fa732965"
    if not _by_value:
        local_t2p_l586_d888c7611e_0 = local_t2p_l586_d888c7611e_0._value if not local_t2p_l586_d888c7611e_0._state else local_t2p_l586_d888c7611e_0.get()
        local_t2p_l587_ef53ba7415_1 = local_t2p_l587_ef53ba7415_1._value if not local_t2p_l587_ef53ba7415_1._state else local_t2p_l587_ef53ba7415_1.get()
        local_t2p_l588_bc059e6636_2 = local_t2p_l588_bc059e6636_2._value if not local_t2p_l588_bc059e6636_2._state else local_t2p_l588_bc059e6636_2.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_84fa732965, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_84fa732965:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_84fa732965 = True
    try:
        value_5 = _Vector([], 0)
        local_t2p_l590_c8a82b8591_5 = _Cell(value_5)
        value_7 = local_t2p_l590_c8a82b8591_5
        value_8 = value_7
        local_t2p_l591_f4ccb114d8_8 = value_8
        value_10 = local_t2p_l588_bc059e6636_2
        value_11 = value_10.tag
        value_12 = value_11 == 7
        if value_12:
            value_14 = local_t2p_l586_d888c7611e_0
            value_15 = local_t2p_l588_bc059e6636_2
            if value_15.tag != 7:
                raise PortableFault(1, None)
            value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
            value_17 = local_t2p_l591_f4ccb114d8_8
            if not isinstance(value_14, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_14.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
            value_18 = value_14.entries.get(id(value_16))
            if value_18 is None:
                value_19 = value_17
            else:
                value_19 = value_18[1]
            value_20 = value_19
            value_13 = value_20
        else:
            value_21 = local_t2p_l591_f4ccb114d8_8
            value_13 = value_21
        local_t2p_l592_8741627745_21 = value_13
        value_23 = local_t2p_l592_8741627745_21
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = len(value_24.cells)
        value_26 = int(value_25) & ((1 << 64) - 1)
        value_27 = float(value_26)
        value_28 = value_27 == 0.0
        if value_28:
            value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_29
        else:
            pass
        value_30 = local_t2p_l592_8741627745_21
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = local_t2p_l587_ef53ba7415_1
        value_33 = value_32
        if math.isnan(value_33):
            value_33 = 0
        elif math.isinf(value_33):
            value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
        else:
            value_33 = int(value_33)
        value_34 = int(value_33) & ((1 << 64) - 1)
        if value_34 < 0 or value_34 >= len(value_31.cells):
            raise PortableFault(1, None)
        value_35 = value_31.cells[value_34]
        value_35 = value_35._value if not value_35._state else value_35.get()
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
