# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9 = False
def fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9 = True
    try:
        value_3 = local_t2p_l1_135d58562b_1
        value_4 = "Failed to set the '" + value_3
        value_5 = value_4 + "' property on 'Animation': "
        local_t2p_l2_2f5406a576_5 = value_5
        value_7 = local_t2p_l0_f2d30b3280_0
        value_8 = local_t2p_l2_2f5406a576_5
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755(state, value_7, "number", value_8, True)
        local_t2p_l3_4724bf89c3_9 = value_9
        value_11 = local_t2p_l3_4724bf89c3_9
        value_12 = value_11.tag
        value_13 = value_12 == 6
        if value_13:
            value_14 = local_t2p_l2_2f5406a576_5
            value_15 = value_14 + "Cannot convert a Symbol value to a number"
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15, True)
        else:
            pass
        value_17 = local_t2p_l3_4724bf89c3_9
        value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_17, True)
        local_t2p_l4_683efe3e44_18 = value_18
        value_20 = local_t2p_l4_683efe3e44_18
        value_21 = local_t2p_l4_683efe3e44_18
        value_22 = value_20 != value_21
        value_23 = value_22
        if not value_22:
            value_24 = local_t2p_l4_683efe3e44_18
            if 0.0 == 0.0:
                value_25 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
            else:
                value_25 = 1.0 / 0.0
            value_26 = value_24 == value_25
            value_23 = value_26
        value_27 = value_23
        if not value_23:
            value_28 = local_t2p_l4_683efe3e44_18
            value_29 = -(1.0)
            if 0.0 == 0.0:
                value_30 = float('nan') if value_29 == 0.0 or math.isnan(value_29) else math.copysign(float('inf'), value_29 * math.copysign(1.0, 0.0))
            else:
                value_30 = value_29 / 0.0
            value_31 = value_28 == value_30
            value_27 = value_31
        if value_27:
            value_32 = local_t2p_l2_2f5406a576_5
            value_33 = value_32 + "The provided double value is non-finite."
            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_33, True)
        else:
            pass
        value_35 = local_t2p_l4_683efe3e44_18
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec = False
def fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec(state, local_t2p_l5_b0cb50bf84_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
    global _linked_fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec = True
    try:
        value_2 = local_t2p_l5_b0cb50bf84_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
        if value_4:
            value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: detached CSS animation control requires its original association protocol", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825 = False
def fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
        local_t2p_l7_cf2c831fd4_1 = local_t2p_l7_cf2c831fd4_1._value if not local_t2p_l7_cf2c831fd4_1._state else local_t2p_l7_cf2c831fd4_1.get()
        local_t2p_l8_73d7c64049_2 = local_t2p_l8_73d7c64049_2._value if not local_t2p_l8_73d7c64049_2._state else local_t2p_l8_73d7c64049_2.get()
    global _linked_fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825 = True
    try:
        value_4 = local_t2p_l7_cf2c831fd4_1
        local_t2p_l9_48b1474cb7_4 = value_4
        while True:
            value_6 = local_t2p_l9_48b1474cb7_4
            value_7 = value_6 >= 0.0
            value_8 = value_7
            if not value_8:
                break
            try:
                value_9 = local_t2p_l9_48b1474cb7_4
                value_10 = local_t2p_l8_73d7c64049_2
                value_11 = value_9 == value_10
                if value_11:
                    return True
                else:
                    pass
                value_12 = local_t2p_l6_67104717c4_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                value_19 = local_t2p_l9_48b1474cb7_4
                value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_18, value_19, True)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                local_t2p_l9_48b1474cb7_4 = value_22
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
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0 = False
def fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0(state, local_t2p_l10_bfb1783f2d_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
    global _linked_fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0, unit_1724ceb56ad6, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0 = True
    try:
        value_2 = local_t2p_l10_bfb1783f2d_0
        value_3 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c(state, value_2, True)
        local_t2p_l11_3de17e38ad_3 = value_3
        value_5 = local_t2p_l10_bfb1783f2d_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        local_t2p_l12_ce5cecb714_7 = value_7
        value_9 = local_t2p_l11_3de17e38ad_3
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        local_t2p_l13_7c5e0b83ce_11 = value_11
        value_13 = local_t2p_l12_ce5cecb714_7
        value_14 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_13, "Animation", True, True)
        local_t2p_l14_1e0578a88a_14 = value_14
        value_16 = local_t2p_l12_ce5cecb714_7
        value_17 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_16, "Document", True, True)
        value_18 = local_t2p_l12_ce5cecb714_7
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l13_7c5e0b83ce_11
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _Cell(value_23)
                value_25 = capture1._value if not capture1._state else capture1.get()
                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                value_27 = _Cell(value_26)
                return value_22(value_24, value_27)
            return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e), (state, capture0, capture1,))
        value_28 = value_22(value_19, value_21)
        value_29 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_17, "Document.prototype", "timeline", "get", value_28, True)
        value_30 = local_t2p_l12_ce5cecb714_7
        value_31 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_30, "AnimationTimeline", True, True)
        value_32 = local_t2p_l11_3de17e38ad_3
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l13_7c5e0b83ce_11
        value_35 = _Cell(value_34)
        def value_36(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _Cell(value_37)
                value_39 = capture1._value if not capture1._state else capture1.get()
                value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                value_41 = _Cell(value_40)
                return value_36(value_38, value_41)
            return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7), (state, capture0, capture1,))
        value_42 = value_36(value_33, value_35)
        value_43 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_31, "AnimationTimeline.prototype", "currentTime", "get", value_42, True)
        value_44 = [_Cell(item) for item in ("effect", "timeline", "startTime", "currentTime", "pending", "playState", "ready", "finished", "playbackRate", "id", "replaceState",)]
        value_45 = _Vector(value_44, 11)
        local_t2p_l15_c11a0aeb31_45 = _Cell(value_45)
        value_47 = local_t2p_l15_c11a0aeb31_45
        value_48 = value_47
        local_t2p_l16_0ee134e0ea_48 = value_48
        local_t2p_l17_abcbcd630c_49 = 0.0
        while True:
            value_51 = local_t2p_l17_abcbcd630c_49
            value_52 = local_t2p_l16_0ee134e0ea_48
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = len(value_53.cells)
            value_55 = int(value_54) & ((1 << 64) - 1)
            value_56 = float(value_55)
            value_57 = value_51 < value_56
            value_58 = value_57
            if not value_58:
                break
            try:
                value_59 = local_t2p_l16_0ee134e0ea_48
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = local_t2p_l17_abcbcd630c_49
                value_62 = value_61
                if math.isnan(value_62):
                    value_62 = 0
                elif math.isinf(value_62):
                    value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                else:
                    value_62 = int(value_62)
                value_63 = int(value_62) & ((1 << 64) - 1)
                if value_63 < 0 or value_63 >= len(value_60.cells):
                    raise PortableFault(1, None)
                value_64 = value_60.cells[value_63]
                value_64 = value_64._value if not value_64._state else value_64.get()
                local_t2p_l18_8601e4b9fd_64 = value_64
                value_66 = local_t2p_l14_1e0578a88a_14
                value_67 = local_t2p_l18_8601e4b9fd_64
                value_68 = local_t2p_l11_3de17e38ad_3
                value_69 = _Cell(value_68)
                value_70 = local_t2p_l13_7c5e0b83ce_11
                value_71 = _Cell(value_70)
                value_72 = local_t2p_l18_8601e4b9fd_64
                value_73 = _Cell(value_72)
                def value_74(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_75 = capture0._value if not capture0._state else capture0.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture1._value if not capture1._state else capture1.get()
                        value_78 = _storage._copy_e18b50ad06c684(value_77, True)
                        value_79 = _Cell(value_78)
                        value_80 = capture2._value if not capture2._state else capture2.get()
                        value_81 = _Cell(value_80)
                        return value_74(value_76, value_79, value_81)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b), (state, capture0, capture1, capture2,))
                value_82 = value_74(value_69, value_71, value_73)
                value_83 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_66, "Animation.prototype", value_67, "get", value_82, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_84 = local_t2p_l17_abcbcd630c_49
                value_85 = value_84 + 1.0
                local_t2p_l17_abcbcd630c_49 = value_85
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l19_4c1a73dcb3_85 = 0.0
        while True:
            value_87 = local_t2p_l19_4c1a73dcb3_85
            value_88 = value_87 < 2.0
            value_89 = value_88
            if not value_89:
                break
            try:
                value_90 = local_t2p_l19_4c1a73dcb3_85
                value_91 = value_90 == 0.0
                if value_91:
                    value_92 = "startTime"
                else:
                    value_92 = "currentTime"
                local_t2p_l20_414de710bd_92 = value_92
                value_94 = local_t2p_l14_1e0578a88a_14
                value_95 = local_t2p_l20_414de710bd_92
                value_96 = local_t2p_l11_3de17e38ad_3
                value_97 = _Cell(value_96)
                value_98 = local_t2p_l20_414de710bd_92
                value_99 = _Cell(value_98)
                def value_100(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_101 = capture0._value if not capture0._state else capture0.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture1._value if not capture1._state else capture1.get()
                        value_104 = _Cell(value_103)
                        return value_100(value_102, value_104)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33), (state, capture0, capture1,))
                value_105 = value_100(value_97, value_99)
                value_106 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_94, "Animation.prototype", value_95, "set", value_105, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_107 = local_t2p_l19_4c1a73dcb3_85
                value_108 = value_107 + 1.0
                local_t2p_l19_4c1a73dcb3_85 = value_108
            except _Continue:
                continue
            except _Break:
                break
        value_109 = _Cell("pause")
        value_110 = _Cell("play")
        value_111 = _Cell("cancel")
        value_112 = _Vector([value_109, value_110, value_111], 3)
        local_t2p_l21_5df930dc86_112 = _Cell(value_112)
        value_114 = local_t2p_l21_5df930dc86_112
        value_115 = value_114
        local_t2p_l22_ac72df1520_115 = value_115
        local_t2p_l23_70c7383ef8_116 = 0.0
        while True:
            value_118 = local_t2p_l23_70c7383ef8_116
            value_119 = local_t2p_l22_ac72df1520_115
            if value_119 is None:
                raise PortableFault(1, None)
            value_120 = value_119._value if not value_119._state else value_119.get()
            value_121 = len(value_120.cells)
            value_122 = int(value_121) & ((1 << 64) - 1)
            value_123 = float(value_122)
            value_124 = value_118 < value_123
            value_125 = value_124
            if not value_125:
                break
            try:
                value_126 = local_t2p_l22_ac72df1520_115
                if value_126 is None:
                    raise PortableFault(1, None)
                value_127 = value_126._value if not value_126._state else value_126.get()
                value_128 = local_t2p_l23_70c7383ef8_116
                value_129 = value_128
                if math.isnan(value_129):
                    value_129 = 0
                elif math.isinf(value_129):
                    value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                else:
                    value_129 = int(value_129)
                value_130 = int(value_129) & ((1 << 64) - 1)
                if value_130 < 0 or value_130 >= len(value_127.cells):
                    raise PortableFault(1, None)
                value_131 = value_127.cells[value_130]
                value_131 = value_131._value if not value_131._state else value_131.get()
                local_t2p_l24_80c640f929_131 = value_131
                value_133 = local_t2p_l14_1e0578a88a_14
                value_134 = local_t2p_l24_80c640f929_131
                value_135 = local_t2p_l11_3de17e38ad_3
                value_136 = _Cell(value_135)
                value_137 = local_t2p_l24_80c640f929_131
                value_138 = _Cell(value_137)
                def value_139(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_140 = capture0._value if not capture0._state else capture0.get()
                        value_141 = _Cell(value_140)
                        value_142 = capture1._value if not capture1._state else capture1.get()
                        value_143 = _Cell(value_142)
                        return value_139(value_141, value_143)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640), (state, capture0, capture1,))
                value_144 = value_139(value_136, value_138)
                value_145 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_133, "Animation.prototype", value_134, "value", value_144, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_146 = local_t2p_l23_70c7383ef8_116
                value_147 = value_146 + 1.0
                local_t2p_l23_70c7383ef8_116 = value_147
            except _Continue:
                continue
            except _Break:
                break
        value_148 = local_t2p_l12_ce5cecb714_7
        value_149 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_148, "CSSAnimation", True, True)
        value_150 = local_t2p_l11_3de17e38ad_3
        value_151 = _Cell(value_150)
        def value_152(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_153 = capture0._value if not capture0._state else capture0.get()
                value_154 = _Cell(value_153)
                return value_152(value_154)
            return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39), (state, capture0,))
        value_155 = value_152(value_151)
        value_156 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_149, "CSSAnimation.prototype", "animationName", "get", value_155, True)
        value_157 = local_t2p_l12_ce5cecb714_7
        value_158 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_157, "KeyframeEffect", True, True)
        value_159 = local_t2p_l11_3de17e38ad_3
        value_160 = _Cell(value_159)
        value_161 = local_t2p_l12_ce5cecb714_7
        value_162 = _Cell(value_161)
        def value_163(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_164 = capture0._value if not capture0._state else capture0.get()
                value_165 = _Cell(value_164)
                value_166 = capture1._value if not capture1._state else capture1.get()
                value_167 = _Cell(value_166)
                return value_163(value_165, value_167)
            return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14), (state, capture0, capture1,))
        value_168 = value_163(value_160, value_162)
        value_169 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_158, "KeyframeEffect.prototype", "target", "get", value_168, True)
        value_170 = local_t2p_l12_ce5cecb714_7
        value_171 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_170, "KeyframeEffect", True, True)
        value_172 = local_t2p_l11_3de17e38ad_3
        value_173 = _Cell(value_172)
        def value_174(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_175 = capture0._value if not capture0._state else capture0.get()
                value_176 = _Cell(value_175)
                return value_174(value_176)
            return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8), (state, capture0,))
        value_177 = value_174(value_173)
        value_178 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_171, "KeyframeEffect.prototype", "pseudoElement", "get", value_177, True)
        value_179 = local_t2p_l12_ce5cecb714_7
        value_180 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_179, "AnimationEffect", True, True)
        value_181 = local_t2p_l11_3de17e38ad_3
        value_182 = _Cell(value_181)
        def value_183(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_184 = capture0._value if not capture0._state else capture0.get()
                value_185 = _Cell(value_184)
                return value_183(value_185)
            return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c), (state, capture0,))
        value_186 = value_183(value_182)
        value_187 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_180, "AnimationEffect.prototype", "getTiming", "value", value_186, True)
        value_188 = local_t2p_l12_ce5cecb714_7
        value_189 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_188, "Element", True, True)
        value_190 = local_t2p_l11_3de17e38ad_3
        value_191 = _Cell(value_190)
        value_192 = local_t2p_l12_ce5cecb714_7
        value_193 = _Cell(value_192)
        def value_194(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_195 = capture0._value if not capture0._state else capture0.get()
                value_196 = _Cell(value_195)
                value_197 = capture1._value if not capture1._state else capture1.get()
                value_198 = _Cell(value_197)
                return value_194(value_196, value_198)
            return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4), (state, capture0, capture1,))
        value_199 = value_194(value_191, value_193)
        value_200 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_189, "Element.prototype", "getAnimations", "value", value_199, True)
        value_201 = local_t2p_l11_3de17e38ad_3
        return value_201
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l26_3953cfda15_1 = local_t2p_l26_3953cfda15_1._value if not local_t2p_l26_3953cfda15_1._state else local_t2p_l26_3953cfda15_1.get()
        local_t2p_l27_bbe1d21ecf_2 = local_t2p_l27_bbe1d21ecf_2._value if not local_t2p_l27_bbe1d21ecf_2._state else local_t2p_l27_bbe1d21ecf_2.get()
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e = True
    try:
        value_5 = local_t2p_l25_e68f9c066f_0
        value_6 = local_t2p_l27_bbe1d21ecf_2
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_5, value_6, "Document", True)
        value_8 = local_t2p_l26_3953cfda15_1
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
        local_t2p_l30_f4b3324412_1 = local_t2p_l30_f4b3324412_1._value if not local_t2p_l30_f4b3324412_1._state else local_t2p_l30_f4b3324412_1.get()
        local_t2p_l31_c45a39a612_2 = local_t2p_l31_c45a39a612_2._value if not local_t2p_l31_c45a39a612_2._state else local_t2p_l31_c45a39a612_2.get()
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7 = True
    try:
        value_5 = local_t2p_l31_c45a39a612_2
        value_6 = local_t2p_l30_f4b3324412_1
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_5, value_6, True)
        value_8 = not (value_7)
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l29_4c5d1997b2_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
        value_13 = value_12
        if value_12:
            value_14 = local_t2p_l29_4c5d1997b2_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[5].get() if value_15._addressed & (1 << 5) else value_15._fields[5])
            value_13 = value_16
        if value_13:
            value_18 = local_t2p_l29_4c5d1997b2_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
            value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_20, True)
            value_17 = value_21
        else:
            value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            value_17 = value_22
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
        local_t2p_l35_b2aa569bbd_2 = local_t2p_l35_b2aa569bbd_2._value if not local_t2p_l35_b2aa569bbd_2._state else local_t2p_l35_b2aa569bbd_2.get()
        local_t2p_l36_817f2a98e4_3 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b, unit_1724ceb56ad6, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b = True
    try:
        value_6 = local_t2p_l33_2273933e52_0
        value_7 = local_t2p_l36_817f2a98e4_3
        value_8 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_6, value_7, False, True)
        local_t2p_l38_1ba6fabe56_8 = value_8
        value_10 = local_t2p_l35_b2aa569bbd_2
        value_11 = value_10 == "effect"
        if value_11:
            value_12 = local_t2p_l38_1ba6fabe56_8
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
            return value_14
        else:
            pass
        value_15 = local_t2p_l35_b2aa569bbd_2
        value_16 = value_15 == "timeline"
        if value_16:
            value_17 = local_t2p_l34_ff37ecc8ca_1
            return value_17
        else:
            pass
        value_18 = local_t2p_l35_b2aa569bbd_2
        value_19 = value_18 == "startTime"
        if value_19:
            value_20 = local_t2p_l38_1ba6fabe56_8
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[8].get() if value_21._addressed & (1 << 8) else value_21._fields[8])
            if value_22:
                value_24 = local_t2p_l38_1ba6fabe56_8
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[7].get() if value_25._addressed & (1 << 7) else value_25._fields[7])
                value_27 = value_26 * 1000.0
                value_28 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_27, True)
                value_23 = value_28
            else:
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_23 = value_29
            return value_23
        else:
            pass
        value_30 = local_t2p_l35_b2aa569bbd_2
        value_31 = value_30 == "currentTime"
        if value_31:
            value_32 = local_t2p_l38_1ba6fabe56_8
            value_33 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_32, True)
            if value_33:
                value_35 = local_t2p_l38_1ba6fabe56_8
                value_36 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_a1ca0f458b(state, value_35, True)
                value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_36, True)
                value_34 = value_37
            else:
                value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_34 = value_38
            return value_34
        else:
            pass
        value_39 = local_t2p_l35_b2aa569bbd_2
        value_40 = value_39 == "pending"
        if value_40:
            value_41 = local_t2p_l38_1ba6fabe56_8
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = (value_42._fields[12].get() if value_42._addressed & (1 << 12) else value_42._fields[12])
            value_44 = value_43 != 0.0
            value_45 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_44, True)
            return value_45
        else:
            pass
        value_46 = local_t2p_l35_b2aa569bbd_2
        value_47 = value_46 == "playState"
        if value_47:
            value_48 = local_t2p_l38_1ba6fabe56_8
            value_49 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_ab1e7bd56a(state, value_48, True)
            value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_49, True)
            return value_50
        else:
            pass
        value_51 = local_t2p_l35_b2aa569bbd_2
        value_52 = value_51 == "ready"
        if value_52:
            value_53 = local_t2p_l38_1ba6fabe56_8
            value_54 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98(state, value_53, True)
            return value_54
        else:
            pass
        value_55 = local_t2p_l35_b2aa569bbd_2
        value_56 = value_55 == "finished"
        if value_56:
            value_57 = local_t2p_l38_1ba6fabe56_8
            value_58 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6(state, value_57, True)
            return value_58
        else:
            pass
        value_59 = local_t2p_l35_b2aa569bbd_2
        value_60 = value_59 == "playbackRate"
        if value_60:
            value_61 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 1.0, True)
            return value_61
        else:
            pass
        value_62 = local_t2p_l35_b2aa569bbd_2
        value_63 = value_62 == "id"
        if value_63:
            value_64 = local_t2p_l38_1ba6fabe56_8
            if value_64 is None:
                raise PortableFault(1, None)
            value_65 = value_64._value if not value_64._state else value_64.get()
            value_66 = (value_65._fields[14].get() if value_65._addressed & (1 << 14) else value_65._fields[14])
            value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_66, True)
            return value_67
        else:
            pass
        value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "active", True)
        return value_68
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l41_2e65edf862_2 = local_t2p_l41_2e65edf862_2._value if not local_t2p_l41_2e65edf862_2._state else local_t2p_l41_2e65edf862_2.get()
        local_t2p_l42_cf6373f4d7_3 = local_t2p_l42_cf6373f4d7_3._value if not local_t2p_l42_cf6373f4d7_3._state else local_t2p_l42_cf6373f4d7_3.get()
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33, unit_1724ceb56ad6, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33 = True
    try:
        value_5 = local_t2p_l39_f5e4bdac94_0
        value_6 = local_t2p_l41_2e65edf862_2
        value_7 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_5, value_6, False, True)
        local_t2p_l43_afdf41e8b9_7 = value_7
        value_9 = local_t2p_l43_afdf41e8b9_7
        value_10 = fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec(state, value_9, True)
        value_11 = local_t2p_l42_cf6373f4d7_3
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        value_16 = value_15 == 0.0
        if value_16:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: direct animation setter needs its original missing-argument protocol", True)
            return value_17
        else:
            pass
        value_18 = local_t2p_l42_cf6373f4d7_3
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = 0.0
        if math.isnan(value_20):
            value_20 = 0
        elif math.isinf(value_20):
            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
        else:
            value_20 = int(value_20)
        value_21 = int(value_20) & ((1 << 64) - 1)
        if value_21 < 0 or value_21 >= len(value_19.cells):
            raise PortableFault(1, None)
        value_22 = value_19.cells[value_21]
        value_22 = value_22._value if not value_22._state else value_22.get()
        local_t2p_l44_98e87f3811_22 = value_22
        value_24 = local_t2p_l44_98e87f3811_22
        value_25 = value_24.tag
        value_26 = value_25 == 1
        value_27 = value_26
        if not value_26:
            value_28 = local_t2p_l44_98e87f3811_22
            value_29 = value_28.tag
            value_30 = value_29 == 0
            value_27 = value_30
        local_t2p_l45_43479e4ff3_30 = value_27
        value_32 = local_t2p_l40_8779ef86a9_1
        value_33 = value_32 == "startTime"
        if value_33:
            value_34 = local_t2p_l45_43479e4ff3_30
            if value_34:
                value_35 = 0.0
            else:
                value_36 = local_t2p_l44_98e87f3811_22
                value_37 = local_t2p_l40_8779ef86a9_1
                value_38 = fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9(state, value_36, value_37, True)
                if 1000.0 == 0.0:
                    value_39 = float('nan') if value_38 == 0.0 or math.isnan(value_38) else math.copysign(float('inf'), value_38 * math.copysign(1.0, 1000.0))
                else:
                    value_39 = value_38 / 1000.0
                value_35 = value_39
            local_t2p_l46_1d7e83e9bb_39 = value_35
            value_41 = local_t2p_l43_afdf41e8b9_7
            value_42 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_41, True)
            local_t2p_l47_e24738c294_42 = value_42
            value_44 = local_t2p_l47_e24738c294_42
            if value_44:
                value_46 = local_t2p_l43_afdf41e8b9_7
                value_47 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1(state, value_46, True)
                value_45 = value_47
            else:
                value_45 = 0.0
            local_t2p_l48_6e13c3f6c3_47 = value_45
            value_49 = local_t2p_l45_43479e4ff3_30
            value_50 = not (value_49)
            value_51 = value_50
            if value_50:
                value_52 = local_t2p_l39_f5e4bdac94_0
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = (value_53._fields[4].get() if value_53._addressed & (1 << 4) else value_53._fields[4])
                value_55 = not (value_54)
                value_51 = value_55
            if value_51:
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: setting animation time requires an active document timeline", True)
                return value_56
            else:
                pass
            value_57 = local_t2p_l46_1d7e83e9bb_39
            value_58 = local_t2p_l39_f5e4bdac94_0
            if value_58 is None:
                raise PortableFault(1, None)
            value_59 = value_58._value if not value_58._state else value_58.get()
            value_60 = (value_59._fields[3].get() if value_59._addressed & (1 << 3) else value_59._fields[3])
            if 1000000.0 == 0.0:
                value_61 = float('nan') if value_60 == 0.0 or math.isnan(value_60) else math.copysign(float('inf'), value_60 * math.copysign(1.0, 1000000.0))
            else:
                value_61 = value_60 / 1000000.0
            value_62 = value_57 - value_61
            local_t2p_l49_dfa465f779_62 = value_62
            value_64 = local_t2p_l45_43479e4ff3_30
            value_65 = not (value_64)
            value_66 = value_65
            if value_65:
                value_67 = local_t2p_l49_dfa465f779_62
                value_68 = value_67 < 0.0
                if value_68:
                    value_70 = local_t2p_l49_dfa465f779_62
                    value_71 = -(value_70)
                    value_69 = value_71
                else:
                    value_72 = local_t2p_l49_dfa465f779_62
                    value_69 = value_72
                if 2251799813685248.0 == 0.0:
                    value_73 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 2251799813685248.0))
                else:
                    value_73 = 1.0 / 2251799813685248.0
                value_74 = value_69 <= value_73
                value_66 = value_74
            if value_66:
                value_75 = local_t2p_l39_f5e4bdac94_0
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = (value_76._fields[3].get() if value_76._addressed & (1 << 3) else value_76._fields[3])
                if 1000000.0 == 0.0:
                    value_78 = float('nan') if value_77 == 0.0 or math.isnan(value_77) else math.copysign(float('inf'), value_77 * math.copysign(1.0, 1000000.0))
                else:
                    value_78 = value_77 / 1000000.0
                local_t2p_l46_1d7e83e9bb_39 = value_78
            else:
                pass
            value_79 = None
            try:
                value_81 = local_t2p_l43_afdf41e8b9_7
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81._value if not value_81._state else value_81.get()
                value_80 = value_82
            except PortableFault as value_83:
                value_79 = value_83
                value_80 = None
            value_84 = local_t2p_l45_43479e4ff3_30
            value_85 = not (value_84)
            if value_79 is not None:
                raise value_79
            value_80._cell(8).value = value_85
            value_86 = None
            try:
                value_88 = local_t2p_l43_afdf41e8b9_7
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88._value if not value_88._state else value_88.get()
                value_87 = value_89
            except PortableFault as value_90:
                value_86 = value_90
                value_87 = None
            value_91 = local_t2p_l46_1d7e83e9bb_39
            if value_86 is not None:
                raise value_86
            value_87._cell(7).value = value_91
            value_92 = None
            try:
                value_94 = local_t2p_l43_afdf41e8b9_7
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94._value if not value_94._state else value_94.get()
                value_93 = value_95
            except PortableFault as value_96:
                value_92 = value_96
                value_93 = None
            value_97 = local_t2p_l45_43479e4ff3_30
            value_98 = value_97
            if value_97:
                value_99 = local_t2p_l47_e24738c294_42
                value_98 = value_99
            if value_92 is not None:
                raise value_92
            value_93._cell(10).value = value_98
            value_100 = None
            try:
                value_102 = local_t2p_l43_afdf41e8b9_7
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102._value if not value_102._state else value_102.get()
                value_101 = value_103
            except PortableFault as value_104:
                value_100 = value_104
                value_101 = None
            value_105 = local_t2p_l48_6e13c3f6c3_47
            if value_100 is not None:
                raise value_100
            value_101._cell(9).value = value_105
            value_106 = None
            try:
                value_108 = local_t2p_l43_afdf41e8b9_7
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108._value if not value_108._state else value_108.get()
                value_107 = value_109
            except PortableFault as value_110:
                value_106 = value_110
                value_107 = None
            value_111 = local_t2p_l45_43479e4ff3_30
            value_112 = value_111
            if value_111:
                value_113 = local_t2p_l47_e24738c294_42
                value_112 = value_113
            if value_106 is not None:
                raise value_106
            value_107._cell(11).value = value_112
            value_114 = None
            try:
                value_116 = local_t2p_l43_afdf41e8b9_7
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116._value if not value_116._state else value_116.get()
                value_115 = value_117
            except PortableFault as value_118:
                value_114 = value_118
                value_115 = None
            if value_114 is not None:
                raise value_114
            value_115._cell(12).value = 0.0
            value_119 = None
            try:
                value_121 = local_t2p_l43_afdf41e8b9_7
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121._value if not value_121._state else value_121.get()
                value_120 = value_122
            except PortableFault as value_123:
                value_119 = value_123
                value_120 = None
            value_124 = local_t2p_l43_afdf41e8b9_7
            if value_124 is None:
                raise PortableFault(1, None)
            value_125 = value_124._value if not value_124._state else value_124.get()
            value_126 = (value_125._fields[8].get() if value_125._addressed & (1 << 8) else value_125._fields[8])
            value_127 = not (value_126)
            value_128 = value_127
            if value_127:
                value_129 = local_t2p_l43_afdf41e8b9_7
                if value_129 is None:
                    raise PortableFault(1, None)
                value_130 = value_129._value if not value_129._state else value_129.get()
                value_131 = (value_130._fields[10].get() if value_130._addressed & (1 << 10) else value_130._fields[10])
                value_132 = not (value_131)
                value_128 = value_132
            if value_119 is not None:
                raise value_119
            value_120._cell(13).value = value_128
            value_133 = local_t2p_l43_afdf41e8b9_7
            value_134 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576(state, value_133, True)
        else:
            value_135 = local_t2p_l45_43479e4ff3_30
            if value_135:
                value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: unresolved currentTime assignment requires its original timing protocol", True)
                return value_136
            else:
                pass
            value_137 = local_t2p_l44_98e87f3811_22
            value_138 = local_t2p_l40_8779ef86a9_1
            value_139 = fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9(state, value_137, value_138, True)
            if 1000.0 == 0.0:
                value_140 = float('nan') if value_139 == 0.0 or math.isnan(value_139) else math.copysign(float('inf'), value_139 * math.copysign(1.0, 1000.0))
            else:
                value_140 = value_139 / 1000.0
            local_t2p_l50_a93244f920_140 = value_140
            value_142 = local_t2p_l43_afdf41e8b9_7
            if value_142 is None:
                raise PortableFault(1, None)
            value_143 = value_142._value if not value_142._state else value_142.get()
            value_144 = (value_143._fields[8].get() if value_143._addressed & (1 << 8) else value_143._fields[8])
            value_145 = value_144
            if value_144:
                value_146 = local_t2p_l43_afdf41e8b9_7
                if value_146 is None:
                    raise PortableFault(1, None)
                value_147 = value_146._value if not value_146._state else value_146.get()
                value_148 = (value_147._fields[11].get() if value_147._addressed & (1 << 11) else value_147._fields[11])
                value_149 = not (value_148)
                value_145 = value_149
            value_150 = value_145
            if value_145:
                value_151 = local_t2p_l39_f5e4bdac94_0
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151._value if not value_151._state else value_151.get()
                value_153 = (value_152._fields[4].get() if value_152._addressed & (1 << 4) else value_152._fields[4])
                value_150 = value_153
            if value_150:
                value_154 = None
                try:
                    value_156 = local_t2p_l43_afdf41e8b9_7
                    if value_156 is None:
                        raise PortableFault(1, None)
                    value_157 = value_156._value if not value_156._state else value_156.get()
                    value_155 = value_157
                except PortableFault as value_158:
                    value_154 = value_158
                    value_155 = None
                value_159 = local_t2p_l39_f5e4bdac94_0
                if value_159 is None:
                    raise PortableFault(1, None)
                value_160 = value_159._value if not value_159._state else value_159.get()
                value_161 = (value_160._fields[3].get() if value_160._addressed & (1 << 3) else value_160._fields[3])
                if 1000000.0 == 0.0:
                    value_162 = float('nan') if value_161 == 0.0 or math.isnan(value_161) else math.copysign(float('inf'), value_161 * math.copysign(1.0, 1000000.0))
                else:
                    value_162 = value_161 / 1000000.0
                value_163 = local_t2p_l50_a93244f920_140
                value_164 = value_162 - value_163
                if value_154 is not None:
                    raise value_154
                value_155._cell(7).value = value_164
                value_165 = None
                try:
                    value_167 = local_t2p_l43_afdf41e8b9_7
                    if value_167 is None:
                        raise PortableFault(1, None)
                    value_168 = value_167._value if not value_167._state else value_167.get()
                    value_166 = value_168
                except PortableFault as value_169:
                    value_165 = value_169
                    value_166 = None
                if value_165 is not None:
                    raise value_165
                value_166._cell(10).value = False
            else:
                value_170 = None
                try:
                    value_172 = local_t2p_l43_afdf41e8b9_7
                    if value_172 is None:
                        raise PortableFault(1, None)
                    value_173 = value_172._value if not value_172._state else value_172.get()
                    value_171 = value_173
                except PortableFault as value_174:
                    value_170 = value_174
                    value_171 = None
                value_175 = local_t2p_l50_a93244f920_140
                if value_170 is not None:
                    raise value_170
                value_171._cell(9).value = value_175
                value_176 = None
                try:
                    value_178 = local_t2p_l43_afdf41e8b9_7
                    if value_178 is None:
                        raise PortableFault(1, None)
                    value_179 = value_178._value if not value_178._state else value_178.get()
                    value_177 = value_179
                except PortableFault as value_180:
                    value_176 = value_180
                    value_177 = None
                if value_176 is not None:
                    raise value_176
                value_177._cell(10).value = True
            value_181 = None
            try:
                value_183 = local_t2p_l43_afdf41e8b9_7
                if value_183 is None:
                    raise PortableFault(1, None)
                value_184 = value_183._value if not value_183._state else value_183.get()
                value_182 = value_184
            except PortableFault as value_185:
                value_181 = value_185
                value_182 = None
            if value_181 is not None:
                raise value_181
            value_182._cell(13).value = False
        value_186 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_186
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l52_4223434bf1_1 = local_t2p_l52_4223434bf1_1._value if not local_t2p_l52_4223434bf1_1._state else local_t2p_l52_4223434bf1_1.get()
        local_t2p_l53_5fc9cb59f5_2 = local_t2p_l53_5fc9cb59f5_2._value if not local_t2p_l53_5fc9cb59f5_2._state else local_t2p_l53_5fc9cb59f5_2.get()
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640, unit_1724ceb56ad6, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640 = True
    try:
        value_5 = local_t2p_l51_495981ac44_0
        value_6 = local_t2p_l53_5fc9cb59f5_2
        value_7 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_5, value_6, False, True)
        local_t2p_l55_88de113ff7_7 = value_7
        value_9 = local_t2p_l55_88de113ff7_7
        value_10 = fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec(state, value_9, True)
        value_11 = local_t2p_l55_88de113ff7_7
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
        if value_13:
            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: scripted CSS animation playback control requires its association protocol", True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l52_4223434bf1_1
        value_16 = value_15 == "cancel"
        if value_16:
            value_17 = local_t2p_l55_88de113ff7_7
            value_18 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925(state, value_17, True)
            value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_19
        else:
            pass
        value_20 = local_t2p_l52_4223434bf1_1
        value_21 = value_20 == "pause"
        if value_21:
            value_22 = local_t2p_l55_88de113ff7_7
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[11].get() if value_23._addressed & (1 << 11) else value_23._fields[11])
            value_25 = value_24
            if value_24:
                value_26 = local_t2p_l55_88de113ff7_7
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[12].get() if value_27._addressed & (1 << 12) else value_27._fields[12])
                value_29 = value_28 == 0.0
                value_25 = value_29
            if value_25:
                value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                return value_30
            else:
                pass
            value_31 = local_t2p_l55_88de113ff7_7
            value_32 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_31, True)
            value_33 = not (value_32)
            if value_33:
                value_34 = None
                try:
                    value_36 = local_t2p_l55_88de113ff7_7
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_35 = value_37
                except PortableFault as value_38:
                    value_34 = value_38
                    value_35 = None
                if value_34 is not None:
                    raise value_34
                value_35._cell(9).value = 0.0
                value_39 = None
                try:
                    value_41 = local_t2p_l55_88de113ff7_7
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41._value if not value_41._state else value_41.get()
                    value_40 = value_42
                except PortableFault as value_43:
                    value_39 = value_43
                    value_40 = None
                if value_39 is not None:
                    raise value_39
                value_40._cell(10).value = True
            else:
                pass
            value_44 = local_t2p_l55_88de113ff7_7
            value_45 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_44d815a9ef(state, value_44, 2.0, True)
        else:
            value_46 = local_t2p_l55_88de113ff7_7
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[8].get() if value_47._addressed & (1 << 8) else value_47._fields[8])
            value_49 = value_48
            if value_48:
                value_50 = local_t2p_l55_88de113ff7_7
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = (value_51._fields[11].get() if value_51._addressed & (1 << 11) else value_51._fields[11])
                value_53 = not (value_52)
                value_49 = value_53
            value_54 = value_49
            if value_49:
                value_55 = local_t2p_l55_88de113ff7_7
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = (value_56._fields[12].get() if value_56._addressed & (1 << 12) else value_56._fields[12])
                value_58 = value_57 == 0.0
                value_54 = value_58
            if value_54:
                value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                return value_59
            else:
                pass
            value_60 = local_t2p_l55_88de113ff7_7
            value_61 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_60, True)
            value_62 = not (value_61)
            if value_62:
                value_63 = None
                try:
                    value_65 = local_t2p_l55_88de113ff7_7
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_64 = value_66
                except PortableFault as value_67:
                    value_63 = value_67
                    value_64 = None
                if value_63 is not None:
                    raise value_63
                value_64._cell(9).value = 0.0
                value_68 = None
                try:
                    value_70 = local_t2p_l55_88de113ff7_7
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70._value if not value_70._state else value_70.get()
                    value_69 = value_71
                except PortableFault as value_72:
                    value_68 = value_72
                    value_69 = None
                if value_68 is not None:
                    raise value_68
                value_69._cell(10).value = True
            else:
                pass
            value_73 = None
            try:
                value_75 = local_t2p_l55_88de113ff7_7
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_74 = value_76
            except PortableFault as value_77:
                value_73 = value_77
                value_74 = None
            if value_73 is not None:
                raise value_73
            value_74._cell(11).value = False
            value_78 = None
            try:
                value_80 = local_t2p_l55_88de113ff7_7
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80._value if not value_80._state else value_80.get()
                value_79 = value_81
            except PortableFault as value_82:
                value_78 = value_82
                value_79 = None
            if value_78 is not None:
                raise value_78
            value_79._cell(13).value = False
            value_83 = local_t2p_l55_88de113ff7_7
            value_84 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_44d815a9ef(state, value_83, 1.0, True)
        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_85
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39, unit_1724ceb56ad6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39 = True
    try:
        value_4 = local_t2p_l56_3eec12e389_0
        value_5 = local_t2p_l57_b6d032597d_1
        value_6 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_4, value_5, False, True)
        local_t2p_l59_1390630493_6 = value_6
        value_8 = local_t2p_l59_1390630493_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
        value_11 = not (value_10)
        if value_11:
            value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l59_1390630493_6
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[4].get() if value_14._addressed & (1 << 4) else value_14._fields[4])
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_17, True)
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14"
    if not _by_value:
        local_t2p_l60_9f8a8b22eb_0 = local_t2p_l60_9f8a8b22eb_0._value if not local_t2p_l60_9f8a8b22eb_0._state else local_t2p_l60_9f8a8b22eb_0.get()
        local_t2p_l61_2f58a2b6a6_1 = local_t2p_l61_2f58a2b6a6_1._value if not local_t2p_l61_2f58a2b6a6_1._state else local_t2p_l61_2f58a2b6a6_1.get()
        local_t2p_l62_b3013a9588_2 = local_t2p_l62_b3013a9588_2._value if not local_t2p_l62_b3013a9588_2._state else local_t2p_l62_b3013a9588_2.get()
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14, unit_1724ceb56ad6, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14 = True
    try:
        value_5 = local_t2p_l61_2f58a2b6a6_1
        value_6 = local_t2p_l60_9f8a8b22eb_0
        value_7 = local_t2p_l62_b3013a9588_2
        value_8 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_6, value_7, True, True)
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
        value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_5, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8"
    if not _by_value:
        local_t2p_l64_adcd6ff785_0 = local_t2p_l64_adcd6ff785_0._value if not local_t2p_l64_adcd6ff785_0._state else local_t2p_l64_adcd6ff785_0.get()
        local_t2p_l65_f9c133897b_1 = local_t2p_l65_f9c133897b_1._value if not local_t2p_l65_f9c133897b_1._state else local_t2p_l65_f9c133897b_1.get()
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8, unit_1724ceb56ad6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8 = True
    try:
        value_4 = local_t2p_l64_adcd6ff785_0
        value_5 = local_t2p_l65_f9c133897b_1
        value_6 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_4, value_5, True, True)
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, local_t2p_l69_b7c6e616fa_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c"
    if not _by_value:
        local_t2p_l67_c324e1f797_0 = local_t2p_l67_c324e1f797_0._value if not local_t2p_l67_c324e1f797_0._state else local_t2p_l67_c324e1f797_0.get()
        local_t2p_l68_7c1e8a52bd_1 = local_t2p_l68_7c1e8a52bd_1._value if not local_t2p_l68_7c1e8a52bd_1._state else local_t2p_l68_7c1e8a52bd_1.get()
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c, unit_1724ceb56ad6, unit_232313f05355, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c = True
    try:
        value_4 = local_t2p_l67_c324e1f797_0
        value_5 = local_t2p_l68_7c1e8a52bd_1
        value_6 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_4, value_5, True, True)
        local_t2p_l70_df915044d4_6 = value_6
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l71_410ee583b3_8 = value_8
        value_10 = local_t2p_l71_410ee583b3_8
        value_11 = local_t2p_l70_df915044d4_6
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[4].get() if value_12._addressed & (1 << 4) else value_12._fields[4])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
        value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_15, True)
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "delay", value_16, True)
        value_18 = local_t2p_l71_410ee583b3_8
        value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "endDelay", value_19, True)
        value_21 = local_t2p_l71_410ee583b3_8
        value_22 = local_t2p_l70_df915044d4_6
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[4].get() if value_23._addressed & (1 << 4) else value_23._fields[4])
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_26, True)
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "fill", value_27, True)
        value_29 = local_t2p_l71_410ee583b3_8
        value_30 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_29, "iterationStart", value_30, True)
        value_32 = local_t2p_l71_410ee583b3_8
        value_33 = local_t2p_l70_df915044d4_6
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = (value_34._fields[4].get() if value_34._addressed & (1 << 4) else value_34._fields[4])
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
        value_38 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_37, True)
        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_32, "iterations", value_38, True)
        value_40 = local_t2p_l71_410ee583b3_8
        value_41 = local_t2p_l70_df915044d4_6
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = (value_42._fields[4].get() if value_42._addressed & (1 << 4) else value_42._fields[4])
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
        value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_45, True)
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_40, "duration", value_46, True)
        value_48 = local_t2p_l71_410ee583b3_8
        value_49 = local_t2p_l70_df915044d4_6
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = (value_50._fields[4].get() if value_50._addressed & (1 << 4) else value_50._fields[4])
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = (value_52._fields[4].get() if value_52._addressed & (1 << 4) else value_52._fields[4])
        value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_53, True)
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_48, "direction", value_54, True)
        value_56 = local_t2p_l71_410ee583b3_8
        value_57 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "linear", True)
        value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_56, "easing", value_57, True)
        value_59 = local_t2p_l71_410ee583b3_8
        return value_59
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4"
    if not _by_value:
        local_t2p_l72_8a8b358134_0 = local_t2p_l72_8a8b358134_0._value if not local_t2p_l72_8a8b358134_0._state else local_t2p_l72_8a8b358134_0.get()
        local_t2p_l73_0c46b7f83c_1 = local_t2p_l73_0c46b7f83c_1._value if not local_t2p_l73_0c46b7f83c_1._state else local_t2p_l73_0c46b7f83c_1.get()
        local_t2p_l74_dfd2936577_2 = local_t2p_l74_dfd2936577_2._value if not local_t2p_l74_dfd2936577_2._state else local_t2p_l74_dfd2936577_2.get()
        local_t2p_l75_8904cfc5f1_3 = local_t2p_l75_8904cfc5f1_3._value if not local_t2p_l75_8904cfc5f1_3._state else local_t2p_l75_8904cfc5f1_3.get()
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4, unit_1724ceb56ad6, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4 = True
    try:
        value_5 = local_t2p_l72_8a8b358134_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[5].get() if value_6._addressed & (1 << 5) else value_6._fields[5])
        value_8 = not (value_7)
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document animation owner is retired", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l73_0c46b7f83c_1
        value_11 = local_t2p_l74_dfd2936577_2
        value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_10, value_11, "Element", True)
        local_t2p_l76_7abea40ec6_12 = value_12
        local_t2p_l77_93acd82ba8_13 = False
        value_15 = local_t2p_l75_8904cfc5f1_3
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        value_20 = value_19 != 0.0
        value_21 = value_20
        if value_20:
            value_22 = local_t2p_l75_8904cfc5f1_3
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
            value_27 = value_26.tag
            value_28 = value_27 != 1
            value_21 = value_28
        value_29 = value_21
        if value_21:
            value_30 = local_t2p_l75_8904cfc5f1_3
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = 0.0
            if math.isnan(value_32):
                value_32 = 0
            elif math.isinf(value_32):
                value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
            else:
                value_32 = int(value_32)
            value_33 = int(value_32) & ((1 << 64) - 1)
            if value_33 < 0 or value_33 >= len(value_31.cells):
                raise PortableFault(1, None)
            value_34 = value_31.cells[value_33]
            value_34 = value_34._value if not value_34._state else value_34.get()
            value_35 = value_34.tag
            value_36 = value_35 != 0
            value_29 = value_36
        if value_29:
            value_37 = local_t2p_l75_8904cfc5f1_3
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = 0.0
            if math.isnan(value_39):
                value_39 = 0
            elif math.isinf(value_39):
                value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
            else:
                value_39 = int(value_39)
            value_40 = int(value_39) & ((1 << 64) - 1)
            if value_40 < 0 or value_40 >= len(value_38.cells):
                raise PortableFault(1, None)
            value_41 = value_38.cells[value_40]
            value_41 = value_41._value if not value_41._state else value_41.get()
            value_42 = value_41.tag
            value_43 = value_42 != 7
            if value_43:
                value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to execute 'getAnimations' on 'Element': The provided value is not of type 'GetAnimationsOptions'.", True)
                return value_44
            else:
                pass
            value_45 = local_t2p_l75_8904cfc5f1_3
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = 0.0
            if math.isnan(value_47):
                value_47 = 0
            elif math.isinf(value_47):
                value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
            else:
                value_47 = int(value_47)
            value_48 = int(value_47) & ((1 << 64) - 1)
            if value_48 < 0 or value_48 >= len(value_46.cells):
                raise PortableFault(1, None)
            value_49 = value_46.cells[value_48]
            value_49 = value_49._value if not value_49._state else value_49.get()
            value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "subtree", True)
            value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_50, True)
            local_t2p_l77_93acd82ba8_13 = value_51
        else:
            pass
        value_52 = local_t2p_l72_8a8b358134_0
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[10].get() if value_53._addressed & (1 << 10) else value_53._fields[10])
        value_55 = local_t2p_l76_7abea40ec6_12
        value_56 = local_t2p_l77_93acd82ba8_13
        if value_54 is None:
            raise PortableFault(1, None)
        value_57 = value_54.invoke(value_55, value_56)
        value_58 = _Vector([], 0)
        local_t2p_l78_74f2c69a00_58 = _Cell(value_58)
        value_60 = local_t2p_l78_74f2c69a00_58
        value_61 = value_60
        local_t2p_l79_e582939d8a_61 = value_61
        value_63 = local_t2p_l72_8a8b358134_0
        if value_63 is None:
            raise PortableFault(1, None)
        value_64 = value_63._value if not value_63._state else value_63.get()
        value_65 = (value_64._fields[11].get() if value_64._addressed & (1 << 11) else value_64._fields[11])
        value_66 = local_t2p_l76_7abea40ec6_12
        value_67 = local_t2p_l77_93acd82ba8_13
        if value_65 is None:
            raise PortableFault(1, None)
        value_68 = value_65.invoke(value_66, value_67)
        local_t2p_l80_57d75c6e32_68 = value_68
        local_t2p_l81_ac80d6242e_69 = 0.0
        while True:
            value_71 = local_t2p_l81_ac80d6242e_69
            value_72 = local_t2p_l80_57d75c6e32_68
            if value_72 is None:
                raise PortableFault(1, None)
            value_73 = value_72._value if not value_72._state else value_72.get()
            value_74 = len(value_73.cells)
            value_75 = int(value_74) & ((1 << 64) - 1)
            value_76 = float(value_75)
            value_77 = value_71 < value_76
            value_78 = value_77
            if not value_78:
                break
            try:
                value_79 = local_t2p_l80_57d75c6e32_68
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = local_t2p_l81_ac80d6242e_69
                value_82 = value_81
                if math.isnan(value_82):
                    value_82 = 0
                elif math.isinf(value_82):
                    value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                else:
                    value_82 = int(value_82)
                value_83 = int(value_82) & ((1 << 64) - 1)
                if value_83 < 0 or value_83 >= len(value_80.cells):
                    raise PortableFault(1, None)
                value_84 = value_80.cells[value_83]
                value_84 = value_84._value if not value_84._state else value_84.get()
                local_t2p_l82_620cd159b2_84 = value_84
                value_86 = local_t2p_l82_620cd159b2_84
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_88 = (value_87._fields[13].get() if value_87._addressed & (1 << 13) else value_87._fields[13])
                value_89 = value_88
                if not value_88:
                    value_90 = local_t2p_l82_620cd159b2_84
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90._value if not value_90._state else value_90.get()
                    value_92 = (value_91._fields[6].get() if value_91._addressed & (1 << 6) else value_91._fields[6])
                    value_89 = value_92
                if value_89:
                    raise _Continue()
                else:
                    pass
                value_93 = local_t2p_l77_93acd82ba8_13
                if value_93:
                    value_95 = local_t2p_l72_8a8b358134_0
                    value_96 = local_t2p_l82_620cd159b2_84
                    if value_96 is None:
                        raise PortableFault(1, None)
                    value_97 = value_96._value if not value_96._state else value_96.get()
                    value_98 = (value_97._fields[3].get() if value_97._addressed & (1 << 3) else value_97._fields[3])
                    value_99 = local_t2p_l76_7abea40ec6_12
                    value_100 = fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825(state, value_95, value_98, value_99, True)
                    value_94 = value_100
                else:
                    value_101 = local_t2p_l82_620cd159b2_84
                    if value_101 is None:
                        raise PortableFault(1, None)
                    value_102 = value_101._value if not value_101._state else value_101.get()
                    value_103 = (value_102._fields[3].get() if value_102._addressed & (1 << 3) else value_102._fields[3])
                    value_104 = local_t2p_l76_7abea40ec6_12
                    value_105 = value_103 == value_104
                    value_94 = value_105
                if value_94:
                    value_106 = local_t2p_l82_620cd159b2_84
                    value_107 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_106, True)
                    value_108 = value_107
                    if value_107:
                        value_109 = local_t2p_l82_620cd159b2_84
                        value_110 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_a1ca0f458b(state, value_109, True)
                        value_111 = value_110 < 0.0
                        value_108 = value_111
                    if value_108:
                        value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: out-of-effect animation enumeration needs its native phase profile", True)
                        return value_112
                    else:
                        pass
                    value_113 = local_t2p_l79_e582939d8a_61
                    if value_113 is None:
                        raise PortableFault(1, None)
                    value_114 = value_113._value if not value_113._state else value_113.get()
                    value_115 = local_t2p_l82_620cd159b2_84
                    if value_115 is None:
                        raise PortableFault(1, None)
                    value_116 = value_115._value if not value_115._state else value_115.get()
                    value_117 = (value_116._fields[1].get() if value_116._addressed & (1 << 1) else value_116._fields[1])
                    value_118 = value_114.capacity
                    try:
                        value_114.cells.append(_Cell(value_117))
                        value_119 = len(value_114.cells)
                        value_114.capacity = value_118 if value_119 <= value_118 else max(value_119, max(1, value_118 * 2))
                        if value_114.capacity != value_118:
                            value_114.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_120 = local_t2p_l81_ac80d6242e_69
                value_121 = value_120 + 1.0
                local_t2p_l81_ac80d6242e_69 = value_121
            except _Continue:
                continue
            except _Break:
                break
        value_122 = local_t2p_l79_e582939d8a_61
        value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_122, True)
        return value_123
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
