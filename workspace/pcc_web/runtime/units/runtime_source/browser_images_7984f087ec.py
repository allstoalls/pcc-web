# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_images_ts_JsImageRequest__04760c6072(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f696d616765735f7473_s4a73496d616765526571756573745f31303438"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_id_a56145270c(self):
        return self._cell(0)

    @property
    def _slot_node_545ea53846(self):
        return self._cell(1)

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(2)

class Type_t2p_rt_browser_images_ts_ImageState_1111_e3f64884d6(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f696d616765735f7473_s496d61676553746174655f31313131"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(1)

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(2)

    @property
    def _slot_current_97b0560280(self):
        return self._cell(3)

    @property
    def _slot_complete_eebbf6457e(self):
        return self._cell(4)

    @property
    def _slot_width_dec0f004ea(self):
        return self._cell(5)

    @property
    def _slot_height_39e0f5efdc(self):
        return self._cell(6)

    @property
    def _slot_failed_5d28a90f44(self):
        return self._cell(7)

    @property
    def _slot_decoders_795b822f98(self):
        return self._cell(8)

class Type_t2p_rt_browser_images_ts_ImageCompletion_281b8f366f(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f696d616765735f7473_s496d616765436f6d706c6574696f6e5f31323738"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(0)

    @property
    def _slot_url_28e5ebabd9(self):
        return self._cell(1)

    @property
    def _slot_width_dec0f004ea(self):
        return self._cell(2)

    @property
    def _slot_height_39e0f5efdc(self):
        return self._cell(3)

    @property
    def _slot_ok_2689367b20(self):
        return self._cell(4)

class Type_t2p_rt_browser_images_ts_JsBrowserImages_b3dbaa70df(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f696d616765735f7473_s4a7342726f77736572496d616765735f31333835"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_constructor_e3c1703abf(self):
        return self._cell(1)

    @property
    def _slot_states_923b4b90ea(self):
        return self._cell(2)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(3)

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(4)

    @property
    def _slot_nextId_8570b7151a(self):
        return self._cell(5)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(6)

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(7)

    @property
    def _slot_resolve_fdf09cdfc2(self):
        return self._cell(8)

_linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486 = False
def fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486"
    global _linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1_135d58562b_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2_2f5406a576_2.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_11, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l3_4724bf89c3_16 = value_16
                _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l3_4724bf89c3_16
                value_19 = value_18.tag
                value_20 = value_19 == 4
                if value_20:
                    value_22 = local_t2p_l3_4724bf89c3_16
                    if value_22.tag != 4:
                        raise PortableFault(1, None)
                    value_23 = value_22._read(0)
                    value_21 = value_23
                else:
                    value_21 = ""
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

def fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1):
    "Generated function: fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1"
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6_67104717c4_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l6_67104717c4_2
                            value_5 = local_t2p_l4_683efe3e44_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l4_683efe3e44_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l6_67104717c4_2
                                value_19 = value_18
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l5_b0cb50bf84_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l4_683efe3e44_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = local_t2p_l6_67104717c4_2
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
                                        value_33 = value_29.cells[value_32].get()
                                        _roots.operands[0].append(value_33)
                                        return value_33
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_34 = local_t2p_l6_67104717c4_2
                                value_35 = value_34 + 1.0
                                local_t2p_l6_67104717c4_2 = value_35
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
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l5_b0cb50bf84_1.get()
                        with _roots.heap.scope_context:
                            try:
                                value_37 = _Vector([], 0)
                                local_t2p_l7_cf2c831fd4_37 = _roots.bind(_Cell(value_37))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_39 = _roots.keep(local_t2p_l7_cf2c831fd4_37)
                            value_40 = value_39
                        value_41 = _roots.keep(Type_t2p_rt_browser_images_ts_ImageState_1111_e3f64884d6(value_36, 0.0, "", "", True, 0.0, 0.0, False, value_40))
                        local_t2p_l8_73d7c64049_41 = _roots.bind(_Cell(value_41))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l8_73d7c64049_41)
                    value_44 = value_43
                local_t2p_l9_48b1474cb7_44 = value_44
                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_44)
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_46)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                _stmt_stack[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l9_48b1474cb7_44
                value_51 = value_49.capacity
                try:
                    value_49.cells.append(_Cell(value_50))
                    value_52 = len(value_49.cells)
                    value_49.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                    if value_49.capacity != value_51:
                        value_49.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l9_48b1474cb7_44
                _roots.operands[0].append(value_53)
                return value_53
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

_linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9 = False
def fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9"
    global _linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9, unit_232313f05355, unit_557cc4ea44b0, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9 = True
    with state._heap.frame(state, (local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l11_3de17e38ad_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("Element")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_8, value_10, value_11)
                local_t2p_l12_ce5cecb714_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12_ce5cecb714_12
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l13_7c5e0b83ce_24 = value_24
                _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l13_7c5e0b83ce_24
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                value_29 = value_28 != "img"
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l13_7c5e0b83ce_24
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
                    value_34 = value_33 != "http://www.w3.org/1999/xhtml"
                    value_30 = value_34
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_35 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_35)
                        _stmt_stack[-1].append(value_36)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_37 = -(1.0)
                        return value_37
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
                value_38 = local_t2p_l12_ce5cecb714_12
                return value_38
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

def fn_t2p_rt_browser_images_ts_dimension_2455__d42013da79(state, local_t2p_l14_1e0578a88a_0) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_dimension_2455__d42013da79"
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l14_1e0578a88a_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l15_c11a0aeb31_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l15_c11a0aeb31_5)
                    value_8 = value_7
                local_t2p_l16_0ee134e0ea_8 = value_8
                _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_8)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l17_abcbcd630c_9 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l18_8601e4b9fd_10 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l19_4c1a73dcb3_11 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_13 = local_t2p_l17_abcbcd630c_9
                        value_14 = local_t2p_l16_0ee134e0ea_8
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        value_16 = len(value_15.cells)
                        value_17 = int(value_16) & ((1 << 64) - 1)
                        value_18 = float(value_17)
                        value_19 = value_13 < value_18
                        value_20 = value_19
                        if value_19:
                            value_21 = local_t2p_l16_0ee134e0ea_8
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = local_t2p_l17_abcbcd630c_9
                            value_24 = value_23
                            if math.isnan(value_24):
                                value_24 = 0
                            elif math.isinf(value_24):
                                value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                            else:
                                value_24 = int(value_24)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            if value_25 < 0 or value_25 >= len(value_22.cells):
                                raise PortableFault(1, None)
                            value_26 = value_22.cells[value_25].get()
                            value_27 = value_26 == 32.0
                            value_28 = value_27
                            if not value_27:
                                value_29 = local_t2p_l16_0ee134e0ea_8
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                value_31 = local_t2p_l17_abcbcd630c_9
                                value_32 = value_31
                                if math.isnan(value_32):
                                    value_32 = 0
                                elif math.isinf(value_32):
                                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                else:
                                    value_32 = int(value_32)
                                value_33 = int(value_32) & ((1 << 64) - 1)
                                if value_33 < 0 or value_33 >= len(value_30.cells):
                                    raise PortableFault(1, None)
                                value_34 = value_30.cells[value_33].get()
                                value_35 = value_34 == 9.0
                                value_28 = value_35
                            value_36 = value_28
                            if not value_28:
                                value_37 = local_t2p_l16_0ee134e0ea_8
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                value_39 = local_t2p_l17_abcbcd630c_9
                                value_40 = value_39
                                if math.isnan(value_40):
                                    value_40 = 0
                                elif math.isinf(value_40):
                                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                else:
                                    value_40 = int(value_40)
                                value_41 = int(value_40) & ((1 << 64) - 1)
                                if value_41 < 0 or value_41 >= len(value_38.cells):
                                    raise PortableFault(1, None)
                                value_42 = value_38.cells[value_41].get()
                                value_43 = value_42 == 10.0
                                value_36 = value_43
                            value_44 = value_36
                            if not value_36:
                                value_45 = local_t2p_l16_0ee134e0ea_8
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                value_47 = local_t2p_l17_abcbcd630c_9
                                value_48 = value_47
                                if math.isnan(value_48):
                                    value_48 = 0
                                elif math.isinf(value_48):
                                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                else:
                                    value_48 = int(value_48)
                                value_49 = int(value_48) & ((1 << 64) - 1)
                                if value_49 < 0 or value_49 >= len(value_46.cells):
                                    raise PortableFault(1, None)
                                value_50 = value_46.cells[value_49].get()
                                value_51 = value_50 == 13.0
                                value_44 = value_51
                            value_52 = value_44
                            if not value_44:
                                value_53 = local_t2p_l16_0ee134e0ea_8
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                value_55 = local_t2p_l17_abcbcd630c_9
                                value_56 = value_55
                                if math.isnan(value_56):
                                    value_56 = 0
                                elif math.isinf(value_56):
                                    value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                else:
                                    value_56 = int(value_56)
                                value_57 = int(value_56) & ((1 << 64) - 1)
                                if value_57 < 0 or value_57 >= len(value_54.cells):
                                    raise PortableFault(1, None)
                                value_58 = value_54.cells[value_57].get()
                                value_59 = value_58 == 12.0
                                value_52 = value_59
                            value_20 = value_52
                        value_60 = value_20
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_60:
                        break
                    try:
                        try:
                            value_61 = local_t2p_l17_abcbcd630c_9
                            value_62 = value_61 + 1.0
                            local_t2p_l17_abcbcd630c_9 = value_62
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
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l17_abcbcd630c_9
                value_64 = local_t2p_l16_0ee134e0ea_8
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = len(value_65.cells)
                value_67 = int(value_66) & ((1 << 64) - 1)
                value_68 = float(value_67)
                value_69 = value_63 < value_68
                value_70 = value_69
                if value_69:
                    value_71 = local_t2p_l16_0ee134e0ea_8
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71.get()
                    _stmt_stack[-1].append(value_72)
                    value_73 = local_t2p_l17_abcbcd630c_9
                    value_74 = value_73
                    if math.isnan(value_74):
                        value_74 = 0
                    elif math.isinf(value_74):
                        value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                    else:
                        value_74 = int(value_74)
                    value_75 = int(value_74) & ((1 << 64) - 1)
                    if value_75 < 0 or value_75 >= len(value_72.cells):
                        raise PortableFault(1, None)
                    value_76 = value_72.cells[value_75].get()
                    value_77 = value_76 == 43.0
                    value_70 = value_77
                if value_70:
                    try:
                        value_78 = local_t2p_l17_abcbcd630c_9
                        value_79 = value_78 + 1.0
                        local_t2p_l17_abcbcd630c_9 = value_79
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
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_80 = local_t2p_l17_abcbcd630c_9
                            value_81 = local_t2p_l16_0ee134e0ea_8
                            if value_81 is None:
                                raise PortableFault(1, None)
                            value_82 = value_81.get()
                            value_83 = len(value_82.cells)
                            value_84 = int(value_83) & ((1 << 64) - 1)
                            value_85 = float(value_84)
                            value_86 = value_80 < value_85
                            value_87 = value_86
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_87:
                            break
                        try:
                            try:
                                value_88 = local_t2p_l16_0ee134e0ea_8
                                if value_88 is None:
                                    raise PortableFault(1, None)
                                value_89 = value_88.get()
                                value_90 = local_t2p_l17_abcbcd630c_9
                                value_91 = value_90
                                if math.isnan(value_91):
                                    value_91 = 0
                                elif math.isinf(value_91):
                                    value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                else:
                                    value_91 = int(value_91)
                                value_92 = int(value_91) & ((1 << 64) - 1)
                                if value_92 < 0 or value_92 >= len(value_89.cells):
                                    raise PortableFault(1, None)
                                value_93 = value_89.cells[value_92].get()
                                value_94 = value_93 - 48.0
                                local_t2p_l20_414de710bd_94 = value_94
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_96 = local_t2p_l20_414de710bd_94
                                value_97 = value_96 < 0.0
                                value_98 = value_97
                                if not value_97:
                                    value_99 = local_t2p_l20_414de710bd_94
                                    value_100 = value_99 > 9.0
                                    value_98 = value_100
                                if value_98:
                                    with _roots.heap.statement_context:
                                        raise _Break()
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
                                value_101 = local_t2p_l19_4c1a73dcb3_11
                                value_102 = value_101 + 1.0
                                local_t2p_l19_4c1a73dcb3_11 = value_102
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_103 = local_t2p_l18_8601e4b9fd_10
                                value_104 = value_103 * 10.0
                                value_105 = local_t2p_l20_414de710bd_94
                                value_106 = value_104 + value_105
                                local_t2p_l18_8601e4b9fd_10 = value_106
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_107 = local_t2p_l18_8601e4b9fd_10
                                value_108 = value_107 > 2147483647.0
                                if value_108:
                                    try:
                                        return 0.0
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_109 = local_t2p_l17_abcbcd630c_9
                                value_110 = value_109 + 1.0
                                local_t2p_l17_abcbcd630c_9 = value_110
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
                value_111 = local_t2p_l19_4c1a73dcb3_11
                value_112 = value_111 == 0.0
                if value_112:
                    value_113 = 0.0
                else:
                    value_114 = local_t2p_l18_8601e4b9fd_10
                    value_113 = value_114
                return value_113
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016 = False
def fn_t2p_rt_browser_images_ts_width_2877____9c40372016(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_width_2877____9c40372016"
    global _linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016 = True
    with state._heap.frame(state, (local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21_5df930dc86_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l22_ac72df1520_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l23_70c7383ef8_2.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_11, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l24_80c640f929_16 = value_16
                _roots.scopes[-1].append(local_t2p_l24_80c640f929_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l24_80c640f929_16
                value_19 = value_18.tag
                value_20 = value_19 == 4
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l24_80c640f929_16
                        if value_21.tag != 4:
                            raise PortableFault(1, None)
                        value_22 = value_21._read(0)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = fn_t2p_rt_browser_images_ts_dimension_2455__d42013da79(state, value_23)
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
                value_25 = local_t2p_l21_5df930dc86_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l22_ac72df1520_1.get()
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_26, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l25_e68f9c066f_29 = value_29
                _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l23_70c7383ef8_2.get()
                value_32 = value_31 == "width"
                if value_32:
                    value_34 = local_t2p_l25_e68f9c066f_29
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = (value_35._fields[5].get() if value_35._addressed & (1 << 5) else value_35._fields[5])
                    value_33 = value_36
                else:
                    value_37 = local_t2p_l25_e68f9c066f_29
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = (value_38._fields[6].get() if value_38._addressed & (1 << 6) else value_38._fields[6])
                    value_33 = value_39
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a = False
def fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, local_t2p_l28_fa5f01525c_2, local_t2p_l29_4c5d1997b2_3) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_setDimension_31_851080887a"
    global _linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a, unit_51fda80c043a, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a = True
    with state._heap.frame(state, (local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, local_t2p_l28_fa5f01525c_2, local_t2p_l29_4c5d1997b2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l29_4c5d1997b2_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_6)
                local_t2p_l30_f4b3324412_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l30_f4b3324412_7
                value_10 = value_9 > 2147483647.0
                if value_10:
                    value_11 = 0.0
                else:
                    value_12 = local_t2p_l30_f4b3324412_7
                    value_11 = value_12
                local_t2p_l31_c45a39a612_12 = value_11
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l26_3953cfda15_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l27_bbe1d21ecf_1.get()
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l28_fa5f01525c_2.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = local_t2p_l31_c45a39a612_12
                        local_t2p_l32_adacdc6612_26 = value_26
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l32_adacdc6612_26
                    value_29 = value_28 == 0.0
                    if value_29:
                        value_30 = "0"
                    else:
                        value_31 = local_t2p_l32_adacdc6612_26
                        value_32 = _roots.keep(_t2p_float_text(value_31, 64, "Decimal"))
                        value_30 = value_32
                    value_33 = _roots.keep(value_30)
                value_34 = "" + value_33
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_21, value_23, value_25, value_35)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40 = False
def fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40"
    global _linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40 = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l34_ff37ecc8ca_1.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[8].get() if value_4._addressed & (1 << 8) else value_4._fields[8])
                local_t2p_l35_b2aa569bbd_5 = value_5
                _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_5)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l34_ff37ecc8ca_1.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l36_817f2a98e4_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l36_817f2a98e4_12)
                    value_15 = value_14
                if value_7 is not None:
                    raise value_7
                value_8._cell(8).value = value_15
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l37_91a9f6584d_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l37_91a9f6584d_15
                            value_18 = local_t2p_l35_b2aa569bbd_5
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l35_b2aa569bbd_5
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l37_91a9f6584d_15
                                value_28 = value_27
                                if math.isnan(value_28):
                                    value_28 = 0
                                elif math.isinf(value_28):
                                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                else:
                                    value_28 = int(value_28)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                if value_29 < 0 or value_29 >= len(value_26.cells):
                                    raise PortableFault(1, None)
                                value_30 = value_26.cells[value_29].get()
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_36 = local_t2p_l33_2273933e52_0.get()
                                        _stmt_stack[-1].append(value_36)
                                        if value_36 is None:
                                            raise PortableFault(1, None)
                                        value_37 = value_36.get()
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                                        _stmt_stack[-1].append(value_38)
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = _Cell("EncodingError")
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell("The source image cannot be decoded.")
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1ed7532854(state, value_41, value_42, value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _roots.keep(_Vector([value_45], 1))
                                        local_t2p_l38_1ba6fabe56_46 = _roots.bind(_Cell(value_46))
                                    value_48 = _roots.keep(local_t2p_l38_1ba6fabe56_46)
                                    value_49 = value_48
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_33, value_35, value_50)
                                _stmt_stack[-1].append(value_51)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_52 = local_t2p_l37_91a9f6584d_15
                                value_53 = value_52 + 1.0
                                local_t2p_l37_91a9f6584d_15 = value_53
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

_linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf = False
def fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf"
    global _linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf, unit_ac73ed8aef22, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf = True
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l41_2e65edf862_2.get()
                value_5 = value_4 != "src"
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l39_f5e4bdac94_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l40_8779ef86a9_1.get()
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_14, value_16)
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
                    value_20 = value_19 != "img"
                    value_6 = value_20
                if value_6:
                    try:
                        return None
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
                value_21 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[6].get() if value_22._addressed & (1 << 6) else value_22._fields[6])
                value_24 = not (value_23)
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("t2p: image source changed after document retirement")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_25)
                        _stmt_stack[-1].append(value_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return None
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
                value_27 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l40_8779ef86a9_1.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_28, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l42_cf6373f4d7_31 = value_31
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l42_cf6373f4d7_31
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40(state, value_34, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = None
                try:
                    value_40 = local_t2p_l42_cf6373f4d7_31
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_39 = value_41
                except PortableFault as value_42:
                    value_38 = value_42
                    value_39 = None
                value_43 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l40_8779ef86a9_1.get()
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("src")
                _stmt_stack[-1].append(value_47)
                value_48 = fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, value_44, value_46, value_47)
                if value_38 is not None:
                    raise value_38
                value_39._cell(2).value = value_48
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = None
                try:
                    value_51 = local_t2p_l42_cf6373f4d7_31
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    value_50 = value_52
                except PortableFault as value_53:
                    value_49 = value_53
                    value_50 = None
                if value_49 is not None:
                    raise value_49
                value_50._cell(3).value = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_54 = None
                try:
                    value_56 = local_t2p_l42_cf6373f4d7_31
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    value_55 = value_57
                except PortableFault as value_58:
                    value_54 = value_58
                    value_55 = None
                if value_54 is not None:
                    raise value_54
                value_55._cell(5).value = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_59 = None
                try:
                    value_61 = local_t2p_l42_cf6373f4d7_31
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                if value_59 is not None:
                    raise value_59
                value_60._cell(6).value = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_64 = None
                try:
                    value_66 = local_t2p_l42_cf6373f4d7_31
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66.get()
                    value_65 = value_67
                except PortableFault as value_68:
                    value_64 = value_68
                    value_65 = None
                if value_64 is not None:
                    raise value_64
                value_65._cell(7).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_69 = None
                try:
                    value_71 = local_t2p_l42_cf6373f4d7_31
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71.get()
                    value_70 = value_72
                except PortableFault as value_73:
                    value_69 = value_73
                    value_70 = None
                if value_69 is not None:
                    raise value_69
                value_70._cell(4).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = (value_75._fields[5].get() if value_75._addressed & (1 << 5) else value_75._fields[5])
                value_77 = value_76 >= 9007199254740991.0
                if value_77:
                    _stmt_stack.append([])
                    try:
                        value_78 = _Cell("t2p: image request identity exhausted")
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_78)
                        _stmt_stack[-1].append(value_79)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return None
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
                value_80 = None
                try:
                    value_82 = local_t2p_l39_f5e4bdac94_0.get()
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82.get()
                    value_81 = value_83
                except PortableFault as value_84:
                    value_80 = value_84
                    value_81 = None
                value_85 = local_t2p_l39_f5e4bdac94_0.get()
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                value_87 = (value_86._fields[5].get() if value_86._addressed & (1 << 5) else value_86._fields[5])
                value_88 = value_87 + 1.0
                if value_80 is not None:
                    raise value_80
                value_81._cell(5).value = value_88
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_89 = None
                try:
                    value_91 = local_t2p_l42_cf6373f4d7_31
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91.get()
                    value_90 = value_92
                except PortableFault as value_93:
                    value_89 = value_93
                    value_90 = None
                value_94 = local_t2p_l39_f5e4bdac94_0.get()
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94.get()
                value_96 = (value_95._fields[5].get() if value_95._addressed & (1 << 5) else value_95._fields[5])
                if value_89 is not None:
                    raise value_89
                value_90._cell(1).value = value_96
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_97 = local_t2p_l39_f5e4bdac94_0.get()
                        if value_97 is None:
                            raise PortableFault(1, None)
                        value_98 = value_97.get()
                        value_99 = (value_98._fields[5].get() if value_98._addressed & (1 << 5) else value_98._fields[5])
                        value_100 = local_t2p_l40_8779ef86a9_1.get()
                        value_101 = local_t2p_l42_cf6373f4d7_31
                        if value_101 is None:
                            raise PortableFault(1, None)
                        value_102 = value_101.get()
                        value_103 = (value_102._fields[2].get() if value_102._addressed & (1 << 2) else value_102._fields[2])
                        value_104 = Type_t2p_rt_browser_images_ts_JsImageRequest__04760c6072(value_99, value_100, value_103)
                        local_t2p_l43_afdf41e8b9_104 = _roots.bind(_Cell(value_104))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_106 = _roots.keep(local_t2p_l43_afdf41e8b9_104)
                    value_107 = value_106
                local_t2p_l44_98e87f3811_107 = value_107
                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_107)
            except (_Return, _Thrown) as _stmt_error:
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
                value_109 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_109)
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109.get()
                _stmt_stack[-1].append(value_110)
                value_111 = (value_110._fields[3].get() if value_110._addressed & (1 << 3) else value_110._fields[3])
                _stmt_stack[-1].append(value_111)
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l44_98e87f3811_107
                value_114 = value_112.capacity
                try:
                    value_112.cells.append(_Cell(value_113))
                    value_115 = len(value_112.cells)
                    value_112.capacity = value_114 if value_115 <= value_114 else max(value_115, max(1, value_114 * 2))
                    if value_112.capacity != value_114:
                        value_112.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_116)
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                _stmt_stack[-1].append(value_117)
                value_118 = (value_117._fields[7].get() if value_117._addressed & (1 << 7) else value_117._fields[7])
                _stmt_stack[-1].append(value_118)
                value_119 = local_t2p_l44_98e87f3811_107
                if value_118 is None:
                    raise PortableFault(1, None)
                value_120 = value_118.invoke(value_119)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab = False
def fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab(state, local_t2p_l45_43479e4ff3_0):
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab"
    global _linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab = True
    with state._heap.frame(state, (local_t2p_l45_43479e4ff3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l45_43479e4ff3_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_3)
                        with _roots.heap.scope_context:
                            try:
                                value_4 = _Vector([], 0)
                                local_t2p_l46_1d7e83e9bb_4 = _roots.bind(_Cell(value_4))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_6 = _roots.keep(local_t2p_l46_1d7e83e9bb_4)
                            value_7 = value_6
                        with _roots.heap.scope_context:
                            try:
                                value_8 = _Vector([], 0)
                                local_t2p_l47_e24738c294_8 = _roots.bind(_Cell(value_8))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_10 = _roots.keep(local_t2p_l47_e24738c294_8)
                            value_11 = value_10
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l48_6e13c3f6c3_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l48_6e13c3f6c3_12)
                            value_15 = value_14
                        def value_16():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9(state, _Cell(argument0))
                            def clone():
                                return value_16()
                            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9), (state, ))
                        value_17 = _roots.keep(value_16())
                        def value_18():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979(state, _Cell(argument0))
                            def clone():
                                return value_18()
                            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979), (state, ))
                        value_19 = _roots.keep(value_18())
                        value_20 = _roots.keep(Type_t2p_rt_browser_images_ts_JsBrowserImages_b3dbaa70df(value_2, value_3, value_7, value_11, value_15, 0.0, True, value_17, value_19))
                        local_t2p_l49_dfa465f779_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l49_dfa465f779_20)
                    value_23 = value_22
                local_t2p_l50_a93244f920_23 = value_23
                _roots.scopes[-1].append(local_t2p_l50_a93244f920_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l45_43479e4ff3_0.get()
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                local_t2p_l51_495981ac44_27 = value_27
                _roots.scopes[-1].append(local_t2p_l51_495981ac44_27)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l51_495981ac44_27
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("HTMLImageElement")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_30, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l52_4223434bf1_33 = value_33
                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l51_495981ac44_27
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("HTMLImageElement")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(False)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_36, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l53_5fc9cb59f5_39 = value_39
                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domImageC_4cbd4cb96d(state)
                _stmt_stack[-1].append(value_41)
                local_t2p_l54_0591951947_41 = value_41
                _roots.scopes[-1].append(local_t2p_l54_0591951947_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l54_0591951947_41
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l54_0591951947_41
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _stmt_stack[-1].append(value_48)
                value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_51()
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db), (state, ))
                value_52 = _roots.keep(value_51())
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l50_a93244f920_23
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l51_495981ac44_27
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                def value_58(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_59 = capture0.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture1.get()
                        value_62 = _Cell(value_61)
                        return value_58(value_60, value_62)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d), (state, capture0, capture1,))
                value_63 = _roots.keep(value_58(value_55, value_57))
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l54_0591951947_41
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSourceHostFunction_8437_76287ef64f(state, value_46, value_50, value_53, value_64, value_68)
                _stmt_stack[-1].append(value_69)
                local_t2p_l55_88de113ff7_69 = value_69
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_69)
            except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l55_88de113ff7_69
                value_72 = value_71.tag
                value_73 = value_72 == 7
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l55_88de113ff7_69
                        if value_74.tag != 7:
                            raise PortableFault(1, None)
                        value_75 = value_74._read(0)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("prototype")
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l52_4223434bf1_33
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(False)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(False)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(False)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_76, value_77, value_79, value_80, value_81, value_82)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_84 = None
                try:
                    value_86 = local_t2p_l50_a93244f920_23
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86.get()
                    value_85 = value_87
                except PortableFault as value_88:
                    value_84 = value_88
                    value_85 = None
                value_89 = local_t2p_l55_88de113ff7_69
                if value_84 is not None:
                    raise value_84
                value_85._cell(1).value = value_89
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = local_t2p_l53_5fc9cb59f5_39
                value_91 = value_90.tag
                value_92 = value_91 == 7
                if value_92:
                    with _roots.heap.scope_context:
                        try:
                            value_93 = local_t2p_l53_5fc9cb59f5_39
                            if value_93.tag != 7:
                                raise PortableFault(1, None)
                            value_94 = value_93._read(0)
                            if value_94 is None:
                                raise PortableFault(1, None)
                            value_95 = value_94.get()
                            value_96 = (value_95._fields[5].get() if value_95._addressed & (1 << 5) else value_95._fields[5])
                            value_97 = _storage._copy_1ace6f09ebc9cd(value_96, False)
                            local_t2p_l56_3eec12e389_97 = value_97
                            _roots.scopes[-1].append(local_t2p_l56_3eec12e389_97)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_99 = local_t2p_l56_3eec12e389_97
                            value_100 = _storage._read_tag_1ace6f09ebc9cd(value_99, _roots.operands[-1])
                            value_101 = value_100 == 10
                            if value_101:
                                _stmt_stack.append([])
                                try:
                                    value_102 = None
                                    try:
                                        value_104 = local_t2p_l53_5fc9cb59f5_39
                                        if value_104.tag != 7:
                                            raise PortableFault(1, None)
                                        value_105 = value_104._read(0)
                                        _stmt_stack[-1].append(value_105)
                                        if value_105 is None:
                                            raise PortableFault(1, None)
                                        value_106 = value_105.get()
                                        _stmt_stack[-1].append(value_106)
                                        value_103 = value_106
                                    except PortableFault as value_107:
                                        value_102 = value_107
                                        value_103 = None
                                    value_108 = local_t2p_l56_3eec12e389_97
                                    if value_108.tag != 10:
                                        raise PortableFault(1, None)
                                    value_109 = value_108.cells[0].get()
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = local_t2p_l56_3eec12e389_97
                                    if value_111.tag != 10:
                                        raise PortableFault(1, None)
                                    value_112 = value_111.cells[1].get()
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    def value_114():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_114()
                                        return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5), (state, ))
                                    value_115 = _roots.keep(value_114())
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = local_t2p_l56_3eec12e389_97
                                    if value_117.tag != 10:
                                        raise PortableFault(1, None)
                                    value_118 = value_117.cells[3].get()
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_110, value_113, value_116, value_119])
                                    _stmt_stack[-1].append(value_120)
                                    if value_102 is not None:
                                        raise value_102
                                    value_103._cell(5).value = _storage._store_1ace6f09ebc9cd(value_103._cell(5).value, value_120)
                                except (_Return, _Thrown) as _stmt_error:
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
                        value_121 = [_Cell(item) for item in ("alt", "src", "width", "height", "naturalWidth", "naturalHeight", "complete", "currentSrc",)]
                        value_122 = _Vector(value_121, 8)
                        local_t2p_l57_b6d032597d_122 = _roots.bind(_Cell(value_122))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_124 = _roots.keep(local_t2p_l57_b6d032597d_122)
                    value_125 = value_124
                local_t2p_l58_6c79e4146d_125 = value_125
                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_125)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l59_1390630493_126 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_128 = local_t2p_l59_1390630493_126
                            value_129 = local_t2p_l58_6c79e4146d_125
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129.get()
                            value_131 = len(value_130.cells)
                            value_132 = int(value_131) & ((1 << 64) - 1)
                            value_133 = float(value_132)
                            value_134 = value_128 < value_133
                            value_135 = value_134
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_135:
                            break
                        try:
                            try:
                                value_136 = local_t2p_l58_6c79e4146d_125
                                if value_136 is None:
                                    raise PortableFault(1, None)
                                value_137 = value_136.get()
                                value_138 = local_t2p_l59_1390630493_126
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
                                local_t2p_l60_9f8a8b22eb_141 = value_141
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l52_4223434bf1_33
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell("HTMLImageElement.prototype")
                                _stmt_stack[-1].append(value_145)
                                value_146 = local_t2p_l60_9f8a8b22eb_141
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell("get")
                                _stmt_stack[-1].append(value_148)
                                value_149 = local_t2p_l50_a93244f920_23
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = local_t2p_l60_9f8a8b22eb_141
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                def value_153(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_154 = capture0.get()
                                        value_155 = _Cell(value_154)
                                        value_156 = capture1.get()
                                        value_157 = _Cell(value_156)
                                        return value_153(value_155, value_157)
                                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046), (state, capture0, capture1,))
                                value_158 = _roots.keep(value_153(value_150, value_152))
                                value_159 = _Cell(value_158)
                                _stmt_stack[-1].append(value_159)
                                value_160 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_144, value_145, value_147, value_148, value_159)
                                _stmt_stack[-1].append(value_160)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_161 = local_t2p_l60_9f8a8b22eb_141
                                value_162 = value_161 == "alt"
                                value_163 = value_162
                                if not value_162:
                                    value_164 = local_t2p_l60_9f8a8b22eb_141
                                    value_165 = value_164 == "src"
                                    value_163 = value_165
                                value_166 = value_163
                                if not value_163:
                                    value_167 = local_t2p_l60_9f8a8b22eb_141
                                    value_168 = value_167 == "width"
                                    value_166 = value_168
                                value_169 = value_166
                                if not value_166:
                                    value_170 = local_t2p_l60_9f8a8b22eb_141
                                    value_171 = value_170 == "height"
                                    value_169 = value_171
                                if value_169:
                                    with _roots.heap.statement_context:
                                        value_172 = local_t2p_l52_4223434bf1_33
                                        value_173 = _Cell(value_172)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = _Cell("HTMLImageElement.prototype")
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = local_t2p_l60_9f8a8b22eb_141
                                        value_176 = _Cell(value_175)
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = _Cell("set")
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = local_t2p_l50_a93244f920_23
                                        value_179 = _Cell(value_178)
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = local_t2p_l51_495981ac44_27
                                        value_181 = _Cell(value_180)
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = local_t2p_l60_9f8a8b22eb_141
                                        value_183 = _Cell(value_182)
                                        _stmt_stack[-1].append(value_183)
                                        def value_184(capture0, capture1, capture2):
                                            def invoke(argument3, argument4):
                                                return fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_185 = capture0.get()
                                                value_186 = _Cell(value_185)
                                                value_187 = capture1.get()
                                                value_188 = _Cell(value_187)
                                                value_189 = capture2.get()
                                                value_190 = _Cell(value_189)
                                                return value_184(value_186, value_188, value_190)
                                            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01), (state, capture0, capture1, capture2,))
                                        value_191 = _roots.keep(value_184(value_179, value_181, value_183))
                                        value_192 = _Cell(value_191)
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_173, value_174, value_176, value_177, value_192)
                                        _stmt_stack[-1].append(value_193)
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
                                value_194 = local_t2p_l59_1390630493_126
                                value_195 = value_194 + 1.0
                                local_t2p_l59_1390630493_126 = value_195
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
                value_196 = local_t2p_l52_4223434bf1_33
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell("HTMLImageElement.prototype")
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell("decode")
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell("value")
                _stmt_stack[-1].append(value_200)
                value_201 = local_t2p_l50_a93244f920_23
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = local_t2p_l51_495981ac44_27
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                def value_205(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_206 = capture0.get()
                        value_207 = _Cell(value_206)
                        value_208 = capture1.get()
                        value_209 = _Cell(value_208)
                        return value_205(value_207, value_209)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa), (state, capture0, capture1,))
                value_210 = _roots.keep(value_205(value_202, value_204))
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_197, value_198, value_199, value_200, value_211)
                _stmt_stack[-1].append(value_212)
            except (_Return, _Thrown) as _stmt_error:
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
                value_213 = local_t2p_l51_495981ac44_27
                if value_213 is None:
                    raise PortableFault(1, None)
                value_214 = value_213.get()
                value_215 = (value_214._fields[0].get() if value_214._addressed & (1 << 0) else value_214._fields[0])
                if value_215 is None:
                    raise PortableFault(1, None)
                value_216 = value_215.get()
                value_217 = (value_216._fields[6].get() if value_216._addressed & (1 << 6) else value_216._fields[6])
                local_t2p_l61_2f58a2b6a6_217 = value_217
                _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_217)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_219 = None
                try:
                    value_221 = local_t2p_l51_495981ac44_27
                    if value_221 is None:
                        raise PortableFault(1, None)
                    value_222 = value_221.get()
                    _stmt_stack[-1].append(value_222)
                    value_223 = (value_222._fields[0].get() if value_222._addressed & (1 << 0) else value_222._fields[0])
                    _stmt_stack[-1].append(value_223)
                    if value_223 is None:
                        raise PortableFault(1, None)
                    value_224 = value_223.get()
                    _stmt_stack[-1].append(value_224)
                    value_220 = value_224
                except PortableFault as value_225:
                    value_219 = value_225
                    value_220 = None
                value_226 = local_t2p_l50_a93244f920_23
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = local_t2p_l61_2f58a2b6a6_217
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                def value_230(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_231 = capture0.get()
                        value_232 = _Cell(value_231)
                        value_233 = capture1.get()
                        value_234 = value_233.clone() if value_233 is not None else None
                        value_235 = _Cell(value_234)
                        return value_230(value_232, value_235)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248), (state, capture0, capture1,))
                value_236 = _roots.keep(value_230(value_227, value_229))
                if value_219 is not None:
                    raise value_219
                value_220._cell(6).value = value_236
            except (_Return, _Thrown) as _stmt_error:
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
                value_237 = local_t2p_l50_a93244f920_23
                _roots.operands[0].append(value_237)
                return value_237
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

_linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15 = False
def fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, local_t2p_l65_f9c133897b_3, local_t2p_l66_5e235f308e_4, local_t2p_l67_c324e1f797_5) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15"
    global _linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15 = True
    with state._heap.frame(state, (local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, local_t2p_l65_f9c133897b_3, local_t2p_l66_5e235f308e_4, local_t2p_l67_c324e1f797_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l62_b3013a9588_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                value_10 = not (value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("t2p: image completion after document retirement")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_11)
                        _stmt_stack[-1].append(value_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return None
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l68_7c1e8a52bd_12 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_14 = local_t2p_l68_7c1e8a52bd_12
                            value_15 = local_t2p_l62_b3013a9588_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = len(value_18.cells)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            value_21 = float(value_20)
                            value_22 = value_14 < value_21
                            value_23 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_23:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_24 = local_t2p_l62_b3013a9588_0.get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l68_7c1e8a52bd_12
                                value_29 = value_28
                                if math.isnan(value_29):
                                    value_29 = 0
                                elif math.isinf(value_29):
                                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                else:
                                    value_29 = int(value_29)
                                value_30 = int(value_29) & ((1 << 64) - 1)
                                if value_30 < 0 or value_30 >= len(value_27.cells):
                                    raise PortableFault(1, None)
                                value_31 = value_27.cells[value_30].get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                value_34 = local_t2p_l63_db453540ac_1.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                                value_37 = value_33 == value_36
                                value_38 = value_37
                                if value_37:
                                    value_39 = local_t2p_l62_b3013a9588_0.get()
                                    _stmt_stack[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
                                    _stmt_stack[-1].append(value_41)
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l68_7c1e8a52bd_12
                                    value_44 = value_43
                                    if math.isnan(value_44):
                                        value_44 = 0
                                    elif math.isinf(value_44):
                                        value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                    else:
                                        value_44 = int(value_44)
                                    value_45 = int(value_44) & ((1 << 64) - 1)
                                    if value_45 < 0 or value_45 >= len(value_42.cells):
                                        raise PortableFault(1, None)
                                    value_46 = value_42.cells[value_45].get()
                                    _stmt_stack[-1].append(value_46)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                    value_49 = local_t2p_l63_db453540ac_1.get()
                                    _stmt_stack[-1].append(value_49)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                                    value_52 = value_48 == value_51
                                    value_38 = value_52
                                value_53 = value_38
                                if value_38:
                                    value_54 = local_t2p_l62_b3013a9588_0.get()
                                    _stmt_stack[-1].append(value_54)
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = (value_55._fields[3].get() if value_55._addressed & (1 << 3) else value_55._fields[3])
                                    _stmt_stack[-1].append(value_56)
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l68_7c1e8a52bd_12
                                    value_59 = value_58
                                    if math.isnan(value_59):
                                        value_59 = 0
                                    elif math.isinf(value_59):
                                        value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                    else:
                                        value_59 = int(value_59)
                                    value_60 = int(value_59) & ((1 << 64) - 1)
                                    if value_60 < 0 or value_60 >= len(value_57.cells):
                                        raise PortableFault(1, None)
                                    value_61 = value_57.cells[value_60].get()
                                    _stmt_stack[-1].append(value_61)
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
                                    value_64 = local_t2p_l63_db453540ac_1.get()
                                    _stmt_stack[-1].append(value_64)
                                    if value_64 is None:
                                        raise PortableFault(1, None)
                                    value_65 = value_64.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                                    value_67 = value_63 == value_66
                                    value_53 = value_67
                                if value_53:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_68():
                                                nonlocal local_t2p_l68_7c1e8a52bd_12
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_69 = _Vector([], 0)
                                                        local_t2p_l69_b7c6e616fa_69 = _roots.bind(_Cell(value_69))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_71 = _roots.keep(local_t2p_l69_b7c6e616fa_69)
                                                    value_72 = value_71
                                                return value_72
                                            value_73 = _roots.keep(value_68())
                                            local_t2p_l70_df915044d4_73 = _roots.bind(_Cell(value_73))
                                        with _roots.heap.statement_context:
                                            def value_75():
                                                nonlocal local_t2p_l68_7c1e8a52bd_12
                                                try:
                                                    local_t2p_l71_410ee583b3_75 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_77 = local_t2p_l71_410ee583b3_75
                                                            value_78 = local_t2p_l62_b3013a9588_0.get()
                                                            if value_78 is None:
                                                                raise PortableFault(1, None)
                                                            value_79 = value_78.get()
                                                            value_80 = (value_79._fields[3].get() if value_79._addressed & (1 << 3) else value_79._fields[3])
                                                            if value_80 is None:
                                                                raise PortableFault(1, None)
                                                            value_81 = value_80.get()
                                                            value_82 = len(value_81.cells)
                                                            value_83 = int(value_82) & ((1 << 64) - 1)
                                                            value_84 = float(value_83)
                                                            value_85 = value_77 < value_84
                                                            value_86 = value_85
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_86:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_87 = local_t2p_l71_410ee583b3_75
                                                                value_88 = local_t2p_l68_7c1e8a52bd_12
                                                                value_89 = value_87 != value_88
                                                                if value_89:
                                                                    with _roots.heap.statement_context:
                                                                        value_90 = local_t2p_l70_df915044d4_73.get()
                                                                        _stmt_stack[-1].append(value_90)
                                                                        if value_90 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_91 = value_90.get()
                                                                        _stmt_stack[-1].append(value_91)
                                                                        value_92 = local_t2p_l62_b3013a9588_0.get()
                                                                        _stmt_stack[-1].append(value_92)
                                                                        if value_92 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_93 = value_92.get()
                                                                        _stmt_stack[-1].append(value_93)
                                                                        value_94 = (value_93._fields[3].get() if value_93._addressed & (1 << 3) else value_93._fields[3])
                                                                        _stmt_stack[-1].append(value_94)
                                                                        if value_94 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_95 = value_94.get()
                                                                        _stmt_stack[-1].append(value_95)
                                                                        value_96 = local_t2p_l71_410ee583b3_75
                                                                        value_97 = value_96
                                                                        if math.isnan(value_97):
                                                                            value_97 = 0
                                                                        elif math.isinf(value_97):
                                                                            value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                                                        else:
                                                                            value_97 = int(value_97)
                                                                        value_98 = int(value_97) & ((1 << 64) - 1)
                                                                        if value_98 < 0 or value_98 >= len(value_95.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_99 = value_95.cells[value_98].get()
                                                                        _stmt_stack[-1].append(value_99)
                                                                        value_100 = value_91.capacity
                                                                        try:
                                                                            value_91.cells.append(_Cell(value_99))
                                                                            value_101 = len(value_91.cells)
                                                                            value_91.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                                                                            if value_91.capacity != value_100:
                                                                                value_91.owner = object()
                                                                        except (MemoryError, OverflowError):
                                                                            raise PortableFault(1, None)
                                                                else:
                                                                    pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_102 = local_t2p_l71_410ee583b3_75
                                                                value_103 = value_102 + 1.0
                                                                local_t2p_l71_410ee583b3_75 = value_103
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_75()
                                        try:
                                            value_104 = None
                                            try:
                                                value_106 = local_t2p_l62_b3013a9588_0.get()
                                                if value_106 is None:
                                                    raise PortableFault(1, None)
                                                value_107 = value_106.get()
                                                value_105 = value_107
                                            except PortableFault as value_108:
                                                value_104 = value_108
                                                value_105 = None
                                            value_109 = local_t2p_l70_df915044d4_73.get()
                                            if value_104 is not None:
                                                raise value_104
                                            value_105._cell(3).value = value_109
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_110 = local_t2p_l65_f9c133897b_3.get()
                                            value_111 = value_110 < 0.0
                                            value_112 = value_111
                                            if not value_111:
                                                value_113 = local_t2p_l66_5e235f308e_4.get()
                                                value_114 = value_113 < 0.0
                                                value_112 = value_114
                                            value_115 = value_112
                                            if not value_112:
                                                value_116 = local_t2p_l65_f9c133897b_3.get()
                                                if 1.0 == 0.0:
                                                    value_117 = float('nan')
                                                else:
                                                    try:
                                                        value_117 = math.fmod(value_116, 1.0)
                                                    except ValueError:
                                                        value_117 = float('nan')
                                                value_118 = value_117 != 0.0
                                                value_115 = value_118
                                            value_119 = value_115
                                            if not value_115:
                                                value_120 = local_t2p_l66_5e235f308e_4.get()
                                                if 1.0 == 0.0:
                                                    value_121 = float('nan')
                                                else:
                                                    try:
                                                        value_121 = math.fmod(value_120, 1.0)
                                                    except ValueError:
                                                        value_121 = float('nan')
                                                value_122 = value_121 != 0.0
                                                value_119 = value_122
                                            value_123 = value_119
                                            if not value_119:
                                                value_124 = local_t2p_l67_c324e1f797_5.get()
                                                value_125 = value_124
                                                if value_124:
                                                    value_126 = local_t2p_l65_f9c133897b_3.get()
                                                    value_127 = value_126 == 0.0
                                                    value_128 = value_127
                                                    if not value_127:
                                                        value_129 = local_t2p_l66_5e235f308e_4.get()
                                                        value_130 = value_129 == 0.0
                                                        value_128 = value_130
                                                    value_125 = value_128
                                                value_123 = value_125
                                            if value_123:
                                                def value_131():
                                                    nonlocal local_t2p_l68_7c1e8a52bd_12
                                                    with _roots.heap.statement_context:
                                                        value_132 = _Cell("t2p: invalid native image completion dimensions")
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                value_131()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_134 = local_t2p_l62_b3013a9588_0.get()
                                            _stmt_stack[-1].append(value_134)
                                            if value_134 is None:
                                                raise PortableFault(1, None)
                                            value_135 = value_134.get()
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = (value_135._fields[4].get() if value_135._addressed & (1 << 4) else value_135._fields[4])
                                            _stmt_stack[-1].append(value_136)
                                            if value_136 is None:
                                                raise PortableFault(1, None)
                                            value_137 = value_136.get()
                                            _stmt_stack[-1].append(value_137)
                                            def value_138():
                                                nonlocal local_t2p_l68_7c1e8a52bd_12
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_139 = local_t2p_l63_db453540ac_1.get()
                                                        value_140 = local_t2p_l64_adcd6ff785_2.get()
                                                        value_141 = local_t2p_l65_f9c133897b_3.get()
                                                        value_142 = local_t2p_l66_5e235f308e_4.get()
                                                        value_143 = local_t2p_l67_c324e1f797_5.get()
                                                        value_144 = Type_t2p_rt_browser_images_ts_ImageCompletion_281b8f366f(value_139, value_140, value_141, value_142, value_143)
                                                        local_t2p_l72_8a8b358134_144 = _roots.bind(_Cell(value_144))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_146 = _roots.keep(local_t2p_l72_8a8b358134_144)
                                                    value_147 = value_146
                                                return value_147
                                            value_148 = _roots.keep(value_138())
                                            value_149 = value_137.capacity
                                            try:
                                                value_137.cells.append(_Cell(value_148))
                                                value_150 = len(value_137.cells)
                                                value_137.capacity = value_149 if value_150 <= value_149 else max(value_150, max(1, value_149 * 2))
                                                if value_137.capacity != value_149:
                                                    value_137.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        try:
                                            return None
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_151 = local_t2p_l68_7c1e8a52bd_12
                                value_152 = value_151 + 1.0
                                local_t2p_l68_7c1e8a52bd_12 = value_152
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
                value_153 = _Cell("t2p: image completion has no pending request")
                _stmt_stack[-1].append(value_153)
                value_154 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_153)
                _stmt_stack[-1].append(value_154)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_images_ts_jsBrowserImageT_37c0040d85(state, local_t2p_l73_0c46b7f83c_0) -> bool:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImageT_37c0040d85"
    with state._heap.frame(state, (local_t2p_l73_0c46b7f83c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l73_0c46b7f83c_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 == 0.0
                if value_9:
                    try:
                        return False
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
                value_10 = local_t2p_l73_0c46b7f83c_0.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = 0.0
                if math.isnan(value_14):
                    value_14 = 0
                elif math.isinf(value_14):
                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                else:
                    value_14 = int(value_14)
                value_15 = int(value_14) & ((1 << 64) - 1)
                if value_15 < 0 or value_15 >= len(value_13.cells):
                    raise PortableFault(1, None)
                value_16 = value_13.cells[value_15].get()
                local_t2p_l74_dfd2936577_16 = value_16
                _roots.scopes[-1].append(local_t2p_l74_dfd2936577_16)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l75_8904cfc5f1_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l75_8904cfc5f1_18)
                    value_21 = value_20
                local_t2p_l76_7abea40ec6_21 = value_21
                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_21)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l77_93acd82ba8_22 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_24 = local_t2p_l77_93acd82ba8_22
                            value_25 = local_t2p_l73_0c46b7f83c_0.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = (value_26._fields[4].get() if value_26._addressed & (1 << 4) else value_26._fields[4])
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_24 < value_31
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
                                value_34 = local_t2p_l76_7abea40ec6_21
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l73_0c46b7f83c_0.get()
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
                                _stmt_stack[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l77_93acd82ba8_22
                                value_41 = value_40
                                if math.isnan(value_41):
                                    value_41 = 0
                                elif math.isinf(value_41):
                                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                else:
                                    value_41 = int(value_41)
                                value_42 = int(value_41) & ((1 << 64) - 1)
                                if value_42 < 0 or value_42 >= len(value_39.cells):
                                    raise PortableFault(1, None)
                                value_43 = value_39.cells[value_42].get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = value_35.capacity
                                try:
                                    value_35.cells.append(_Cell(value_43))
                                    value_45 = len(value_35.cells)
                                    value_35.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                                    if value_35.capacity != value_44:
                                        value_35.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_46 = local_t2p_l77_93acd82ba8_22
                                value_47 = value_46 + 1.0
                                local_t2p_l77_93acd82ba8_22 = value_47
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
            try:
                value_48 = None
                try:
                    value_50 = local_t2p_l73_0c46b7f83c_0.get()
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50.get()
                    value_49 = value_51
                except PortableFault as value_52:
                    value_48 = value_52
                    value_49 = None
                value_53 = local_t2p_l76_7abea40ec6_21
                if value_48 is not None:
                    raise value_48
                value_49._cell(4).value = value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l73_0c46b7f83c_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l74_dfd2936577_16
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _stmt_stack[-1].append(value_57)
                value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                _stmt_stack[-1].append(value_58)
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _stmt_stack[-1].append(value_59)
                value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_55, value_61)
                _stmt_stack[-1].append(value_62)
                local_t2p_l78_74f2c69a00_62 = value_62
                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_62)
            except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l78_74f2c69a00_62
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                value_67 = local_t2p_l74_dfd2936577_16
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _stmt_stack[-1].append(value_68)
                value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                value_72 = value_66 != value_71
                if value_72:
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
            try:
                value_73 = None
                try:
                    value_75 = local_t2p_l78_74f2c69a00_62
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    value_74 = value_76
                except PortableFault as value_77:
                    value_73 = value_77
                    value_74 = None
                if value_73 is not None:
                    raise value_73
                value_74._cell(4).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_78 = None
                try:
                    value_80 = local_t2p_l78_74f2c69a00_62
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80.get()
                    value_79 = value_81
                except PortableFault as value_82:
                    value_78 = value_82
                    value_79 = None
                value_83 = local_t2p_l74_dfd2936577_16
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                value_85 = (value_84._fields[4].get() if value_84._addressed & (1 << 4) else value_84._fields[4])
                value_86 = not (value_85)
                if value_78 is not None:
                    raise value_78
                value_79._cell(7).value = value_86
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_87 = None
                try:
                    value_89 = local_t2p_l78_74f2c69a00_62
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89.get()
                    value_88 = value_90
                except PortableFault as value_91:
                    value_87 = value_91
                    value_88 = None
                value_92 = local_t2p_l74_dfd2936577_16
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                if value_87 is not None:
                    raise value_87
                value_88._cell(3).value = value_94
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = None
                try:
                    value_97 = local_t2p_l78_74f2c69a00_62
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_98 = value_97.get()
                    _stmt_stack[-1].append(value_98)
                    value_96 = value_98
                except PortableFault as value_99:
                    value_95 = value_99
                    value_96 = None
                value_100 = local_t2p_l74_dfd2936577_16
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100.get()
                _stmt_stack[-1].append(value_101)
                value_102 = (value_101._fields[4].get() if value_101._addressed & (1 << 4) else value_101._fields[4])
                if value_102:
                    value_104 = local_t2p_l74_dfd2936577_16
                    if value_104 is None:
                        raise PortableFault(1, None)
                    value_105 = value_104.get()
                    _stmt_stack[-1].append(value_105)
                    value_106 = (value_105._fields[2].get() if value_105._addressed & (1 << 2) else value_105._fields[2])
                    value_103 = value_106
                else:
                    value_103 = 0.0
                if value_95 is not None:
                    raise value_95
                value_96._cell(5).value = value_103
            except (_Return, _Thrown) as _stmt_error:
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
                value_107 = None
                try:
                    value_109 = local_t2p_l78_74f2c69a00_62
                    if value_109 is None:
                        raise PortableFault(1, None)
                    value_110 = value_109.get()
                    _stmt_stack[-1].append(value_110)
                    value_108 = value_110
                except PortableFault as value_111:
                    value_107 = value_111
                    value_108 = None
                value_112 = local_t2p_l74_dfd2936577_16
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112.get()
                _stmt_stack[-1].append(value_113)
                value_114 = (value_113._fields[4].get() if value_113._addressed & (1 << 4) else value_113._fields[4])
                if value_114:
                    value_116 = local_t2p_l74_dfd2936577_16
                    if value_116 is None:
                        raise PortableFault(1, None)
                    value_117 = value_116.get()
                    _stmt_stack[-1].append(value_117)
                    value_118 = (value_117._fields[3].get() if value_117._addressed & (1 << 3) else value_117._fields[3])
                    value_115 = value_118
                else:
                    value_115 = 0.0
                if value_107 is not None:
                    raise value_107
                value_108._cell(6).value = value_115
            except (_Return, _Thrown) as _stmt_error:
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
                value_119 = local_t2p_l73_0c46b7f83c_0.get()
                _stmt_stack[-1].append(value_119)
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                _stmt_stack[-1].append(value_120)
                value_121 = (value_120._fields[0].get() if value_120._addressed & (1 << 0) else value_120._fields[0])
                _stmt_stack[-1].append(value_121)
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121.get()
                _stmt_stack[-1].append(value_122)
                value_123 = (value_122._fields[6].get() if value_122._addressed & (1 << 6) else value_122._fields[6])
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l73_0c46b7f83c_0.get()
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l74_dfd2936577_16
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l78_74f2c69a00_62
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                def value_130(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79(state, capture0, capture1, capture2)
                    def clone():
                        value_131 = capture0.get()
                        value_132 = _Cell(value_131)
                        value_133 = capture1.get()
                        value_134 = _Cell(value_133)
                        value_135 = capture2.get()
                        value_136 = _Cell(value_135)
                        return value_130(value_132, value_134, value_136)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79), (state, capture0, capture1, capture2,))
                value_137 = _roots.keep(value_130(value_125, value_127, value_129))
                if value_123 is None:
                    raise PortableFault(1, None)
                value_138 = value_123.invoke(value_137)
                _stmt_stack[-1].append(value_138)
            except (_Return, _Thrown) as _stmt_error:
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
                return True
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

def fn_t2p_rt_browser_images_ts_jsBrowserImages_9baaf076e7(state, local_t2p_l79_e582939d8a_0) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImages_9baaf076e7"
    with state._heap.frame(state, (local_t2p_l79_e582939d8a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l79_e582939d8a_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(6).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l79_e582939d8a_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l80_57d75c6e32_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l80_57d75c6e32_12)
                    value_15 = value_14
                if value_7 is not None:
                    raise value_7
                value_8._cell(2).value = value_15
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = None
                try:
                    value_18 = local_t2p_l79_e582939d8a_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l81_ac80d6242e_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l81_ac80d6242e_21)
                    value_24 = value_23
                if value_16 is not None:
                    raise value_16
                value_17._cell(3).value = value_24
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = None
                try:
                    value_27 = local_t2p_l79_e582939d8a_0.get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                with _roots.heap.scope_context:
                    try:
                        value_30 = _Vector([], 0)
                        local_t2p_l82_620cd159b2_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l82_620cd159b2_30)
                    value_33 = value_32
                if value_25 is not None:
                    raise value_25
                value_26._cell(4).value = value_33
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8 = False
def fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, local_t2p_l83_8862fa430a_0) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8"
    global _linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8 = True
    with state._heap.frame(state, (local_t2p_l83_8862fa430a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l83_8862fa430a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 4
                if value_4:
                    try:
                        value_5 = local_t2p_l83_8862fa430a_0.get()
                        if value_5.tag != 4:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        return value_6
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
                value_7 = _Cell("t2p: image catalog text missing")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
                _stmt_stack[-1].append(value_8)
            except (_Return, _Thrown) as _stmt_error:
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
                return ""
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

_linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476 = False
def fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476(state, local_t2p_l84_b80febd6a6_0) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476"
    global _linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476 = True
    with state._heap.frame(state, (local_t2p_l84_b80febd6a6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l84_b80febd6a6_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 3
                if value_4:
                    try:
                        value_5 = local_t2p_l84_b80febd6a6_0.get()
                        if value_5.tag != 3:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        return value_6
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
                value_7 = _Cell("t2p: image catalog dimension missing")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
                _stmt_stack[-1].append(value_8)
            except (_Return, _Thrown) as _stmt_error:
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
                return 0.0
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

_linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f = False
def fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f(state, local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1):
    "Generated function: fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f"
    global _linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f, unit_3d0c4d3b503e, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f = True
    with state._heap.frame(state, (local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l87_b8501ed3b0_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        _stmt_stack.append([])
                        try:
                            value_4 = local_t2p_l87_b8501ed3b0_2
                            value_5 = local_t2p_l85_d19e62c43f_0.get()
                            _stmt_stack[-1].append(value_5)
                            value_6 = _Cell(value_5)
                            _stmt_stack[-1].append(value_6)
                            value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_6)
                            value_8 = value_4 < value_7
                            value_9 = value_8
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_9:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_10 = local_t2p_l85_d19e62c43f_0.get()
                                    _stmt_stack[-1].append(value_10)
                                    value_11 = _Cell(value_10)
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = local_t2p_l87_b8501ed3b0_2
                                    value_13 = _Cell(value_12)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_11, value_13)
                                    _stmt_stack[-1].append(value_14)
                                    local_t2p_l88_53a4f681e3_14 = _roots.bind(_Cell(value_14))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_16 = local_t2p_l86_e42fdd540d_1.get()
                                    value_17 = local_t2p_l88_53a4f681e3_14.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell(value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell("request")
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_21)
                                    value_23 = value_16 == value_22
                                    value_24 = value_23
                                    if not value_23:
                                        value_25 = local_t2p_l86_e42fdd540d_1.get()
                                        value_26 = local_t2p_l88_53a4f681e3_14.get()
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = _Cell(value_26)
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = _Cell("url")
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _Cell(value_29)
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_30)
                                        value_32 = value_25 == value_31
                                        value_24 = value_32
                                    if value_24:
                                        def value_33():
                                            nonlocal local_t2p_l87_b8501ed3b0_2
                                            with _roots.heap.statement_context:
                                                value_34 = local_t2p_l88_53a4f681e3_14.get()
                                                _stmt_stack[-1].append(value_34)
                                                _roots.operands[0].append(value_34)
                                                return (value_34,)
                                        _forwarded = value_33()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                value_35 = local_t2p_l87_b8501ed3b0_2
                                value_36 = value_35 + 1.0
                                local_t2p_l87_b8501ed3b0_2 = value_36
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
                value_37 = local_t2p_l86_e42fdd540d_1.get()
                value_38 = "t2p: image resource is outside the bound static catalog: " + value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_39)
                _stmt_stack[-1].append(value_40)
                _roots.operands[0].append(value_40)
                return value_40
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_images_ts_jsBrowserImageC_480e39a651(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImageC_480e39a651"
    with state._heap.frame(state, (local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l89_8ab40717a2_0.get()
                    _stmt_stack[-1].append(value_5)
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    _stmt_stack[-1].append(value_6)
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l90_7eadb0def4_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c(state, capture0, _Cell(argument1))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                        value_13 = _Cell(value_12)
                        return value_10(value_13)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c), (state, capture0,))
                value_14 = _roots.keep(value_10(value_9))
                if value_3 is not None:
                    raise value_3
                value_4._cell(8).value = value_14
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = None
                try:
                    value_17 = local_t2p_l89_8ab40717a2_0.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                value_20 = local_t2p_l89_8ab40717a2_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l90_7eadb0def4_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                        value_29 = _Cell(value_28)
                        return value_24(value_26, value_29)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac), (state, capture0, capture1,))
                value_30 = _roots.keep(value_24(value_21, value_23))
                if value_15 is not None:
                    raise value_15
                value_16._cell(7).value = value_30
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9(state, local_t2p_l91_73f9084c56_0) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9"
    with state._heap.frame(state, (local_t2p_l91_73f9084c56_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979(state, local_t2p_l92_887e886a3b_0) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979 = True
    with state._heap.frame(state, (local_t2p_l92_887e886a3b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: relative image URL needs its original document base/resource owner")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_2)
                _stmt_stack[-1].append(value_3)
            except (_Return, _Thrown) as _stmt_error:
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
                return ""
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db = True
    with state._heap.frame(state, (local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'Image': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1, local_t2p_l97_710aa6b62f_2, local_t2p_l98_fb80d8a83a_3):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d, unit_557cc4ea44b0, unit_aae94d9c4648
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d = True
    with state._heap.frame(state, (local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1, local_t2p_l97_710aa6b62f_2, local_t2p_l98_fb80d8a83a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l96_15cb31a92e_1.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("img")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("http://www.w3.org/1999/xhtml")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6(state, value_8, value_9, value_10)
                local_t2p_l99_92f082e013_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l96_15cb31a92e_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l99_92f082e013_11
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l100_b145b592de_17 = value_17
                _roots.scopes[-1].append(local_t2p_l100_b145b592de_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l98_fb80d8a83a_3.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_23 > 0.0
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l95_83189293b8_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l99_92f082e013_11
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("width")
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l98_fb80d8a83a_3.get()
                        _stmt_stack[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _stmt_stack[-1].append(value_31)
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
                        value_34 = value_31.cells[value_33].get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, value_26, value_28, value_29, value_35)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l98_fb80d8a83a_3.get()
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = len(value_38.cells)
                value_40 = int(value_39) & ((1 << 64) - 1)
                value_41 = float(value_40)
                value_42 = value_41 > 1.0
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l95_83189293b8_0.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l99_92f082e013_11
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("height")
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l98_fb80d8a83a_3.get()
                        _stmt_stack[-1].append(value_48)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = 1.0
                        if math.isnan(value_50):
                            value_50 = 0
                        elif math.isinf(value_50):
                            value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                        else:
                            value_50 = int(value_50)
                        value_51 = int(value_50) & ((1 << 64) - 1)
                        if value_51 < 0 or value_51 >= len(value_49.cells):
                            raise PortableFault(1, None)
                        value_52 = value_49.cells[value_51].get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, value_44, value_46, value_47, value_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_55 = local_t2p_l100_b145b592de_17
                _roots.operands[0].append(value_55)
                return value_55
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5 = True
    with state._heap.frame(state, (local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'HTMLImageElement': Illegal constructor")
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046 = True
    with state._heap.frame(state, (local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l103_c6600a5705_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l105_94afa48e74_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, value_6, value_8)
                local_t2p_l107_4e12ac27c8_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l103_c6600a5705_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l107_4e12ac27c8_9
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l108_d9cd7b3475_15 = value_15
                _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l104_7e36effbcb_1.get()
                value_18 = value_17 == "alt"
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l103_c6600a5705_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l107_4e12ac27c8_9
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("alt")
                        _stmt_stack[-1].append(value_23)
                        value_24 = fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, value_20, value_22, value_23)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_25)
                        _stmt_stack[-1].append(value_26)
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
                value_27 = local_t2p_l104_7e36effbcb_1.get()
                value_28 = value_27 == "src"
                if value_28:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l103_c6600a5705_0.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l107_4e12ac27c8_9
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("src")
                            _stmt_stack[-1].append(value_33)
                            value_34 = fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, value_30, value_32, value_33)
                            local_t2p_l109_9cb708f1bd_34 = value_34
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_36 = local_t2p_l109_9cb708f1bd_34
                                    value_37 = value_36.encode('utf-16-le')
                                    def value_38(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_39 = value_38(value_37)
                                    local_t2p_l110_ea352cdc7a_39 = _roots.bind(_Cell(value_39))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_41 = _roots.keep(local_t2p_l110_ea352cdc7a_39)
                                value_42 = value_41
                            local_t2p_l111_90fcc95819_42 = value_42
                            _roots.scopes[-1].append(local_t2p_l111_90fcc95819_42)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_44 = local_t2p_l109_9cb708f1bd_34
                            value_45 = value_44 == ""
                            value_46 = value_45
                            if not value_45:
                                value_47 = local_t2p_l111_90fcc95819_42
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = len(value_48.cells)
                                value_50 = int(value_49) & ((1 << 64) - 1)
                                value_51 = float(value_50)
                                value_52 = value_51 >= 5.0
                                value_53 = value_52
                                if value_52:
                                    value_54 = local_t2p_l111_90fcc95819_42
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = 0.0
                                    if math.isnan(value_56):
                                        value_56 = 0
                                    elif math.isinf(value_56):
                                        value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                    else:
                                        value_56 = int(value_56)
                                    value_57 = int(value_56) & ((1 << 64) - 1)
                                    if value_57 < 0 or value_57 >= len(value_55.cells):
                                        raise PortableFault(1, None)
                                    value_58 = value_55.cells[value_57].get()
                                    value_59 = value_58 == 100.0
                                    value_53 = value_59
                                value_60 = value_53
                                if value_53:
                                    value_61 = local_t2p_l111_90fcc95819_42
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = 1.0
                                    if math.isnan(value_63):
                                        value_63 = 0
                                    elif math.isinf(value_63):
                                        value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                                    else:
                                        value_63 = int(value_63)
                                    value_64 = int(value_63) & ((1 << 64) - 1)
                                    if value_64 < 0 or value_64 >= len(value_62.cells):
                                        raise PortableFault(1, None)
                                    value_65 = value_62.cells[value_64].get()
                                    value_66 = value_65 == 97.0
                                    value_60 = value_66
                                value_67 = value_60
                                if value_60:
                                    value_68 = local_t2p_l111_90fcc95819_42
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = 2.0
                                    if math.isnan(value_70):
                                        value_70 = 0
                                    elif math.isinf(value_70):
                                        value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                    else:
                                        value_70 = int(value_70)
                                    value_71 = int(value_70) & ((1 << 64) - 1)
                                    if value_71 < 0 or value_71 >= len(value_69.cells):
                                        raise PortableFault(1, None)
                                    value_72 = value_69.cells[value_71].get()
                                    value_73 = value_72 == 116.0
                                    value_67 = value_73
                                value_74 = value_67
                                if value_67:
                                    value_75 = local_t2p_l111_90fcc95819_42
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = 3.0
                                    if math.isnan(value_77):
                                        value_77 = 0
                                    elif math.isinf(value_77):
                                        value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                    else:
                                        value_77 = int(value_77)
                                    value_78 = int(value_77) & ((1 << 64) - 1)
                                    if value_78 < 0 or value_78 >= len(value_76.cells):
                                        raise PortableFault(1, None)
                                    value_79 = value_76.cells[value_78].get()
                                    value_80 = value_79 == 97.0
                                    value_74 = value_80
                                value_81 = value_74
                                if value_74:
                                    value_82 = local_t2p_l111_90fcc95819_42
                                    if value_82 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_82.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = 4.0
                                    if math.isnan(value_84):
                                        value_84 = 0
                                    elif math.isinf(value_84):
                                        value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                                    else:
                                        value_84 = int(value_84)
                                    value_85 = int(value_84) & ((1 << 64) - 1)
                                    if value_85 < 0 or value_85 >= len(value_83.cells):
                                        raise PortableFault(1, None)
                                    value_86 = value_83.cells[value_85].get()
                                    value_87 = value_86 == 58.0
                                    value_81 = value_87
                                value_46 = value_81
                            if value_46:
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l109_9cb708f1bd_34
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_89)
                                    _stmt_stack[-1].append(value_90)
                                    _roots.operands[0].append(value_90)
                                    return value_90
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_91 = local_t2p_l103_c6600a5705_0.get()
                            _stmt_stack[-1].append(value_91)
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = (value_92._fields[8].get() if value_92._addressed & (1 << 8) else value_92._fields[8])
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l109_9cb708f1bd_34
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_95 = value_93.invoke(value_94)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_96)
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
                value_98 = local_t2p_l104_7e36effbcb_1.get()
                value_99 = value_98 == "width"
                value_100 = value_99
                if not value_99:
                    value_101 = local_t2p_l104_7e36effbcb_1.get()
                    value_102 = value_101 == "height"
                    value_100 = value_102
                if value_100:
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l103_c6600a5705_0.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = local_t2p_l107_4e12ac27c8_9
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = local_t2p_l104_7e36effbcb_1.get()
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = fn_t2p_rt_browser_images_ts_width_2877____9c40372016(state, value_104, value_106, value_108)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_110)
                        _stmt_stack[-1].append(value_111)
                        _roots.operands[0].append(value_111)
                        return value_111
                    except (_Return, _Thrown) as _stmt_error:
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
                value_112 = local_t2p_l104_7e36effbcb_1.get()
                value_113 = value_112 == "naturalWidth"
                value_114 = value_113
                if not value_113:
                    value_115 = local_t2p_l104_7e36effbcb_1.get()
                    value_116 = value_115 == "naturalHeight"
                    value_114 = value_116
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_117 = local_t2p_l104_7e36effbcb_1.get()
                        value_118 = value_117 == "naturalWidth"
                        if value_118:
                            value_120 = local_t2p_l108_d9cd7b3475_15
                            if value_120 is None:
                                raise PortableFault(1, None)
                            value_121 = value_120.get()
                            _stmt_stack[-1].append(value_121)
                            value_122 = (value_121._fields[5].get() if value_121._addressed & (1 << 5) else value_121._fields[5])
                            value_119 = value_122
                        else:
                            value_123 = local_t2p_l108_d9cd7b3475_15
                            if value_123 is None:
                                raise PortableFault(1, None)
                            value_124 = value_123.get()
                            _stmt_stack[-1].append(value_124)
                            value_125 = (value_124._fields[6].get() if value_124._addressed & (1 << 6) else value_124._fields[6])
                            value_119 = value_125
                        value_126 = _Cell(value_119)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_126)
                        _stmt_stack[-1].append(value_127)
                        _roots.operands[0].append(value_127)
                        return value_127
                    except (_Return, _Thrown) as _stmt_error:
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
                value_128 = local_t2p_l104_7e36effbcb_1.get()
                value_129 = value_128 == "complete"
                if value_129:
                    _stmt_stack.append([])
                    try:
                        value_130 = local_t2p_l108_d9cd7b3475_15
                        if value_130 is None:
                            raise PortableFault(1, None)
                        value_131 = value_130.get()
                        _stmt_stack[-1].append(value_131)
                        value_132 = (value_131._fields[4].get() if value_131._addressed & (1 << 4) else value_131._fields[4])
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_133)
                        _stmt_stack[-1].append(value_134)
                        _roots.operands[0].append(value_134)
                        return value_134
                    except (_Return, _Thrown) as _stmt_error:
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
                value_135 = local_t2p_l108_d9cd7b3475_15
                if value_135 is None:
                    raise PortableFault(1, None)
                value_136 = value_135.get()
                _stmt_stack[-1].append(value_136)
                value_137 = (value_136._fields[3].get() if value_136._addressed & (1 << 3) else value_136._fields[3])
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_138)
                _stmt_stack[-1].append(value_139)
                _roots.operands[0].append(value_139)
                return value_139
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, local_t2p_l116_1b5eaeac14_4):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01, unit_978244ecfe9e, unit_ac73ed8aef22, unit_bc6bfd611a40, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01 = True
    with state._heap.frame(state, (local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, local_t2p_l116_1b5eaeac14_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l112_d2555c70f0_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l115_7d3eede67d_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, value_7, value_9)
                local_t2p_l117_eddef7ff3e_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l116_1b5eaeac14_4.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 == 0.0
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: direct image setter without argument needs its native conversion profile")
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
                value_20 = local_t2p_l114_c1b047f1d0_2.get()
                value_21 = value_20 == "width"
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l114_c1b047f1d0_2.get()
                    value_24 = value_23 == "height"
                    value_22 = value_24
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l112_d2555c70f0_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l117_eddef7ff3e_10
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l114_c1b047f1d0_2.get()
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l116_1b5eaeac14_4.get()
                        _stmt_stack[-1].append(value_31)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = 0.0
                        if math.isnan(value_33):
                            value_33 = 0
                        elif math.isinf(value_33):
                            value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                        else:
                            value_33 = int(value_33)
                        value_34 = int(value_33) & ((1 << 64) - 1)
                        if value_34 < 0 or value_34 >= len(value_32.cells):
                            raise PortableFault(1, None)
                        value_35 = value_32.cells[value_34].get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, value_26, value_28, value_30, value_36)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_38 = local_t2p_l113_2af19f2002_1.get()
                        _stmt_stack[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l117_eddef7ff3e_10
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l114_c1b047f1d0_2.get()
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l116_1b5eaeac14_4.get()
                        _stmt_stack[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = 0.0
                        if math.isnan(value_48):
                            value_48 = 0
                        elif math.isinf(value_48):
                            value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                        else:
                            value_48 = int(value_48)
                        value_49 = int(value_48) & ((1 << 64) - 1)
                        if value_49 < 0 or value_49 >= len(value_47.cells):
                            raise PortableFault(1, None)
                        value_50 = value_47.cells[value_49].get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l114_c1b047f1d0_2.get()
                        value_53 = "Failed to set the '" + value_52
                        value_54 = value_53 + "' property on 'HTMLImageElement': "
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_51, value_55)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_41, value_43, value_45, value_57)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_59)
                _roots.operands[0].append(value_59)
                return value_59
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa, unit_276a81d31fb4, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa = True
    with state._heap.frame(state, (local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l118_0f6ac37989_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l118_0f6ac37989_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l120_83e9545801_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, value_8, value_10)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_6, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l122_6062ad4e09_13 = value_13
                _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_15)
                local_t2p_l123_b768544202_15 = value_15
                _roots.scopes[-1].append(local_t2p_l123_b768544202_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l122_6062ad4e09_13
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[4].get() if value_18._addressed & (1 << 4) else value_18._fields[4])
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l122_6062ad4e09_13
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                        value_23 = value_22 > 0.0
                        value_24 = value_23
                        if value_23:
                            value_25 = local_t2p_l122_6062ad4e09_13
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = (value_26._fields[7].get() if value_26._addressed & (1 << 7) else value_26._fields[7])
                            value_28 = not (value_27)
                            value_24 = value_28
                        if value_24:
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l123_b768544202_15
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = _Vector([], 0)
                                        local_t2p_l124_90f030d837_35 = _roots.bind(_Cell(value_35))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_37 = _roots.keep(local_t2p_l124_90f030d837_35)
                                    value_38 = value_37
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_32, value_34, value_39)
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
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l123_b768544202_15
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_47 = local_t2p_l119_ee62bc8e3f_1.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _Cell("EncodingError")
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _Cell("The source image cannot be decoded.")
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1ed7532854(state, value_48, value_49, value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _roots.keep(_Vector([value_52], 1))
                                        local_t2p_l125_dfc203f750_53 = _roots.bind(_Cell(value_53))
                                    value_55 = _roots.keep(local_t2p_l125_dfc203f750_53)
                                    value_56 = value_55
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_44, value_46, value_57)
                                _stmt_stack[-1].append(value_58)
                            except (_Return, _Thrown) as _stmt_error:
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l122_6062ad4e09_13
                        if value_59 is None:
                            raise PortableFault(1, None)
                        value_60 = value_59.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = (value_60._fields[8].get() if value_60._addressed & (1 << 8) else value_60._fields[8])
                        _stmt_stack[-1].append(value_61)
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l123_b768544202_15
                        value_64 = value_62.capacity
                        try:
                            value_62.cells.append(_Cell(value_63))
                            value_65 = len(value_62.cells)
                            value_62.capacity = value_64 if value_65 <= value_64 else max(value_65, max(1, value_64 * 2))
                            if value_62.capacity != value_64:
                                value_62.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_66 = local_t2p_l123_b768544202_15
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                _roots.operands[0].append(value_68)
                return value_68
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

def fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, local_t2p_l129_56603719a4_3) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248"
    with state._heap.frame(state, (local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, local_t2p_l129_56603719a4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l127_ca7e0756c7_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l128_3a025aedb1_2.get()
                value_7 = local_t2p_l129_56603719a4_3.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l126_a538c967b7_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l128_3a025aedb1_2.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l129_56603719a4_3.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf(state, value_10, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79 = True
    with state._heap.frame(state, (local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l131_8161343142_1.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                if value_6:
                    with _roots.heap.scope_context:
                        try:
                            value_7 = local_t2p_l132_5f21fb8a24_2.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[8].get() if value_8._addressed & (1 << 8) else value_8._fields[8])
                            local_t2p_l133_93c8fd8dd5_9 = _roots.bind(_Cell(value_9))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = None
                            try:
                                value_13 = local_t2p_l132_5f21fb8a24_2.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_12 = value_14
                            except PortableFault as value_15:
                                value_11 = value_15
                                value_12 = None
                            with _roots.heap.scope_context:
                                try:
                                    value_16 = _Vector([], 0)
                                    local_t2p_l134_a802cd0be7_16 = _roots.bind(_Cell(value_16))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_18 = _roots.keep(local_t2p_l134_a802cd0be7_16)
                                value_19 = value_18
                            if value_11 is not None:
                                raise value_11
                            value_12._cell(8).value = value_19
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l135_096085a258_19 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_21 = local_t2p_l135_096085a258_19
                                        value_22 = local_t2p_l133_93c8fd8dd5_9.get()
                                        if value_22 is None:
                                            raise PortableFault(1, None)
                                        value_23 = value_22.get()
                                        value_24 = len(value_23.cells)
                                        value_25 = int(value_24) & ((1 << 64) - 1)
                                        value_26 = float(value_25)
                                        value_27 = value_21 < value_26
                                        value_28 = value_27
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_28:
                                        break
                                    try:
                                        def value_29():
                                            nonlocal local_t2p_l135_096085a258_19
                                            with _roots.heap.statement_context:
                                                value_30 = local_t2p_l133_93c8fd8dd5_9.get()
                                                _stmt_stack[-1].append(value_30)
                                                if value_30 is None:
                                                    raise PortableFault(1, None)
                                                value_31 = value_30.get()
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = local_t2p_l135_096085a258_19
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
                                                value_35 = value_31.cells[value_34].get()
                                                _stmt_stack[-1].append(value_35)
                                                if value_35 is None:
                                                    raise PortableFault(1, None)
                                                value_36 = value_35.get()
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = _Cell(value_37)
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = _Cell(value_39)
                                                _stmt_stack[-1].append(value_40)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_41 = _Vector([], 0)
                                                        local_t2p_l136_ae846fa7aa_41 = _roots.bind(_Cell(value_41))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_43 = _roots.keep(local_t2p_l136_ae846fa7aa_41)
                                                    value_44 = value_43
                                                value_45 = _Cell(value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_38, value_40, value_45)
                                                _stmt_stack[-1].append(value_46)
                                        value_29()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_47():
                                            nonlocal local_t2p_l135_096085a258_19
                                            try:
                                                value_48 = local_t2p_l135_096085a258_19
                                                value_49 = value_48 + 1.0
                                                local_t2p_l135_096085a258_19 = value_49
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_47()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l130_57da4bd172_0.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l132_5f21fb8a24_2.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40(state, value_51, value_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_55 = local_t2p_l130_57da4bd172_0.get()
                _stmt_stack[-1].append(value_55)
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _stmt_stack[-1].append(value_56)
                value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l130_57da4bd172_0.get()
                _stmt_stack[-1].append(value_59)
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                _stmt_stack[-1].append(value_60)
                value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                _stmt_stack[-1].append(value_61)
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                _stmt_stack[-1].append(value_62)
                value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l131_8161343142_1.get()
                _stmt_stack[-1].append(value_65)
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                _stmt_stack[-1].append(value_67)
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _stmt_stack[-1].append(value_68)
                value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_64, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l131_8161343142_1.get()
                _stmt_stack[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                value_75 = (value_74._fields[4].get() if value_74._addressed & (1 << 4) else value_74._fields[4])
                if value_75:
                    value_76 = "load"
                else:
                    value_76 = "error"
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d(state, value_58, value_72, value_77)
            except (_Return, _Thrown) as _stmt_error:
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
                value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_79)
                _roots.operands[0].append(value_79)
                return value_79
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c(state, local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c = True
    with state._heap.frame(state, (local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l137_81d478ef98_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l138_ca7e7b6362_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("url")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_11)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac = True
    with state._heap.frame(state, (local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l140_e536a2cffc_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l141_870182163f_2.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f(state, value_5, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l142_7614050236_10 = value_10
                _roots.scopes[-1].append(local_t2p_l142_7614050236_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l142_7614050236_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("ok")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l143_6d81c35155_15 = value_15
                _roots.scopes[-1].append(local_t2p_l143_6d81c35155_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l143_6d81c35155_15
                value_18 = value_17.tag
                value_19 = value_18 != 2
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = _Cell("t2p: image catalog completion missing")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_20)
                        _stmt_stack[-1].append(value_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return None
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
                value_22 = local_t2p_l139_5521bc3a57_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l141_870182163f_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l142_7614050236_10
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("url")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_30)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l142_7614050236_10
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("width")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476(state, value_37)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l142_7614050236_10
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("height")
                _stmt_stack[-1].append(value_42)
                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476(state, value_44)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l143_6d81c35155_15
                if value_47.tag != 2:
                    raise PortableFault(1, None)
                value_48 = value_47._read(0)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15(state, value_23, value_25, value_32, value_39, value_46, value_49)
            except (_Return, _Thrown) as _stmt_error:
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
