# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9 = False
def fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1) -> float:
    "Generated function: fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9"
    global _linked_fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l1_135d58562b_1.get()
                value_4 = "Failed to set the '" + value_3
                value_5 = value_4 + "' property on 'Animation': "
                local_t2p_l2_2f5406a576_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("number")
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2_2f5406a576_5
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitiveContext_1252_bf62cd51e2(state, value_8, value_9, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l3_4724bf89c3_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_12)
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
                value_14 = local_t2p_l3_4724bf89c3_12
                value_15 = value_14.tag
                value_16 = value_15 == 6
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l2_2f5406a576_5
                        value_18 = value_17 + "Cannot convert a Symbol value to a number"
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_19)
                        _stmt_stack[-1].append(value_20)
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
                value_21 = local_t2p_l3_4724bf89c3_12
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_22)
                local_t2p_l4_683efe3e44_23 = value_23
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
                value_25 = local_t2p_l4_683efe3e44_23
                value_26 = local_t2p_l4_683efe3e44_23
                value_27 = value_25 != value_26
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l4_683efe3e44_23
                    if 0.0 == 0.0:
                        value_30 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_30 = 1.0 / 0.0
                    value_31 = value_29 == value_30
                    value_28 = value_31
                value_32 = value_28
                if not value_28:
                    value_33 = local_t2p_l4_683efe3e44_23
                    value_34 = -(1.0)
                    if 0.0 == 0.0:
                        value_35 = float('nan') if value_34 == 0.0 or math.isnan(value_34) else math.copysign(float('inf'), value_34 * math.copysign(1.0, 0.0))
                    else:
                        value_35 = value_34 / 0.0
                    value_36 = value_33 == value_35
                    value_32 = value_36
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l2_2f5406a576_5
                        value_38 = value_37 + "The provided double value is non-finite."
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_39)
                        _stmt_stack[-1].append(value_40)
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
                value_41 = local_t2p_l4_683efe3e44_23
                return value_41
            finally:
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

_linked_fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec = False
def fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec(state, local_t2p_l5_b0cb50bf84_0) -> None:
    "Generated function: fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec"
    global _linked_fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec = True
    with state._heap.frame(state, (local_t2p_l5_b0cb50bf84_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("t2p: detached CSS animation control requires its original association protocol")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_5)
                        _stmt_stack[-1].append(value_6)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825 = False
def fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2) -> bool:
    "Generated function: fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825"
    global _linked_fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825 = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l7_cf2c831fd4_1.get()
                local_t2p_l9_48b1474cb7_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_6 = local_t2p_l9_48b1474cb7_4
                        value_7 = value_6 >= 0.0
                        value_8 = value_7
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_8:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_9 = local_t2p_l9_48b1474cb7_4
                            value_10 = local_t2p_l8_73d7c64049_2.get()
                            value_11 = value_9 == value_10
                            if value_11:
                                try:
                                    return True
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
                            value_12 = local_t2p_l6_67104717c4_0.get()
                            _stmt_stack[-1].append(value_12)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                            _stmt_stack[-1].append(value_14)
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                            _stmt_stack[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l9_48b1474cb7_4
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_19, value_21)
                            _stmt_stack[-1].append(value_22)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
                            local_t2p_l9_48b1474cb7_4 = value_24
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
            try:
                return False
            finally:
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

