# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
def fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
    global _linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486 = True
    try:
        value_4 = local_t2p_l0_f2d30b3280_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        value_11 = local_t2p_l1_135d58562b_1
        value_12 = local_t2p_l2_2f5406a576_2
        value_13 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_10, value_11, value_12, True)
        local_t2p_l3_4724bf89c3_13 = value_13
        value_15 = local_t2p_l3_4724bf89c3_13
        value_16 = value_15.tag
        value_17 = value_16 == 4
        if value_17:
            value_19 = local_t2p_l3_4724bf89c3_13
            if value_19.tag != 4:
                raise PortableFault(1, None)
            value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
            value_18 = value_20
        else:
            value_18 = ""
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    try:
        local_t2p_l6_67104717c4_2 = 0.0
        while True:
            value_4 = local_t2p_l6_67104717c4_2
            value_5 = local_t2p_l4_683efe3e44_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_4 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l4_683efe3e44_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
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
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = local_t2p_l5_b0cb50bf84_1
                value_25 = value_23 == value_24
                if value_25:
                    value_26 = local_t2p_l4_683efe3e44_0
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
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
                    value_33 = value_29.cells[value_32]
                    value_33 = value_33._value if not value_33._state else value_33.get()
                    return value_33
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_34 = local_t2p_l6_67104717c4_2
                value_35 = value_34 + 1.0
                local_t2p_l6_67104717c4_2 = value_35
            except _Continue:
                continue
            except _Break:
                break
        value_36 = local_t2p_l5_b0cb50bf84_1
        value_37 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_37 = _Cell(value_37)
        value_39 = local_t2p_l7_cf2c831fd4_37
        value_40 = value_39
        value_41 = Type_t2p_rt_browser_images_ts_ImageState_1111_e3f64884d6(value_36, 0.0, "", "", True, 0.0, 0.0, False, value_40)
        local_t2p_l8_73d7c64049_41 = _Cell(value_41)
        value_43 = local_t2p_l8_73d7c64049_41
        value_44 = value_43
        local_t2p_l9_48b1474cb7_44 = value_44
        value_46 = local_t2p_l4_683efe3e44_0
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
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
        value_53 = local_t2p_l9_48b1474cb7_44
        return value_53
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9 = False
def fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
    global _linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9 = True
    try:
        value_3 = local_t2p_l10_bfb1783f2d_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        value_8 = local_t2p_l11_3de17e38ad_1
        value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_7, value_8, "Element", True)
        local_t2p_l12_ce5cecb714_9 = value_9
        value_11 = local_t2p_l10_bfb1783f2d_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
        value_18 = local_t2p_l12_ce5cecb714_9
        value_19 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_17, value_18, True)
        local_t2p_l13_7c5e0b83ce_19 = value_19
        value_21 = local_t2p_l13_7c5e0b83ce_19
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
        value_24 = value_23 != "img"
        value_25 = value_24
        if not value_24:
            value_26 = local_t2p_l13_7c5e0b83ce_19
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
            value_29 = value_28 != "http://www.w3.org/1999/xhtml"
            value_25 = value_29
        if value_25:
            value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            value_31 = -(1.0)
            return value_31
        else:
            pass
        value_32 = local_t2p_l12_ce5cecb714_9
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_images_ts_dimension_2455__d42013da79(state, local_t2p_l14_1e0578a88a_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_dimension_2455__d42013da79"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
    try:
        value_2 = local_t2p_l14_1e0578a88a_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l15_c11a0aeb31_5 = _Cell(value_5)
        value_7 = local_t2p_l15_c11a0aeb31_5
        value_8 = value_7
        local_t2p_l16_0ee134e0ea_8 = value_8
        local_t2p_l17_abcbcd630c_9 = 0.0
        local_t2p_l18_8601e4b9fd_10 = 0.0
        local_t2p_l19_4c1a73dcb3_11 = 0.0
        while True:
            value_13 = local_t2p_l17_abcbcd630c_9
            value_14 = local_t2p_l16_0ee134e0ea_8
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 < value_18
            value_20 = value_19
            if value_19:
                value_21 = local_t2p_l16_0ee134e0ea_8
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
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
                value_26 = value_22.cells[value_25]
                value_26 = value_26._value if not value_26._state else value_26.get()
                value_27 = value_26 == 32.0
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l16_0ee134e0ea_8
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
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
                    value_34 = value_30.cells[value_33]
                    value_34 = value_34._value if not value_34._state else value_34.get()
                    value_35 = value_34 == 9.0
                    value_28 = value_35
                value_36 = value_28
                if not value_28:
                    value_37 = local_t2p_l16_0ee134e0ea_8
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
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
                    value_42 = value_38.cells[value_41]
                    value_42 = value_42._value if not value_42._state else value_42.get()
                    value_43 = value_42 == 10.0
                    value_36 = value_43
                value_44 = value_36
                if not value_36:
                    value_45 = local_t2p_l16_0ee134e0ea_8
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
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
                    value_50 = value_46.cells[value_49]
                    value_50 = value_50._value if not value_50._state else value_50.get()
                    value_51 = value_50 == 13.0
                    value_44 = value_51
                value_52 = value_44
                if not value_44:
                    value_53 = local_t2p_l16_0ee134e0ea_8
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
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
                    value_58 = value_54.cells[value_57]
                    value_58 = value_58._value if not value_58._state else value_58.get()
                    value_59 = value_58 == 12.0
                    value_52 = value_59
                value_20 = value_52
            value_60 = value_20
            if not value_60:
                break
            try:
                value_61 = local_t2p_l17_abcbcd630c_9
                value_62 = value_61 + 1.0
                local_t2p_l17_abcbcd630c_9 = value_62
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
        value_63 = local_t2p_l17_abcbcd630c_9
        value_64 = local_t2p_l16_0ee134e0ea_8
        if value_64 is None:
            raise PortableFault(1, None)
        value_65 = value_64._value if not value_64._state else value_64.get()
        value_66 = len(value_65.cells)
        value_67 = int(value_66) & ((1 << 64) - 1)
        value_68 = float(value_67)
        value_69 = value_63 < value_68
        value_70 = value_69
        if value_69:
            value_71 = local_t2p_l16_0ee134e0ea_8
            if value_71 is None:
                raise PortableFault(1, None)
            value_72 = value_71._value if not value_71._state else value_71.get()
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
            value_76 = value_72.cells[value_75]
            value_76 = value_76._value if not value_76._state else value_76.get()
            value_77 = value_76 == 43.0
            value_70 = value_77
        if value_70:
            value_78 = local_t2p_l17_abcbcd630c_9
            value_79 = value_78 + 1.0
            local_t2p_l17_abcbcd630c_9 = value_79
        else:
            pass
        while True:
            value_80 = local_t2p_l17_abcbcd630c_9
            value_81 = local_t2p_l16_0ee134e0ea_8
            if value_81 is None:
                raise PortableFault(1, None)
            value_82 = value_81._value if not value_81._state else value_81.get()
            value_83 = len(value_82.cells)
            value_84 = int(value_83) & ((1 << 64) - 1)
            value_85 = float(value_84)
            value_86 = value_80 < value_85
            value_87 = value_86
            if not value_87:
                break
            try:
                value_88 = local_t2p_l16_0ee134e0ea_8
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88._value if not value_88._state else value_88.get()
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
                value_93 = value_89.cells[value_92]
                value_93 = value_93._value if not value_93._state else value_93.get()
                value_94 = value_93 - 48.0
                local_t2p_l20_414de710bd_94 = value_94
                value_96 = local_t2p_l20_414de710bd_94
                value_97 = value_96 < 0.0
                value_98 = value_97
                if not value_97:
                    value_99 = local_t2p_l20_414de710bd_94
                    value_100 = value_99 > 9.0
                    value_98 = value_100
                if value_98:
                    raise _Break()
                else:
                    pass
                value_101 = local_t2p_l19_4c1a73dcb3_11
                value_102 = value_101 + 1.0
                local_t2p_l19_4c1a73dcb3_11 = value_102
                value_103 = local_t2p_l18_8601e4b9fd_10
                value_104 = value_103 * 10.0
                value_105 = local_t2p_l20_414de710bd_94
                value_106 = value_104 + value_105
                local_t2p_l18_8601e4b9fd_10 = value_106
                value_107 = local_t2p_l18_8601e4b9fd_10
                value_108 = value_107 > 2147483647.0
                if value_108:
                    return 0.0
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_109 = local_t2p_l17_abcbcd630c_9
                value_110 = value_109 + 1.0
                local_t2p_l17_abcbcd630c_9 = value_110
            except _Continue:
                continue
            except _Break:
                break
        value_111 = local_t2p_l19_4c1a73dcb3_11
        value_112 = value_111 == 0.0
        if value_112:
            value_113 = 0.0
        else:
            value_114 = local_t2p_l18_8601e4b9fd_10
            value_113 = value_114
        return value_113
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016 = False
def fn_t2p_rt_browser_images_ts_width_2877____9c40372016(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_width_2877____9c40372016"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
        local_t2p_l23_70c7383ef8_2 = local_t2p_l23_70c7383ef8_2._value if not local_t2p_l23_70c7383ef8_2._state else local_t2p_l23_70c7383ef8_2.get()
    global _linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016 = True
    try:
        value_4 = local_t2p_l21_5df930dc86_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        value_11 = local_t2p_l22_ac72df1520_1
        value_12 = local_t2p_l23_70c7383ef8_2
        value_13 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_10, value_11, value_12, True)
        local_t2p_l24_80c640f929_13 = value_13
        value_15 = local_t2p_l24_80c640f929_13
        value_16 = value_15.tag
        value_17 = value_16 == 4
        if value_17:
            value_18 = local_t2p_l24_80c640f929_13
            if value_18.tag != 4:
                raise PortableFault(1, None)
            value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
            value_20 = fn_t2p_rt_browser_images_ts_dimension_2455__d42013da79(state, value_19, True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l21_5df930dc86_0
        value_22 = local_t2p_l22_ac72df1520_1
        value_23 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_21, value_22, True)
        local_t2p_l25_e68f9c066f_23 = value_23
        value_25 = local_t2p_l23_70c7383ef8_2
        value_26 = value_25 == "width"
        if value_26:
            value_28 = local_t2p_l25_e68f9c066f_23
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[5].get() if value_29._addressed & (1 << 5) else value_29._fields[5])
            value_27 = value_30
        else:
            value_31 = local_t2p_l25_e68f9c066f_23
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[6].get() if value_32._addressed & (1 << 6) else value_32._fields[6])
            value_27 = value_33
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a = False
def fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, local_t2p_l28_fa5f01525c_2, local_t2p_l29_4c5d1997b2_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_setDimension_31_851080887a"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
        local_t2p_l27_bbe1d21ecf_1 = local_t2p_l27_bbe1d21ecf_1._value if not local_t2p_l27_bbe1d21ecf_1._state else local_t2p_l27_bbe1d21ecf_1.get()
        local_t2p_l28_fa5f01525c_2 = local_t2p_l28_fa5f01525c_2._value if not local_t2p_l28_fa5f01525c_2._state else local_t2p_l28_fa5f01525c_2.get()
        local_t2p_l29_4c5d1997b2_3 = local_t2p_l29_4c5d1997b2_3._value if not local_t2p_l29_4c5d1997b2_3._state else local_t2p_l29_4c5d1997b2_3.get()
    global _linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a, unit_4d89f1d7a209, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a = True
    try:
        value_5 = local_t2p_l29_4c5d1997b2_3
        value_6 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_5, True)
        local_t2p_l30_f4b3324412_6 = value_6
        value_8 = local_t2p_l30_f4b3324412_6
        value_9 = value_8 > 2147483647.0
        if value_9:
            value_10 = 0.0
        else:
            value_11 = local_t2p_l30_f4b3324412_6
            value_10 = value_11
        local_t2p_l31_c45a39a612_11 = value_10
        value_13 = local_t2p_l26_3953cfda15_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
        value_20 = local_t2p_l27_bbe1d21ecf_1
        value_21 = local_t2p_l28_fa5f01525c_2
        value_22 = local_t2p_l31_c45a39a612_11
        local_t2p_l32_adacdc6612_22 = value_22
        value_24 = local_t2p_l32_adacdc6612_22
        value_25 = value_24 == 0.0
        if value_25:
            value_26 = "0"
        else:
            value_27 = local_t2p_l32_adacdc6612_22
            value_28 = _t2p_float_text(value_27, 64, "Decimal")
            value_26 = value_28
        value_29 = value_26
        value_30 = "" + value_29
        value_31 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_19, value_20, value_21, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40 = False
def fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
    global _linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40, unit_557cc4ea44b0, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40 = True
    try:
        value_3 = local_t2p_l34_ff37ecc8ca_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[8].get() if value_4._addressed & (1 << 8) else value_4._fields[8])
        local_t2p_l35_b2aa569bbd_5 = value_5
        value_7 = None
        try:
            value_9 = local_t2p_l34_ff37ecc8ca_1
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = _Vector([], 0)
        local_t2p_l36_817f2a98e4_12 = _Cell(value_12)
        value_14 = local_t2p_l36_817f2a98e4_12
        value_15 = value_14
        if value_7 is not None:
            raise value_7
        value_8._cell(8).value = value_15
        local_t2p_l37_91a9f6584d_15 = 0.0
        while True:
            value_17 = local_t2p_l37_91a9f6584d_15
            value_18 = local_t2p_l35_b2aa569bbd_5
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_17 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l35_b2aa569bbd_5
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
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
                value_30 = value_26.cells[value_29]
                value_30 = value_30._value if not value_30._state else value_30.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_34 = local_t2p_l33_2273933e52_0
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                value_39 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_38, "EncodingError", "The source image cannot be decoded.", True)
                value_40 = _Cell(value_39)
                value_41 = _Vector([value_40], 1)
                local_t2p_l38_1ba6fabe56_41 = _Cell(value_41)
                value_43 = local_t2p_l38_1ba6fabe56_41
                value_44 = value_43
                value_45 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_32, value_33, value_44, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_46 = local_t2p_l37_91a9f6584d_15
                value_47 = value_46 + 1.0
                local_t2p_l37_91a9f6584d_15 = value_47
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf = False
def fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l41_2e65edf862_2 = local_t2p_l41_2e65edf862_2._value if not local_t2p_l41_2e65edf862_2._state else local_t2p_l41_2e65edf862_2.get()
    global _linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf = True
    try:
        value_4 = local_t2p_l41_2e65edf862_2
        value_5 = value_4 != "src"
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l39_f5e4bdac94_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
            value_14 = local_t2p_l40_8779ef86a9_1
            value_15 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_13, value_14, True)
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
            value_18 = value_17 != "img"
            value_6 = value_18
        if value_6:
            return None
        else:
            pass
        value_19 = local_t2p_l39_f5e4bdac94_0
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[6].get() if value_20._addressed & (1 << 6) else value_20._fields[6])
        value_22 = not (value_21)
        if value_22:
            value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: image source changed after document retirement", True)
            return None
        else:
            pass
        value_24 = local_t2p_l39_f5e4bdac94_0
        value_25 = local_t2p_l40_8779ef86a9_1
        value_26 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_24, value_25, True)
        local_t2p_l42_cf6373f4d7_26 = value_26
        value_28 = local_t2p_l39_f5e4bdac94_0
        value_29 = local_t2p_l42_cf6373f4d7_26
        value_30 = fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40(state, value_28, value_29, True)
        value_31 = None
        try:
            value_33 = local_t2p_l42_cf6373f4d7_26
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_32 = value_34
        except PortableFault as value_35:
            value_31 = value_35
            value_32 = None
        value_36 = local_t2p_l39_f5e4bdac94_0
        value_37 = local_t2p_l40_8779ef86a9_1
        value_38 = fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, value_36, value_37, "src", True)
        if value_31 is not None:
            raise value_31
        value_32._cell(2).value = value_38
        value_39 = None
        try:
            value_41 = local_t2p_l42_cf6373f4d7_26
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_40 = value_42
        except PortableFault as value_43:
            value_39 = value_43
            value_40 = None
        if value_39 is not None:
            raise value_39
        value_40._cell(3).value = ""
        value_44 = None
        try:
            value_46 = local_t2p_l42_cf6373f4d7_26
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_45 = value_47
        except PortableFault as value_48:
            value_44 = value_48
            value_45 = None
        if value_44 is not None:
            raise value_44
        value_45._cell(5).value = 0.0
        value_49 = None
        try:
            value_51 = local_t2p_l42_cf6373f4d7_26
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_50 = value_52
        except PortableFault as value_53:
            value_49 = value_53
            value_50 = None
        if value_49 is not None:
            raise value_49
        value_50._cell(6).value = 0.0
        value_54 = None
        try:
            value_56 = local_t2p_l42_cf6373f4d7_26
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_55 = value_57
        except PortableFault as value_58:
            value_54 = value_58
            value_55 = None
        if value_54 is not None:
            raise value_54
        value_55._cell(7).value = False
        value_59 = None
        try:
            value_61 = local_t2p_l42_cf6373f4d7_26
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_60 = value_62
        except PortableFault as value_63:
            value_59 = value_63
            value_60 = None
        if value_59 is not None:
            raise value_59
        value_60._cell(4).value = False
        value_64 = local_t2p_l39_f5e4bdac94_0
        if value_64 is None:
            raise PortableFault(1, None)
        value_65 = value_64._value if not value_64._state else value_64.get()
        value_66 = (value_65._fields[5].get() if value_65._addressed & (1 << 5) else value_65._fields[5])
        value_67 = value_66 >= 9007199254740991.0
        if value_67:
            value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: image request identity exhausted", True)
            return None
        else:
            pass
        value_69 = None
        try:
            value_71 = local_t2p_l39_f5e4bdac94_0
            if value_71 is None:
                raise PortableFault(1, None)
            value_72 = value_71._value if not value_71._state else value_71.get()
            value_70 = value_72
        except PortableFault as value_73:
            value_69 = value_73
            value_70 = None
        value_74 = local_t2p_l39_f5e4bdac94_0
        if value_74 is None:
            raise PortableFault(1, None)
        value_75 = value_74._value if not value_74._state else value_74.get()
        value_76 = (value_75._fields[5].get() if value_75._addressed & (1 << 5) else value_75._fields[5])
        value_77 = value_76 + 1.0
        if value_69 is not None:
            raise value_69
        value_70._cell(5).value = value_77
        value_78 = None
        try:
            value_80 = local_t2p_l42_cf6373f4d7_26
            if value_80 is None:
                raise PortableFault(1, None)
            value_81 = value_80._value if not value_80._state else value_80.get()
            value_79 = value_81
        except PortableFault as value_82:
            value_78 = value_82
            value_79 = None
        value_83 = local_t2p_l39_f5e4bdac94_0
        if value_83 is None:
            raise PortableFault(1, None)
        value_84 = value_83._value if not value_83._state else value_83.get()
        value_85 = (value_84._fields[5].get() if value_84._addressed & (1 << 5) else value_84._fields[5])
        if value_78 is not None:
            raise value_78
        value_79._cell(1).value = value_85
        value_86 = local_t2p_l39_f5e4bdac94_0
        if value_86 is None:
            raise PortableFault(1, None)
        value_87 = value_86._value if not value_86._state else value_86.get()
        value_88 = (value_87._fields[5].get() if value_87._addressed & (1 << 5) else value_87._fields[5])
        value_89 = local_t2p_l40_8779ef86a9_1
        value_90 = local_t2p_l42_cf6373f4d7_26
        if value_90 is None:
            raise PortableFault(1, None)
        value_91 = value_90._value if not value_90._state else value_90.get()
        value_92 = (value_91._fields[2].get() if value_91._addressed & (1 << 2) else value_91._fields[2])
        value_93 = Type_t2p_rt_browser_images_ts_JsImageRequest__04760c6072(value_88, value_89, value_92)
        local_t2p_l43_afdf41e8b9_93 = _Cell(value_93)
        value_95 = local_t2p_l43_afdf41e8b9_93
        value_96 = value_95
        local_t2p_l44_98e87f3811_96 = value_96
        value_98 = local_t2p_l39_f5e4bdac94_0
        if value_98 is None:
            raise PortableFault(1, None)
        value_99 = value_98._value if not value_98._state else value_98.get()
        value_100 = (value_99._fields[3].get() if value_99._addressed & (1 << 3) else value_99._fields[3])
        if value_100 is None:
            raise PortableFault(1, None)
        value_101 = value_100._value if not value_100._state else value_100.get()
        value_102 = local_t2p_l44_98e87f3811_96
        value_103 = value_101.capacity
        try:
            value_101.cells.append(_Cell(value_102))
            value_104 = len(value_101.cells)
            value_101.capacity = value_103 if value_104 <= value_103 else max(value_104, max(1, value_103 * 2))
            if value_101.capacity != value_103:
                value_101.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_105 = local_t2p_l39_f5e4bdac94_0
        if value_105 is None:
            raise PortableFault(1, None)
        value_106 = value_105._value if not value_105._state else value_105.get()
        value_107 = (value_106._fields[7].get() if value_106._addressed & (1 << 7) else value_106._fields[7])
        value_108 = local_t2p_l44_98e87f3811_96
        if value_107 is None:
            raise PortableFault(1, None)
        value_109 = value_107.invoke(value_108)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab = False
def fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab(state, local_t2p_l45_43479e4ff3_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
    global _linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab = True
    try:
        value_2 = local_t2p_l45_43479e4ff3_0
        value_3 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_4 = _Vector([], 0)
        local_t2p_l46_1d7e83e9bb_4 = _Cell(value_4)
        value_6 = local_t2p_l46_1d7e83e9bb_4
        value_7 = value_6
        value_8 = _Vector([], 0)
        local_t2p_l47_e24738c294_8 = _Cell(value_8)
        value_10 = local_t2p_l47_e24738c294_8
        value_11 = value_10
        value_12 = _Vector([], 0)
        local_t2p_l48_6e13c3f6c3_12 = _Cell(value_12)
        value_14 = local_t2p_l48_6e13c3f6c3_12
        value_15 = value_14
        def value_16():
            def invoke(argument0):
                return fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9(state, _Cell(argument0))
            def clone():
                return value_16()
            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9), (state, ))
        value_17 = value_16()
        def value_18():
            def invoke(argument0):
                return fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979(state, _Cell(argument0))
            def clone():
                return value_18()
            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979), (state, ))
        value_19 = value_18()
        value_20 = Type_t2p_rt_browser_images_ts_JsBrowserImages_b3dbaa70df(value_2, value_3, value_7, value_11, value_15, 0.0, True, value_17, value_19)
        local_t2p_l49_dfa465f779_20 = _Cell(value_20)
        value_22 = local_t2p_l49_dfa465f779_20
        value_23 = value_22
        local_t2p_l50_a93244f920_23 = value_23
        value_25 = local_t2p_l45_43479e4ff3_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
        local_t2p_l51_495981ac44_27 = value_27
        value_29 = local_t2p_l51_495981ac44_27
        value_30 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_29, "HTMLImageElement", True, True)
        local_t2p_l52_4223434bf1_30 = value_30
        value_32 = local_t2p_l51_495981ac44_27
        value_33 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_32, "HTMLImageElement", False, True)
        local_t2p_l53_5fc9cb59f5_33 = value_33
        value_35 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domImageC_08e182e283(state)
        local_t2p_l54_0591951947_35 = value_35
        value_37 = local_t2p_l54_0591951947_35
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
        value_40 = local_t2p_l54_0591951947_35
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
        def value_43():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_43()
            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db), (state, ))
        value_44 = value_43()
        value_45 = local_t2p_l50_a93244f920_23
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l51_495981ac44_27
        value_48 = _Cell(value_47)
        def value_49(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _Cell(value_50)
                value_52 = capture1._value if not capture1._state else capture1.get()
                value_53 = _Cell(value_52)
                return value_49(value_51, value_53)
            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d), (state, capture0, capture1,))
        value_54 = value_49(value_46, value_48)
        value_55 = local_t2p_l54_0591951947_35
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[2].get() if value_56._addressed & (1 << 2) else value_56._fields[2])
        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_39, value_42, value_44, value_54, value_57, True)
        local_t2p_l55_88de113ff7_58 = value_58
        value_60 = local_t2p_l55_88de113ff7_58
        value_61 = value_60.tag
        value_62 = value_61 == 7
        if value_62:
            value_63 = local_t2p_l55_88de113ff7_58
            if value_63.tag != 7:
                raise PortableFault(1, None)
            value_64 = (value_63._payload[0] if type(value_63._payload) is tuple else value_63._payload[0].get())
            value_65 = local_t2p_l52_4223434bf1_30
            value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_64, "prototype", value_65, False, False, False, True)
        else:
            pass
        value_67 = None
        try:
            value_69 = local_t2p_l50_a93244f920_23
            if value_69 is None:
                raise PortableFault(1, None)
            value_70 = value_69._value if not value_69._state else value_69.get()
            value_68 = value_70
        except PortableFault as value_71:
            value_67 = value_71
            value_68 = None
        value_72 = local_t2p_l55_88de113ff7_58
        if value_67 is not None:
            raise value_67
        value_68._cell(1).value = value_72
        value_73 = local_t2p_l53_5fc9cb59f5_33
        value_74 = value_73.tag
        value_75 = value_74 == 7
        if value_75:
            value_76 = local_t2p_l53_5fc9cb59f5_33
            if value_76.tag != 7:
                raise PortableFault(1, None)
            value_77 = (value_76._payload[0] if type(value_76._payload) is tuple else value_76._payload[0].get())
            if value_77 is None:
                raise PortableFault(1, None)
            value_78 = value_77._value if not value_77._state else value_77.get()
            value_79 = (value_78._fields[6].get() if value_78._addressed & (1 << 6) else value_78._fields[6])
            value_80 = _storage._copy_f170232bf178d6(value_79, False)
            local_t2p_l56_3eec12e389_80 = value_80
            value_82 = local_t2p_l56_3eec12e389_80
            value_83 = _storage._read_tag_f170232bf178d6(value_82, None)
            value_84 = value_83 == 10
            if value_84:
                value_85 = None
                try:
                    value_87 = local_t2p_l53_5fc9cb59f5_33
                    if value_87.tag != 7:
                        raise PortableFault(1, None)
                    value_88 = (value_87._payload[0] if type(value_87._payload) is tuple else value_87._payload[0].get())
                    if value_88 is None:
                        raise PortableFault(1, None)
                    value_89 = value_88._value if not value_88._state else value_88.get()
                    value_86 = value_89
                except PortableFault as value_90:
                    value_85 = value_90
                    value_86 = None
                value_91 = local_t2p_l56_3eec12e389_80
                if value_91.tag != 10:
                    raise PortableFault(1, None)
                value_92 = (value_91._payload[0] if type(value_91._payload) is tuple else value_91._payload[0].get())
                value_93 = value_92
                value_94 = local_t2p_l56_3eec12e389_80
                if value_94.tag != 10:
                    raise PortableFault(1, None)
                value_95 = (value_94._payload[1] if type(value_94._payload) is tuple else value_94._payload[1].get())
                value_96 = value_95
                def value_97():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_97()
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5), (state, ))
                value_98 = value_97()
                value_99 = value_98
                value_100 = local_t2p_l56_3eec12e389_80
                if value_100.tag != 10:
                    raise PortableFault(1, None)
                value_101 = (value_100._payload[3] if type(value_100._payload) is tuple else value_100._payload[3].get())
                value_102 = value_101
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_93, value_96, value_99, value_102,))
                if value_85 is not None:
                    raise value_85
                value_86._cell(6).value = _storage._store_f170232bf178d6(value_86._cell(6).value, value_103)
            else:
                pass
        else:
            pass
        value_104 = [_Cell(item) for item in ("alt", "src", "width", "height", "naturalWidth", "naturalHeight", "complete", "currentSrc",)]
        value_105 = _Vector(value_104, 8)
        local_t2p_l57_b6d032597d_105 = _Cell(value_105)
        value_107 = local_t2p_l57_b6d032597d_105
        value_108 = value_107
        local_t2p_l58_6c79e4146d_108 = value_108
        local_t2p_l59_1390630493_109 = 0.0
        while True:
            value_111 = local_t2p_l59_1390630493_109
            value_112 = local_t2p_l58_6c79e4146d_108
            if value_112 is None:
                raise PortableFault(1, None)
            value_113 = value_112._value if not value_112._state else value_112.get()
            value_114 = len(value_113.cells)
            value_115 = int(value_114) & ((1 << 64) - 1)
            value_116 = float(value_115)
            value_117 = value_111 < value_116
            value_118 = value_117
            if not value_118:
                break
            try:
                value_119 = local_t2p_l58_6c79e4146d_108
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119._value if not value_119._state else value_119.get()
                value_121 = local_t2p_l59_1390630493_109
                value_122 = value_121
                if math.isnan(value_122):
                    value_122 = 0
                elif math.isinf(value_122):
                    value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                else:
                    value_122 = int(value_122)
                value_123 = int(value_122) & ((1 << 64) - 1)
                if value_123 < 0 or value_123 >= len(value_120.cells):
                    raise PortableFault(1, None)
                value_124 = value_120.cells[value_123]
                value_124 = value_124._value if not value_124._state else value_124.get()
                local_t2p_l60_9f8a8b22eb_124 = value_124
                value_126 = local_t2p_l52_4223434bf1_30
                value_127 = local_t2p_l60_9f8a8b22eb_124
                value_128 = local_t2p_l50_a93244f920_23
                value_129 = _Cell(value_128)
                value_130 = local_t2p_l60_9f8a8b22eb_124
                value_131 = _Cell(value_130)
                def value_132(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_133 = capture0._value if not capture0._state else capture0.get()
                        value_134 = _Cell(value_133)
                        value_135 = capture1._value if not capture1._state else capture1.get()
                        value_136 = _Cell(value_135)
                        return value_132(value_134, value_136)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046), (state, capture0, capture1,))
                value_137 = value_132(value_129, value_131)
                value_138 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_126, "HTMLImageElement.prototype", value_127, "get", value_137, True)
                value_139 = local_t2p_l60_9f8a8b22eb_124
                value_140 = value_139 == "alt"
                value_141 = value_140
                if not value_140:
                    value_142 = local_t2p_l60_9f8a8b22eb_124
                    value_143 = value_142 == "src"
                    value_141 = value_143
                value_144 = value_141
                if not value_141:
                    value_145 = local_t2p_l60_9f8a8b22eb_124
                    value_146 = value_145 == "width"
                    value_144 = value_146
                value_147 = value_144
                if not value_144:
                    value_148 = local_t2p_l60_9f8a8b22eb_124
                    value_149 = value_148 == "height"
                    value_147 = value_149
                if value_147:
                    value_150 = local_t2p_l52_4223434bf1_30
                    value_151 = local_t2p_l60_9f8a8b22eb_124
                    value_152 = local_t2p_l50_a93244f920_23
                    value_153 = _Cell(value_152)
                    value_154 = local_t2p_l51_495981ac44_27
                    value_155 = _Cell(value_154)
                    value_156 = local_t2p_l60_9f8a8b22eb_124
                    value_157 = _Cell(value_156)
                    def value_158(capture0, capture1, capture2):
                        def invoke(argument3, argument4):
                            return fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                        def clone():
                            value_159 = capture0._value if not capture0._state else capture0.get()
                            value_160 = _Cell(value_159)
                            value_161 = capture1._value if not capture1._state else capture1.get()
                            value_162 = _Cell(value_161)
                            value_163 = capture2._value if not capture2._state else capture2.get()
                            value_164 = _Cell(value_163)
                            return value_158(value_160, value_162, value_164)
                        return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01), (state, capture0, capture1, capture2,))
                    value_165 = value_158(value_153, value_155, value_157)
                    value_166 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_150, "HTMLImageElement.prototype", value_151, "set", value_165, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_167 = local_t2p_l59_1390630493_109
                value_168 = value_167 + 1.0
                local_t2p_l59_1390630493_109 = value_168
            except _Continue:
                continue
            except _Break:
                break
        value_169 = local_t2p_l52_4223434bf1_30
        value_170 = local_t2p_l50_a93244f920_23
        value_171 = _Cell(value_170)
        value_172 = local_t2p_l51_495981ac44_27
        value_173 = _Cell(value_172)
        def value_174(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_175 = capture0._value if not capture0._state else capture0.get()
                value_176 = _Cell(value_175)
                value_177 = capture1._value if not capture1._state else capture1.get()
                value_178 = _Cell(value_177)
                return value_174(value_176, value_178)
            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa), (state, capture0, capture1,))
        value_179 = value_174(value_171, value_173)
        value_180 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_169, "HTMLImageElement.prototype", "decode", "value", value_179, True)
        value_181 = local_t2p_l51_495981ac44_27
        if value_181 is None:
            raise PortableFault(1, None)
        value_182 = value_181._value if not value_181._state else value_181.get()
        value_183 = (value_182._fields[0].get() if value_182._addressed & (1 << 0) else value_182._fields[0])
        if value_183 is None:
            raise PortableFault(1, None)
        value_184 = value_183._value if not value_183._state else value_183.get()
        value_185 = (value_184._fields[6].get() if value_184._addressed & (1 << 6) else value_184._fields[6])
        local_t2p_l61_2f58a2b6a6_185 = value_185
        value_187 = None
        try:
            value_189 = local_t2p_l51_495981ac44_27
            if value_189 is None:
                raise PortableFault(1, None)
            value_190 = value_189._value if not value_189._state else value_189.get()
            value_191 = (value_190._fields[0].get() if value_190._addressed & (1 << 0) else value_190._fields[0])
            if value_191 is None:
                raise PortableFault(1, None)
            value_192 = value_191._value if not value_191._state else value_191.get()
            value_188 = value_192
        except PortableFault as value_193:
            value_187 = value_193
            value_188 = None
        value_194 = local_t2p_l50_a93244f920_23
        value_195 = _Cell(value_194)
        value_196 = local_t2p_l61_2f58a2b6a6_185
        value_197 = _Cell(value_196)
        def value_198(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_199 = capture0._value if not capture0._state else capture0.get()
                value_200 = _Cell(value_199)
                value_201 = capture1._value if not capture1._state else capture1.get()
                value_202 = value_201.clone() if value_201 is not None else None
                value_203 = _Cell(value_202)
                return value_198(value_200, value_203)
            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248), (state, capture0, capture1,))
        value_204 = value_198(value_195, value_197)
        if value_187 is not None:
            raise value_187
        value_188._cell(6).value = value_204
        value_205 = local_t2p_l50_a93244f920_23
        return value_205
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15 = False
def fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, local_t2p_l65_f9c133897b_3, local_t2p_l66_5e235f308e_4, local_t2p_l67_c324e1f797_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15"
    if not _by_value:
        local_t2p_l62_b3013a9588_0 = local_t2p_l62_b3013a9588_0._value if not local_t2p_l62_b3013a9588_0._state else local_t2p_l62_b3013a9588_0.get()
        local_t2p_l63_db453540ac_1 = local_t2p_l63_db453540ac_1._value if not local_t2p_l63_db453540ac_1._state else local_t2p_l63_db453540ac_1.get()
        local_t2p_l64_adcd6ff785_2 = local_t2p_l64_adcd6ff785_2._value if not local_t2p_l64_adcd6ff785_2._state else local_t2p_l64_adcd6ff785_2.get()
        local_t2p_l65_f9c133897b_3 = local_t2p_l65_f9c133897b_3._value if not local_t2p_l65_f9c133897b_3._state else local_t2p_l65_f9c133897b_3.get()
        local_t2p_l66_5e235f308e_4 = local_t2p_l66_5e235f308e_4._value if not local_t2p_l66_5e235f308e_4._state else local_t2p_l66_5e235f308e_4.get()
        local_t2p_l67_c324e1f797_5 = local_t2p_l67_c324e1f797_5._value if not local_t2p_l67_c324e1f797_5._state else local_t2p_l67_c324e1f797_5.get()
    global _linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15 = True
    try:
        value_7 = local_t2p_l62_b3013a9588_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
        value_10 = not (value_9)
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: image completion after document retirement", True)
            return None
        else:
            pass
        local_t2p_l68_7c1e8a52bd_11 = 0.0
        while True:
            value_13 = local_t2p_l68_7c1e8a52bd_11
            value_14 = local_t2p_l62_b3013a9588_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_13 < value_20
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l62_b3013a9588_0
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l68_7c1e8a52bd_11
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
                value_30 = value_26.cells[value_29]
                value_30 = value_30._value if not value_30._state else value_30.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                value_33 = local_t2p_l63_db453540ac_1
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                value_36 = value_32 == value_35
                value_37 = value_36
                if value_36:
                    value_38 = local_t2p_l62_b3013a9588_0
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = (value_39._fields[3].get() if value_39._addressed & (1 << 3) else value_39._fields[3])
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = local_t2p_l68_7c1e8a52bd_11
                    value_43 = value_42
                    if math.isnan(value_43):
                        value_43 = 0
                    elif math.isinf(value_43):
                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                    else:
                        value_43 = int(value_43)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    if value_44 < 0 or value_44 >= len(value_41.cells):
                        raise PortableFault(1, None)
                    value_45 = value_41.cells[value_44]
                    value_45 = value_45._value if not value_45._state else value_45.get()
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
                    value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                    value_48 = local_t2p_l63_db453540ac_1
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                    value_51 = value_47 == value_50
                    value_37 = value_51
                value_52 = value_37
                if value_37:
                    value_53 = local_t2p_l62_b3013a9588_0
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = local_t2p_l68_7c1e8a52bd_11
                    value_58 = value_57
                    if math.isnan(value_58):
                        value_58 = 0
                    elif math.isinf(value_58):
                        value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                    else:
                        value_58 = int(value_58)
                    value_59 = int(value_58) & ((1 << 64) - 1)
                    if value_59 < 0 or value_59 >= len(value_56.cells):
                        raise PortableFault(1, None)
                    value_60 = value_56.cells[value_59]
                    value_60 = value_60._value if not value_60._state else value_60.get()
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                    value_63 = local_t2p_l63_db453540ac_1
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63._value if not value_63._state else value_63.get()
                    value_65 = (value_64._fields[2].get() if value_64._addressed & (1 << 2) else value_64._fields[2])
                    value_66 = value_62 == value_65
                    value_52 = value_66
                if value_52:
                    value_67 = _Vector([], 0)
                    local_t2p_l69_b7c6e616fa_67 = _Cell(value_67)
                    value_69 = local_t2p_l69_b7c6e616fa_67
                    value_70 = value_69
                    local_t2p_l70_df915044d4_70 = value_70
                    local_t2p_l71_410ee583b3_71 = 0.0
                    while True:
                        value_73 = local_t2p_l71_410ee583b3_71
                        value_74 = local_t2p_l62_b3013a9588_0
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74._value if not value_74._state else value_74.get()
                        value_76 = (value_75._fields[3].get() if value_75._addressed & (1 << 3) else value_75._fields[3])
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76._value if not value_76._state else value_76.get()
                        value_78 = len(value_77.cells)
                        value_79 = int(value_78) & ((1 << 64) - 1)
                        value_80 = float(value_79)
                        value_81 = value_73 < value_80
                        value_82 = value_81
                        if not value_82:
                            break
                        try:
                            value_83 = local_t2p_l71_410ee583b3_71
                            value_84 = local_t2p_l68_7c1e8a52bd_11
                            value_85 = value_83 != value_84
                            if value_85:
                                def value_86():
                                    nonlocal local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, local_t2p_l65_f9c133897b_3, local_t2p_l66_5e235f308e_4, local_t2p_l67_c324e1f797_5, local_t2p_l68_7c1e8a52bd_11, local_t2p_l71_410ee583b3_71
                                    value_87 = local_t2p_l70_df915044d4_70
                                    if value_87 is None:
                                        raise PortableFault(1, None)
                                    value_88 = value_87._value if not value_87._state else value_87.get()
                                    value_89 = local_t2p_l62_b3013a9588_0
                                    if value_89 is None:
                                        raise PortableFault(1, None)
                                    value_90 = value_89._value if not value_89._state else value_89.get()
                                    value_91 = (value_90._fields[3].get() if value_90._addressed & (1 << 3) else value_90._fields[3])
                                    if value_91 is None:
                                        raise PortableFault(1, None)
                                    value_92 = value_91._value if not value_91._state else value_91.get()
                                    value_93 = local_t2p_l71_410ee583b3_71
                                    value_94 = value_93
                                    if math.isnan(value_94):
                                        value_94 = 0
                                    elif math.isinf(value_94):
                                        value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                    else:
                                        value_94 = int(value_94)
                                    value_95 = int(value_94) & ((1 << 64) - 1)
                                    if value_95 < 0 or value_95 >= len(value_92.cells):
                                        raise PortableFault(1, None)
                                    value_96 = value_92.cells[value_95]
                                    value_96 = value_96._value if not value_96._state else value_96.get()
                                    value_97 = value_88.capacity
                                    try:
                                        value_88.cells.append(_Cell(value_96))
                                        value_98 = len(value_88.cells)
                                        value_88.capacity = value_97 if value_98 <= value_97 else max(value_98, max(1, value_97 * 2))
                                        if value_88.capacity != value_97:
                                            value_88.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                value_86()
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_99 = local_t2p_l71_410ee583b3_71
                            value_100 = value_99 + 1.0
                            local_t2p_l71_410ee583b3_71 = value_100
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_101 = None
                    try:
                        value_103 = local_t2p_l62_b3013a9588_0
                        if value_103 is None:
                            raise PortableFault(1, None)
                        value_104 = value_103._value if not value_103._state else value_103.get()
                        value_102 = value_104
                    except PortableFault as value_105:
                        value_101 = value_105
                        value_102 = None
                    value_106 = local_t2p_l70_df915044d4_70
                    if value_101 is not None:
                        raise value_101
                    value_102._cell(3).value = value_106
                    value_107 = local_t2p_l65_f9c133897b_3
                    value_108 = value_107 < 0.0
                    value_109 = value_108
                    if not value_108:
                        value_110 = local_t2p_l66_5e235f308e_4
                        value_111 = value_110 < 0.0
                        value_109 = value_111
                    value_112 = value_109
                    if not value_109:
                        value_113 = local_t2p_l65_f9c133897b_3
                        if 1.0 == 0.0:
                            value_114 = float('nan')
                        else:
                            try:
                                value_114 = math.fmod(value_113, 1.0)
                            except ValueError:
                                value_114 = float('nan')
                        value_115 = value_114 != 0.0
                        value_112 = value_115
                    value_116 = value_112
                    if not value_112:
                        value_117 = local_t2p_l66_5e235f308e_4
                        if 1.0 == 0.0:
                            value_118 = float('nan')
                        else:
                            try:
                                value_118 = math.fmod(value_117, 1.0)
                            except ValueError:
                                value_118 = float('nan')
                        value_119 = value_118 != 0.0
                        value_116 = value_119
                    value_120 = value_116
                    if not value_116:
                        value_121 = local_t2p_l67_c324e1f797_5
                        value_122 = value_121
                        if value_121:
                            value_123 = local_t2p_l65_f9c133897b_3
                            value_124 = value_123 == 0.0
                            value_125 = value_124
                            if not value_124:
                                value_126 = local_t2p_l66_5e235f308e_4
                                value_127 = value_126 == 0.0
                                value_125 = value_127
                            value_122 = value_125
                        value_120 = value_122
                    if value_120:
                        value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid native image completion dimensions", True)
                        return None
                    else:
                        pass
                    value_129 = local_t2p_l62_b3013a9588_0
                    if value_129 is None:
                        raise PortableFault(1, None)
                    value_130 = value_129._value if not value_129._state else value_129.get()
                    value_131 = (value_130._fields[4].get() if value_130._addressed & (1 << 4) else value_130._fields[4])
                    if value_131 is None:
                        raise PortableFault(1, None)
                    value_132 = value_131._value if not value_131._state else value_131.get()
                    value_133 = local_t2p_l63_db453540ac_1
                    value_134 = local_t2p_l64_adcd6ff785_2
                    value_135 = local_t2p_l65_f9c133897b_3
                    value_136 = local_t2p_l66_5e235f308e_4
                    value_137 = local_t2p_l67_c324e1f797_5
                    value_138 = Type_t2p_rt_browser_images_ts_ImageCompletion_281b8f366f(value_133, value_134, value_135, value_136, value_137)
                    local_t2p_l72_8a8b358134_138 = _Cell(value_138)
                    value_140 = local_t2p_l72_8a8b358134_138
                    value_141 = value_140
                    value_142 = value_132.capacity
                    try:
                        value_132.cells.append(_Cell(value_141))
                        value_143 = len(value_132.cells)
                        value_132.capacity = value_142 if value_143 <= value_142 else max(value_143, max(1, value_142 * 2))
                        if value_132.capacity != value_142:
                            value_132.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_144 = local_t2p_l68_7c1e8a52bd_11
                value_145 = value_144 + 1.0
                local_t2p_l68_7c1e8a52bd_11 = value_145
            except _Continue:
                continue
            except _Break:
                break
        value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: image completion has no pending request", True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_images_ts_jsBrowserImageT_37c0040d85(state, local_t2p_l73_0c46b7f83c_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImageT_37c0040d85"
    if not _by_value:
        local_t2p_l73_0c46b7f83c_0 = local_t2p_l73_0c46b7f83c_0._value if not local_t2p_l73_0c46b7f83c_0._state else local_t2p_l73_0c46b7f83c_0.get()
    try:
        value_2 = local_t2p_l73_0c46b7f83c_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_8 == 0.0
        if value_9:
            return False
        else:
            pass
        value_10 = local_t2p_l73_0c46b7f83c_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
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
        value_16 = value_13.cells[value_15]
        value_16 = value_16._value if not value_16._state else value_16.get()
        local_t2p_l74_dfd2936577_16 = value_16
        value_18 = _Vector([], 0)
        local_t2p_l75_8904cfc5f1_18 = _Cell(value_18)
        value_20 = local_t2p_l75_8904cfc5f1_18
        value_21 = value_20
        local_t2p_l76_7abea40ec6_21 = value_21
        local_t2p_l77_93acd82ba8_22 = 1.0
        while True:
            value_24 = local_t2p_l77_93acd82ba8_22
            value_25 = local_t2p_l73_0c46b7f83c_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[4].get() if value_26._addressed & (1 << 4) else value_26._fields[4])
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = len(value_28.cells)
            value_30 = int(value_29) & ((1 << 64) - 1)
            value_31 = float(value_30)
            value_32 = value_24 < value_31
            value_33 = value_32
            if not value_33:
                break
            try:
                value_34 = local_t2p_l76_7abea40ec6_21
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = local_t2p_l73_0c46b7f83c_0
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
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
                value_43 = value_39.cells[value_42]
                value_43 = value_43._value if not value_43._state else value_43.get()
                value_44 = value_35.capacity
                try:
                    value_35.cells.append(_Cell(value_43))
                    value_45 = len(value_35.cells)
                    value_35.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                    if value_35.capacity != value_44:
                        value_35.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_46 = local_t2p_l77_93acd82ba8_22
                value_47 = value_46 + 1.0
                local_t2p_l77_93acd82ba8_22 = value_47
            except _Continue:
                continue
            except _Break:
                break
        value_48 = None
        try:
            value_50 = local_t2p_l73_0c46b7f83c_0
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_49 = value_51
        except PortableFault as value_52:
            value_48 = value_52
            value_49 = None
        value_53 = local_t2p_l76_7abea40ec6_21
        if value_48 is not None:
            raise value_48
        value_49._cell(4).value = value_53
        value_54 = local_t2p_l73_0c46b7f83c_0
        value_55 = local_t2p_l74_dfd2936577_16
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
        if value_57 is None:
            raise PortableFault(1, None)
        value_58 = value_57._value if not value_57._state else value_57.get()
        value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
        value_60 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_54, value_59, True)
        local_t2p_l78_74f2c69a00_60 = value_60
        value_62 = local_t2p_l78_74f2c69a00_60
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
        value_65 = local_t2p_l74_dfd2936577_16
        if value_65 is None:
            raise PortableFault(1, None)
        value_66 = value_65._value if not value_65._state else value_65.get()
        value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
        value_70 = value_64 != value_69
        if value_70:
            return True
        else:
            pass
        value_71 = None
        try:
            value_73 = local_t2p_l78_74f2c69a00_60
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_72 = value_74
        except PortableFault as value_75:
            value_71 = value_75
            value_72 = None
        if value_71 is not None:
            raise value_71
        value_72._cell(4).value = True
        value_76 = None
        try:
            value_78 = local_t2p_l78_74f2c69a00_60
            if value_78 is None:
                raise PortableFault(1, None)
            value_79 = value_78._value if not value_78._state else value_78.get()
            value_77 = value_79
        except PortableFault as value_80:
            value_76 = value_80
            value_77 = None
        value_81 = local_t2p_l74_dfd2936577_16
        if value_81 is None:
            raise PortableFault(1, None)
        value_82 = value_81._value if not value_81._state else value_81.get()
        value_83 = (value_82._fields[4].get() if value_82._addressed & (1 << 4) else value_82._fields[4])
        value_84 = not (value_83)
        if value_76 is not None:
            raise value_76
        value_77._cell(7).value = value_84
        value_85 = None
        try:
            value_87 = local_t2p_l78_74f2c69a00_60
            if value_87 is None:
                raise PortableFault(1, None)
            value_88 = value_87._value if not value_87._state else value_87.get()
            value_86 = value_88
        except PortableFault as value_89:
            value_85 = value_89
            value_86 = None
        value_90 = local_t2p_l74_dfd2936577_16
        if value_90 is None:
            raise PortableFault(1, None)
        value_91 = value_90._value if not value_90._state else value_90.get()
        value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
        if value_85 is not None:
            raise value_85
        value_86._cell(3).value = value_92
        value_93 = None
        try:
            value_95 = local_t2p_l78_74f2c69a00_60
            if value_95 is None:
                raise PortableFault(1, None)
            value_96 = value_95._value if not value_95._state else value_95.get()
            value_94 = value_96
        except PortableFault as value_97:
            value_93 = value_97
            value_94 = None
        value_98 = local_t2p_l74_dfd2936577_16
        if value_98 is None:
            raise PortableFault(1, None)
        value_99 = value_98._value if not value_98._state else value_98.get()
        value_100 = (value_99._fields[4].get() if value_99._addressed & (1 << 4) else value_99._fields[4])
        if value_100:
            value_102 = local_t2p_l74_dfd2936577_16
            if value_102 is None:
                raise PortableFault(1, None)
            value_103 = value_102._value if not value_102._state else value_102.get()
            value_104 = (value_103._fields[2].get() if value_103._addressed & (1 << 2) else value_103._fields[2])
            value_101 = value_104
        else:
            value_101 = 0.0
        if value_93 is not None:
            raise value_93
        value_94._cell(5).value = value_101
        value_105 = None
        try:
            value_107 = local_t2p_l78_74f2c69a00_60
            if value_107 is None:
                raise PortableFault(1, None)
            value_108 = value_107._value if not value_107._state else value_107.get()
            value_106 = value_108
        except PortableFault as value_109:
            value_105 = value_109
            value_106 = None
        value_110 = local_t2p_l74_dfd2936577_16
        if value_110 is None:
            raise PortableFault(1, None)
        value_111 = value_110._value if not value_110._state else value_110.get()
        value_112 = (value_111._fields[4].get() if value_111._addressed & (1 << 4) else value_111._fields[4])
        if value_112:
            value_114 = local_t2p_l74_dfd2936577_16
            if value_114 is None:
                raise PortableFault(1, None)
            value_115 = value_114._value if not value_114._state else value_114.get()
            value_116 = (value_115._fields[3].get() if value_115._addressed & (1 << 3) else value_115._fields[3])
            value_113 = value_116
        else:
            value_113 = 0.0
        if value_105 is not None:
            raise value_105
        value_106._cell(6).value = value_113
        value_117 = local_t2p_l73_0c46b7f83c_0
        if value_117 is None:
            raise PortableFault(1, None)
        value_118 = value_117._value if not value_117._state else value_117.get()
        value_119 = (value_118._fields[0].get() if value_118._addressed & (1 << 0) else value_118._fields[0])
        if value_119 is None:
            raise PortableFault(1, None)
        value_120 = value_119._value if not value_119._state else value_119.get()
        value_121 = (value_120._fields[6].get() if value_120._addressed & (1 << 6) else value_120._fields[6])
        value_122 = local_t2p_l73_0c46b7f83c_0
        value_123 = _Cell(value_122)
        value_124 = local_t2p_l74_dfd2936577_16
        value_125 = _Cell(value_124)
        value_126 = local_t2p_l78_74f2c69a00_60
        value_127 = _Cell(value_126)
        def value_128(capture0, capture1, capture2):
            def invoke():
                return fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79(state, capture0, capture1, capture2)
            def clone():
                value_129 = capture0._value if not capture0._state else capture0.get()
                value_130 = _Cell(value_129)
                value_131 = capture1._value if not capture1._state else capture1.get()
                value_132 = _Cell(value_131)
                value_133 = capture2._value if not capture2._state else capture2.get()
                value_134 = _Cell(value_133)
                return value_128(value_130, value_132, value_134)
            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79), (state, capture0, capture1, capture2,))
        value_135 = value_128(value_123, value_125, value_127)
        if value_121 is None:
            raise PortableFault(1, None)
        value_136 = value_121.invoke(value_135)
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_images_ts_jsBrowserImages_9baaf076e7(state, local_t2p_l79_e582939d8a_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImages_9baaf076e7"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l79_e582939d8a_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        if value_2 is not None:
            raise value_2
        value_3._cell(6).value = False
        value_7 = None
        try:
            value_9 = local_t2p_l79_e582939d8a_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = _Vector([], 0)
        local_t2p_l80_57d75c6e32_12 = _Cell(value_12)
        value_14 = local_t2p_l80_57d75c6e32_12
        value_15 = value_14
        if value_7 is not None:
            raise value_7
        value_8._cell(2).value = value_15
        value_16 = None
        try:
            value_18 = local_t2p_l79_e582939d8a_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_17 = value_19
        except PortableFault as value_20:
            value_16 = value_20
            value_17 = None
        value_21 = _Vector([], 0)
        local_t2p_l81_ac80d6242e_21 = _Cell(value_21)
        value_23 = local_t2p_l81_ac80d6242e_21
        value_24 = value_23
        if value_16 is not None:
            raise value_16
        value_17._cell(3).value = value_24
        value_25 = None
        try:
            value_27 = local_t2p_l79_e582939d8a_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_26 = value_28
        except PortableFault as value_29:
            value_25 = value_29
            value_26 = None
        value_30 = _Vector([], 0)
        local_t2p_l82_620cd159b2_30 = _Cell(value_30)
        value_32 = local_t2p_l82_620cd159b2_30
        value_33 = value_32
        if value_25 is not None:
            raise value_25
        value_26._cell(4).value = value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8 = False
def fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, local_t2p_l83_8862fa430a_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
    global _linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8 = True
    try:
        value_2 = local_t2p_l83_8862fa430a_0
        value_3 = value_2.tag
        value_4 = value_3 == 4
        if value_4:
            value_5 = local_t2p_l83_8862fa430a_0
            if value_5.tag != 4:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            return value_6
        else:
            pass
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: image catalog text missing", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476 = False
def fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476(state, local_t2p_l84_b80febd6a6_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476"
    if not _by_value:
        local_t2p_l84_b80febd6a6_0 = local_t2p_l84_b80febd6a6_0._value if not local_t2p_l84_b80febd6a6_0._state else local_t2p_l84_b80febd6a6_0.get()
    global _linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476 = True
    try:
        value_2 = local_t2p_l84_b80febd6a6_0
        value_3 = value_2.tag
        value_4 = value_3 == 3
        if value_4:
            value_5 = local_t2p_l84_b80febd6a6_0
            if value_5.tag != 3:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            return value_6
        else:
            pass
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: image catalog dimension missing", True)
        return 0.0
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f = False
def fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f(state, local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f"
    if not _by_value:
        local_t2p_l85_d19e62c43f_0 = local_t2p_l85_d19e62c43f_0._value if not local_t2p_l85_d19e62c43f_0._state else local_t2p_l85_d19e62c43f_0.get()
        local_t2p_l86_e42fdd540d_1 = local_t2p_l86_e42fdd540d_1._value if not local_t2p_l86_e42fdd540d_1._state else local_t2p_l86_e42fdd540d_1.get()
    global _linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f = True
    try:
        local_t2p_l87_b8501ed3b0_2 = 0.0
        while True:
            value_4 = local_t2p_l87_b8501ed3b0_2
            value_5 = local_t2p_l85_d19e62c43f_0
            value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5, True)
            value_7 = value_4 < value_6
            value_8 = value_7
            if not value_8:
                break
            try:
                value_9 = local_t2p_l85_d19e62c43f_0
                value_10 = local_t2p_l87_b8501ed3b0_2
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_9, value_10, True)
                local_t2p_l88_53a4f681e3_11 = value_11
                value_13 = local_t2p_l86_e42fdd540d_1
                value_14 = local_t2p_l88_53a4f681e3_11
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "request", True)
                value_16 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_15, True)
                value_17 = value_13 == value_16
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l86_e42fdd540d_1
                    value_20 = local_t2p_l88_53a4f681e3_11
                    value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "url", True)
                    value_22 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_21, True)
                    value_23 = value_19 == value_22
                    value_18 = value_23
                if value_18:
                    value_24 = local_t2p_l88_53a4f681e3_11
                    return value_24
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_25 = local_t2p_l87_b8501ed3b0_2
                value_26 = value_25 + 1.0
                local_t2p_l87_b8501ed3b0_2 = value_26
            except _Continue:
                continue
            except _Break:
                break
        value_27 = local_t2p_l86_e42fdd540d_1
        value_28 = "t2p: image resource is outside the bound static catalog: " + value_27
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_28, True)
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_images_ts_jsBrowserImageC_480e39a651(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImageC_480e39a651"
    if not _by_value:
        local_t2p_l89_8ab40717a2_0 = local_t2p_l89_8ab40717a2_0._value if not local_t2p_l89_8ab40717a2_0._state else local_t2p_l89_8ab40717a2_0.get()
        local_t2p_l90_7eadb0def4_1 = local_t2p_l90_7eadb0def4_1._value if not local_t2p_l90_7eadb0def4_1._state else local_t2p_l90_7eadb0def4_1.get()
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l89_8ab40717a2_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_4 = value_6
        except PortableFault as value_7:
            value_3 = value_7
            value_4 = None
        value_8 = local_t2p_l90_7eadb0def4_1
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c), (state, capture0,))
        value_14 = value_10(value_9)
        if value_3 is not None:
            raise value_3
        value_4._cell(8).value = value_14
        value_15 = None
        try:
            value_17 = local_t2p_l89_8ab40717a2_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_16 = value_18
        except PortableFault as value_19:
            value_15 = value_19
            value_16 = None
        value_20 = local_t2p_l89_8ab40717a2_0
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l90_7eadb0def4_1
        value_23 = _Cell(value_22)
        def value_24(capture0, capture1):
            def invoke(argument2):
                return fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _Cell(value_25)
                value_27 = capture1._value if not capture1._state else capture1.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                return value_24(value_26, value_29)
            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac), (state, capture0, capture1,))
        value_30 = value_24(value_21, value_23)
        if value_15 is not None:
            raise value_15
        value_16._cell(7).value = value_30
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9(state, local_t2p_l91_73f9084c56_0) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979(state, local_t2p_l92_887e886a3b_0) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979 = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: relative image URL needs its original document base/resource owner", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'Image': Please use the 'new' operator, this DOM object constructor cannot be called as a function.", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1, local_t2p_l97_710aa6b62f_2, local_t2p_l98_fb80d8a83a_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d"
    if not _by_value:
        local_t2p_l95_83189293b8_0 = local_t2p_l95_83189293b8_0._value if not local_t2p_l95_83189293b8_0._state else local_t2p_l95_83189293b8_0.get()
        local_t2p_l96_15cb31a92e_1 = local_t2p_l96_15cb31a92e_1._value if not local_t2p_l96_15cb31a92e_1._state else local_t2p_l96_15cb31a92e_1.get()
        local_t2p_l98_fb80d8a83a_3 = local_t2p_l98_fb80d8a83a_3._value if not local_t2p_l98_fb80d8a83a_3._state else local_t2p_l98_fb80d8a83a_3.get()
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d, unit_557cc4ea44b0, unit_aae94d9c4648
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d = True
    try:
        value_5 = local_t2p_l96_15cb31a92e_1
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6(state, value_7, "img", "http://www.w3.org/1999/xhtml", True)
        local_t2p_l99_92f082e013_8 = value_8
        value_10 = local_t2p_l96_15cb31a92e_1
        value_11 = local_t2p_l99_92f082e013_8
        value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_10, value_11, True)
        local_t2p_l100_b145b592de_12 = value_12
        value_14 = local_t2p_l98_fb80d8a83a_3
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = len(value_15.cells)
        value_17 = int(value_16) & ((1 << 64) - 1)
        value_18 = float(value_17)
        value_19 = value_18 > 0.0
        if value_19:
            value_20 = local_t2p_l95_83189293b8_0
            value_21 = local_t2p_l99_92f082e013_8
            value_22 = local_t2p_l98_fb80d8a83a_3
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
            value_27 = fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, value_20, value_21, "width", value_26, True)
        else:
            pass
        value_28 = local_t2p_l98_fb80d8a83a_3
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = len(value_29.cells)
        value_31 = int(value_30) & ((1 << 64) - 1)
        value_32 = float(value_31)
        value_33 = value_32 > 1.0
        if value_33:
            value_34 = local_t2p_l95_83189293b8_0
            value_35 = local_t2p_l99_92f082e013_8
            value_36 = local_t2p_l98_fb80d8a83a_3
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = 1.0
            if math.isnan(value_38):
                value_38 = 0
            elif math.isinf(value_38):
                value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
            else:
                value_38 = int(value_38)
            value_39 = int(value_38) & ((1 << 64) - 1)
            if value_39 < 0 or value_39 >= len(value_37.cells):
                raise PortableFault(1, None)
            value_40 = value_37.cells[value_39]
            value_40 = value_40._value if not value_40._state else value_40.get()
            value_41 = fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, value_34, value_35, "height", value_40, True)
        else:
            pass
        value_42 = local_t2p_l100_b145b592de_12
        return value_42
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'HTMLImageElement': Illegal constructor", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046"
    if not _by_value:
        local_t2p_l103_c6600a5705_0 = local_t2p_l103_c6600a5705_0._value if not local_t2p_l103_c6600a5705_0._state else local_t2p_l103_c6600a5705_0.get()
        local_t2p_l104_7e36effbcb_1 = local_t2p_l104_7e36effbcb_1._value if not local_t2p_l104_7e36effbcb_1._state else local_t2p_l104_7e36effbcb_1.get()
        local_t2p_l105_94afa48e74_2 = local_t2p_l105_94afa48e74_2._value if not local_t2p_l105_94afa48e74_2._state else local_t2p_l105_94afa48e74_2.get()
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046 = True
    try:
        value_5 = local_t2p_l103_c6600a5705_0
        value_6 = local_t2p_l105_94afa48e74_2
        value_7 = fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, value_5, value_6, True)
        local_t2p_l107_4e12ac27c8_7 = value_7
        value_9 = local_t2p_l103_c6600a5705_0
        value_10 = local_t2p_l107_4e12ac27c8_7
        value_11 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_9, value_10, True)
        local_t2p_l108_d9cd7b3475_11 = value_11
        value_13 = local_t2p_l104_7e36effbcb_1
        value_14 = value_13 == "alt"
        if value_14:
            value_15 = local_t2p_l103_c6600a5705_0
            value_16 = local_t2p_l107_4e12ac27c8_7
            value_17 = fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, value_15, value_16, "alt", True)
            value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_17, True)
            return value_18
        else:
            pass
        value_19 = local_t2p_l104_7e36effbcb_1
        value_20 = value_19 == "src"
        if value_20:
            value_21 = local_t2p_l103_c6600a5705_0
            value_22 = local_t2p_l107_4e12ac27c8_7
            value_23 = fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, value_21, value_22, "src", True)
            local_t2p_l109_9cb708f1bd_23 = value_23
            value_25 = local_t2p_l109_9cb708f1bd_23
            value_26 = value_25.encode('utf-16-le')
            def value_27(raw):
                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
            value_28 = value_27(value_26)
            local_t2p_l110_ea352cdc7a_28 = _Cell(value_28)
            value_30 = local_t2p_l110_ea352cdc7a_28
            value_31 = value_30
            local_t2p_l111_90fcc95819_31 = value_31
            value_33 = local_t2p_l109_9cb708f1bd_23
            value_34 = value_33 == ""
            value_35 = value_34
            if not value_34:
                value_36 = local_t2p_l111_90fcc95819_31
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = len(value_37.cells)
                value_39 = int(value_38) & ((1 << 64) - 1)
                value_40 = float(value_39)
                value_41 = value_40 >= 5.0
                value_42 = value_41
                if value_41:
                    value_43 = local_t2p_l111_90fcc95819_31
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = 0.0
                    if math.isnan(value_45):
                        value_45 = 0
                    elif math.isinf(value_45):
                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                    else:
                        value_45 = int(value_45)
                    value_46 = int(value_45) & ((1 << 64) - 1)
                    if value_46 < 0 or value_46 >= len(value_44.cells):
                        raise PortableFault(1, None)
                    value_47 = value_44.cells[value_46]
                    value_47 = value_47._value if not value_47._state else value_47.get()
                    value_48 = value_47 == 100.0
                    value_42 = value_48
                value_49 = value_42
                if value_42:
                    value_50 = local_t2p_l111_90fcc95819_31
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50._value if not value_50._state else value_50.get()
                    value_52 = 1.0
                    if math.isnan(value_52):
                        value_52 = 0
                    elif math.isinf(value_52):
                        value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                    else:
                        value_52 = int(value_52)
                    value_53 = int(value_52) & ((1 << 64) - 1)
                    if value_53 < 0 or value_53 >= len(value_51.cells):
                        raise PortableFault(1, None)
                    value_54 = value_51.cells[value_53]
                    value_54 = value_54._value if not value_54._state else value_54.get()
                    value_55 = value_54 == 97.0
                    value_49 = value_55
                value_56 = value_49
                if value_49:
                    value_57 = local_t2p_l111_90fcc95819_31
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = 2.0
                    if math.isnan(value_59):
                        value_59 = 0
                    elif math.isinf(value_59):
                        value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                    else:
                        value_59 = int(value_59)
                    value_60 = int(value_59) & ((1 << 64) - 1)
                    if value_60 < 0 or value_60 >= len(value_58.cells):
                        raise PortableFault(1, None)
                    value_61 = value_58.cells[value_60]
                    value_61 = value_61._value if not value_61._state else value_61.get()
                    value_62 = value_61 == 116.0
                    value_56 = value_62
                value_63 = value_56
                if value_56:
                    value_64 = local_t2p_l111_90fcc95819_31
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64._value if not value_64._state else value_64.get()
                    value_66 = 3.0
                    if math.isnan(value_66):
                        value_66 = 0
                    elif math.isinf(value_66):
                        value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                    else:
                        value_66 = int(value_66)
                    value_67 = int(value_66) & ((1 << 64) - 1)
                    if value_67 < 0 or value_67 >= len(value_65.cells):
                        raise PortableFault(1, None)
                    value_68 = value_65.cells[value_67]
                    value_68 = value_68._value if not value_68._state else value_68.get()
                    value_69 = value_68 == 97.0
                    value_63 = value_69
                value_70 = value_63
                if value_63:
                    value_71 = local_t2p_l111_90fcc95819_31
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71._value if not value_71._state else value_71.get()
                    value_73 = 4.0
                    if math.isnan(value_73):
                        value_73 = 0
                    elif math.isinf(value_73):
                        value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                    else:
                        value_73 = int(value_73)
                    value_74 = int(value_73) & ((1 << 64) - 1)
                    if value_74 < 0 or value_74 >= len(value_72.cells):
                        raise PortableFault(1, None)
                    value_75 = value_72.cells[value_74]
                    value_75 = value_75._value if not value_75._state else value_75.get()
                    value_76 = value_75 == 58.0
                    value_70 = value_76
                value_35 = value_70
            if value_35:
                value_77 = local_t2p_l109_9cb708f1bd_23
                value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_77, True)
                return value_78
            else:
                pass
            value_79 = local_t2p_l103_c6600a5705_0
            if value_79 is None:
                raise PortableFault(1, None)
            value_80 = value_79._value if not value_79._state else value_79.get()
            value_81 = (value_80._fields[8].get() if value_80._addressed & (1 << 8) else value_80._fields[8])
            value_82 = local_t2p_l109_9cb708f1bd_23
            if value_81 is None:
                raise PortableFault(1, None)
            value_83 = value_81.invoke(value_82)
            value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_83, True)
            return value_84
        else:
            pass
        value_85 = local_t2p_l104_7e36effbcb_1
        value_86 = value_85 == "width"
        value_87 = value_86
        if not value_86:
            value_88 = local_t2p_l104_7e36effbcb_1
            value_89 = value_88 == "height"
            value_87 = value_89
        if value_87:
            value_90 = local_t2p_l103_c6600a5705_0
            value_91 = local_t2p_l107_4e12ac27c8_7
            value_92 = local_t2p_l104_7e36effbcb_1
            value_93 = fn_t2p_rt_browser_images_ts_width_2877____9c40372016(state, value_90, value_91, value_92, True)
            value_94 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_93, True)
            return value_94
        else:
            pass
        value_95 = local_t2p_l104_7e36effbcb_1
        value_96 = value_95 == "naturalWidth"
        value_97 = value_96
        if not value_96:
            value_98 = local_t2p_l104_7e36effbcb_1
            value_99 = value_98 == "naturalHeight"
            value_97 = value_99
        if value_97:
            value_100 = local_t2p_l104_7e36effbcb_1
            value_101 = value_100 == "naturalWidth"
            if value_101:
                value_103 = local_t2p_l108_d9cd7b3475_11
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103._value if not value_103._state else value_103.get()
                value_105 = (value_104._fields[5].get() if value_104._addressed & (1 << 5) else value_104._fields[5])
                value_102 = value_105
            else:
                value_106 = local_t2p_l108_d9cd7b3475_11
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106._value if not value_106._state else value_106.get()
                value_108 = (value_107._fields[6].get() if value_107._addressed & (1 << 6) else value_107._fields[6])
                value_102 = value_108
            value_109 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_102, True)
            return value_109
        else:
            pass
        value_110 = local_t2p_l104_7e36effbcb_1
        value_111 = value_110 == "complete"
        if value_111:
            value_112 = local_t2p_l108_d9cd7b3475_11
            if value_112 is None:
                raise PortableFault(1, None)
            value_113 = value_112._value if not value_112._state else value_112.get()
            value_114 = (value_113._fields[4].get() if value_113._addressed & (1 << 4) else value_113._fields[4])
            value_115 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_114, True)
            return value_115
        else:
            pass
        value_116 = local_t2p_l108_d9cd7b3475_11
        if value_116 is None:
            raise PortableFault(1, None)
        value_117 = value_116._value if not value_116._state else value_116.get()
        value_118 = (value_117._fields[3].get() if value_117._addressed & (1 << 3) else value_117._fields[3])
        value_119 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_118, True)
        return value_119
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, local_t2p_l116_1b5eaeac14_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01"
    if not _by_value:
        local_t2p_l112_d2555c70f0_0 = local_t2p_l112_d2555c70f0_0._value if not local_t2p_l112_d2555c70f0_0._state else local_t2p_l112_d2555c70f0_0.get()
        local_t2p_l113_2af19f2002_1 = local_t2p_l113_2af19f2002_1._value if not local_t2p_l113_2af19f2002_1._state else local_t2p_l113_2af19f2002_1.get()
        local_t2p_l114_c1b047f1d0_2 = local_t2p_l114_c1b047f1d0_2._value if not local_t2p_l114_c1b047f1d0_2._state else local_t2p_l114_c1b047f1d0_2.get()
        local_t2p_l115_7d3eede67d_3 = local_t2p_l115_7d3eede67d_3._value if not local_t2p_l115_7d3eede67d_3._state else local_t2p_l115_7d3eede67d_3.get()
        local_t2p_l116_1b5eaeac14_4 = local_t2p_l116_1b5eaeac14_4._value if not local_t2p_l116_1b5eaeac14_4._state else local_t2p_l116_1b5eaeac14_4.get()
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01, unit_978244ecfe9e, unit_bc6bfd611a40, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01 = True
    try:
        value_6 = local_t2p_l112_d2555c70f0_0
        value_7 = local_t2p_l115_7d3eede67d_3
        value_8 = fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, value_6, value_7, True)
        local_t2p_l117_eddef7ff3e_8 = value_8
        value_10 = local_t2p_l116_1b5eaeac14_4
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 == 0.0
        if value_15:
            value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: direct image setter without argument needs its native conversion profile", True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l114_c1b047f1d0_2
        value_18 = value_17 == "width"
        value_19 = value_18
        if not value_18:
            value_20 = local_t2p_l114_c1b047f1d0_2
            value_21 = value_20 == "height"
            value_19 = value_21
        if value_19:
            value_22 = local_t2p_l112_d2555c70f0_0
            value_23 = local_t2p_l117_eddef7ff3e_8
            value_24 = local_t2p_l114_c1b047f1d0_2
            value_25 = local_t2p_l116_1b5eaeac14_4
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = 0.0
            if math.isnan(value_27):
                value_27 = 0
            elif math.isinf(value_27):
                value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
            else:
                value_27 = int(value_27)
            value_28 = int(value_27) & ((1 << 64) - 1)
            if value_28 < 0 or value_28 >= len(value_26.cells):
                raise PortableFault(1, None)
            value_29 = value_26.cells[value_28]
            value_29 = value_29._value if not value_29._state else value_29.get()
            value_30 = fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, value_22, value_23, value_24, value_29, True)
        else:
            value_31 = local_t2p_l113_2af19f2002_1
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
            value_34 = local_t2p_l117_eddef7ff3e_8
            value_35 = local_t2p_l114_c1b047f1d0_2
            value_36 = local_t2p_l116_1b5eaeac14_4
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = 0.0
            if math.isnan(value_38):
                value_38 = 0
            elif math.isinf(value_38):
                value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
            else:
                value_38 = int(value_38)
            value_39 = int(value_38) & ((1 << 64) - 1)
            if value_39 < 0 or value_39 >= len(value_37.cells):
                raise PortableFault(1, None)
            value_40 = value_37.cells[value_39]
            value_40 = value_40._value if not value_40._state else value_40.get()
            value_41 = local_t2p_l114_c1b047f1d0_2
            value_42 = "Failed to set the '" + value_41
            value_43 = value_42 + "' property on 'HTMLImageElement': "
            value_44 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_40, value_43, True)
            value_45 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_33, value_34, value_35, value_44, True)
        value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_46
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa"
    if not _by_value:
        local_t2p_l118_0f6ac37989_0 = local_t2p_l118_0f6ac37989_0._value if not local_t2p_l118_0f6ac37989_0._state else local_t2p_l118_0f6ac37989_0.get()
        local_t2p_l119_ee62bc8e3f_1 = local_t2p_l119_ee62bc8e3f_1._value if not local_t2p_l119_ee62bc8e3f_1._state else local_t2p_l119_ee62bc8e3f_1.get()
        local_t2p_l120_83e9545801_2 = local_t2p_l120_83e9545801_2._value if not local_t2p_l120_83e9545801_2._state else local_t2p_l120_83e9545801_2.get()
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa, unit_276a81d31fb4, unit_557cc4ea44b0, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa = True
    try:
        value_5 = local_t2p_l118_0f6ac37989_0
        value_6 = local_t2p_l118_0f6ac37989_0
        value_7 = local_t2p_l120_83e9545801_2
        value_8 = fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, value_6, value_7, True)
        value_9 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_5, value_8, True)
        local_t2p_l122_6062ad4e09_9 = value_9
        value_11 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
        local_t2p_l123_b768544202_11 = value_11
        value_13 = local_t2p_l122_6062ad4e09_9
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[4].get() if value_14._addressed & (1 << 4) else value_14._fields[4])
        if value_15:
            value_16 = local_t2p_l122_6062ad4e09_9
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
            value_19 = value_18 > 0.0
            value_20 = value_19
            if value_19:
                value_21 = local_t2p_l122_6062ad4e09_9
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[7].get() if value_22._addressed & (1 << 7) else value_22._fields[7])
                value_24 = not (value_23)
                value_20 = value_24
            if value_20:
                value_25 = local_t2p_l123_b768544202_11
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_29 = _Vector([], 0)
                local_t2p_l124_90f030d837_29 = _Cell(value_29)
                value_31 = local_t2p_l124_90f030d837_29
                value_32 = value_31
                value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_27, value_28, value_32, True)
            else:
                value_34 = local_t2p_l123_b768544202_11
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_38 = local_t2p_l119_ee62bc8e3f_1
                value_39 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_38, "EncodingError", "The source image cannot be decoded.", True)
                value_40 = _Cell(value_39)
                value_41 = _Vector([value_40], 1)
                local_t2p_l125_dfc203f750_41 = _Cell(value_41)
                value_43 = local_t2p_l125_dfc203f750_41
                value_44 = value_43
                value_45 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_36, value_37, value_44, True)
        else:
            value_46 = local_t2p_l122_6062ad4e09_9
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[8].get() if value_47._addressed & (1 << 8) else value_47._fields[8])
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = local_t2p_l123_b768544202_11
            value_51 = value_49.capacity
            try:
                value_49.cells.append(_Cell(value_50))
                value_52 = len(value_49.cells)
                value_49.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                if value_49.capacity != value_51:
                    value_49.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        value_53 = local_t2p_l123_b768544202_11
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
        return value_55
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, local_t2p_l129_56603719a4_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248"
    if not _by_value:
        local_t2p_l126_a538c967b7_0 = local_t2p_l126_a538c967b7_0._value if not local_t2p_l126_a538c967b7_0._state else local_t2p_l126_a538c967b7_0.get()
        local_t2p_l127_ca7e0756c7_1 = local_t2p_l127_ca7e0756c7_1._value if not local_t2p_l127_ca7e0756c7_1._state else local_t2p_l127_ca7e0756c7_1.get()
        local_t2p_l128_3a025aedb1_2 = local_t2p_l128_3a025aedb1_2._value if not local_t2p_l128_3a025aedb1_2._state else local_t2p_l128_3a025aedb1_2.get()
        local_t2p_l129_56603719a4_3 = local_t2p_l129_56603719a4_3._value if not local_t2p_l129_56603719a4_3._state else local_t2p_l129_56603719a4_3.get()
    try:
        value_5 = local_t2p_l127_ca7e0756c7_1
        value_6 = local_t2p_l128_3a025aedb1_2
        value_7 = local_t2p_l129_56603719a4_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_8 = value_5.invoke(value_6, value_7)
        value_9 = local_t2p_l126_a538c967b7_0
        value_10 = local_t2p_l128_3a025aedb1_2
        value_11 = local_t2p_l129_56603719a4_3
        value_12 = fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf(state, value_9, value_10, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79"
    if not _by_value:
        local_t2p_l130_57da4bd172_0 = local_t2p_l130_57da4bd172_0._value if not local_t2p_l130_57da4bd172_0._state else local_t2p_l130_57da4bd172_0.get()
        local_t2p_l131_8161343142_1 = local_t2p_l131_8161343142_1._value if not local_t2p_l131_8161343142_1._state else local_t2p_l131_8161343142_1.get()
        local_t2p_l132_5f21fb8a24_2 = local_t2p_l132_5f21fb8a24_2._value if not local_t2p_l132_5f21fb8a24_2._state else local_t2p_l132_5f21fb8a24_2.get()
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79 = True
    try:
        value_4 = local_t2p_l131_8161343142_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
        if value_6:
            value_7 = local_t2p_l132_5f21fb8a24_2
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[8].get() if value_8._addressed & (1 << 8) else value_8._fields[8])
            local_t2p_l133_93c8fd8dd5_9 = value_9
            value_11 = None
            try:
                value_13 = local_t2p_l132_5f21fb8a24_2
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_12 = value_14
            except PortableFault as value_15:
                value_11 = value_15
                value_12 = None
            value_16 = _Vector([], 0)
            local_t2p_l134_a802cd0be7_16 = _Cell(value_16)
            value_18 = local_t2p_l134_a802cd0be7_16
            value_19 = value_18
            if value_11 is not None:
                raise value_11
            value_12._cell(8).value = value_19
            local_t2p_l135_096085a258_19 = 0.0
            while True:
                value_21 = local_t2p_l135_096085a258_19
                value_22 = local_t2p_l133_93c8fd8dd5_9
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = len(value_23.cells)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                value_27 = value_21 < value_26
                value_28 = value_27
                if not value_28:
                    break
                try:
                    value_29 = local_t2p_l133_93c8fd8dd5_9
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = local_t2p_l135_096085a258_19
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
                    value_34 = value_30.cells[value_33]
                    value_34 = value_34._value if not value_34._state else value_34.get()
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                    value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    value_38 = _Vector([], 0)
                    local_t2p_l136_ae846fa7aa_38 = _Cell(value_38)
                    value_40 = local_t2p_l136_ae846fa7aa_38
                    value_41 = value_40
                    value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_36, value_37, value_41, True)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_43 = local_t2p_l135_096085a258_19
                    value_44 = value_43 + 1.0
                    local_t2p_l135_096085a258_19 = value_44
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            value_45 = local_t2p_l130_57da4bd172_0
            value_46 = local_t2p_l132_5f21fb8a24_2
            value_47 = fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40(state, value_45, value_46, True)
        value_48 = local_t2p_l130_57da4bd172_0
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
        value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
        value_51 = local_t2p_l130_57da4bd172_0
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
        value_56 = local_t2p_l131_8161343142_1
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
        if value_58 is None:
            raise PortableFault(1, None)
        value_59 = value_58._value if not value_58._state else value_58.get()
        value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
        value_61 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_55, value_60, True)
        value_62 = local_t2p_l131_8161343142_1
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = (value_63._fields[4].get() if value_63._addressed & (1 << 4) else value_63._fields[4])
        if value_64:
            value_65 = "load"
        else:
            value_65 = "error"
        value_66 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d(state, value_50, value_61, value_65, True)
        value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_67
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c(state, local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c"
    if not _by_value:
        local_t2p_l137_81d478ef98_0 = local_t2p_l137_81d478ef98_0._value if not local_t2p_l137_81d478ef98_0._state else local_t2p_l137_81d478ef98_0.get()
        local_t2p_l138_ca7e7b6362_1 = local_t2p_l138_ca7e7b6362_1._value if not local_t2p_l138_ca7e7b6362_1._state else local_t2p_l138_ca7e7b6362_1.get()
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c = True
    try:
        value_3 = local_t2p_l137_81d478ef98_0
        value_4 = local_t2p_l138_ca7e7b6362_1
        value_5 = fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f(state, value_3, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "url", True)
        value_7 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac"
    if not _by_value:
        local_t2p_l139_5521bc3a57_0 = local_t2p_l139_5521bc3a57_0._value if not local_t2p_l139_5521bc3a57_0._state else local_t2p_l139_5521bc3a57_0.get()
        local_t2p_l140_e536a2cffc_1 = local_t2p_l140_e536a2cffc_1._value if not local_t2p_l140_e536a2cffc_1._state else local_t2p_l140_e536a2cffc_1.get()
        local_t2p_l141_870182163f_2 = local_t2p_l141_870182163f_2._value if not local_t2p_l141_870182163f_2._state else local_t2p_l141_870182163f_2.get()
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac = True
    try:
        value_4 = local_t2p_l140_e536a2cffc_1
        value_5 = local_t2p_l141_870182163f_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
        value_8 = fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f(state, value_4, value_7, True)
        local_t2p_l142_7614050236_8 = value_8
        value_10 = local_t2p_l142_7614050236_8
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "ok", True)
        local_t2p_l143_6d81c35155_11 = value_11
        value_13 = local_t2p_l143_6d81c35155_11
        value_14 = value_13.tag
        value_15 = value_14 != 2
        if value_15:
            value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: image catalog completion missing", True)
            return None
        else:
            pass
        value_17 = local_t2p_l139_5521bc3a57_0
        value_18 = local_t2p_l141_870182163f_2
        value_19 = local_t2p_l142_7614050236_8
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "url", True)
        value_21 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_20, True)
        value_22 = local_t2p_l142_7614050236_8
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "width", True)
        value_24 = fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476(state, value_23, True)
        value_25 = local_t2p_l142_7614050236_8
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "height", True)
        value_27 = fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476(state, value_26, True)
        value_28 = local_t2p_l143_6d81c35155_11
        if value_28.tag != 2:
            raise PortableFault(1, None)
        value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
        value_30 = fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15(state, value_17, value_18, value_21, value_24, value_27, value_29, True)
        return None
    except _Return as returned:
        return returned.value
