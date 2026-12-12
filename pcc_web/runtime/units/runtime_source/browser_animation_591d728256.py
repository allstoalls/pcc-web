# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9 = False
def fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9(state, local_t2p_l4554_5568f06666_0, local_t2p_l4555_dfb613ac53_1) -> float:
    "Generated function: fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9"
    global _linked_fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9 = True
    with state._heap.frame(state, (local_t2p_l4554_5568f06666_0, local_t2p_l4555_dfb613ac53_1,)) as _roots:
        try:
            try:
                value_3 = local_t2p_l4555_dfb613ac53_1.get()
                value_4 = "Failed to set the '" + value_3
                value_5 = value_4 + "' property on 'Animation': "
                local_t2p_l4556_bcd08b84a6_5 = value_5
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = local_t2p_l4554_5568f06666_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("number")
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l4556_bcd08b84a6_5
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToPrimitiveContext_9722_2113aa1ef3(state, value_9, value_10, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l4557_5b9507a0be_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = local_t2p_l4557_5b9507a0be_13.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 == 5
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l4556_bcd08b84a6_5
                        value_19 = value_18 + "Cannot convert a Symbol value to a number"
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_20)
                        _roots.operands[-1].append(value_21)
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l4557_5b9507a0be_13.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_24)
                local_t2p_l4558_77eaa543f0_25 = value_25
            with _roots.heap.statement_context:
                value_27 = local_t2p_l4558_77eaa543f0_25
                value_28 = local_t2p_l4558_77eaa543f0_25
                value_29 = value_27 != value_28
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l4558_77eaa543f0_25
                    if 0.0 == 0.0:
                        value_32 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_32 = 1.0 / 0.0
                    value_33 = value_31 == value_32
                    value_30 = value_33
                value_34 = value_30
                if not value_30:
                    value_35 = local_t2p_l4558_77eaa543f0_25
                    value_36 = _roots.keep(-(1.0))
                    if 0.0 == 0.0:
                        value_37 = float('nan') if value_36 == 0.0 or math.isnan(value_36) else math.copysign(float('inf'), value_36 * math.copysign(1.0, 0.0))
                    else:
                        value_37 = value_36 / 0.0
                    value_38 = value_35 == value_37
                    value_34 = value_38
                if value_34:
                    with _roots.heap.statement_context:
                        value_39 = local_t2p_l4556_bcd08b84a6_5
                        value_40 = value_39 + "The provided double value is non-finite."
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_41)
                        _roots.operands[-1].append(value_42)
                else:
                    pass
            try:
                value_43 = local_t2p_l4558_77eaa543f0_25
                return value_43
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec = False
def fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec(state, local_t2p_l4559_501bc7d8f3_0) -> None:
    "Generated function: fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec"
    global _linked_fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec = True
    with state._heap.frame(state, (local_t2p_l4559_501bc7d8f3_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4559_501bc7d8f3_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("t2p: detached CSS animation control requires its original association protocol")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_5)
                        _roots.operands[-1].append(value_6)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825 = False
def fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825(state, local_t2p_l4560_8ea5ac3946_0, local_t2p_l4561_7d24960294_1, local_t2p_l4562_ca8a54f03f_2) -> bool:
    "Generated function: fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825"
    global _linked_fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825 = True
    with state._heap.frame(state, (local_t2p_l4560_8ea5ac3946_0, local_t2p_l4561_7d24960294_1, local_t2p_l4562_ca8a54f03f_2,)) as _roots:
        try:
            try:
                value_4 = local_t2p_l4561_7d24960294_1.get()
                local_t2p_l4563_65bb8caf38_4 = value_4
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_6 = local_t2p_l4563_65bb8caf38_4
                        value_7 = value_6 >= 0.0
                        value_8 = value_7
                    finally:
                        _roots.heap.poll()
                    if not value_8:
                        break
                    try:
                        with _roots.heap.statement_context:
                            value_9 = local_t2p_l4563_65bb8caf38_4
                            value_10 = local_t2p_l4562_ca8a54f03f_2.get()
                            value_11 = value_9 == value_10
                            if value_11:
                                try:
                                    return True
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_12 = local_t2p_l4560_8ea5ac3946_0.get()
                            _roots.operands[-1].append(value_12)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            _roots.operands[-1].append(value_13)
                            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                            _roots.operands[-1].append(value_14)
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                            _roots.operands[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _roots.operands[-1].append(value_17)
                            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = local_t2p_l4563_65bb8caf38_4
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_19, value_21)
                            _roots.operands[-1].append(value_22)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
                            local_t2p_l4563_65bb8caf38_4 = value_24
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
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0 = False
def fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0(state, local_t2p_l4564_fbad4fa3b9_0):
    "Generated function: fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0"
    global _linked_fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0, unit_1724ceb56ad6, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0 = True
    with state._heap.frame(state, (local_t2p_l4564_fbad4fa3b9_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4564_fbad4fa3b9_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l4565_ca4eaa76d3_4 = _roots.bind(_Cell(value_4))
            try:
                value_6 = local_t2p_l4564_fbad4fa3b9_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                local_t2p_l4566_6316bee2df_8 = _roots.bind(_Cell(value_8))
            finally:
                _roots.heap.poll()
            try:
                value_10 = local_t2p_l4565_ca4eaa76d3_4.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                local_t2p_l4567_ba0ff0446c_13 = _roots.bind(_Cell(value_13))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_15 = local_t2p_l4566_6316bee2df_8.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("Animation")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(True)
                _roots.operands[-1].append(value_18)
                value_19 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_16, value_17, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l4568_7391e9cef0_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l4566_6316bee2df_8.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("Document")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(True)
                _roots.operands[-1].append(value_24)
                value_25 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_22, value_23, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell("Document.prototype")
                _roots.operands[-1].append(value_27)
                value_28 = _Cell("timeline")
                _roots.operands[-1].append(value_28)
                value_29 = _Cell("get")
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l4566_6316bee2df_8.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l4567_ba0ff0446c_13.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                def value_35(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _storage._copy_37f69ecb266d05(value_38, True)
                        value_40 = _Cell(value_39)
                        return value_35(value_37, value_40)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e), (state, capture0, capture1,))
                value_41 = _roots.keep(value_35(value_31, value_34))
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_26, value_27, value_28, value_29, value_42)
                _roots.operands[-1].append(value_43)
            with _roots.heap.statement_context:
                value_44 = local_t2p_l4566_6316bee2df_8.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell("AnimationTimeline")
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(True)
                _roots.operands[-1].append(value_47)
                value_48 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_45, value_46, value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell("AnimationTimeline.prototype")
                _roots.operands[-1].append(value_50)
                value_51 = _Cell("currentTime")
                _roots.operands[-1].append(value_51)
                value_52 = _Cell("get")
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l4565_ca4eaa76d3_4.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l4567_ba0ff0446c_13.get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                def value_58(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_59 = capture0.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture1.get()
                        value_62 = _storage._copy_37f69ecb266d05(value_61, True)
                        value_63 = _Cell(value_62)
                        return value_58(value_60, value_63)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7), (state, capture0, capture1,))
                value_64 = _roots.keep(value_58(value_54, value_57))
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_49, value_50, value_51, value_52, value_65)
                _roots.operands[-1].append(value_66)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_67 = [_Cell(item) for item in ("effect", "timeline", "startTime", "currentTime", "pending", "playState", "ready", "finished", "playbackRate", "id", "replaceState",)]
                        value_68 = _Vector(value_67, 11)
                        local_t2p_l4569_a9b56d4d59_68 = _roots.bind(_Cell(value_68))
                    finally:
                        _roots.heap.poll()
                    value_70 = _roots.keep(local_t2p_l4569_a9b56d4d59_68)
                    value_71 = _roots.keep(value_70)
                local_t2p_l4570_d5d98b2e2f_71 = _roots.bind(_Cell(value_71))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4571_9dff60c1c3_72 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_74 = local_t2p_l4571_9dff60c1c3_72
                            value_75 = local_t2p_l4570_d5d98b2e2f_71.get()
                            if value_75 is None:
                                raise PortableFault(1, None)
                            value_76 = value_75.get()
                            value_77 = len(value_76.cells)
                            value_78 = int(value_77) & ((1 << 64) - 1)
                            value_79 = float(value_78)
                            value_80 = value_74 < value_79
                            value_81 = value_80
                        finally:
                            _roots.heap.poll()
                        if not value_81:
                            break
                        try:
                            try:
                                value_82 = local_t2p_l4570_d5d98b2e2f_71.get()
                                if value_82 is None:
                                    raise PortableFault(1, None)
                                value_83 = value_82.get()
                                value_84 = local_t2p_l4571_9dff60c1c3_72
                                value_85 = value_84
                                if math.isnan(value_85):
                                    value_85 = 0
                                elif math.isinf(value_85):
                                    value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                                else:
                                    value_85 = int(value_85)
                                value_86 = int(value_85) & ((1 << 64) - 1)
                                if value_86 < 0 or value_86 >= len(value_83.cells):
                                    raise PortableFault(1, None)
                                value_87 = value_83.cells[value_86].get()
                                local_t2p_l4572_7b752aff0a_87 = value_87
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_89 = local_t2p_l4568_7391e9cef0_19.get()
                                _roots.operands[-1].append(value_89)
                                value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                                _roots.operands[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _roots.operands[-1].append(value_91)
                                value_92 = _Cell("Animation.prototype")
                                _roots.operands[-1].append(value_92)
                                value_93 = local_t2p_l4572_7b752aff0a_87
                                value_94 = _Cell(value_93)
                                _roots.operands[-1].append(value_94)
                                value_95 = _Cell("get")
                                _roots.operands[-1].append(value_95)
                                value_96 = local_t2p_l4565_ca4eaa76d3_4.get()
                                _roots.operands[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _roots.operands[-1].append(value_97)
                                value_98 = local_t2p_l4567_ba0ff0446c_13.get()
                                _roots.operands[-1].append(value_98)
                                value_99 = _storage._copy_37f69ecb266d05(value_98, False)
                                _roots.operands[-1].append(value_99)
                                value_100 = _Cell(value_99)
                                _roots.operands[-1].append(value_100)
                                value_101 = local_t2p_l4572_7b752aff0a_87
                                value_102 = _Cell(value_101)
                                _roots.operands[-1].append(value_102)
                                def value_103(capture0, capture1, capture2):
                                    def invoke(argument3, argument4):
                                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_104 = capture0.get()
                                        value_105 = _Cell(value_104)
                                        value_106 = capture1.get()
                                        value_107 = _storage._copy_37f69ecb266d05(value_106, True)
                                        value_108 = _Cell(value_107)
                                        value_109 = capture2.get()
                                        value_110 = _Cell(value_109)
                                        return value_103(value_105, value_108, value_110)
                                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b), (state, capture0, capture1, capture2,))
                                value_111 = _roots.keep(value_103(value_97, value_100, value_102))
                                value_112 = _Cell(value_111)
                                _roots.operands[-1].append(value_112)
                                value_113 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_91, value_92, value_94, value_95, value_112)
                                _roots.operands[-1].append(value_113)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_114 = local_t2p_l4571_9dff60c1c3_72
                                value_115 = value_114 + 1.0
                                local_t2p_l4571_9dff60c1c3_72 = value_115
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4573_e8eed5d047_115 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_117 = local_t2p_l4573_e8eed5d047_115
                            value_118 = value_117 < 2.0
                            value_119 = value_118
                        finally:
                            _roots.heap.poll()
                        if not value_119:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_120 = local_t2p_l4573_e8eed5d047_115
                                value_121 = value_120 == 0.0
                                if value_121:
                                    value_122 = "startTime"
                                else:
                                    value_122 = "currentTime"
                                local_t2p_l4574_1c62f61de2_122 = value_122
                            with _roots.heap.statement_context:
                                value_124 = local_t2p_l4568_7391e9cef0_19.get()
                                _roots.operands[-1].append(value_124)
                                value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                                _roots.operands[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _roots.operands[-1].append(value_126)
                                value_127 = _Cell("Animation.prototype")
                                _roots.operands[-1].append(value_127)
                                value_128 = local_t2p_l4574_1c62f61de2_122
                                value_129 = _Cell(value_128)
                                _roots.operands[-1].append(value_129)
                                value_130 = _Cell("set")
                                _roots.operands[-1].append(value_130)
                                value_131 = local_t2p_l4565_ca4eaa76d3_4.get()
                                _roots.operands[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _roots.operands[-1].append(value_132)
                                value_133 = local_t2p_l4574_1c62f61de2_122
                                value_134 = _Cell(value_133)
                                _roots.operands[-1].append(value_134)
                                def value_135(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_136 = capture0.get()
                                        value_137 = _Cell(value_136)
                                        value_138 = capture1.get()
                                        value_139 = _Cell(value_138)
                                        return value_135(value_137, value_139)
                                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33), (state, capture0, capture1,))
                                value_140 = _roots.keep(value_135(value_132, value_134))
                                value_141 = _Cell(value_140)
                                _roots.operands[-1].append(value_141)
                                value_142 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_126, value_127, value_129, value_130, value_141)
                                _roots.operands[-1].append(value_142)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_143 = local_t2p_l4573_e8eed5d047_115
                                value_144 = value_143 + 1.0
                                local_t2p_l4573_e8eed5d047_115 = value_144
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_145 = _Cell("pause")
                        value_146 = _Cell("play")
                        value_147 = _Cell("cancel")
                        value_148 = _Vector([value_145, value_146, value_147], 3)
                        local_t2p_l4575_36995dc953_148 = _roots.bind(_Cell(value_148))
                    finally:
                        _roots.heap.poll()
                    value_150 = _roots.keep(local_t2p_l4575_36995dc953_148)
                    value_151 = _roots.keep(value_150)
                local_t2p_l4576_b7de41d094_151 = _roots.bind(_Cell(value_151))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4577_d04a71739e_152 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_154 = local_t2p_l4577_d04a71739e_152
                            value_155 = local_t2p_l4576_b7de41d094_151.get()
                            if value_155 is None:
                                raise PortableFault(1, None)
                            value_156 = value_155.get()
                            value_157 = len(value_156.cells)
                            value_158 = int(value_157) & ((1 << 64) - 1)
                            value_159 = float(value_158)
                            value_160 = value_154 < value_159
                            value_161 = value_160
                        finally:
                            _roots.heap.poll()
                        if not value_161:
                            break
                        try:
                            try:
                                value_162 = local_t2p_l4576_b7de41d094_151.get()
                                if value_162 is None:
                                    raise PortableFault(1, None)
                                value_163 = value_162.get()
                                value_164 = local_t2p_l4577_d04a71739e_152
                                value_165 = value_164
                                if math.isnan(value_165):
                                    value_165 = 0
                                elif math.isinf(value_165):
                                    value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                                else:
                                    value_165 = int(value_165)
                                value_166 = int(value_165) & ((1 << 64) - 1)
                                if value_166 < 0 or value_166 >= len(value_163.cells):
                                    raise PortableFault(1, None)
                                value_167 = value_163.cells[value_166].get()
                                local_t2p_l4578_cfcb481626_167 = value_167
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_169 = local_t2p_l4568_7391e9cef0_19.get()
                                _roots.operands[-1].append(value_169)
                                value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                                _roots.operands[-1].append(value_170)
                                value_171 = _Cell(value_170)
                                _roots.operands[-1].append(value_171)
                                value_172 = _Cell("Animation.prototype")
                                _roots.operands[-1].append(value_172)
                                value_173 = local_t2p_l4578_cfcb481626_167
                                value_174 = _Cell(value_173)
                                _roots.operands[-1].append(value_174)
                                value_175 = _Cell("value")
                                _roots.operands[-1].append(value_175)
                                value_176 = local_t2p_l4565_ca4eaa76d3_4.get()
                                _roots.operands[-1].append(value_176)
                                value_177 = _Cell(value_176)
                                _roots.operands[-1].append(value_177)
                                value_178 = local_t2p_l4578_cfcb481626_167
                                value_179 = _Cell(value_178)
                                _roots.operands[-1].append(value_179)
                                def value_180(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_181 = capture0.get()
                                        value_182 = _Cell(value_181)
                                        value_183 = capture1.get()
                                        value_184 = _Cell(value_183)
                                        return value_180(value_182, value_184)
                                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640), (state, capture0, capture1,))
                                value_185 = _roots.keep(value_180(value_177, value_179))
                                value_186 = _Cell(value_185)
                                _roots.operands[-1].append(value_186)
                                value_187 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_171, value_172, value_174, value_175, value_186)
                                _roots.operands[-1].append(value_187)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_188 = local_t2p_l4577_d04a71739e_152
                                value_189 = value_188 + 1.0
                                local_t2p_l4577_d04a71739e_152 = value_189
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_190 = local_t2p_l4566_6316bee2df_8.get()
                _roots.operands[-1].append(value_190)
                value_191 = _Cell(value_190)
                _roots.operands[-1].append(value_191)
                value_192 = _Cell("CSSAnimation")
                _roots.operands[-1].append(value_192)
                value_193 = _Cell(True)
                _roots.operands[-1].append(value_193)
                value_194 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_191, value_192, value_193)
                _roots.operands[-1].append(value_194)
                value_195 = _Cell(value_194)
                _roots.operands[-1].append(value_195)
                value_196 = _Cell("CSSAnimation.prototype")
                _roots.operands[-1].append(value_196)
                value_197 = _Cell("animationName")
                _roots.operands[-1].append(value_197)
                value_198 = _Cell("get")
                _roots.operands[-1].append(value_198)
                value_199 = local_t2p_l4565_ca4eaa76d3_4.get()
                _roots.operands[-1].append(value_199)
                value_200 = _Cell(value_199)
                _roots.operands[-1].append(value_200)
                def value_201(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_202 = capture0.get()
                        value_203 = _Cell(value_202)
                        return value_201(value_203)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39), (state, capture0,))
                value_204 = _roots.keep(value_201(value_200))
                value_205 = _Cell(value_204)
                _roots.operands[-1].append(value_205)
                value_206 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_195, value_196, value_197, value_198, value_205)
                _roots.operands[-1].append(value_206)
            with _roots.heap.statement_context:
                value_207 = local_t2p_l4566_6316bee2df_8.get()
                _roots.operands[-1].append(value_207)
                value_208 = _Cell(value_207)
                _roots.operands[-1].append(value_208)
                value_209 = _Cell("KeyframeEffect")
                _roots.operands[-1].append(value_209)
                value_210 = _Cell(True)
                _roots.operands[-1].append(value_210)
                value_211 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_208, value_209, value_210)
                _roots.operands[-1].append(value_211)
                value_212 = _Cell(value_211)
                _roots.operands[-1].append(value_212)
                value_213 = _Cell("KeyframeEffect.prototype")
                _roots.operands[-1].append(value_213)
                value_214 = _Cell("target")
                _roots.operands[-1].append(value_214)
                value_215 = _Cell("get")
                _roots.operands[-1].append(value_215)
                value_216 = local_t2p_l4565_ca4eaa76d3_4.get()
                _roots.operands[-1].append(value_216)
                value_217 = _Cell(value_216)
                _roots.operands[-1].append(value_217)
                value_218 = local_t2p_l4566_6316bee2df_8.get()
                _roots.operands[-1].append(value_218)
                value_219 = _Cell(value_218)
                _roots.operands[-1].append(value_219)
                def value_220(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_221 = capture0.get()
                        value_222 = _Cell(value_221)
                        value_223 = capture1.get()
                        value_224 = _Cell(value_223)
                        return value_220(value_222, value_224)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14), (state, capture0, capture1,))
                value_225 = _roots.keep(value_220(value_217, value_219))
                value_226 = _Cell(value_225)
                _roots.operands[-1].append(value_226)
                value_227 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_212, value_213, value_214, value_215, value_226)
                _roots.operands[-1].append(value_227)
            with _roots.heap.statement_context:
                value_228 = local_t2p_l4566_6316bee2df_8.get()
                _roots.operands[-1].append(value_228)
                value_229 = _Cell(value_228)
                _roots.operands[-1].append(value_229)
                value_230 = _Cell("KeyframeEffect")
                _roots.operands[-1].append(value_230)
                value_231 = _Cell(True)
                _roots.operands[-1].append(value_231)
                value_232 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_229, value_230, value_231)
                _roots.operands[-1].append(value_232)
                value_233 = _Cell(value_232)
                _roots.operands[-1].append(value_233)
                value_234 = _Cell("KeyframeEffect.prototype")
                _roots.operands[-1].append(value_234)
                value_235 = _Cell("pseudoElement")
                _roots.operands[-1].append(value_235)
                value_236 = _Cell("get")
                _roots.operands[-1].append(value_236)
                value_237 = local_t2p_l4565_ca4eaa76d3_4.get()
                _roots.operands[-1].append(value_237)
                value_238 = _Cell(value_237)
                _roots.operands[-1].append(value_238)
                def value_239(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_240 = capture0.get()
                        value_241 = _Cell(value_240)
                        return value_239(value_241)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8), (state, capture0,))
                value_242 = _roots.keep(value_239(value_238))
                value_243 = _Cell(value_242)
                _roots.operands[-1].append(value_243)
                value_244 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_233, value_234, value_235, value_236, value_243)
                _roots.operands[-1].append(value_244)
            with _roots.heap.statement_context:
                value_245 = local_t2p_l4566_6316bee2df_8.get()
                _roots.operands[-1].append(value_245)
                value_246 = _Cell(value_245)
                _roots.operands[-1].append(value_246)
                value_247 = _Cell("AnimationEffect")
                _roots.operands[-1].append(value_247)
                value_248 = _Cell(True)
                _roots.operands[-1].append(value_248)
                value_249 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_246, value_247, value_248)
                _roots.operands[-1].append(value_249)
                value_250 = _Cell(value_249)
                _roots.operands[-1].append(value_250)
                value_251 = _Cell("AnimationEffect.prototype")
                _roots.operands[-1].append(value_251)
                value_252 = _Cell("getTiming")
                _roots.operands[-1].append(value_252)
                value_253 = _Cell("value")
                _roots.operands[-1].append(value_253)
                value_254 = local_t2p_l4565_ca4eaa76d3_4.get()
                _roots.operands[-1].append(value_254)
                value_255 = _Cell(value_254)
                _roots.operands[-1].append(value_255)
                def value_256(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_257 = capture0.get()
                        value_258 = _Cell(value_257)
                        return value_256(value_258)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c), (state, capture0,))
                value_259 = _roots.keep(value_256(value_255))
                value_260 = _Cell(value_259)
                _roots.operands[-1].append(value_260)
                value_261 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_250, value_251, value_252, value_253, value_260)
                _roots.operands[-1].append(value_261)
            with _roots.heap.statement_context:
                value_262 = local_t2p_l4566_6316bee2df_8.get()
                _roots.operands[-1].append(value_262)
                value_263 = _Cell(value_262)
                _roots.operands[-1].append(value_263)
                value_264 = _Cell("Element")
                _roots.operands[-1].append(value_264)
                value_265 = _Cell(True)
                _roots.operands[-1].append(value_265)
                value_266 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_263, value_264, value_265)
                _roots.operands[-1].append(value_266)
                value_267 = _Cell(value_266)
                _roots.operands[-1].append(value_267)
                value_268 = _Cell("Element.prototype")
                _roots.operands[-1].append(value_268)
                value_269 = _Cell("getAnimations")
                _roots.operands[-1].append(value_269)
                value_270 = _Cell("value")
                _roots.operands[-1].append(value_270)
                value_271 = local_t2p_l4565_ca4eaa76d3_4.get()
                _roots.operands[-1].append(value_271)
                value_272 = _Cell(value_271)
                _roots.operands[-1].append(value_272)
                value_273 = local_t2p_l4566_6316bee2df_8.get()
                _roots.operands[-1].append(value_273)
                value_274 = _Cell(value_273)
                _roots.operands[-1].append(value_274)
                def value_275(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_276 = capture0.get()
                        value_277 = _Cell(value_276)
                        value_278 = capture1.get()
                        value_279 = _Cell(value_278)
                        return value_275(value_277, value_279)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4), (state, capture0, capture1,))
                value_280 = _roots.keep(value_275(value_272, value_274))
                value_281 = _Cell(value_280)
                _roots.operands[-1].append(value_281)
                value_282 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_267, value_268, value_269, value_270, value_281)
                _roots.operands[-1].append(value_282)
            try:
                value_283 = local_t2p_l4565_ca4eaa76d3_4.get()
                _roots.operands[0].append(value_283)
                return value_283
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e(state, local_t2p_l4579_3b74ec5157_0, local_t2p_l4580_6ed740489d_1, local_t2p_l4581_0c68212ae6_2, local_t2p_l4582_84a9024757_3):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e = True
    with state._heap.frame(state, (local_t2p_l4579_3b74ec5157_0, local_t2p_l4580_6ed740489d_1, local_t2p_l4581_0c68212ae6_2, local_t2p_l4582_84a9024757_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4579_3b74ec5157_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4581_0c68212ae6_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("Document")
                _roots.operands[-1].append(value_10)
                value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_6, value_9, value_10)
            try:
                value_12 = local_t2p_l4580_6ed740489d_1.get()
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[0].append(value_13)
                return value_13
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7(state, local_t2p_l4583_be6be0ec77_0, local_t2p_l4584_35a431e24c_1, local_t2p_l4585_bafb6f2d70_2, local_t2p_l4586_95181e4f59_3):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7, unit_232313f05355, unit_51fda80c043a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7 = True
    with state._heap.frame(state, (local_t2p_l4583_be6be0ec77_0, local_t2p_l4584_35a431e24c_1, local_t2p_l4585_bafb6f2d70_2, local_t2p_l4586_95181e4f59_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4585_bafb6f2d70_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l4584_35a431e24c_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_7, value_10)
                value_12 = _roots.keep(not (value_11))
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_13)
                        _roots.operands[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l4583_be6be0ec77_0.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[4].get() if value_16._addressed & (1 << 4) else value_16._fields[4])
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l4583_be6be0ec77_0.get()
                    _roots.operands[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                    value_18 = value_21
                if value_18:
                    value_23 = local_t2p_l4583_be6be0ec77_0.get()
                    _roots.operands[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_26)
                    _roots.operands[-1].append(value_27)
                    value_22 = value_27
                else:
                    value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                    _roots.operands[-1].append(value_28)
                    value_22 = value_28
                _roots.operands[0].append(value_22)
                return value_22
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b(state, local_t2p_l4587_7994107a22_0, local_t2p_l4588_4aedef70e9_1, local_t2p_l4589_b85da5720a_2, local_t2p_l4590_ba3cdf08b9_3, local_t2p_l4591_325e390f1e_4):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b, unit_1724ceb56ad6, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b = True
    with state._heap.frame(state, (local_t2p_l4587_7994107a22_0, local_t2p_l4588_4aedef70e9_1, local_t2p_l4589_b85da5720a_2, local_t2p_l4590_ba3cdf08b9_3, local_t2p_l4591_325e390f1e_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l4587_7994107a22_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l4590_ba3cdf08b9_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(False)
                _roots.operands[-1].append(value_11)
                value_12 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_7, value_10, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l4592_f32268a874_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l4589_b85da5720a_2.get()
                value_15 = value_14 == "effect"
                if value_15:
                    try:
                        value_16 = local_t2p_l4592_f32268a874_12.get()
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[0].append(value_19)
                        return value_19
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l4589_b85da5720a_2.get()
                value_21 = value_20 == "timeline"
                if value_21:
                    try:
                        value_22 = local_t2p_l4588_4aedef70e9_1.get()
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[0].append(value_23)
                        return value_23
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l4589_b85da5720a_2.get()
                value_25 = value_24 == "startTime"
                if value_25:
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l4592_f32268a874_12.get()
                        _roots.operands[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = (value_27._fields[8].get() if value_27._addressed & (1 << 8) else value_27._fields[8])
                        if value_28:
                            value_30 = local_t2p_l4592_f32268a874_12.get()
                            _roots.operands[-1].append(value_30)
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = (value_31._fields[7].get() if value_31._addressed & (1 << 7) else value_31._fields[7])
                            value_33 = value_32 * 1000.0
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_34)
                            _roots.operands[-1].append(value_35)
                            value_29 = value_35
                        else:
                            value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                            _roots.operands[-1].append(value_36)
                            value_29 = value_36
                        _roots.operands[0].append(value_29)
                        return value_29
                else:
                    pass
            with _roots.heap.statement_context:
                value_37 = local_t2p_l4589_b85da5720a_2.get()
                value_38 = value_37 == "currentTime"
                if value_38:
                    with _roots.heap.statement_context:
                        value_39 = local_t2p_l4592_f32268a874_12.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_40)
                        if value_41:
                            value_43 = local_t2p_l4592_f32268a874_12.get()
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_a1ca0f458b(state, value_44)
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_46)
                            _roots.operands[-1].append(value_47)
                            value_42 = value_47
                        else:
                            value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                            _roots.operands[-1].append(value_48)
                            value_42 = value_48
                        _roots.operands[0].append(value_42)
                        return value_42
                else:
                    pass
            with _roots.heap.statement_context:
                value_49 = local_t2p_l4589_b85da5720a_2.get()
                value_50 = value_49 == "pending"
                if value_50:
                    with _roots.heap.statement_context:
                        value_51 = local_t2p_l4592_f32268a874_12.get()
                        _roots.operands[-1].append(value_51)
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = (value_52._fields[12].get() if value_52._addressed & (1 << 12) else value_52._fields[12])
                        value_54 = value_53 != 0.0
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_55)
                        _roots.operands[-1].append(value_56)
                        _roots.operands[0].append(value_56)
                        return value_56
                else:
                    pass
            with _roots.heap.statement_context:
                value_57 = local_t2p_l4589_b85da5720a_2.get()
                value_58 = value_57 == "playState"
                if value_58:
                    with _roots.heap.statement_context:
                        value_59 = local_t2p_l4592_f32268a874_12.get()
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_ab1e7bd56a(state, value_60)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_62)
                        _roots.operands[-1].append(value_63)
                        _roots.operands[0].append(value_63)
                        return value_63
                else:
                    pass
            with _roots.heap.statement_context:
                value_64 = local_t2p_l4589_b85da5720a_2.get()
                value_65 = value_64 == "ready"
                if value_65:
                    with _roots.heap.statement_context:
                        value_66 = local_t2p_l4592_f32268a874_12.get()
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98(state, value_67)
                        _roots.operands[-1].append(value_68)
                        _roots.operands[0].append(value_68)
                        return value_68
                else:
                    pass
            with _roots.heap.statement_context:
                value_69 = local_t2p_l4589_b85da5720a_2.get()
                value_70 = value_69 == "finished"
                if value_70:
                    with _roots.heap.statement_context:
                        value_71 = local_t2p_l4592_f32268a874_12.get()
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6(state, value_72)
                        _roots.operands[-1].append(value_73)
                        _roots.operands[0].append(value_73)
                        return value_73
                else:
                    pass
            with _roots.heap.statement_context:
                value_74 = local_t2p_l4589_b85da5720a_2.get()
                value_75 = value_74 == "playbackRate"
                if value_75:
                    with _roots.heap.statement_context:
                        value_76 = _Cell(1.0)
                        _roots.operands[-1].append(value_76)
                        value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_76)
                        _roots.operands[-1].append(value_77)
                        _roots.operands[0].append(value_77)
                        return value_77
                else:
                    pass
            with _roots.heap.statement_context:
                value_78 = local_t2p_l4589_b85da5720a_2.get()
                value_79 = value_78 == "id"
                if value_79:
                    with _roots.heap.statement_context:
                        value_80 = local_t2p_l4592_f32268a874_12.get()
                        _roots.operands[-1].append(value_80)
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        _roots.operands[-1].append(value_81)
                        value_82 = (value_81._fields[14].get() if value_81._addressed & (1 << 14) else value_81._fields[14])
                        value_83 = _Cell(value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_83)
                        _roots.operands[-1].append(value_84)
                        _roots.operands[0].append(value_84)
                        return value_84
                else:
                    pass
            with _roots.heap.statement_context:
                value_85 = _Cell("active")
                _roots.operands[-1].append(value_85)
                value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_85)
                _roots.operands[-1].append(value_86)
                _roots.operands[0].append(value_86)
                return value_86
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33(state, local_t2p_l4593_aa3f82c580_0, local_t2p_l4594_470c0bff0c_1, local_t2p_l4595_e7a146fe43_2, local_t2p_l4596_b1683302f7_3):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33, unit_1724ceb56ad6, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33 = True
    with state._heap.frame(state, (local_t2p_l4593_aa3f82c580_0, local_t2p_l4594_470c0bff0c_1, local_t2p_l4595_e7a146fe43_2, local_t2p_l4596_b1683302f7_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4593_aa3f82c580_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4595_e7a146fe43_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(False)
                _roots.operands[-1].append(value_10)
                value_11 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_6, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l4597_10519ea4b6_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l4597_10519ea4b6_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec(state, value_14)
            with _roots.heap.statement_context:
                value_16 = local_t2p_l4596_b1683302f7_3.get()
                _roots.operands[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _roots.operands[-1].append(value_17)
                value_18 = _roots.keep(len(value_17.cells))
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = value_20 == 0.0
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = _Cell("t2p: direct animation setter needs its original missing-argument protocol")
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_22)
                        _roots.operands[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
                else:
                    pass
            try:
                value_24 = local_t2p_l4596_b1683302f7_3.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                value_26 = 0.0
                if math.isnan(value_26):
                    value_26 = 0
                elif math.isinf(value_26):
                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                else:
                    value_26 = int(value_26)
                value_27 = int(value_26) & ((1 << 64) - 1)
                if value_27 < 0 or value_27 >= len(value_25.cells):
                    raise PortableFault(1, None)
                value_28 = value_25.cells[value_27].get()
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                local_t2p_l4598_3e2bef91c6_29 = _roots.bind(_Cell(value_29))
            finally:
                _roots.heap.poll()
            try:
                value_31 = local_t2p_l4598_3e2bef91c6_29.get()
                value_32 = _storage._read_tag_37f69ecb266d05(value_31, None)
                value_33 = value_32 == 1
                value_34 = value_33
                if not value_33:
                    value_35 = local_t2p_l4598_3e2bef91c6_29.get()
                    value_36 = _storage._read_tag_37f69ecb266d05(value_35, None)
                    value_37 = value_36 == 0
                    value_34 = value_37
                local_t2p_l4599_259fbcd8ac_37 = value_34
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_39 = local_t2p_l4594_470c0bff0c_1.get()
                value_40 = value_39 == "startTime"
                if value_40:
                    with _roots.heap.statement_context:
                        value_41 = local_t2p_l4599_259fbcd8ac_37
                        if value_41:
                            value_42 = 0.0
                        else:
                            value_43 = local_t2p_l4598_3e2bef91c6_29.get()
                            _roots.operands[-1].append(value_43)
                            value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = local_t2p_l4594_470c0bff0c_1.get()
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9(state, value_45, value_47)
                            if 1000.0 == 0.0:
                                value_49 = float('nan') if value_48 == 0.0 or math.isnan(value_48) else math.copysign(float('inf'), value_48 * math.copysign(1.0, 1000.0))
                            else:
                                value_49 = value_48 / 1000.0
                            value_42 = value_49
                        local_t2p_l4600_a1d067b384_49 = value_42
                    with _roots.heap.statement_context:
                        value_51 = local_t2p_l4597_10519ea4b6_11.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_52)
                        local_t2p_l4601_6bf95b8773_53 = value_53
                    with _roots.heap.statement_context:
                        value_55 = local_t2p_l4601_6bf95b8773_53
                        if value_55:
                            value_57 = local_t2p_l4597_10519ea4b6_11.get()
                            _roots.operands[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _roots.operands[-1].append(value_58)
                            value_59 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1(state, value_58)
                            value_56 = value_59
                        else:
                            value_56 = 0.0
                        local_t2p_l4602_29f46db191_59 = value_56
                    with _roots.heap.statement_context:
                        value_61 = local_t2p_l4599_259fbcd8ac_37
                        value_62 = _roots.keep(not (value_61))
                        value_63 = value_62
                        if value_62:
                            value_64 = local_t2p_l4593_aa3f82c580_0.get()
                            _roots.operands[-1].append(value_64)
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            _roots.operands[-1].append(value_65)
                            value_66 = (value_65._fields[4].get() if value_65._addressed & (1 << 4) else value_65._fields[4])
                            value_67 = _roots.keep(not (value_66))
                            value_63 = value_67
                        if value_63:
                            with _roots.heap.statement_context:
                                value_68 = _Cell("t2p: setting animation time requires an active document timeline")
                                _roots.operands[-1].append(value_68)
                                value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_68)
                                _roots.operands[-1].append(value_69)
                                _roots.operands[0].append(value_69)
                                return value_69
                        else:
                            pass
                    try:
                        value_70 = local_t2p_l4600_a1d067b384_49
                        value_71 = local_t2p_l4593_aa3f82c580_0.get()
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71.get()
                        value_73 = (value_72._fields[3].get() if value_72._addressed & (1 << 3) else value_72._fields[3])
                        if 1000000.0 == 0.0:
                            value_74 = float('nan') if value_73 == 0.0 or math.isnan(value_73) else math.copysign(float('inf'), value_73 * math.copysign(1.0, 1000000.0))
                        else:
                            value_74 = value_73 / 1000000.0
                        value_75 = value_70 - value_74
                        local_t2p_l4603_0d4f88d3e9_75 = value_75
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_77 = local_t2p_l4599_259fbcd8ac_37
                        value_78 = _roots.keep(not (value_77))
                        value_79 = value_78
                        if value_78:
                            value_80 = local_t2p_l4603_0d4f88d3e9_75
                            value_81 = value_80 < 0.0
                            if value_81:
                                value_83 = local_t2p_l4603_0d4f88d3e9_75
                                value_84 = _roots.keep(-(value_83))
                                value_82 = value_84
                            else:
                                value_85 = local_t2p_l4603_0d4f88d3e9_75
                                value_82 = value_85
                            if 2251799813685248.0 == 0.0:
                                value_86 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 2251799813685248.0))
                            else:
                                value_86 = 1.0 / 2251799813685248.0
                            value_87 = value_82 <= value_86
                            value_79 = value_87
                        if value_79:
                            try:
                                value_88 = local_t2p_l4593_aa3f82c580_0.get()
                                if value_88 is None:
                                    raise PortableFault(1, None)
                                value_89 = value_88.get()
                                value_90 = (value_89._fields[3].get() if value_89._addressed & (1 << 3) else value_89._fields[3])
                                if 1000000.0 == 0.0:
                                    value_91 = float('nan') if value_90 == 0.0 or math.isnan(value_90) else math.copysign(float('inf'), value_90 * math.copysign(1.0, 1000000.0))
                                else:
                                    value_91 = value_90 / 1000000.0
                                local_t2p_l4600_a1d067b384_49 = value_91
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    try:
                        value_92 = None
                        try:
                            value_94 = local_t2p_l4597_10519ea4b6_11.get()
                            if value_94 is None:
                                raise PortableFault(1, None)
                            value_95 = value_94.get()
                            value_93 = value_95
                        except PortableFault as value_96:
                            value_92 = value_96
                            value_93 = None
                        value_97 = local_t2p_l4599_259fbcd8ac_37
                        value_98 = not (value_97)
                        if value_92 is not None:
                            raise value_92
                        value_93._cell(8).value = value_98
                    finally:
                        _roots.heap.poll()
                    try:
                        value_99 = None
                        try:
                            value_101 = local_t2p_l4597_10519ea4b6_11.get()
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101.get()
                            value_100 = value_102
                        except PortableFault as value_103:
                            value_99 = value_103
                            value_100 = None
                        value_104 = local_t2p_l4600_a1d067b384_49
                        if value_99 is not None:
                            raise value_99
                        value_100._cell(7).value = value_104
                    finally:
                        _roots.heap.poll()
                    try:
                        value_105 = None
                        try:
                            value_107 = local_t2p_l4597_10519ea4b6_11.get()
                            if value_107 is None:
                                raise PortableFault(1, None)
                            value_108 = value_107.get()
                            value_106 = value_108
                        except PortableFault as value_109:
                            value_105 = value_109
                            value_106 = None
                        value_110 = local_t2p_l4599_259fbcd8ac_37
                        value_111 = value_110
                        if value_110:
                            value_112 = local_t2p_l4601_6bf95b8773_53
                            value_111 = value_112
                        if value_105 is not None:
                            raise value_105
                        value_106._cell(10).value = value_111
                    finally:
                        _roots.heap.poll()
                    try:
                        value_113 = None
                        try:
                            value_115 = local_t2p_l4597_10519ea4b6_11.get()
                            if value_115 is None:
                                raise PortableFault(1, None)
                            value_116 = value_115.get()
                            value_114 = value_116
                        except PortableFault as value_117:
                            value_113 = value_117
                            value_114 = None
                        value_118 = local_t2p_l4602_29f46db191_59
                        if value_113 is not None:
                            raise value_113
                        value_114._cell(9).value = value_118
                    finally:
                        _roots.heap.poll()
                    try:
                        value_119 = None
                        try:
                            value_121 = local_t2p_l4597_10519ea4b6_11.get()
                            if value_121 is None:
                                raise PortableFault(1, None)
                            value_122 = value_121.get()
                            value_120 = value_122
                        except PortableFault as value_123:
                            value_119 = value_123
                            value_120 = None
                        value_124 = local_t2p_l4599_259fbcd8ac_37
                        value_125 = value_124
                        if value_124:
                            value_126 = local_t2p_l4601_6bf95b8773_53
                            value_125 = value_126
                        if value_119 is not None:
                            raise value_119
                        value_120._cell(11).value = value_125
                    finally:
                        _roots.heap.poll()
                    try:
                        value_127 = None
                        try:
                            value_129 = local_t2p_l4597_10519ea4b6_11.get()
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129.get()
                            value_128 = value_130
                        except PortableFault as value_131:
                            value_127 = value_131
                            value_128 = None
                        if value_127 is not None:
                            raise value_127
                        value_128._cell(12).value = 0.0
                    finally:
                        _roots.heap.poll()
                    try:
                        value_132 = None
                        try:
                            value_134 = local_t2p_l4597_10519ea4b6_11.get()
                            if value_134 is None:
                                raise PortableFault(1, None)
                            value_135 = value_134.get()
                            value_133 = value_135
                        except PortableFault as value_136:
                            value_132 = value_136
                            value_133 = None
                        value_137 = local_t2p_l4597_10519ea4b6_11.get()
                        if value_137 is None:
                            raise PortableFault(1, None)
                        value_138 = value_137.get()
                        value_139 = (value_138._fields[8].get() if value_138._addressed & (1 << 8) else value_138._fields[8])
                        value_140 = not (value_139)
                        value_141 = value_140
                        if value_140:
                            value_142 = local_t2p_l4597_10519ea4b6_11.get()
                            if value_142 is None:
                                raise PortableFault(1, None)
                            value_143 = value_142.get()
                            value_144 = (value_143._fields[10].get() if value_143._addressed & (1 << 10) else value_143._fields[10])
                            value_145 = not (value_144)
                            value_141 = value_145
                        if value_132 is not None:
                            raise value_132
                        value_133._cell(13).value = value_141
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_146 = local_t2p_l4597_10519ea4b6_11.get()
                        _roots.operands[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _roots.operands[-1].append(value_147)
                        value_148 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576(state, value_147)
                else:
                    with _roots.heap.statement_context:
                        value_149 = local_t2p_l4599_259fbcd8ac_37
                        if value_149:
                            with _roots.heap.statement_context:
                                value_150 = _Cell("t2p: unresolved currentTime assignment requires its original timing protocol")
                                _roots.operands[-1].append(value_150)
                                value_151 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_150)
                                _roots.operands[-1].append(value_151)
                                _roots.operands[0].append(value_151)
                                return value_151
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_152 = local_t2p_l4598_3e2bef91c6_29.get()
                        _roots.operands[-1].append(value_152)
                        value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                        _roots.operands[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _roots.operands[-1].append(value_154)
                        value_155 = local_t2p_l4594_470c0bff0c_1.get()
                        value_156 = _Cell(value_155)
                        _roots.operands[-1].append(value_156)
                        value_157 = fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9(state, value_154, value_156)
                        if 1000.0 == 0.0:
                            value_158 = float('nan') if value_157 == 0.0 or math.isnan(value_157) else math.copysign(float('inf'), value_157 * math.copysign(1.0, 1000.0))
                        else:
                            value_158 = value_157 / 1000.0
                        local_t2p_l4604_eeb05fc779_158 = value_158
                    with _roots.heap.statement_context:
                        value_160 = local_t2p_l4597_10519ea4b6_11.get()
                        _roots.operands[-1].append(value_160)
                        if value_160 is None:
                            raise PortableFault(1, None)
                        value_161 = value_160.get()
                        _roots.operands[-1].append(value_161)
                        value_162 = (value_161._fields[8].get() if value_161._addressed & (1 << 8) else value_161._fields[8])
                        value_163 = value_162
                        if value_162:
                            value_164 = local_t2p_l4597_10519ea4b6_11.get()
                            _roots.operands[-1].append(value_164)
                            if value_164 is None:
                                raise PortableFault(1, None)
                            value_165 = value_164.get()
                            _roots.operands[-1].append(value_165)
                            value_166 = (value_165._fields[11].get() if value_165._addressed & (1 << 11) else value_165._fields[11])
                            value_167 = _roots.keep(not (value_166))
                            value_163 = value_167
                        value_168 = value_163
                        if value_163:
                            value_169 = local_t2p_l4593_aa3f82c580_0.get()
                            _roots.operands[-1].append(value_169)
                            if value_169 is None:
                                raise PortableFault(1, None)
                            value_170 = value_169.get()
                            _roots.operands[-1].append(value_170)
                            value_171 = (value_170._fields[4].get() if value_170._addressed & (1 << 4) else value_170._fields[4])
                            value_168 = value_171
                        if value_168:
                            try:
                                value_172 = None
                                try:
                                    value_174 = local_t2p_l4597_10519ea4b6_11.get()
                                    if value_174 is None:
                                        raise PortableFault(1, None)
                                    value_175 = value_174.get()
                                    value_173 = value_175
                                except PortableFault as value_176:
                                    value_172 = value_176
                                    value_173 = None
                                value_177 = local_t2p_l4593_aa3f82c580_0.get()
                                if value_177 is None:
                                    raise PortableFault(1, None)
                                value_178 = value_177.get()
                                value_179 = (value_178._fields[3].get() if value_178._addressed & (1 << 3) else value_178._fields[3])
                                if 1000000.0 == 0.0:
                                    value_180 = float('nan') if value_179 == 0.0 or math.isnan(value_179) else math.copysign(float('inf'), value_179 * math.copysign(1.0, 1000000.0))
                                else:
                                    value_180 = value_179 / 1000000.0
                                value_181 = local_t2p_l4604_eeb05fc779_158
                                value_182 = value_180 - value_181
                                if value_172 is not None:
                                    raise value_172
                                value_173._cell(7).value = value_182
                            finally:
                                _roots.heap.poll()
                            try:
                                value_183 = None
                                try:
                                    value_185 = local_t2p_l4597_10519ea4b6_11.get()
                                    if value_185 is None:
                                        raise PortableFault(1, None)
                                    value_186 = value_185.get()
                                    value_184 = value_186
                                except PortableFault as value_187:
                                    value_183 = value_187
                                    value_184 = None
                                if value_183 is not None:
                                    raise value_183
                                value_184._cell(10).value = False
                            finally:
                                _roots.heap.poll()
                        else:
                            try:
                                value_188 = None
                                try:
                                    value_190 = local_t2p_l4597_10519ea4b6_11.get()
                                    if value_190 is None:
                                        raise PortableFault(1, None)
                                    value_191 = value_190.get()
                                    value_189 = value_191
                                except PortableFault as value_192:
                                    value_188 = value_192
                                    value_189 = None
                                value_193 = local_t2p_l4604_eeb05fc779_158
                                if value_188 is not None:
                                    raise value_188
                                value_189._cell(9).value = value_193
                            finally:
                                _roots.heap.poll()
                            try:
                                value_194 = None
                                try:
                                    value_196 = local_t2p_l4597_10519ea4b6_11.get()
                                    if value_196 is None:
                                        raise PortableFault(1, None)
                                    value_197 = value_196.get()
                                    value_195 = value_197
                                except PortableFault as value_198:
                                    value_194 = value_198
                                    value_195 = None
                                if value_194 is not None:
                                    raise value_194
                                value_195._cell(10).value = True
                            finally:
                                _roots.heap.poll()
                    try:
                        value_199 = None
                        try:
                            value_201 = local_t2p_l4597_10519ea4b6_11.get()
                            if value_201 is None:
                                raise PortableFault(1, None)
                            value_202 = value_201.get()
                            value_200 = value_202
                        except PortableFault as value_203:
                            value_199 = value_203
                            value_200 = None
                        if value_199 is not None:
                            raise value_199
                        value_200._cell(13).value = False
                    finally:
                        _roots.heap.poll()
            with _roots.heap.statement_context:
                value_204 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_204)
                _roots.operands[0].append(value_204)
                return value_204
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640(state, local_t2p_l4605_4c25f472ba_0, local_t2p_l4606_f98f60951d_1, local_t2p_l4607_92fd681b0f_2, local_t2p_l4608_a934ad9554_3):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640, unit_1724ceb56ad6, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640 = True
    with state._heap.frame(state, (local_t2p_l4605_4c25f472ba_0, local_t2p_l4606_f98f60951d_1, local_t2p_l4607_92fd681b0f_2, local_t2p_l4608_a934ad9554_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4605_4c25f472ba_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4607_92fd681b0f_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(False)
                _roots.operands[-1].append(value_10)
                value_11 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_6, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l4609_b3f8ebca38_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l4609_b3f8ebca38_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec(state, value_14)
            with _roots.heap.statement_context:
                value_16 = local_t2p_l4609_b3f8ebca38_11.get()
                _roots.operands[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _roots.operands[-1].append(value_17)
                value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                if value_18:
                    with _roots.heap.statement_context:
                        value_19 = _Cell("t2p: scripted CSS animation playback control requires its association protocol")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_19)
                        _roots.operands[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l4606_f98f60951d_1.get()
                value_22 = value_21 == "cancel"
                if value_22:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l4609_b3f8ebca38_11.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925(state, value_24)
                    with _roots.heap.statement_context:
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_26)
                        _roots.operands[0].append(value_26)
                        return value_26
                else:
                    pass
            with _roots.heap.statement_context:
                value_27 = local_t2p_l4606_f98f60951d_1.get()
                value_28 = value_27 == "pause"
                if value_28:
                    with _roots.heap.statement_context:
                        value_29 = local_t2p_l4609_b3f8ebca38_11.get()
                        _roots.operands[-1].append(value_29)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = (value_30._fields[11].get() if value_30._addressed & (1 << 11) else value_30._fields[11])
                        value_32 = value_31
                        if value_31:
                            value_33 = local_t2p_l4609_b3f8ebca38_11.get()
                            _roots.operands[-1].append(value_33)
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = (value_34._fields[12].get() if value_34._addressed & (1 << 12) else value_34._fields[12])
                            value_36 = value_35 == 0.0
                            value_32 = value_36
                        if value_32:
                            with _roots.heap.statement_context:
                                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_37)
                                _roots.operands[0].append(value_37)
                                return value_37
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_38 = local_t2p_l4609_b3f8ebca38_11.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_39)
                        value_41 = _roots.keep(not (value_40))
                        if value_41:
                            try:
                                value_42 = None
                                try:
                                    value_44 = local_t2p_l4609_b3f8ebca38_11.get()
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    value_43 = value_45
                                except PortableFault as value_46:
                                    value_42 = value_46
                                    value_43 = None
                                if value_42 is not None:
                                    raise value_42
                                value_43._cell(9).value = 0.0
                            finally:
                                _roots.heap.poll()
                            try:
                                value_47 = None
                                try:
                                    value_49 = local_t2p_l4609_b3f8ebca38_11.get()
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    value_48 = value_50
                                except PortableFault as value_51:
                                    value_47 = value_51
                                    value_48 = None
                                if value_47 is not None:
                                    raise value_47
                                value_48._cell(10).value = True
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_52 = local_t2p_l4609_b3f8ebca38_11.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(2.0)
                        _roots.operands[-1].append(value_54)
                        value_55 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_44d815a9ef(state, value_53, value_54)
                else:
                    with _roots.heap.statement_context:
                        value_56 = local_t2p_l4609_b3f8ebca38_11.get()
                        _roots.operands[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = (value_57._fields[8].get() if value_57._addressed & (1 << 8) else value_57._fields[8])
                        value_59 = value_58
                        if value_58:
                            value_60 = local_t2p_l4609_b3f8ebca38_11.get()
                            _roots.operands[-1].append(value_60)
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            _roots.operands[-1].append(value_61)
                            value_62 = (value_61._fields[11].get() if value_61._addressed & (1 << 11) else value_61._fields[11])
                            value_63 = _roots.keep(not (value_62))
                            value_59 = value_63
                        value_64 = value_59
                        if value_59:
                            value_65 = local_t2p_l4609_b3f8ebca38_11.get()
                            _roots.operands[-1].append(value_65)
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            _roots.operands[-1].append(value_66)
                            value_67 = (value_66._fields[12].get() if value_66._addressed & (1 << 12) else value_66._fields[12])
                            value_68 = value_67 == 0.0
                            value_64 = value_68
                        if value_64:
                            with _roots.heap.statement_context:
                                value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_69)
                                _roots.operands[0].append(value_69)
                                return value_69
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_70 = local_t2p_l4609_b3f8ebca38_11.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_71)
                        value_73 = _roots.keep(not (value_72))
                        if value_73:
                            try:
                                value_74 = None
                                try:
                                    value_76 = local_t2p_l4609_b3f8ebca38_11.get()
                                    if value_76 is None:
                                        raise PortableFault(1, None)
                                    value_77 = value_76.get()
                                    value_75 = value_77
                                except PortableFault as value_78:
                                    value_74 = value_78
                                    value_75 = None
                                if value_74 is not None:
                                    raise value_74
                                value_75._cell(9).value = 0.0
                            finally:
                                _roots.heap.poll()
                            try:
                                value_79 = None
                                try:
                                    value_81 = local_t2p_l4609_b3f8ebca38_11.get()
                                    if value_81 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.get()
                                    value_80 = value_82
                                except PortableFault as value_83:
                                    value_79 = value_83
                                    value_80 = None
                                if value_79 is not None:
                                    raise value_79
                                value_80._cell(10).value = True
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    try:
                        value_84 = None
                        try:
                            value_86 = local_t2p_l4609_b3f8ebca38_11.get()
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86.get()
                            value_85 = value_87
                        except PortableFault as value_88:
                            value_84 = value_88
                            value_85 = None
                        if value_84 is not None:
                            raise value_84
                        value_85._cell(11).value = False
                    finally:
                        _roots.heap.poll()
                    try:
                        value_89 = None
                        try:
                            value_91 = local_t2p_l4609_b3f8ebca38_11.get()
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91.get()
                            value_90 = value_92
                        except PortableFault as value_93:
                            value_89 = value_93
                            value_90 = None
                        if value_89 is not None:
                            raise value_89
                        value_90._cell(13).value = False
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_94 = local_t2p_l4609_b3f8ebca38_11.get()
                        _roots.operands[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        value_96 = _Cell(1.0)
                        _roots.operands[-1].append(value_96)
                        value_97 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_44d815a9ef(state, value_95, value_96)
            with _roots.heap.statement_context:
                value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_98)
                _roots.operands[0].append(value_98)
                return value_98
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39(state, local_t2p_l4610_3d3381b811_0, local_t2p_l4611_036d9dce60_1, local_t2p_l4612_d9919790f0_2):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39, unit_1724ceb56ad6, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39 = True
    with state._heap.frame(state, (local_t2p_l4610_3d3381b811_0, local_t2p_l4611_036d9dce60_1, local_t2p_l4612_d9919790f0_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4610_3d3381b811_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4611_036d9dce60_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(False)
                _roots.operands[-1].append(value_9)
                value_10 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_5, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l4613_84994d9651_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l4613_84994d9651_10.get()
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                value_15 = _roots.keep(not (value_14))
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_16)
                        _roots.operands[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l4613_84994d9651_10.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14(state, local_t2p_l4614_7c32e4cda6_0, local_t2p_l4615_6a4951bd6d_1, local_t2p_l4616_e4a51e279d_2, local_t2p_l4617_cb2ec1ab44_3):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14, unit_1724ceb56ad6, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14 = True
    with state._heap.frame(state, (local_t2p_l4614_7c32e4cda6_0, local_t2p_l4615_6a4951bd6d_1, local_t2p_l4616_e4a51e279d_2, local_t2p_l4617_cb2ec1ab44_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4615_6a4951bd6d_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4614_7c32e4cda6_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l4616_e4a51e279d_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(True)
                _roots.operands[-1].append(value_12)
                value_13 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_8, value_11, value_12)
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_6, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8(state, local_t2p_l4618_0a6ab0e3f9_0, local_t2p_l4619_8bab494d31_1, local_t2p_l4620_aa81388377_2):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8, unit_1724ceb56ad6, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8 = True
    with state._heap.frame(state, (local_t2p_l4618_0a6ab0e3f9_0, local_t2p_l4619_8bab494d31_1, local_t2p_l4620_aa81388377_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4618_0a6ab0e3f9_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4619_8bab494d31_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_5, value_8, value_9)
                _roots.operands[-1].append(value_10)
            with _roots.heap.statement_context:
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c(state, local_t2p_l4621_635244bf76_0, local_t2p_l4622_9ebf54d5a0_1, local_t2p_l4623_f46311b6fe_2):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c, unit_1724ceb56ad6, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c = True
    with state._heap.frame(state, (local_t2p_l4621_635244bf76_0, local_t2p_l4622_9ebf54d5a0_1, local_t2p_l4623_f46311b6fe_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4621_635244bf76_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4622_9ebf54d5a0_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_5, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l4624_812a6ef755_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_12)
                local_t2p_l4625_59e45e657b_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l4625_59e45e657b_12.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("delay")
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l4624_812a6ef755_10.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = (value_21._fields[2].get() if value_21._addressed & (1 << 2) else value_21._fields[2])
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_16, value_17, value_25)
            with _roots.heap.statement_context:
                value_27 = local_t2p_l4625_59e45e657b_12.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell("endDelay")
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(0.0)
                _roots.operands[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_29, value_30, value_33)
            with _roots.heap.statement_context:
                value_35 = local_t2p_l4625_59e45e657b_12.get()
                _roots.operands[-1].append(value_35)
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell("fill")
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l4624_812a6ef755_10.get()
                _roots.operands[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _roots.operands[-1].append(value_40)
                value_41 = (value_40._fields[4].get() if value_40._addressed & (1 << 4) else value_40._fields[4])
                _roots.operands[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _roots.operands[-1].append(value_42)
                value_43 = (value_42._fields[5].get() if value_42._addressed & (1 << 5) else value_42._fields[5])
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_37, value_38, value_46)
            with _roots.heap.statement_context:
                value_48 = local_t2p_l4625_59e45e657b_12.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell("iterationStart")
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(0.0)
                _roots.operands[-1].append(value_52)
                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_52)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_50, value_51, value_54)
            with _roots.heap.statement_context:
                value_56 = local_t2p_l4625_59e45e657b_12.get()
                _roots.operands[-1].append(value_56)
                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell("iterations")
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l4624_812a6ef755_10.get()
                _roots.operands[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _roots.operands[-1].append(value_61)
                value_62 = (value_61._fields[4].get() if value_61._addressed & (1 << 4) else value_61._fields[4])
                _roots.operands[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _roots.operands[-1].append(value_63)
                value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_65)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_58, value_59, value_67)
            with _roots.heap.statement_context:
                value_69 = local_t2p_l4625_59e45e657b_12.get()
                _roots.operands[-1].append(value_69)
                value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell("duration")
                _roots.operands[-1].append(value_72)
                value_73 = local_t2p_l4624_812a6ef755_10.get()
                _roots.operands[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _roots.operands[-1].append(value_74)
                value_75 = (value_74._fields[4].get() if value_74._addressed & (1 << 4) else value_74._fields[4])
                _roots.operands[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _roots.operands[-1].append(value_76)
                value_77 = (value_76._fields[1].get() if value_76._addressed & (1 << 1) else value_76._fields[1])
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_78)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_71, value_72, value_80)
            with _roots.heap.statement_context:
                value_82 = local_t2p_l4625_59e45e657b_12.get()
                _roots.operands[-1].append(value_82)
                value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                _roots.operands[-1].append(value_83)
                value_84 = _Cell(value_83)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell("direction")
                _roots.operands[-1].append(value_85)
                value_86 = local_t2p_l4624_812a6ef755_10.get()
                _roots.operands[-1].append(value_86)
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86.get()
                _roots.operands[-1].append(value_87)
                value_88 = (value_87._fields[4].get() if value_87._addressed & (1 << 4) else value_87._fields[4])
                _roots.operands[-1].append(value_88)
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88.get()
                _roots.operands[-1].append(value_89)
                value_90 = (value_89._fields[4].get() if value_89._addressed & (1 << 4) else value_89._fields[4])
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_91)
                _roots.operands[-1].append(value_92)
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_84, value_85, value_93)
            with _roots.heap.statement_context:
                value_95 = local_t2p_l4625_59e45e657b_12.get()
                _roots.operands[-1].append(value_95)
                value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                value_98 = _Cell("easing")
                _roots.operands[-1].append(value_98)
                value_99 = _Cell("linear")
                _roots.operands[-1].append(value_99)
                value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_99)
                _roots.operands[-1].append(value_100)
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_97, value_98, value_101)
            try:
                value_103 = local_t2p_l4625_59e45e657b_12.get()
                value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                _roots.operands[0].append(value_104)
                return value_104
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4(state, local_t2p_l4626_2e9b824621_0, local_t2p_l4627_0d9729eec9_1, local_t2p_l4628_7964f47b48_2, local_t2p_l4629_e2fdf7b3a4_3):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4, unit_1724ceb56ad6, unit_557cc4ea44b0, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4 = True
    with state._heap.frame(state, (local_t2p_l4626_2e9b824621_0, local_t2p_l4627_0d9729eec9_1, local_t2p_l4628_7964f47b48_2, local_t2p_l4629_e2fdf7b3a4_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4626_2e9b824621_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[5].get() if value_6._addressed & (1 << 5) else value_6._fields[5])
                value_8 = _roots.keep(not (value_7))
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = _Cell("t2p: document animation owner is retired")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_9)
                        _roots.operands[-1].append(value_10)
                        _roots.operands[0].append(value_10)
                        return value_10
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l4627_0d9729eec9_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l4628_7964f47b48_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("Element")
                _roots.operands[-1].append(value_16)
                value_17 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_12, value_15, value_16)
                local_t2p_l4630_c02e3b214b_17 = value_17
            try:
                local_t2p_l4631_34048a956d_18 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_20 = local_t2p_l4629_e2fdf7b3a4_3.get()
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = _roots.keep(len(value_21.cells))
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_24 != 0.0
                value_26 = value_25
                if value_25:
                    value_27 = local_t2p_l4629_e2fdf7b3a4_3.get()
                    _roots.operands[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _roots.keep(0.0)
                    if math.isnan(value_29):
                        value_29 = 0
                    elif math.isinf(value_29):
                        value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                    else:
                        value_29 = int(value_29)
                    value_30 = int(value_29) & ((1 << 64) - 1)
                    if value_30 < 0 or value_30 >= len(value_28.cells):
                        raise PortableFault(1, None)
                    value_31 = value_28.cells[value_30].get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._read_tag_37f69ecb266d05(value_31, _roots.operands[-1])
                    value_33 = value_32 != 1
                    value_26 = value_33
                value_34 = value_26
                if value_26:
                    value_35 = local_t2p_l4629_e2fdf7b3a4_3.get()
                    _roots.operands[-1].append(value_35)
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    _roots.operands[-1].append(value_36)
                    value_37 = _roots.keep(0.0)
                    if math.isnan(value_37):
                        value_37 = 0
                    elif math.isinf(value_37):
                        value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                    else:
                        value_37 = int(value_37)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    if value_38 < 0 or value_38 >= len(value_36.cells):
                        raise PortableFault(1, None)
                    value_39 = value_36.cells[value_38].get()
                    _roots.operands[-1].append(value_39)
                    value_40 = _storage._read_tag_37f69ecb266d05(value_39, _roots.operands[-1])
                    value_41 = value_40 != 0
                    value_34 = value_41
                if value_34:
                    with _roots.heap.statement_context:
                        value_42 = local_t2p_l4629_e2fdf7b3a4_3.get()
                        _roots.operands[-1].append(value_42)
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        _roots.operands[-1].append(value_43)
                        value_44 = _roots.keep(0.0)
                        if math.isnan(value_44):
                            value_44 = 0
                        elif math.isinf(value_44):
                            value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                        else:
                            value_44 = int(value_44)
                        value_45 = int(value_44) & ((1 << 64) - 1)
                        if value_45 < 0 or value_45 >= len(value_43.cells):
                            raise PortableFault(1, None)
                        value_46 = value_43.cells[value_45].get()
                        _roots.operands[-1].append(value_46)
                        value_47 = _storage._read_tag_37f69ecb266d05(value_46, _roots.operands[-1])
                        value_48 = value_47 != 6
                        if value_48:
                            with _roots.heap.statement_context:
                                value_49 = _Cell("Failed to execute 'getAnimations' on 'Element': The provided value is not of type 'GetAnimationsOptions'.")
                                _roots.operands[-1].append(value_49)
                                value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_49)
                                _roots.operands[-1].append(value_50)
                                _roots.operands[0].append(value_50)
                                return value_50
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_51 = local_t2p_l4629_e2fdf7b3a4_3.get()
                        _roots.operands[-1].append(value_51)
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _roots.keep(0.0)
                        if math.isnan(value_53):
                            value_53 = 0
                        elif math.isinf(value_53):
                            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                        else:
                            value_53 = int(value_53)
                        value_54 = int(value_53) & ((1 << 64) - 1)
                        if value_54 < 0 or value_54 >= len(value_52.cells):
                            raise PortableFault(1, None)
                        value_55 = value_52.cells[value_54].get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell("subtree")
                        _roots.operands[-1].append(value_58)
                        value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_57, value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_60)
                        local_t2p_l4631_34048a956d_18 = value_61
                else:
                    pass
            with _roots.heap.statement_context:
                value_62 = local_t2p_l4626_2e9b824621_0.get()
                _roots.operands[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _roots.operands[-1].append(value_63)
                value_64 = (value_63._fields[10].get() if value_63._addressed & (1 << 10) else value_63._fields[10])
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l4630_c02e3b214b_17
                value_66 = local_t2p_l4631_34048a956d_18
                if value_64 is None:
                    raise PortableFault(1, None)
                value_67 = value_64.invoke(value_65, value_66)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_68 = _Vector([], 0)
                        local_t2p_l4632_9cc0ac89df_68 = _roots.bind(_Cell(value_68))
                    finally:
                        _roots.heap.poll()
                    value_70 = _roots.keep(local_t2p_l4632_9cc0ac89df_68)
                    value_71 = _roots.keep(value_70)
                local_t2p_l4633_d25f3fce18_71 = _roots.bind(_Cell(value_71))
            with _roots.heap.statement_context:
                value_73 = local_t2p_l4626_2e9b824621_0.get()
                _roots.operands[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _roots.operands[-1].append(value_74)
                value_75 = (value_74._fields[11].get() if value_74._addressed & (1 << 11) else value_74._fields[11])
                _roots.operands[-1].append(value_75)
                value_76 = local_t2p_l4630_c02e3b214b_17
                value_77 = local_t2p_l4631_34048a956d_18
                if value_75 is None:
                    raise PortableFault(1, None)
                value_78 = value_75.invoke(value_76, value_77)
                _roots.operands[-1].append(value_78)
                local_t2p_l4634_eed80f1ca1_78 = _roots.bind(_Cell(value_78))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4635_0931bbab39_79 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_81 = local_t2p_l4635_0931bbab39_79
                            value_82 = local_t2p_l4634_eed80f1ca1_78.get()
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            value_84 = len(value_83.cells)
                            value_85 = int(value_84) & ((1 << 64) - 1)
                            value_86 = float(value_85)
                            value_87 = value_81 < value_86
                            value_88 = value_87
                        finally:
                            _roots.heap.poll()
                        if not value_88:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_89 = local_t2p_l4634_eed80f1ca1_78.get()
                                    if value_89 is None:
                                        raise PortableFault(1, None)
                                    value_90 = value_89.get()
                                    value_91 = local_t2p_l4635_0931bbab39_79
                                    value_92 = value_91
                                    if math.isnan(value_92):
                                        value_92 = 0
                                    elif math.isinf(value_92):
                                        value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                    else:
                                        value_92 = int(value_92)
                                    value_93 = int(value_92) & ((1 << 64) - 1)
                                    if value_93 < 0 or value_93 >= len(value_90.cells):
                                        raise PortableFault(1, None)
                                    value_94 = value_90.cells[value_93].get()
                                    local_t2p_l4636_50f65a2db1_94 = _roots.bind(_Cell(value_94))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_96 = local_t2p_l4636_50f65a2db1_94.get()
                                    _roots.operands[-1].append(value_96)
                                    if value_96 is None:
                                        raise PortableFault(1, None)
                                    value_97 = value_96.get()
                                    _roots.operands[-1].append(value_97)
                                    value_98 = (value_97._fields[13].get() if value_97._addressed & (1 << 13) else value_97._fields[13])
                                    value_99 = value_98
                                    if not value_98:
                                        value_100 = local_t2p_l4636_50f65a2db1_94.get()
                                        _roots.operands[-1].append(value_100)
                                        if value_100 is None:
                                            raise PortableFault(1, None)
                                        value_101 = value_100.get()
                                        _roots.operands[-1].append(value_101)
                                        value_102 = (value_101._fields[6].get() if value_101._addressed & (1 << 6) else value_101._fields[6])
                                        value_99 = value_102
                                    if value_99:
                                        def value_103():
                                            nonlocal local_t2p_l4630_c02e3b214b_17, local_t2p_l4631_34048a956d_18, local_t2p_l4635_0931bbab39_79
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_103()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_104 = local_t2p_l4631_34048a956d_18
                                    if value_104:
                                        value_106 = local_t2p_l4626_2e9b824621_0.get()
                                        _roots.operands[-1].append(value_106)
                                        value_107 = _Cell(value_106)
                                        _roots.operands[-1].append(value_107)
                                        value_108 = local_t2p_l4636_50f65a2db1_94.get()
                                        _roots.operands[-1].append(value_108)
                                        if value_108 is None:
                                            raise PortableFault(1, None)
                                        value_109 = value_108.get()
                                        _roots.operands[-1].append(value_109)
                                        value_110 = (value_109._fields[3].get() if value_109._addressed & (1 << 3) else value_109._fields[3])
                                        value_111 = _Cell(value_110)
                                        _roots.operands[-1].append(value_111)
                                        value_112 = local_t2p_l4630_c02e3b214b_17
                                        value_113 = _Cell(value_112)
                                        _roots.operands[-1].append(value_113)
                                        value_114 = fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825(state, value_107, value_111, value_113)
                                        value_105 = value_114
                                    else:
                                        value_115 = local_t2p_l4636_50f65a2db1_94.get()
                                        _roots.operands[-1].append(value_115)
                                        if value_115 is None:
                                            raise PortableFault(1, None)
                                        value_116 = value_115.get()
                                        _roots.operands[-1].append(value_116)
                                        value_117 = (value_116._fields[3].get() if value_116._addressed & (1 << 3) else value_116._fields[3])
                                        value_118 = local_t2p_l4630_c02e3b214b_17
                                        value_119 = value_117 == value_118
                                        value_105 = value_119
                                    if value_105:
                                        def value_120():
                                            nonlocal local_t2p_l4630_c02e3b214b_17, local_t2p_l4631_34048a956d_18, local_t2p_l4635_0931bbab39_79
                                            with _roots.heap.statement_context:
                                                value_121 = local_t2p_l4636_50f65a2db1_94.get()
                                                _roots.operands[-1].append(value_121)
                                                value_122 = _Cell(value_121)
                                                _roots.operands[-1].append(value_122)
                                                value_123 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_122)
                                                value_124 = value_123
                                                if value_123:
                                                    value_125 = local_t2p_l4636_50f65a2db1_94.get()
                                                    _roots.operands[-1].append(value_125)
                                                    value_126 = _Cell(value_125)
                                                    _roots.operands[-1].append(value_126)
                                                    value_127 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_a1ca0f458b(state, value_126)
                                                    value_128 = value_127 < 0.0
                                                    value_124 = value_128
                                                if value_124:
                                                    with _roots.heap.statement_context:
                                                        value_129 = _Cell("t2p: out-of-effect animation enumeration needs its native phase profile")
                                                        _roots.operands[-1].append(value_129)
                                                        value_130 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_129)
                                                        _roots.operands[-1].append(value_130)
                                                        raise _Return(value_130)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_131 = local_t2p_l4633_d25f3fce18_71.get()
                                                _roots.operands[-1].append(value_131)
                                                if value_131 is None:
                                                    raise PortableFault(1, None)
                                                value_132 = value_131.get()
                                                _roots.operands[-1].append(value_132)
                                                value_133 = local_t2p_l4636_50f65a2db1_94.get()
                                                _roots.operands[-1].append(value_133)
                                                if value_133 is None:
                                                    raise PortableFault(1, None)
                                                value_134 = value_133.get()
                                                _roots.operands[-1].append(value_134)
                                                value_135 = (value_134._fields[1].get() if value_134._addressed & (1 << 1) else value_134._fields[1])
                                                _roots.operands[-1].append(value_135)
                                                value_136 = _storage._copy_37f69ecb266d05(value_135, False)
                                                _roots.operands[-1].append(value_136)
                                                value_137 = _roots.keep(value_132.capacity)
                                                try:
                                                    value_132.cells.append(_Cell(value_136))
                                                    value_138 = _roots.keep(len(value_132.cells))
                                                    value_132.capacity = value_137 if value_138 <= value_137 else max(value_138, max(1, value_137 * 2))
                                                    if value_132.capacity != value_137:
                                                        value_132.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_120()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_139 = local_t2p_l4635_0931bbab39_79
                                value_140 = value_139 + 1.0
                                local_t2p_l4635_0931bbab39_79 = value_140
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_141 = local_t2p_l4633_d25f3fce18_71.get()
                _roots.operands[-1].append(value_141)
                value_142 = _Cell(value_141)
                _roots.operands[-1].append(value_142)
                value_143 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_142)
                _roots.operands[-1].append(value_143)
                _roots.operands[0].append(value_143)
                return value_143
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