_linked_fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0 = False
def fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0(state, local_t2p_l10_bfb1783f2d_0):
    "Generated function: fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0"
    global _linked_fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0, unit_1724ceb56ad6, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_animation_ts_jsBrowserAni_5a5cda87b0 = True
    with state._heap.frame(state, (local_t2p_l10_bfb1783f2d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l11_3de17e38ad_4 = value_4
                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_4)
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
                value_6 = local_t2p_l10_bfb1783f2d_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                local_t2p_l12_ce5cecb714_8 = value_8
                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_8)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l11_3de17e38ad_4
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                local_t2p_l13_7c5e0b83ce_12 = value_12
                _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l12_ce5cecb714_8
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("Animation")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_15, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l14_1e0578a88a_18 = value_18
                _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_18)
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
                value_20 = local_t2p_l12_ce5cecb714_8
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("Document")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_21, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("timeline")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("get")
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l12_ce5cecb714_8
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l13_7c5e0b83ce_12
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                def value_33(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture1.get()
                        value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                        value_38 = _Cell(value_37)
                        return value_33(value_35, value_38)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e), (state, capture0, capture1,))
                value_39 = _roots.keep(value_33(value_30, value_32))
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_25, value_26, value_27, value_28, value_40)
                _stmt_stack[-1].append(value_41)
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
                value_42 = local_t2p_l12_ce5cecb714_8
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("AnimationTimeline")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_43, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("AnimationTimeline.prototype")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("currentTime")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("get")
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l11_3de17e38ad_4
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13_7c5e0b83ce_12
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _storage._copy_e18b50ad06c684(value_58, True)
                        value_60 = _Cell(value_59)
                        return value_55(value_57, value_60)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7), (state, capture0, capture1,))
                value_61 = _roots.keep(value_55(value_52, value_54))
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_47, value_48, value_49, value_50, value_62)
                _stmt_stack[-1].append(value_63)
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
                        value_64 = [_Cell(item) for item in ("effect", "timeline", "startTime", "currentTime", "pending", "playState", "ready", "finished", "playbackRate", "id", "replaceState",)]
                        value_65 = _Vector(value_64, 11)
                        local_t2p_l15_c11a0aeb31_65 = _roots.bind(_Cell(value_65))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = _roots.keep(local_t2p_l15_c11a0aeb31_65)
                    value_68 = value_67
                local_t2p_l16_0ee134e0ea_68 = value_68
                _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_68)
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
                    local_t2p_l17_abcbcd630c_69 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_71 = local_t2p_l17_abcbcd630c_69
                            value_72 = local_t2p_l16_0ee134e0ea_68
                            if value_72 is None:
                                raise PortableFault(1, None)
                            value_73 = value_72.get()
                            value_74 = len(value_73.cells)
                            value_75 = int(value_74) & ((1 << 64) - 1)
                            value_76 = float(value_75)
                            value_77 = value_71 < value_76
                            value_78 = value_77
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_78:
                            break
                        try:
                            try:
                                value_79 = local_t2p_l16_0ee134e0ea_68
                                if value_79 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_79.get()
                                value_81 = local_t2p_l17_abcbcd630c_69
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
                                value_84 = value_80.cells[value_83].get()
                                local_t2p_l18_8601e4b9fd_84 = value_84
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_86 = local_t2p_l14_1e0578a88a_18
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell("Animation.prototype")
                                _stmt_stack[-1].append(value_88)
                                value_89 = local_t2p_l18_8601e4b9fd_84
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell("get")
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l11_3de17e38ad_4
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = local_t2p_l13_7c5e0b83ce_12
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l18_8601e4b9fd_84
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                def value_98(capture0, capture1, capture2):
                                    def invoke(argument3, argument4):
                                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_99 = capture0.get()
                                        value_100 = _Cell(value_99)
                                        value_101 = capture1.get()
                                        value_102 = _storage._copy_e18b50ad06c684(value_101, True)
                                        value_103 = _Cell(value_102)
                                        value_104 = capture2.get()
                                        value_105 = _Cell(value_104)
                                        return value_98(value_100, value_103, value_105)
                                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b), (state, capture0, capture1, capture2,))
                                value_106 = _roots.keep(value_98(value_93, value_95, value_97))
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_87, value_88, value_90, value_91, value_107)
                                _stmt_stack[-1].append(value_108)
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
                                value_109 = local_t2p_l17_abcbcd630c_69
                                value_110 = value_109 + 1.0
                                local_t2p_l17_abcbcd630c_69 = value_110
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
                try:
                    local_t2p_l19_4c1a73dcb3_110 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_112 = local_t2p_l19_4c1a73dcb3_110
                            value_113 = value_112 < 2.0
                            value_114 = value_113
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_114:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_115 = local_t2p_l19_4c1a73dcb3_110
                                value_116 = value_115 == 0.0
                                if value_116:
                                    value_117 = "startTime"
                                else:
                                    value_117 = "currentTime"
                                local_t2p_l20_414de710bd_117 = value_117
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
                                value_119 = local_t2p_l14_1e0578a88a_18
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = _Cell("Animation.prototype")
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l20_414de710bd_117
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell("set")
                                _stmt_stack[-1].append(value_124)
                                value_125 = local_t2p_l11_3de17e38ad_4
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = local_t2p_l20_414de710bd_117
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                def value_129(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_130 = capture0.get()
                                        value_131 = _Cell(value_130)
                                        value_132 = capture1.get()
                                        value_133 = _Cell(value_132)
                                        return value_129(value_131, value_133)
                                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33), (state, capture0, capture1,))
                                value_134 = _roots.keep(value_129(value_126, value_128))
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_120, value_121, value_123, value_124, value_135)
                                _stmt_stack[-1].append(value_136)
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
                                value_137 = local_t2p_l19_4c1a73dcb3_110
                                value_138 = value_137 + 1.0
                                local_t2p_l19_4c1a73dcb3_110 = value_138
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
                        value_139 = _Cell("pause")
                        value_140 = _Cell("play")
                        value_141 = _Cell("cancel")
                        value_142 = _Vector([value_139, value_140, value_141], 3)
                        local_t2p_l21_5df930dc86_142 = _roots.bind(_Cell(value_142))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_144 = _roots.keep(local_t2p_l21_5df930dc86_142)
                    value_145 = value_144
                local_t2p_l22_ac72df1520_145 = value_145
                _roots.scopes[-1].append(local_t2p_l22_ac72df1520_145)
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
                    local_t2p_l23_70c7383ef8_146 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_148 = local_t2p_l23_70c7383ef8_146
                            value_149 = local_t2p_l22_ac72df1520_145
                            if value_149 is None:
                                raise PortableFault(1, None)
                            value_150 = value_149.get()
                            value_151 = len(value_150.cells)
                            value_152 = int(value_151) & ((1 << 64) - 1)
                            value_153 = float(value_152)
                            value_154 = value_148 < value_153
                            value_155 = value_154
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_155:
                            break
                        try:
                            try:
                                value_156 = local_t2p_l22_ac72df1520_145
                                if value_156 is None:
                                    raise PortableFault(1, None)
                                value_157 = value_156.get()
                                value_158 = local_t2p_l23_70c7383ef8_146
                                value_159 = value_158
                                if math.isnan(value_159):
                                    value_159 = 0
                                elif math.isinf(value_159):
                                    value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
                                else:
                                    value_159 = int(value_159)
                                value_160 = int(value_159) & ((1 << 64) - 1)
                                if value_160 < 0 or value_160 >= len(value_157.cells):
                                    raise PortableFault(1, None)
                                value_161 = value_157.cells[value_160].get()
                                local_t2p_l24_80c640f929_161 = value_161
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_163 = local_t2p_l14_1e0578a88a_18
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell("Animation.prototype")
                                _stmt_stack[-1].append(value_165)
                                value_166 = local_t2p_l24_80c640f929_161
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell("value")
                                _stmt_stack[-1].append(value_168)
                                value_169 = local_t2p_l11_3de17e38ad_4
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = local_t2p_l24_80c640f929_161
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                def value_173(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_174 = capture0.get()
                                        value_175 = _Cell(value_174)
                                        value_176 = capture1.get()
                                        value_177 = _Cell(value_176)
                                        return value_173(value_175, value_177)
                                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640), (state, capture0, capture1,))
                                value_178 = _roots.keep(value_173(value_170, value_172))
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_164, value_165, value_167, value_168, value_179)
                                _stmt_stack[-1].append(value_180)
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
                                value_181 = local_t2p_l23_70c7383ef8_146
                                value_182 = value_181 + 1.0
                                local_t2p_l23_70c7383ef8_146 = value_182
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
                value_183 = local_t2p_l12_ce5cecb714_8
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell("CSSAnimation")
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(True)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_184, value_185, value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell("CSSAnimation.prototype")
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell("animationName")
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell("get")
                _stmt_stack[-1].append(value_191)
                value_192 = local_t2p_l11_3de17e38ad_4
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                def value_194(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_195 = capture0.get()
                        value_196 = _Cell(value_195)
                        return value_194(value_196)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39), (state, capture0,))
                value_197 = _roots.keep(value_194(value_193))
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_188, value_189, value_190, value_191, value_198)
                _stmt_stack[-1].append(value_199)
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
                value_200 = local_t2p_l12_ce5cecb714_8
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell("KeyframeEffect")
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell(True)
                _stmt_stack[-1].append(value_203)
                value_204 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_201, value_202, value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell("KeyframeEffect.prototype")
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell("target")
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("get")
                _stmt_stack[-1].append(value_208)
                value_209 = local_t2p_l11_3de17e38ad_4
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = local_t2p_l12_ce5cecb714_8
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                def value_213(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_214 = capture0.get()
                        value_215 = _Cell(value_214)
                        value_216 = capture1.get()
                        value_217 = _Cell(value_216)
                        return value_213(value_215, value_217)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14), (state, capture0, capture1,))
                value_218 = _roots.keep(value_213(value_210, value_212))
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_205, value_206, value_207, value_208, value_219)
                _stmt_stack[-1].append(value_220)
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
                value_221 = local_t2p_l12_ce5cecb714_8
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell("KeyframeEffect")
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(True)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_222, value_223, value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell("KeyframeEffect.prototype")
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell("pseudoElement")
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell("get")
                _stmt_stack[-1].append(value_229)
                value_230 = local_t2p_l11_3de17e38ad_4
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                def value_232(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_233 = capture0.get()
                        value_234 = _Cell(value_233)
                        return value_232(value_234)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8), (state, capture0,))
                value_235 = _roots.keep(value_232(value_231))
                value_236 = _Cell(value_235)
                _stmt_stack[-1].append(value_236)
                value_237 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_226, value_227, value_228, value_229, value_236)
                _stmt_stack[-1].append(value_237)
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
                value_238 = local_t2p_l12_ce5cecb714_8
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell("AnimationEffect")
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell(True)
                _stmt_stack[-1].append(value_241)
                value_242 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_239, value_240, value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell("AnimationEffect.prototype")
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell("getTiming")
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell("value")
                _stmt_stack[-1].append(value_246)
                value_247 = local_t2p_l11_3de17e38ad_4
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                def value_249(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_250 = capture0.get()
                        value_251 = _Cell(value_250)
                        return value_249(value_251)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c), (state, capture0,))
                value_252 = _roots.keep(value_249(value_248))
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_243, value_244, value_245, value_246, value_253)
                _stmt_stack[-1].append(value_254)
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
                value_255 = local_t2p_l12_ce5cecb714_8
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell("Element")
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(True)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_256, value_257, value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell("Element.prototype")
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell("getAnimations")
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell("value")
                _stmt_stack[-1].append(value_263)
                value_264 = local_t2p_l11_3de17e38ad_4
                value_265 = _Cell(value_264)
                _stmt_stack[-1].append(value_265)
                value_266 = local_t2p_l12_ce5cecb714_8
                value_267 = _Cell(value_266)
                _stmt_stack[-1].append(value_267)
                def value_268(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_269 = capture0.get()
                        value_270 = _Cell(value_269)
                        value_271 = capture1.get()
                        value_272 = _Cell(value_271)
                        return value_268(value_270, value_272)
                    return _Function(fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4), (state, capture0, capture1,))
                value_273 = _roots.keep(value_268(value_265, value_267))
                value_274 = _Cell(value_273)
                _stmt_stack[-1].append(value_274)
                value_275 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_260, value_261, value_262, value_263, value_274)
                _stmt_stack[-1].append(value_275)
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
                value_276 = local_t2p_l11_3de17e38ad_4
                _roots.operands[0].append(value_276)
                return value_276
            finally:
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

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_185f296d1e = True
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l25_e68f9c066f_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l27_bbe1d21ecf_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("Document")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_6, value_8, value_9)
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
                value_11 = local_t2p_l26_3953cfda15_1.get()
                _roots.operands[0].append(value_11)
                return value_11
            finally:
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

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7, unit_232313f05355, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_742c8b20a7 = True
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31_c45a39a612_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l30_f4b3324412_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_6, value_8)
                value_10 = not (value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        _roots.operands[0].append(value_12)
                        return value_12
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
                value_13 = local_t2p_l29_4c5d1997b2_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[4].get() if value_14._addressed & (1 << 4) else value_14._fields[4])
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l29_4c5d1997b2_0.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                    value_16 = value_19
                if value_16:
                    value_21 = local_t2p_l29_4c5d1997b2_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_24)
                    _stmt_stack[-1].append(value_25)
                    value_20 = value_25
                else:
                    value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                    _stmt_stack[-1].append(value_26)
                    value_20 = value_26
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b, unit_1724ceb56ad6, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_5d0e392f6b = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_7, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l38_1ba6fabe56_11 = value_11
                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_11)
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
                value_13 = local_t2p_l35_b2aa569bbd_2.get()
                value_14 = value_13 == "effect"
                if value_14:
                    try:
                        value_15 = local_t2p_l38_1ba6fabe56_11
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                        _roots.operands[0].append(value_17)
                        return value_17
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
                value_18 = local_t2p_l35_b2aa569bbd_2.get()
                value_19 = value_18 == "timeline"
                if value_19:
                    try:
                        value_20 = local_t2p_l34_ff37ecc8ca_1.get()
                        _roots.operands[0].append(value_20)
                        return value_20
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
                value_21 = local_t2p_l35_b2aa569bbd_2.get()
                value_22 = value_21 == "startTime"
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l38_1ba6fabe56_11
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[8].get() if value_24._addressed & (1 << 8) else value_24._fields[8])
                        if value_25:
                            value_27 = local_t2p_l38_1ba6fabe56_11
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = (value_28._fields[7].get() if value_28._addressed & (1 << 7) else value_28._fields[7])
                            value_30 = value_29 * 1000.0
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_26 = value_32
                        else:
                            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                            _stmt_stack[-1].append(value_33)
                            value_26 = value_33
                        _roots.operands[0].append(value_26)
                        return value_26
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
                value_34 = local_t2p_l35_b2aa569bbd_2.get()
                value_35 = value_34 == "currentTime"
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l38_1ba6fabe56_11
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_37)
                        if value_38:
                            value_40 = local_t2p_l38_1ba6fabe56_11
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_a1ca0f458b(state, value_41)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_39 = value_44
                        else:
                            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                            _stmt_stack[-1].append(value_45)
                            value_39 = value_45
                        _roots.operands[0].append(value_39)
                        return value_39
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
                value_46 = local_t2p_l35_b2aa569bbd_2.get()
                value_47 = value_46 == "pending"
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l38_1ba6fabe56_11
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = (value_49._fields[12].get() if value_49._addressed & (1 << 12) else value_49._fields[12])
                        value_51 = value_50 != 0.0
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        _roots.operands[0].append(value_53)
                        return value_53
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
                value_54 = local_t2p_l35_b2aa569bbd_2.get()
                value_55 = value_54 == "playState"
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l38_1ba6fabe56_11
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_ab1e7bd56a(state, value_57)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        _roots.operands[0].append(value_60)
                        return value_60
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
                value_61 = local_t2p_l35_b2aa569bbd_2.get()
                value_62 = value_61 == "ready"
                if value_62:
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l38_1ba6fabe56_11
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98(state, value_64)
                        _stmt_stack[-1].append(value_65)
                        _roots.operands[0].append(value_65)
                        return value_65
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
                value_66 = local_t2p_l35_b2aa569bbd_2.get()
                value_67 = value_66 == "finished"
                if value_67:
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l38_1ba6fabe56_11
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6(state, value_69)
                        _stmt_stack[-1].append(value_70)
                        _roots.operands[0].append(value_70)
                        return value_70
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
                value_71 = local_t2p_l35_b2aa569bbd_2.get()
                value_72 = value_71 == "playbackRate"
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = _Cell(1.0)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_73)
                        _stmt_stack[-1].append(value_74)
                        _roots.operands[0].append(value_74)
                        return value_74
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
                value_75 = local_t2p_l35_b2aa569bbd_2.get()
                value_76 = value_75 == "id"
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l38_1ba6fabe56_11
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = (value_78._fields[14].get() if value_78._addressed & (1 << 14) else value_78._fields[14])
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_80)
                        _stmt_stack[-1].append(value_81)
                        _roots.operands[0].append(value_81)
                        return value_81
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
                value_82 = _Cell("active")
                _stmt_stack[-1].append(value_82)
                value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_82)
                _stmt_stack[-1].append(value_83)
                _roots.operands[0].append(value_83)
                return value_83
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

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33, unit_1724ceb56ad6, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_03d591bc33 = True
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l41_2e65edf862_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_6, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l43_afdf41e8b9_10 = value_10
                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_10)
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
                value_12 = local_t2p_l43_afdf41e8b9_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec(state, value_13)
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
                value_15 = local_t2p_l42_cf6373f4d7_3.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = len(value_16.cells)
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                value_20 = value_19 == 0.0
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("t2p: direct animation setter needs its original missing-argument protocol")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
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
                value_23 = local_t2p_l42_cf6373f4d7_3.get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = 0.0
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_24.cells):
                    raise PortableFault(1, None)
                value_27 = value_24.cells[value_26].get()
                local_t2p_l44_98e87f3811_27 = value_27
                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_27)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_29 = local_t2p_l44_98e87f3811_27
                value_30 = value_29.tag
                value_31 = value_30 == 1
                value_32 = value_31
                if not value_31:
                    value_33 = local_t2p_l44_98e87f3811_27
                    value_34 = value_33.tag
                    value_35 = value_34 == 0
                    value_32 = value_35
                local_t2p_l45_43479e4ff3_35 = value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l40_8779ef86a9_1.get()
                value_38 = value_37 == "startTime"
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l45_43479e4ff3_35
                        if value_39:
                            value_40 = 0.0
                        else:
                            value_41 = local_t2p_l44_98e87f3811_27
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l40_8779ef86a9_1.get()
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9(state, value_42, value_44)
                            if 1000.0 == 0.0:
                                value_46 = float('nan') if value_45 == 0.0 or math.isnan(value_45) else math.copysign(float('inf'), value_45 * math.copysign(1.0, 1000.0))
                            else:
                                value_46 = value_45 / 1000.0
                            value_40 = value_46
                        local_t2p_l46_1d7e83e9bb_46 = value_40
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
                        value_48 = local_t2p_l43_afdf41e8b9_10
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_49)
                        local_t2p_l47_e24738c294_50 = value_50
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
                        value_52 = local_t2p_l47_e24738c294_50
                        if value_52:
                            value_54 = local_t2p_l43_afdf41e8b9_10
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1(state, value_55)
                            value_53 = value_56
                        else:
                            value_53 = 0.0
                        local_t2p_l48_6e13c3f6c3_56 = value_53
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
                        value_58 = local_t2p_l45_43479e4ff3_35
                        value_59 = not (value_58)
                        value_60 = value_59
                        if value_59:
                            value_61 = local_t2p_l39_f5e4bdac94_0.get()
                            _stmt_stack[-1].append(value_61)
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = (value_62._fields[4].get() if value_62._addressed & (1 << 4) else value_62._fields[4])
                            value_64 = not (value_63)
                            value_60 = value_64
                        if value_60:
                            _stmt_stack.append([])
                            try:
                                value_65 = _Cell("t2p: setting animation time requires an active document timeline")
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_65)
                                _stmt_stack[-1].append(value_66)
                                _roots.operands[0].append(value_66)
                                return value_66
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
                        value_67 = local_t2p_l46_1d7e83e9bb_46
                        value_68 = local_t2p_l39_f5e4bdac94_0.get()
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68.get()
                        value_70 = (value_69._fields[3].get() if value_69._addressed & (1 << 3) else value_69._fields[3])
                        if 1000000.0 == 0.0:
                            value_71 = float('nan') if value_70 == 0.0 or math.isnan(value_70) else math.copysign(float('inf'), value_70 * math.copysign(1.0, 1000000.0))
                        else:
                            value_71 = value_70 / 1000000.0
                        value_72 = value_67 - value_71
                        local_t2p_l49_dfa465f779_72 = value_72
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l45_43479e4ff3_35
                        value_75 = not (value_74)
                        value_76 = value_75
                        if value_75:
                            value_77 = local_t2p_l49_dfa465f779_72
                            value_78 = value_77 < 0.0
                            if value_78:
                                value_80 = local_t2p_l49_dfa465f779_72
                                value_81 = -(value_80)
                                value_79 = value_81
                            else:
                                value_82 = local_t2p_l49_dfa465f779_72
                                value_79 = value_82
                            if 2251799813685248.0 == 0.0:
                                value_83 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 2251799813685248.0))
                            else:
                                value_83 = 1.0 / 2251799813685248.0
                            value_84 = value_79 <= value_83
                            value_76 = value_84
                        if value_76:
                            try:
                                value_85 = local_t2p_l39_f5e4bdac94_0.get()
                                if value_85 is None:
                                    raise PortableFault(1, None)
                                value_86 = value_85.get()
                                value_87 = (value_86._fields[3].get() if value_86._addressed & (1 << 3) else value_86._fields[3])
                                if 1000000.0 == 0.0:
                                    value_88 = float('nan') if value_87 == 0.0 or math.isnan(value_87) else math.copysign(float('inf'), value_87 * math.copysign(1.0, 1000000.0))
                                else:
                                    value_88 = value_87 / 1000000.0
                                local_t2p_l46_1d7e83e9bb_46 = value_88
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
                    try:
                        value_89 = None
                        try:
                            value_91 = local_t2p_l43_afdf41e8b9_10
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91.get()
                            value_90 = value_92
                        except PortableFault as value_93:
                            value_89 = value_93
                            value_90 = None
                        value_94 = local_t2p_l45_43479e4ff3_35
                        value_95 = not (value_94)
                        if value_89 is not None:
                            raise value_89
                        value_90._cell(8).value = value_95
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_96 = None
                        try:
                            value_98 = local_t2p_l43_afdf41e8b9_10
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98.get()
                            value_97 = value_99
                        except PortableFault as value_100:
                            value_96 = value_100
                            value_97 = None
                        value_101 = local_t2p_l46_1d7e83e9bb_46
                        if value_96 is not None:
                            raise value_96
                        value_97._cell(7).value = value_101
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_102 = None
                        try:
                            value_104 = local_t2p_l43_afdf41e8b9_10
                            if value_104 is None:
                                raise PortableFault(1, None)
                            value_105 = value_104.get()
                            value_103 = value_105
                        except PortableFault as value_106:
                            value_102 = value_106
                            value_103 = None
                        value_107 = local_t2p_l45_43479e4ff3_35
                        value_108 = value_107
                        if value_107:
                            value_109 = local_t2p_l47_e24738c294_50
                            value_108 = value_109
                        if value_102 is not None:
                            raise value_102
                        value_103._cell(10).value = value_108
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_110 = None
                        try:
                            value_112 = local_t2p_l43_afdf41e8b9_10
                            if value_112 is None:
                                raise PortableFault(1, None)
                            value_113 = value_112.get()
                            value_111 = value_113
                        except PortableFault as value_114:
                            value_110 = value_114
                            value_111 = None
                        value_115 = local_t2p_l48_6e13c3f6c3_56
                        if value_110 is not None:
                            raise value_110
                        value_111._cell(9).value = value_115
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_116 = None
                        try:
                            value_118 = local_t2p_l43_afdf41e8b9_10
                            if value_118 is None:
                                raise PortableFault(1, None)
                            value_119 = value_118.get()
                            value_117 = value_119
                        except PortableFault as value_120:
                            value_116 = value_120
                            value_117 = None
                        value_121 = local_t2p_l45_43479e4ff3_35
                        value_122 = value_121
                        if value_121:
                            value_123 = local_t2p_l47_e24738c294_50
                            value_122 = value_123
                        if value_116 is not None:
                            raise value_116
                        value_117._cell(11).value = value_122
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_124 = None
                        try:
                            value_126 = local_t2p_l43_afdf41e8b9_10
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126.get()
                            value_125 = value_127
                        except PortableFault as value_128:
                            value_124 = value_128
                            value_125 = None
                        if value_124 is not None:
                            raise value_124
                        value_125._cell(12).value = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_129 = None
                        try:
                            value_131 = local_t2p_l43_afdf41e8b9_10
                            if value_131 is None:
                                raise PortableFault(1, None)
                            value_132 = value_131.get()
                            value_130 = value_132
                        except PortableFault as value_133:
                            value_129 = value_133
                            value_130 = None
                        value_134 = local_t2p_l43_afdf41e8b9_10
                        if value_134 is None:
                            raise PortableFault(1, None)
                        value_135 = value_134.get()
                        value_136 = (value_135._fields[8].get() if value_135._addressed & (1 << 8) else value_135._fields[8])
                        value_137 = not (value_136)
                        value_138 = value_137
                        if value_137:
                            value_139 = local_t2p_l43_afdf41e8b9_10
                            if value_139 is None:
                                raise PortableFault(1, None)
                            value_140 = value_139.get()
                            value_141 = (value_140._fields[10].get() if value_140._addressed & (1 << 10) else value_140._fields[10])
                            value_142 = not (value_141)
                            value_138 = value_142
                        if value_129 is not None:
                            raise value_129
                        value_130._cell(13).value = value_138
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_143 = local_t2p_l43_afdf41e8b9_10
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576(state, value_144)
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
                    _stmt_stack.append([])
                    try:
                        value_146 = local_t2p_l45_43479e4ff3_35
                        if value_146:
                            _stmt_stack.append([])
                            try:
                                value_147 = _Cell("t2p: unresolved currentTime assignment requires its original timing protocol")
                                _stmt_stack[-1].append(value_147)
                                value_148 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_147)
                                _stmt_stack[-1].append(value_148)
                                _roots.operands[0].append(value_148)
                                return value_148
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
                        value_149 = local_t2p_l44_98e87f3811_27
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = local_t2p_l40_8779ef86a9_1.get()
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = fn_t2p_rt_browser_animation_ts_converted_75_8b030d0ed9(state, value_150, value_152)
                        if 1000.0 == 0.0:
                            value_154 = float('nan') if value_153 == 0.0 or math.isnan(value_153) else math.copysign(float('inf'), value_153 * math.copysign(1.0, 1000.0))
                        else:
                            value_154 = value_153 / 1000.0
                        local_t2p_l50_a93244f920_154 = value_154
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
                        value_156 = local_t2p_l43_afdf41e8b9_10
                        if value_156 is None:
                            raise PortableFault(1, None)
                        value_157 = value_156.get()
                        _stmt_stack[-1].append(value_157)
                        value_158 = (value_157._fields[8].get() if value_157._addressed & (1 << 8) else value_157._fields[8])
                        value_159 = value_158
                        if value_158:
                            value_160 = local_t2p_l43_afdf41e8b9_10
                            if value_160 is None:
                                raise PortableFault(1, None)
                            value_161 = value_160.get()
                            _stmt_stack[-1].append(value_161)
                            value_162 = (value_161._fields[11].get() if value_161._addressed & (1 << 11) else value_161._fields[11])
                            value_163 = not (value_162)
                            value_159 = value_163
                        value_164 = value_159
                        if value_159:
                            value_165 = local_t2p_l39_f5e4bdac94_0.get()
                            _stmt_stack[-1].append(value_165)
                            if value_165 is None:
                                raise PortableFault(1, None)
                            value_166 = value_165.get()
                            _stmt_stack[-1].append(value_166)
                            value_167 = (value_166._fields[4].get() if value_166._addressed & (1 << 4) else value_166._fields[4])
                            value_164 = value_167
                        if value_164:
                            try:
                                value_168 = None
                                try:
                                    value_170 = local_t2p_l43_afdf41e8b9_10
                                    if value_170 is None:
                                        raise PortableFault(1, None)
                                    value_171 = value_170.get()
                                    value_169 = value_171
                                except PortableFault as value_172:
                                    value_168 = value_172
                                    value_169 = None
                                value_173 = local_t2p_l39_f5e4bdac94_0.get()
                                if value_173 is None:
                                    raise PortableFault(1, None)
                                value_174 = value_173.get()
                                value_175 = (value_174._fields[3].get() if value_174._addressed & (1 << 3) else value_174._fields[3])
                                if 1000000.0 == 0.0:
                                    value_176 = float('nan') if value_175 == 0.0 or math.isnan(value_175) else math.copysign(float('inf'), value_175 * math.copysign(1.0, 1000000.0))
                                else:
                                    value_176 = value_175 / 1000000.0
                                value_177 = local_t2p_l50_a93244f920_154
                                value_178 = value_176 - value_177
                                if value_168 is not None:
                                    raise value_168
                                value_169._cell(7).value = value_178
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_179 = None
                                try:
                                    value_181 = local_t2p_l43_afdf41e8b9_10
                                    if value_181 is None:
                                        raise PortableFault(1, None)
                                    value_182 = value_181.get()
                                    value_180 = value_182
                                except PortableFault as value_183:
                                    value_179 = value_183
                                    value_180 = None
                                if value_179 is not None:
                                    raise value_179
                                value_180._cell(10).value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            try:
                                value_184 = None
                                try:
                                    value_186 = local_t2p_l43_afdf41e8b9_10
                                    if value_186 is None:
                                        raise PortableFault(1, None)
                                    value_187 = value_186.get()
                                    value_185 = value_187
                                except PortableFault as value_188:
                                    value_184 = value_188
                                    value_185 = None
                                value_189 = local_t2p_l50_a93244f920_154
                                if value_184 is not None:
                                    raise value_184
                                value_185._cell(9).value = value_189
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_190 = None
                                try:
                                    value_192 = local_t2p_l43_afdf41e8b9_10
                                    if value_192 is None:
                                        raise PortableFault(1, None)
                                    value_193 = value_192.get()
                                    value_191 = value_193
                                except PortableFault as value_194:
                                    value_190 = value_194
                                    value_191 = None
                                if value_190 is not None:
                                    raise value_190
                                value_191._cell(10).value = True
                            finally:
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
                    try:
                        value_195 = None
                        try:
                            value_197 = local_t2p_l43_afdf41e8b9_10
                            if value_197 is None:
                                raise PortableFault(1, None)
                            value_198 = value_197.get()
                            value_196 = value_198
                        except PortableFault as value_199:
                            value_195 = value_199
                            value_196 = None
                        if value_195 is not None:
                            raise value_195
                        value_196._cell(13).value = False
                    finally:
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
                value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_200)
                _roots.operands[0].append(value_200)
                return value_200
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

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640, unit_1724ceb56ad6, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_a4c3c0c640 = True
    with state._heap.frame(state, (local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l51_495981ac44_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l53_5fc9cb59f5_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_6, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l55_88de113ff7_10 = value_10
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_10)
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
                value_12 = local_t2p_l55_88de113ff7_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_animation_ts_attached_120_fe7cdffdec(state, value_13)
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
                value_15 = local_t2p_l55_88de113ff7_10
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: scripted CSS animation playback control requires its association protocol")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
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
                value_20 = local_t2p_l52_4223434bf1_1.get()
                value_21 = value_20 == "cancel"
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l55_88de113ff7_10
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925(state, value_23)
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
                        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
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
                value_26 = local_t2p_l52_4223434bf1_1.get()
                value_27 = value_26 == "pause"
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l55_88de113ff7_10
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = (value_29._fields[11].get() if value_29._addressed & (1 << 11) else value_29._fields[11])
                        value_31 = value_30
                        if value_30:
                            value_32 = local_t2p_l55_88de113ff7_10
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = (value_33._fields[12].get() if value_33._addressed & (1 << 12) else value_33._fields[12])
                            value_35 = value_34 == 0.0
                            value_31 = value_35
                        if value_31:
                            _stmt_stack.append([])
                            try:
                                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_36)
                                _roots.operands[0].append(value_36)
                                return value_36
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
                        value_37 = local_t2p_l55_88de113ff7_10
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_38)
                        value_40 = not (value_39)
                        if value_40:
                            try:
                                value_41 = None
                                try:
                                    value_43 = local_t2p_l55_88de113ff7_10
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    value_42 = value_44
                                except PortableFault as value_45:
                                    value_41 = value_45
                                    value_42 = None
                                if value_41 is not None:
                                    raise value_41
                                value_42._cell(9).value = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_46 = None
                                try:
                                    value_48 = local_t2p_l55_88de113ff7_10
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    value_47 = value_49
                                except PortableFault as value_50:
                                    value_46 = value_50
                                    value_47 = None
                                if value_46 is not None:
                                    raise value_46
                                value_47._cell(10).value = True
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
                        value_51 = local_t2p_l55_88de113ff7_10
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(2.0)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_44d815a9ef(state, value_52, value_53)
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
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l55_88de113ff7_10
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = (value_56._fields[8].get() if value_56._addressed & (1 << 8) else value_56._fields[8])
                        value_58 = value_57
                        if value_57:
                            value_59 = local_t2p_l55_88de113ff7_10
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = (value_60._fields[11].get() if value_60._addressed & (1 << 11) else value_60._fields[11])
                            value_62 = not (value_61)
                            value_58 = value_62
                        value_63 = value_58
                        if value_58:
                            value_64 = local_t2p_l55_88de113ff7_10
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = (value_65._fields[12].get() if value_65._addressed & (1 << 12) else value_65._fields[12])
                            value_67 = value_66 == 0.0
                            value_63 = value_67
                        if value_63:
                            _stmt_stack.append([])
                            try:
                                value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_68)
                                _roots.operands[0].append(value_68)
                                return value_68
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
                        value_69 = local_t2p_l55_88de113ff7_10
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_70)
                        value_72 = not (value_71)
                        if value_72:
                            try:
                                value_73 = None
                                try:
                                    value_75 = local_t2p_l55_88de113ff7_10
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    value_74 = value_76
                                except PortableFault as value_77:
                                    value_73 = value_77
                                    value_74 = None
                                if value_73 is not None:
                                    raise value_73
                                value_74._cell(9).value = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_78 = None
                                try:
                                    value_80 = local_t2p_l55_88de113ff7_10
                                    if value_80 is None:
                                        raise PortableFault(1, None)
                                    value_81 = value_80.get()
                                    value_79 = value_81
                                except PortableFault as value_82:
                                    value_78 = value_82
                                    value_79 = None
                                if value_78 is not None:
                                    raise value_78
                                value_79._cell(10).value = True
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
                    try:
                        value_83 = None
                        try:
                            value_85 = local_t2p_l55_88de113ff7_10
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85.get()
                            value_84 = value_86
                        except PortableFault as value_87:
                            value_83 = value_87
                            value_84 = None
                        if value_83 is not None:
                            raise value_83
                        value_84._cell(11).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_88 = None
                        try:
                            value_90 = local_t2p_l55_88de113ff7_10
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.get()
                            value_89 = value_91
                        except PortableFault as value_92:
                            value_88 = value_92
                            value_89 = None
                        if value_88 is not None:
                            raise value_88
                        value_89._cell(13).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l55_88de113ff7_10
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(1.0)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_44d815a9ef(state, value_94, value_95)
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
                value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_97)
                _roots.operands[0].append(value_97)
                return value_97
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

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39, unit_1724ceb56ad6, unit_232313f05355, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_aaf4776e39 = True
    with state._heap.frame(state, (local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l57_b6d032597d_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_5, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l59_1390630493_9 = value_9
                _roots.scopes[-1].append(local_t2p_l59_1390630493_9)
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
                value_11 = local_t2p_l59_1390630493_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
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
                value_17 = local_t2p_l59_1390630493_9
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[4].get() if value_18._addressed & (1 << 4) else value_18._fields[4])
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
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

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14, unit_1724ceb56ad6, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_2b1a79db14 = True
    with state._heap.frame(state, (local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l60_9f8a8b22eb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l62_b3013a9588_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_8, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_6, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8, unit_1724ceb56ad6, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_0a5c9cf2d8 = True
    with state._heap.frame(state, (local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l64_adcd6ff785_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l65_f9c133897b_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_5, value_7, value_8)
                _stmt_stack[-1].append(value_9)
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
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, local_t2p_l69_b7c6e616fa_2):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c, unit_1724ceb56ad6, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_4cd89cde1c = True
    with state._heap.frame(state, (local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, local_t2p_l69_b7c6e616fa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l67_c324e1f797_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l68_7c1e8a52bd_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, value_5, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l70_df915044d4_9 = value_9
                _roots.scopes[-1].append(local_t2p_l70_df915044d4_9)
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
                value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_11)
                local_t2p_l71_410ee583b3_11 = value_11
                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_11)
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
                value_13 = local_t2p_l71_410ee583b3_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("delay")
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70_df915044d4_9
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[4].get() if value_17._addressed & (1 << 4) else value_17._fields[4])
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_14, value_15, value_23)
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
                value_25 = local_t2p_l71_410ee583b3_11
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("endDelay")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_26, value_27, value_30)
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
                value_32 = local_t2p_l71_410ee583b3_11
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("fill")
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l70_df915044d4_9
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = (value_38._fields[5].get() if value_38._addressed & (1 << 5) else value_38._fields[5])
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_33, value_34, value_42)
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
                value_44 = local_t2p_l71_410ee583b3_11
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("iterationStart")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(0.0)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_45, value_46, value_49)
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
                value_51 = local_t2p_l71_410ee583b3_11
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("iterations")
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l70_df915044d4_9
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = (value_55._fields[4].get() if value_55._addressed & (1 << 4) else value_55._fields[4])
                _stmt_stack[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _stmt_stack[-1].append(value_57)
                value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_52, value_53, value_61)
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
                value_63 = local_t2p_l71_410ee583b3_11
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("duration")
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l70_df915044d4_9
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = (value_67._fields[4].get() if value_67._addressed & (1 << 4) else value_67._fields[4])
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_64, value_65, value_73)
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
                value_75 = local_t2p_l71_410ee583b3_11
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("direction")
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l70_df915044d4_9
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _stmt_stack[-1].append(value_79)
                value_80 = (value_79._fields[4].get() if value_79._addressed & (1 << 4) else value_79._fields[4])
                _stmt_stack[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = (value_81._fields[4].get() if value_81._addressed & (1 << 4) else value_81._fields[4])
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_76, value_77, value_85)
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
                value_87 = local_t2p_l71_410ee583b3_11
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("easing")
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("linear")
                _stmt_stack[-1].append(value_90)
                value_91 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_88, value_89, value_92)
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
                value_94 = local_t2p_l71_410ee583b3_11
                _roots.operands[0].append(value_94)
                return value_94
            finally:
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

_linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4 = False
def fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3):
    "Generated function: fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4"
    global _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4, unit_1724ceb56ad6, unit_232313f05355, unit_557cc4ea44b0, unit_73e301235121, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_animation_ts_t2p_static_f_e762260da4 = True
    with state._heap.frame(state, (local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l72_8a8b358134_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[5].get() if value_6._addressed & (1 << 5) else value_6._fields[5])
                value_8 = not (value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: document animation owner is retired")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        _roots.operands[0].append(value_10)
                        return value_10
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
                value_11 = local_t2p_l73_0c46b7f83c_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l74_dfd2936577_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("Element")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_12, value_14, value_15)
                local_t2p_l76_7abea40ec6_16 = value_16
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
                local_t2p_l77_93acd82ba8_17 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l75_8904cfc5f1_3.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_23 != 0.0
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l75_8904cfc5f1_3.get()
                    _stmt_stack[-1].append(value_26)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _stmt_stack[-1].append(value_27)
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
                    _stmt_stack[-1].append(value_30)
                    value_31 = value_30.tag
                    value_32 = value_31 != 1
                    value_25 = value_32
                value_33 = value_25
                if value_25:
                    value_34 = local_t2p_l75_8904cfc5f1_3.get()
                    _stmt_stack[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = 0.0
                    if math.isnan(value_36):
                        value_36 = 0
                    elif math.isinf(value_36):
                        value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                    else:
                        value_36 = int(value_36)
                    value_37 = int(value_36) & ((1 << 64) - 1)
                    if value_37 < 0 or value_37 >= len(value_35.cells):
                        raise PortableFault(1, None)
                    value_38 = value_35.cells[value_37].get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38.tag
                    value_40 = value_39 != 0
                    value_33 = value_40
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l75_8904cfc5f1_3.get()
                        _stmt_stack[-1].append(value_41)
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = 0.0
                        if math.isnan(value_43):
                            value_43 = 0
                        elif math.isinf(value_43):
                            value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                        else:
                            value_43 = int(value_43)
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        if value_44 < 0 or value_44 >= len(value_42.cells):
                            raise PortableFault(1, None)
                        value_45 = value_42.cells[value_44].get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = value_45.tag
                        value_47 = value_46 != 7
                        if value_47:
                            _stmt_stack.append([])
                            try:
                                value_48 = _Cell("Failed to execute 'getAnimations' on 'Element': The provided value is not of type 'GetAnimationsOptions'.")
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_48)
                                _stmt_stack[-1].append(value_49)
                                _roots.operands[0].append(value_49)
                                return value_49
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
                        value_50 = local_t2p_l75_8904cfc5f1_3.get()
                        _stmt_stack[-1].append(value_50)
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = 0.0
                        if math.isnan(value_52):
                            value_52 = 0
                        elif math.isinf(value_52):
                            value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                        else:
                            value_52 = int(value_52)
                        value_53 = int(value_52) & ((1 << 64) - 1)
                        if value_53 < 0 or value_53 >= len(value_51.cells):
                            raise PortableFault(1, None)
                        value_54 = value_51.cells[value_53].get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("subtree")
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_58)
                        local_t2p_l77_93acd82ba8_17 = value_59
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
                value_60 = local_t2p_l72_8a8b358134_0.get()
                _stmt_stack[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = (value_61._fields[10].get() if value_61._addressed & (1 << 10) else value_61._fields[10])
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l76_7abea40ec6_16
                value_64 = local_t2p_l77_93acd82ba8_17
                if value_62 is None:
                    raise PortableFault(1, None)
                value_65 = value_62.invoke(value_63, value_64)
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
                        value_66 = _Vector([], 0)
                        local_t2p_l78_74f2c69a00_66 = _roots.bind(_Cell(value_66))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = _roots.keep(local_t2p_l78_74f2c69a00_66)
                    value_69 = value_68
                local_t2p_l79_e582939d8a_69 = _roots.bind(_Cell(value_69))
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
                value_71 = local_t2p_l72_8a8b358134_0.get()
                _stmt_stack[-1].append(value_71)
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                _stmt_stack[-1].append(value_72)
                value_73 = (value_72._fields[11].get() if value_72._addressed & (1 << 11) else value_72._fields[11])
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l76_7abea40ec6_16
                value_75 = local_t2p_l77_93acd82ba8_17
                if value_73 is None:
                    raise PortableFault(1, None)
                value_76 = value_73.invoke(value_74, value_75)
                _stmt_stack[-1].append(value_76)
                local_t2p_l80_57d75c6e32_76 = value_76
                _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_76)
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
                    local_t2p_l81_ac80d6242e_77 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_79 = local_t2p_l81_ac80d6242e_77
                            value_80 = local_t2p_l80_57d75c6e32_76
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            value_82 = len(value_81.cells)
                            value_83 = int(value_82) & ((1 << 64) - 1)
                            value_84 = float(value_83)
                            value_85 = value_79 < value_84
                            value_86 = value_85
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_86:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_87 = local_t2p_l80_57d75c6e32_76
                                    if value_87 is None:
                                        raise PortableFault(1, None)
                                    value_88 = value_87.get()
                                    value_89 = local_t2p_l81_ac80d6242e_77
                                    value_90 = value_89
                                    if math.isnan(value_90):
                                        value_90 = 0
                                    elif math.isinf(value_90):
                                        value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                                    else:
                                        value_90 = int(value_90)
                                    value_91 = int(value_90) & ((1 << 64) - 1)
                                    if value_91 < 0 or value_91 >= len(value_88.cells):
                                        raise PortableFault(1, None)
                                    value_92 = value_88.cells[value_91].get()
                                    local_t2p_l82_620cd159b2_92 = _roots.bind(_Cell(value_92))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_94 = local_t2p_l82_620cd159b2_92.get()
                                    _stmt_stack[-1].append(value_94)
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.get()
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = (value_95._fields[13].get() if value_95._addressed & (1 << 13) else value_95._fields[13])
                                    value_97 = value_96
                                    if not value_96:
                                        value_98 = local_t2p_l82_620cd159b2_92.get()
                                        _stmt_stack[-1].append(value_98)
                                        if value_98 is None:
                                            raise PortableFault(1, None)
                                        value_99 = value_98.get()
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = (value_99._fields[6].get() if value_99._addressed & (1 << 6) else value_99._fields[6])
                                        value_97 = value_100
                                    if value_97:
                                        def value_101():
                                            nonlocal local_t2p_l76_7abea40ec6_16, local_t2p_l77_93acd82ba8_17, local_t2p_l81_ac80d6242e_77
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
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
                                        value_101()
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
                                    value_102 = local_t2p_l77_93acd82ba8_17
                                    if value_102:
                                        value_104 = local_t2p_l72_8a8b358134_0.get()
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = _Cell(value_104)
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = local_t2p_l82_620cd159b2_92.get()
                                        _stmt_stack[-1].append(value_106)
                                        if value_106 is None:
                                            raise PortableFault(1, None)
                                        value_107 = value_106.get()
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = (value_107._fields[3].get() if value_107._addressed & (1 << 3) else value_107._fields[3])
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = local_t2p_l76_7abea40ec6_16
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = fn_t2p_rt_browser_animation_ts_inSubtree_13_9d7d63f825(state, value_105, value_109, value_111)
                                        value_103 = value_112
                                    else:
                                        value_113 = local_t2p_l82_620cd159b2_92.get()
                                        _stmt_stack[-1].append(value_113)
                                        if value_113 is None:
                                            raise PortableFault(1, None)
                                        value_114 = value_113.get()
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = (value_114._fields[3].get() if value_114._addressed & (1 << 3) else value_114._fields[3])
                                        value_116 = local_t2p_l76_7abea40ec6_16
                                        value_117 = value_115 == value_116
                                        value_103 = value_117
                                    if value_103:
                                        def value_118():
                                            nonlocal local_t2p_l76_7abea40ec6_16, local_t2p_l77_93acd82ba8_17, local_t2p_l81_ac80d6242e_77
                                            with _roots.heap.statement_context:
                                                value_119 = local_t2p_l82_620cd159b2_92.get()
                                                _stmt_stack[-1].append(value_119)
                                                value_120 = _Cell(value_119)
                                                _stmt_stack[-1].append(value_120)
                                                value_121 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_120)
                                                value_122 = value_121
                                                if value_121:
                                                    value_123 = local_t2p_l82_620cd159b2_92.get()
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = _Cell(value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_a1ca0f458b(state, value_124)
                                                    value_126 = value_125 < 0.0
                                                    value_122 = value_126
                                                if value_122:
                                                    with _roots.heap.statement_context:
                                                        value_127 = _Cell("t2p: out-of-effect animation enumeration needs its native phase profile")
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        _roots.operands[0].append(value_128)
                                                        return (value_128,)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_129 = local_t2p_l79_e582939d8a_69.get()
                                                _stmt_stack[-1].append(value_129)
                                                if value_129 is None:
                                                    raise PortableFault(1, None)
                                                value_130 = value_129.get()
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = local_t2p_l82_620cd159b2_92.get()
                                                _stmt_stack[-1].append(value_131)
                                                if value_131 is None:
                                                    raise PortableFault(1, None)
                                                value_132 = value_131.get()
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = (value_132._fields[1].get() if value_132._addressed & (1 << 1) else value_132._fields[1])
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = value_130.capacity
                                                try:
                                                    value_130.cells.append(_Cell(value_133))
                                                    value_135 = len(value_130.cells)
                                                    value_130.capacity = value_134 if value_135 <= value_134 else max(value_135, max(1, value_134 * 2))
                                                    if value_130.capacity != value_134:
                                                        value_130.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        _forwarded = value_118()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_136 = local_t2p_l81_ac80d6242e_77
                                value_137 = value_136 + 1.0
                                local_t2p_l81_ac80d6242e_77 = value_137
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_138 = local_t2p_l79_e582939d8a_69.get()
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_139)
                _stmt_stack[-1].append(value_140)
                _roots.operands[0].append(value_140)
                return value_140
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
