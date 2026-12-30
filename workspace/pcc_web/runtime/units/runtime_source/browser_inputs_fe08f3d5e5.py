# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_inputs_ts_InputState_747__c35029a97e(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f696e707574735f7473_s496e70757453746174655f373437"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_file_3b9c358f36(self):
        return self._cell(1)

    @property
    def _slot_files_3d7db37d08(self):
        return self._cell(2)

    @property
    def _slot_dirty_d0c92c764c(self):
        return self._cell(3)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(4)

    @property
    def _slot_checkedDirty_0c73f7121a(self):
        return self._cell(5)

    @property
    def _slot_checked_e61a3d78c6(self):
        return self._cell(6)

class Type_t2p_rt_browser_inputs_ts_JsBrowserInputs_3bd6e10700(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f696e707574735f7473_s4a7342726f77736572496e707574735f383830"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_dom_7e6e9877ff(self):
        return self._cell(0)

    @property
    def _slot_states_923b4b90ea(self):
        return self._cell(1)

_linked_fn_t2p_rt_browser_inputs_ts_attr_1088____1673b9a398 = False
def fn_t2p_rt_browser_inputs_ts_attr_1088____1673b9a398(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_inputs_ts_attr_1088____1673b9a398"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
    global _linked_fn_t2p_rt_browser_inputs_ts_attr_1088____1673b9a398, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_inputs_ts_attr_1088____1673b9a398:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_inputs_ts_attr_1088____1673b9a398 = True
    try:
        value_4 = local_t2p_l0_f2d30b3280_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = local_t2p_l1_135d58562b_1
        value_10 = local_t2p_l2_2f5406a576_2
        value_11 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_8, value_9, value_10, True)
        local_t2p_l3_4724bf89c3_11 = value_11
        value_13 = local_t2p_l3_4724bf89c3_11
        value_14 = value_13.tag
        value_15 = value_14 == 4
        if value_15:
            value_17 = local_t2p_l3_4724bf89c3_11
            if value_17.tag != 4:
                raise PortableFault(1, None)
            value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
            value_16 = value_18
        else:
            value_16 = ""
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_kind_1262____5b9088452c = False
def fn_t2p_rt_browser_inputs_ts_kind_1262____5b9088452c(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_inputs_ts_kind_1262____5b9088452c"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    global _linked_fn_t2p_rt_browser_inputs_ts_kind_1262____5b9088452c, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_inputs_ts_kind_1262____5b9088452c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_inputs_ts_kind_1262____5b9088452c = True
    try:
        value_3 = local_t2p_l4_683efe3e44_0
        value_4 = local_t2p_l5_b0cb50bf84_1
        value_5 = fn_t2p_rt_browser_inputs_ts_attr_1088____1673b9a398(state, value_3, value_4, "type", True)
        value_6 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_5, True)
        local_t2p_l6_67104717c4_6 = value_6
        value_8 = local_t2p_l6_67104717c4_6
        value_9 = value_8 == "password"
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l6_67104717c4_6
            value_12 = value_11 == "file"
            value_10 = value_12
        if value_10:
            value_13 = local_t2p_l6_67104717c4_6
            return value_13
        else:
            pass
        value_14 = [_Cell(item) for item in ("hidden", "search", "tel", "url", "email", "date", "month", "week", "time", "datetime-local", "number", "range", "color", "checkbox", "radio", "submit", "image", "reset", "button",)]
        value_15 = _Vector(value_14, 19)
        local_t2p_l7_cf2c831fd4_15 = _Cell(value_15)
        value_17 = local_t2p_l7_cf2c831fd4_15
        value_18 = value_17
        local_t2p_l8_73d7c64049_18 = value_18
        local_t2p_l9_48b1474cb7_19 = 0.0
        while True:
            value_21 = local_t2p_l9_48b1474cb7_19
            value_22 = local_t2p_l8_73d7c64049_18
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
                value_29 = local_t2p_l6_67104717c4_6
                value_30 = local_t2p_l8_73d7c64049_18
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = local_t2p_l9_48b1474cb7_19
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
                value_36 = value_29 == value_35
                if value_36:
                    value_37 = local_t2p_l6_67104717c4_6
                    value_38 = "t2p: input value mode needs its native protocol: " + value_37
                    value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_38, True)
                    return ""
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_40 = local_t2p_l9_48b1474cb7_19
                value_41 = value_40 + 1.0
                local_t2p_l9_48b1474cb7_19 = value_41
            except _Continue:
                continue
            except _Break:
                break
        return "text"
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_state_1766____c6bcf878ea = False
def fn_t2p_rt_browser_inputs_ts_state_1766____c6bcf878ea(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_inputs_ts_state_1766____c6bcf878ea"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
    global _linked_fn_t2p_rt_browser_inputs_ts_state_1766____c6bcf878ea, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_inputs_ts_state_1766____c6bcf878ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_inputs_ts_state_1766____c6bcf878ea = True
    try:
        value_3 = local_t2p_l10_bfb1783f2d_0
        value_4 = local_t2p_l11_3de17e38ad_1
        value_5 = fn_t2p_rt_browser_inputs_ts_kind_1262____5b9088452c(state, value_3, value_4, True)
        local_t2p_l12_ce5cecb714_5 = 0.0
        while True:
            value_7 = local_t2p_l12_ce5cecb714_5
            value_8 = local_t2p_l10_bfb1783f2d_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = value_7 < value_14
            value_16 = value_15
            if not value_16:
                break
            try:
                value_17 = local_t2p_l10_bfb1783f2d_0
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l12_ce5cecb714_5
                value_22 = value_21
                if math.isnan(value_22):
                    value_22 = 0
                elif math.isinf(value_22):
                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                else:
                    value_22 = int(value_22)
                value_23 = int(value_22) & ((1 << 64) - 1)
                if value_23 < 0 or value_23 >= len(value_20.cells):
                    raise PortableFault(1, None)
                value_24 = value_20.cells[value_23]
                value_24 = value_24._value if not value_24._state else value_24.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                value_27 = local_t2p_l11_3de17e38ad_1
                value_28 = value_26 == value_27
                if value_28:
                    value_29 = local_t2p_l10_bfb1783f2d_0
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = local_t2p_l12_ce5cecb714_5
                    value_34 = value_33
                    if math.isnan(value_34):
                        value_34 = 0
                    elif math.isinf(value_34):
                        value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                    else:
                        value_34 = int(value_34)
                    value_35 = int(value_34) & ((1 << 64) - 1)
                    if value_35 < 0 or value_35 >= len(value_32.cells):
                        raise PortableFault(1, None)
                    value_36 = value_32.cells[value_35]
                    value_36 = value_36._value if not value_36._state else value_36.get()
                    return value_36
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_37 = local_t2p_l12_ce5cecb714_5
                value_38 = value_37 + 1.0
                local_t2p_l12_ce5cecb714_5 = value_38
            except _Continue:
                continue
            except _Break:
                break
        value_39 = local_t2p_l11_3de17e38ad_1
        value_40 = local_t2p_l10_bfb1783f2d_0
        value_41 = local_t2p_l11_3de17e38ad_1
        value_42 = fn_t2p_rt_browser_inputs_ts_kind_1262____5b9088452c(state, value_40, value_41, True)
        value_43 = value_42 == "file"
        value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_45 = Type_t2p_rt_browser_inputs_ts_InputState_747__c35029a97e(value_39, value_43, value_44, False, "", False, False)
        local_t2p_l13_7c5e0b83ce_45 = _Cell(value_45)
        value_47 = local_t2p_l13_7c5e0b83ce_45
        value_48 = value_47
        local_t2p_l14_1e0578a88a_48 = value_48
        value_50 = local_t2p_l10_bfb1783f2d_0
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = local_t2p_l14_1e0578a88a_48
        value_55 = value_53.capacity
        try:
            value_53.cells.append(_Cell(value_54))
            value_56 = len(value_53.cells)
            value_53.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
            if value_53.capacity != value_55:
                value_53.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_57 = local_t2p_l14_1e0578a88a_48
        return value_57
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_inputs_ts_sanitize_2123___857a5eeeea(state, local_t2p_l15_c11a0aeb31_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_inputs_ts_sanitize_2123___857a5eeeea"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
    try:
        value_2 = local_t2p_l15_c11a0aeb31_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l16_0ee134e0ea_5 = _Cell(value_5)
        value_7 = local_t2p_l16_0ee134e0ea_5
        value_8 = value_7
        local_t2p_l17_abcbcd630c_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l18_8601e4b9fd_10 = _Cell(value_10)
        value_12 = local_t2p_l18_8601e4b9fd_10
        value_13 = value_12
        local_t2p_l19_4c1a73dcb3_13 = value_13
        local_t2p_l20_414de710bd_14 = 0.0
        while True:
            value_16 = local_t2p_l20_414de710bd_14
            value_17 = local_t2p_l17_abcbcd630c_8
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_16 < value_21
            value_23 = value_22
            if not value_23:
                break
            try:
                value_24 = local_t2p_l17_abcbcd630c_8
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l20_414de710bd_14
                value_27 = value_26
                if math.isnan(value_27):
                    value_27 = 0
                elif math.isinf(value_27):
                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                else:
                    value_27 = int(value_27)
                value_28 = int(value_27) & ((1 << 64) - 1)
                if value_28 < 0 or value_28 >= len(value_25.cells):
                    raise PortableFault(1, None)
                value_29 = value_25.cells[value_28]
                value_29 = value_29._value if not value_29._state else value_29.get()
                value_30 = value_29 != 10.0
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l17_abcbcd630c_8
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l20_414de710bd_14
                    value_35 = value_34
                    if math.isnan(value_35):
                        value_35 = 0
                    elif math.isinf(value_35):
                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                    else:
                        value_35 = int(value_35)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    if value_36 < 0 or value_36 >= len(value_33.cells):
                        raise PortableFault(1, None)
                    value_37 = value_33.cells[value_36]
                    value_37 = value_37._value if not value_37._state else value_37.get()
                    value_38 = value_37 != 13.0
                    value_31 = value_38
                if value_31:
                    value_39 = local_t2p_l19_4c1a73dcb3_13
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = local_t2p_l17_abcbcd630c_8
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41._value if not value_41._state else value_41.get()
                    value_43 = local_t2p_l20_414de710bd_14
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
                    value_46 = value_42.cells[value_45]
                    value_46 = value_46._value if not value_46._state else value_46.get()
                    value_47 = value_40.capacity
                    try:
                        value_40.cells.append(_Cell(value_46))
                        value_48 = len(value_40.cells)
                        value_40.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                        if value_40.capacity != value_47:
                            value_40.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_49 = local_t2p_l20_414de710bd_14
                value_50 = value_49 + 1.0
                local_t2p_l20_414de710bd_14 = value_50
            except _Continue:
                continue
            except _Break:
                break
        value_51 = local_t2p_l19_4c1a73dcb3_13
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = 0.0
        if math.isnan(value_53):
            value_53 = 0
        elif math.isinf(value_53):
            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
        else:
            value_53 = int(value_53)
        value_54 = int(value_53) & ((1 << 64) - 1)
        value_55 = local_t2p_l19_4c1a73dcb3_13
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = len(value_56.cells)
        value_58 = int(value_57) & ((1 << 64) - 1)
        value_59 = float(value_58)
        value_60 = value_59
        if math.isnan(value_60):
            value_60 = 0
        elif math.isinf(value_60):
            value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
        else:
            value_60 = int(value_60)
        value_61 = int(value_60) & ((1 << 64) - 1)
        if value_54 < 0 or value_61 < value_54 or value_61 > len(value_52.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_62 = bytearray()
        for value_63 in range(value_54, value_61):
            value_64 = value_52.cells[value_63]
            value_64 = value_64._value if not value_64._state else value_64.get()
            if not (0 <= value_64 <= 65535) or int(value_64) != value_64:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_65 = int(value_64)
            value_62.append(value_65 & 255)
            value_62.append(value_65 >> 8)
        try:
            value_66 = value_62.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_66
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_index_2357____55dc3ec215 = False
def fn_t2p_rt_browser_inputs_ts_index_2357____55dc3ec215(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_inputs_ts_index_2357____55dc3ec215"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
    global _linked_fn_t2p_rt_browser_inputs_ts_index_2357____55dc3ec215, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_inputs_ts_index_2357____55dc3ec215:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_inputs_ts_index_2357____55dc3ec215 = True
    try:
        value_3 = local_t2p_l21_5df930dc86_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l22_ac72df1520_1
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_5, value_6, "Element", True)
        local_t2p_l23_70c7383ef8_7 = value_7
        value_9 = local_t2p_l21_5df930dc86_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        value_14 = local_t2p_l23_70c7383ef8_7
        value_15 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_13, value_14, True)
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
        value_18 = value_17 != "input"
        if value_18:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            value_20 = -(1.0)
            return value_20
        else:
            pass
        value_21 = local_t2p_l23_70c7383ef8_7
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_6b10a2081f = False
def fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_6b10a2081f(state, local_t2p_l24_80c640f929_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_6b10a2081f"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
    global _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_6b10a2081f, unit_1b146fe98089, unit_557cc4ea44b0, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_6b10a2081f:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_6b10a2081f = True
    try:
        value_2 = local_t2p_l24_80c640f929_0
        value_3 = _Vector([], 0)
        local_t2p_l25_e68f9c066f_3 = _Cell(value_3)
        value_5 = local_t2p_l25_e68f9c066f_3
        value_6 = value_5
        value_7 = Type_t2p_rt_browser_inputs_ts_JsBrowserInputs_3bd6e10700(value_2, value_6)
        local_t2p_l26_3953cfda15_7 = _Cell(value_7)
        value_9 = local_t2p_l26_3953cfda15_7
        value_10 = value_9
        local_t2p_l27_bbe1d21ecf_10 = value_10
        value_12 = local_t2p_l24_80c640f929_0
        value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_12, "HTMLInputElement", True, True)
        local_t2p_l28_fa5f01525c_13 = value_13
        value_15 = [_Cell(item) for item in ("type", "value", "defaultValue", "checked", "defaultChecked", "disabled", "required", "readOnly", "multiple", "name", "placeholder", "autocomplete", "accept", "alt",)]
        value_16 = _Vector(value_15, 14)
        local_t2p_l29_4c5d1997b2_16 = _Cell(value_16)
        value_18 = local_t2p_l29_4c5d1997b2_16
        value_19 = value_18
        local_t2p_l30_f4b3324412_19 = value_19
        local_t2p_l31_c45a39a612_20 = 0.0
        while True:
            value_22 = local_t2p_l31_c45a39a612_20
            value_23 = local_t2p_l30_f4b3324412_19
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_28 = value_22 < value_27
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l30_f4b3324412_19
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = local_t2p_l31_c45a39a612_20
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
                local_t2p_l32_adacdc6612_35 = value_35
                value_37 = local_t2p_l32_adacdc6612_35
                value_38 = value_37 == "defaultValue"
                if value_38:
                    value_39 = "value"
                else:
                    value_40 = local_t2p_l32_adacdc6612_35
                    value_41 = value_40 == "defaultChecked"
                    if value_41:
                        value_42 = "checked"
                    else:
                        value_43 = local_t2p_l32_adacdc6612_35
                        value_44 = value_43 == "readOnly"
                        if value_44:
                            value_45 = "readonly"
                        else:
                            value_46 = local_t2p_l32_adacdc6612_35
                            value_45 = value_46
                        value_42 = value_45
                    value_39 = value_42
                local_t2p_l33_2273933e52_46 = value_39
                value_48 = local_t2p_l32_adacdc6612_35
                value_49 = value_48 == "checked"
                value_50 = value_49
                if not value_49:
                    value_51 = local_t2p_l32_adacdc6612_35
                    value_52 = value_51 == "defaultChecked"
                    value_50 = value_52
                value_53 = value_50
                if not value_50:
                    value_54 = local_t2p_l32_adacdc6612_35
                    value_55 = value_54 == "disabled"
                    value_53 = value_55
                value_56 = value_53
                if not value_53:
                    value_57 = local_t2p_l32_adacdc6612_35
                    value_58 = value_57 == "required"
                    value_56 = value_58
                value_59 = value_56
                if not value_56:
                    value_60 = local_t2p_l32_adacdc6612_35
                    value_61 = value_60 == "readOnly"
                    value_59 = value_61
                value_62 = value_59
                if not value_59:
                    value_63 = local_t2p_l32_adacdc6612_35
                    value_64 = value_63 == "multiple"
                    value_62 = value_64
                local_t2p_l34_ff37ecc8ca_64 = value_62
                value_66 = local_t2p_l28_fa5f01525c_13
                value_67 = local_t2p_l32_adacdc6612_35
                value_68 = local_t2p_l24_80c640f929_0
                value_69 = _Cell(value_68)
                value_70 = local_t2p_l27_bbe1d21ecf_10
                value_71 = _Cell(value_70)
                value_72 = local_t2p_l32_adacdc6612_35
                value_73 = _Cell(value_72)
                value_74 = local_t2p_l33_2273933e52_46
                value_75 = _Cell(value_74)
                value_76 = local_t2p_l34_ff37ecc8ca_64
                value_77 = _Cell(value_76)
                def value_78(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_d295960a78(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_79 = capture0._value if not capture0._state else capture0.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture1._value if not capture1._state else capture1.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture2._value if not capture2._state else capture2.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture3._value if not capture3._state else capture3.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture4._value if not capture4._state else capture4.get()
                        value_88 = _Cell(value_87)
                        return value_78(value_80, value_82, value_84, value_86, value_88)
                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_d295960a78, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_d295960a78), (state, capture0, capture1, capture2, capture3, capture4,))
                value_89 = value_78(value_69, value_71, value_73, value_75, value_77)
                value_90 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_66, "HTMLInputElement.prototype", value_67, "get", value_89, True)
                value_91 = local_t2p_l28_fa5f01525c_13
                value_92 = local_t2p_l32_adacdc6612_35
                value_93 = local_t2p_l24_80c640f929_0
                value_94 = _Cell(value_93)
                value_95 = local_t2p_l27_bbe1d21ecf_10
                value_96 = _Cell(value_95)
                value_97 = local_t2p_l32_adacdc6612_35
                value_98 = _Cell(value_97)
                value_99 = local_t2p_l33_2273933e52_46
                value_100 = _Cell(value_99)
                value_101 = local_t2p_l34_ff37ecc8ca_64
                value_102 = _Cell(value_101)
                def value_103(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_f3761590b4(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_104 = capture0._value if not capture0._state else capture0.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture1._value if not capture1._state else capture1.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture2._value if not capture2._state else capture2.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture3._value if not capture3._state else capture3.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture4._value if not capture4._state else capture4.get()
                        value_113 = _Cell(value_112)
                        return value_103(value_105, value_107, value_109, value_111, value_113)
                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_f3761590b4, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_f3761590b4), (state, capture0, capture1, capture2, capture3, capture4,))
                value_114 = value_103(value_94, value_96, value_98, value_100, value_102)
                value_115 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_91, "HTMLInputElement.prototype", value_92, "set", value_114, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_116 = local_t2p_l31_c45a39a612_20
                value_117 = value_116 + 1.0
                local_t2p_l31_c45a39a612_20 = value_117
            except _Continue:
                continue
            except _Break:
                break
        value_118 = local_t2p_l24_80c640f929_0
        value_119 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_118, "FileList", True, True)
        local_t2p_l35_b2aa569bbd_119 = value_119
        value_121 = local_t2p_l27_bbe1d21ecf_10
        value_122 = _Cell(value_121)
        def value_123(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_4e6106111b(state, capture0, _Cell(argument1))
            def clone():
                value_124 = capture0._value if not capture0._state else capture0.get()
                value_125 = _Cell(value_124)
                return value_123(value_125)
            return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_4e6106111b, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_4e6106111b), (state, capture0,))
        value_126 = value_123(value_122)
        local_t2p_l36_817f2a98e4_126 = value_126
        value_128 = local_t2p_l28_fa5f01525c_13
        value_129 = local_t2p_l27_bbe1d21ecf_10
        value_130 = _Cell(value_129)
        value_131 = local_t2p_l35_b2aa569bbd_119
        value_132 = _Cell(value_131)
        def value_133(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_38d66ecd23(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_134 = capture0._value if not capture0._state else capture0.get()
                value_135 = _Cell(value_134)
                value_136 = capture1._value if not capture1._state else capture1.get()
                value_137 = _storage._copy_e18b50ad06c684(value_136, True)
                value_138 = _Cell(value_137)
                return value_133(value_135, value_138)
            return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_38d66ecd23, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_38d66ecd23), (state, capture0, capture1,))
        value_139 = value_133(value_130, value_132)
        value_140 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_128, "HTMLInputElement.prototype", "files", "get", value_139, True)
        value_141 = local_t2p_l35_b2aa569bbd_119
        value_142 = local_t2p_l36_817f2a98e4_126
        value_143 = _Cell(value_142)
        def value_144(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_1a8dd3570e(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_145 = capture0._value if not capture0._state else capture0.get()
                value_146 = value_145.clone() if value_145 is not None else None
                value_147 = _Cell(value_146)
                return value_144(value_147)
            return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_1a8dd3570e, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_1a8dd3570e), (state, capture0,))
        value_148 = value_144(value_143)
        value_149 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_141, "FileList.prototype", "length", "get", value_148, True)
        value_150 = local_t2p_l35_b2aa569bbd_119
        value_151 = local_t2p_l36_817f2a98e4_126
        value_152 = _Cell(value_151)
        def value_153(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_fac2f80419(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_154 = capture0._value if not capture0._state else capture0.get()
                value_155 = value_154.clone() if value_154 is not None else None
                value_156 = _Cell(value_155)
                return value_153(value_156)
            return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_fac2f80419, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_fac2f80419), (state, capture0,))
        value_157 = value_153(value_152)
        value_158 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_150, "FileList.prototype", "item", "value", value_157, True)
        value_159 = local_t2p_l35_b2aa569bbd_119
        value_160 = value_159.tag
        value_161 = value_160 == 7
        if value_161:
            local_t2p_l37_91a9f6584d_161 = 0.0
            while True:
                value_163 = local_t2p_l37_91a9f6584d_161
                value_164 = local_t2p_l35_b2aa569bbd_119
                if value_164.tag != 7:
                    raise PortableFault(1, None)
                value_165 = (value_164._payload[0] if type(value_164._payload) is tuple else value_164._payload[0].get())
                if value_165 is None:
                    raise PortableFault(1, None)
                value_166 = value_165._value if not value_165._state else value_165.get()
                value_167 = (value_166._fields[3].get() if value_166._addressed & (1 << 3) else value_166._fields[3])
                if value_167 is None:
                    raise PortableFault(1, None)
                value_168 = value_167._value if not value_167._state else value_167.get()
                value_169 = len(value_168.cells)
                value_170 = int(value_169) & ((1 << 64) - 1)
                value_171 = float(value_170)
                value_172 = value_163 < value_171
                value_173 = value_172
                if not value_173:
                    break
                try:
                    value_174 = local_t2p_l35_b2aa569bbd_119
                    if value_174.tag != 7:
                        raise PortableFault(1, None)
                    value_175 = (value_174._payload[0] if type(value_174._payload) is tuple else value_174._payload[0].get())
                    if value_175 is None:
                        raise PortableFault(1, None)
                    value_176 = value_175._value if not value_175._state else value_175.get()
                    value_177 = (value_176._fields[3].get() if value_176._addressed & (1 << 3) else value_176._fields[3])
                    if value_177 is None:
                        raise PortableFault(1, None)
                    value_178 = value_177._value if not value_177._state else value_177.get()
                    value_179 = local_t2p_l37_91a9f6584d_161
                    value_180 = value_179
                    if math.isnan(value_180):
                        value_180 = 0
                    elif math.isinf(value_180):
                        value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
                    else:
                        value_180 = int(value_180)
                    value_181 = int(value_180) & ((1 << 64) - 1)
                    if value_181 < 0 or value_181 >= len(value_178.cells):
                        raise PortableFault(1, None)
                    value_182 = value_178.cells[value_181]
                    value_182 = value_182._value if not value_182._state else value_182.get()
                    local_t2p_l38_1ba6fabe56_182 = value_182
                    value_184 = local_t2p_l38_1ba6fabe56_182
                    if value_184 is None:
                        raise PortableFault(1, None)
                    value_185 = value_184._value if not value_184._state else value_184.get()
                    value_186 = (value_185._fields[0].get() if value_185._addressed & (1 << 0) else value_185._fields[0])
                    value_187 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
                    value_188 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_186, value_187, True)
                    if value_188:
                        value_189 = None
                        try:
                            value_191 = local_t2p_l38_1ba6fabe56_182
                            if value_191 is None:
                                raise PortableFault(1, None)
                            value_192 = value_191._value if not value_191._state else value_191.get()
                            value_190 = value_192
                        except PortableFault as value_193:
                            value_189 = value_193
                            value_190 = None
                        value_194 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
                        value_194 = value_194._value if not value_194._state else value_194.get()
                        value_195 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_194, True)
                        value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_195, "values", True)
                        if value_189 is not None:
                            raise value_189
                        value_190._cell(1).value = value_196
                        value_197 = None
                        try:
                            value_199 = local_t2p_l38_1ba6fabe56_182
                            if value_199 is None:
                                raise PortableFault(1, None)
                            value_200 = value_199._value if not value_199._state else value_199.get()
                            value_198 = value_200
                        except PortableFault as value_201:
                            value_197 = value_201
                            value_198 = None
                        if value_197 is not None:
                            raise value_197
                        value_198._cell(8).value = ""
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_202 = local_t2p_l37_91a9f6584d_161
                    value_203 = value_202 + 1.0
                    local_t2p_l37_91a9f6584d_161 = value_203
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_204 = local_t2p_l24_80c640f929_0
        if value_204 is None:
            raise PortableFault(1, None)
        value_205 = value_204._value if not value_204._state else value_204.get()
        value_206 = (value_205._fields[0].get() if value_205._addressed & (1 << 0) else value_205._fields[0])
        if value_206 is None:
            raise PortableFault(1, None)
        value_207 = value_206._value if not value_206._state else value_206.get()
        value_208 = (value_207._fields[6].get() if value_207._addressed & (1 << 6) else value_207._fields[6])
        local_t2p_l39_f5e4bdac94_208 = value_208
        value_210 = None
        try:
            value_212 = local_t2p_l24_80c640f929_0
            if value_212 is None:
                raise PortableFault(1, None)
            value_213 = value_212._value if not value_212._state else value_212.get()
            value_214 = (value_213._fields[0].get() if value_213._addressed & (1 << 0) else value_213._fields[0])
            if value_214 is None:
                raise PortableFault(1, None)
            value_215 = value_214._value if not value_214._state else value_214.get()
            value_211 = value_215
        except PortableFault as value_216:
            value_210 = value_216
            value_211 = None
        value_217 = local_t2p_l24_80c640f929_0
        value_218 = _Cell(value_217)
        value_219 = local_t2p_l27_bbe1d21ecf_10
        value_220 = _Cell(value_219)
        value_221 = local_t2p_l39_f5e4bdac94_208
        value_222 = _Cell(value_221)
        def value_223(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_7a9f2831c5(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_224 = capture0._value if not capture0._state else capture0.get()
                value_225 = _Cell(value_224)
                value_226 = capture1._value if not capture1._state else capture1.get()
                value_227 = _Cell(value_226)
                value_228 = capture2._value if not capture2._state else capture2.get()
                value_229 = value_228.clone() if value_228 is not None else None
                value_230 = _Cell(value_229)
                return value_223(value_225, value_227, value_230)
            return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_7a9f2831c5, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_7a9f2831c5), (state, capture0, capture1, capture2,))
        value_231 = value_223(value_218, value_220, value_222)
        if value_210 is not None:
            raise value_210
        value_211._cell(6).value = value_231
        value_232 = local_t2p_l27_bbe1d21ecf_10
        return value_232
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_688fa5a609 = False
def fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_688fa5a609(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_688fa5a609"
    if not _by_value:
        local_t2p_l40_8779ef86a9_0 = local_t2p_l40_8779ef86a9_0._value if not local_t2p_l40_8779ef86a9_0._state else local_t2p_l40_8779ef86a9_0.get()
        local_t2p_l41_2e65edf862_1 = local_t2p_l41_2e65edf862_1._value if not local_t2p_l41_2e65edf862_1._state else local_t2p_l41_2e65edf862_1.get()
        local_t2p_l42_cf6373f4d7_2 = local_t2p_l42_cf6373f4d7_2._value if not local_t2p_l42_cf6373f4d7_2._state else local_t2p_l42_cf6373f4d7_2.get()
    global _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_688fa5a609, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_688fa5a609:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_688fa5a609 = True
    try:
        value_4 = local_t2p_l40_8779ef86a9_0
        value_5 = local_t2p_l41_2e65edf862_1
        value_6 = fn_t2p_rt_browser_inputs_ts_state_1766____c6bcf878ea(state, value_4, value_5, True)
        local_t2p_l43_afdf41e8b9_6 = value_6
        value_8 = local_t2p_l43_afdf41e8b9_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: file selection requires a native file chooser", True)
            return None
        else:
            pass
        value_12 = None
        try:
            value_14 = local_t2p_l43_afdf41e8b9_6
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_13 = value_15
        except PortableFault as value_16:
            value_12 = value_16
            value_13 = None
        if value_12 is not None:
            raise value_12
        value_13._cell(3).value = True
        value_17 = None
        try:
            value_19 = local_t2p_l43_afdf41e8b9_6
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_18 = value_20
        except PortableFault as value_21:
            value_17 = value_21
            value_18 = None
        value_22 = local_t2p_l42_cf6373f4d7_2
        value_23 = fn_t2p_rt_browser_inputs_ts_sanitize_2123___857a5eeeea(state, value_22, True)
        if value_17 is not None:
            raise value_17
        value_18._cell(4).value = value_23
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_3b1663dbbb(state, local_t2p_l44_98e87f3811_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_3b1663dbbb"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l44_98e87f3811_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = _Vector([], 0)
        local_t2p_l45_43479e4ff3_7 = _Cell(value_7)
        value_9 = local_t2p_l45_43479e4ff3_7
        value_10 = value_9
        if value_2 is not None:
            raise value_2
        value_3._cell(1).value = value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_d295960a78 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_d295960a78(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3, local_t2p_l50_a93244f920_4, local_t2p_l51_495981ac44_5, local_t2p_l52_4223434bf1_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_d295960a78"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
        local_t2p_l47_e24738c294_1 = local_t2p_l47_e24738c294_1._value if not local_t2p_l47_e24738c294_1._state else local_t2p_l47_e24738c294_1.get()
        local_t2p_l48_6e13c3f6c3_2 = local_t2p_l48_6e13c3f6c3_2._value if not local_t2p_l48_6e13c3f6c3_2._state else local_t2p_l48_6e13c3f6c3_2.get()
        local_t2p_l49_dfa465f779_3 = local_t2p_l49_dfa465f779_3._value if not local_t2p_l49_dfa465f779_3._state else local_t2p_l49_dfa465f779_3.get()
        local_t2p_l50_a93244f920_4 = local_t2p_l50_a93244f920_4._value if not local_t2p_l50_a93244f920_4._state else local_t2p_l50_a93244f920_4.get()
        local_t2p_l51_495981ac44_5 = local_t2p_l51_495981ac44_5._value if not local_t2p_l51_495981ac44_5._state else local_t2p_l51_495981ac44_5.get()
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_d295960a78, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_d295960a78:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_d295960a78 = True
    try:
        value_8 = local_t2p_l47_e24738c294_1
        value_9 = local_t2p_l51_495981ac44_5
        value_10 = fn_t2p_rt_browser_inputs_ts_index_2357____55dc3ec215(state, value_8, value_9, True)
        local_t2p_l53_5fc9cb59f5_10 = value_10
        value_12 = local_t2p_l48_6e13c3f6c3_2
        value_13 = value_12 == "type"
        if value_13:
            value_14 = local_t2p_l47_e24738c294_1
            value_15 = local_t2p_l53_5fc9cb59f5_10
            value_16 = fn_t2p_rt_browser_inputs_ts_kind_1262____5b9088452c(state, value_14, value_15, True)
            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_16, True)
            return value_17
        else:
            pass
        value_18 = local_t2p_l48_6e13c3f6c3_2
        value_19 = value_18 == "value"
        if value_19:
            value_20 = local_t2p_l47_e24738c294_1
            value_21 = local_t2p_l53_5fc9cb59f5_10
            value_22 = fn_t2p_rt_browser_inputs_ts_state_1766____c6bcf878ea(state, value_20, value_21, True)
            local_t2p_l54_0591951947_22 = value_22
            value_24 = local_t2p_l54_0591951947_22
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
            if value_26:
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
                return value_27
            else:
                pass
            value_28 = local_t2p_l54_0591951947_22
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[3].get() if value_29._addressed & (1 << 3) else value_29._fields[3])
            if value_30:
                value_32 = local_t2p_l54_0591951947_22
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                value_31 = value_34
            else:
                value_35 = local_t2p_l47_e24738c294_1
                value_36 = local_t2p_l53_5fc9cb59f5_10
                value_37 = fn_t2p_rt_browser_inputs_ts_attr_1088____1673b9a398(state, value_35, value_36, "value", True)
                value_38 = fn_t2p_rt_browser_inputs_ts_sanitize_2123___857a5eeeea(state, value_37, True)
                value_31 = value_38
            value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_31, True)
            return value_39
        else:
            pass
        value_40 = local_t2p_l48_6e13c3f6c3_2
        value_41 = value_40 == "checked"
        if value_41:
            value_42 = local_t2p_l47_e24738c294_1
            value_43 = local_t2p_l53_5fc9cb59f5_10
            value_44 = fn_t2p_rt_browser_inputs_ts_state_1766____c6bcf878ea(state, value_42, value_43, True)
            local_t2p_l55_88de113ff7_44 = value_44
            value_46 = local_t2p_l55_88de113ff7_44
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[5].get() if value_47._addressed & (1 << 5) else value_47._fields[5])
            if value_48:
                value_50 = local_t2p_l55_88de113ff7_44
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = (value_51._fields[6].get() if value_51._addressed & (1 << 6) else value_51._fields[6])
                value_49 = value_52
            else:
                value_53 = local_t2p_l46_1d7e83e9bb_0
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                value_56 = local_t2p_l53_5fc9cb59f5_10
                value_57 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_55, value_56, "checked", True)
                value_58 = value_57.tag
                value_59 = value_58 != 1
                value_49 = value_59
            value_60 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_49, True)
            return value_60
        else:
            pass
        value_61 = local_t2p_l50_a93244f920_4
        if value_61:
            value_62 = local_t2p_l46_1d7e83e9bb_0
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
            value_65 = local_t2p_l53_5fc9cb59f5_10
            value_66 = local_t2p_l49_dfa465f779_3
            value_67 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_64, value_65, value_66, True)
            value_68 = value_67.tag
            value_69 = value_68 != 1
            value_70 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_69, True)
            return value_70
        else:
            pass
        value_71 = local_t2p_l47_e24738c294_1
        value_72 = local_t2p_l53_5fc9cb59f5_10
        value_73 = local_t2p_l49_dfa465f779_3
        value_74 = fn_t2p_rt_browser_inputs_ts_attr_1088____1673b9a398(state, value_71, value_72, value_73, True)
        value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_74, True)
        return value_75
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_f3761590b4 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_f3761590b4(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, local_t2p_l60_9f8a8b22eb_4, local_t2p_l61_2f58a2b6a6_5, local_t2p_l62_b3013a9588_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_f3761590b4"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
        local_t2p_l58_6c79e4146d_2 = local_t2p_l58_6c79e4146d_2._value if not local_t2p_l58_6c79e4146d_2._state else local_t2p_l58_6c79e4146d_2.get()
        local_t2p_l59_1390630493_3 = local_t2p_l59_1390630493_3._value if not local_t2p_l59_1390630493_3._state else local_t2p_l59_1390630493_3.get()
        local_t2p_l60_9f8a8b22eb_4 = local_t2p_l60_9f8a8b22eb_4._value if not local_t2p_l60_9f8a8b22eb_4._state else local_t2p_l60_9f8a8b22eb_4.get()
        local_t2p_l61_2f58a2b6a6_5 = local_t2p_l61_2f58a2b6a6_5._value if not local_t2p_l61_2f58a2b6a6_5._state else local_t2p_l61_2f58a2b6a6_5.get()
        local_t2p_l62_b3013a9588_6 = local_t2p_l62_b3013a9588_6._value if not local_t2p_l62_b3013a9588_6._state else local_t2p_l62_b3013a9588_6.get()
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_f3761590b4, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3f5c78ce292, unit_bc6bfd611a40, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_f3761590b4:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_f3761590b4 = True
    try:
        value_8 = local_t2p_l57_b6d032597d_1
        value_9 = local_t2p_l61_2f58a2b6a6_5
        value_10 = fn_t2p_rt_browser_inputs_ts_index_2357____55dc3ec215(state, value_8, value_9, True)
        local_t2p_l63_db453540ac_10 = value_10
        value_12 = local_t2p_l62_b3013a9588_6
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = len(value_13.cells)
        value_15 = int(value_14) & ((1 << 64) - 1)
        value_16 = float(value_15)
        value_17 = value_16 == 0.0
        if value_17:
            value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: direct input setter without argument needs its original conversion profile", True)
            raise _Return(value_18)
        else:
            pass
        value_19 = local_t2p_l58_6c79e4146d_2
        value_20 = value_19 == "checked"
        if value_20:
            value_21 = local_t2p_l57_b6d032597d_1
            value_22 = local_t2p_l63_db453540ac_10
            value_23 = fn_t2p_rt_browser_inputs_ts_state_1766____c6bcf878ea(state, value_21, value_22, True)
            local_t2p_l64_adcd6ff785_23 = value_23
            value_25 = None
            try:
                value_27 = local_t2p_l64_adcd6ff785_23
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_26 = value_28
            except PortableFault as value_29:
                value_25 = value_29
                value_26 = None
            if value_25 is not None:
                raise value_25
            value_26._cell(5).value = True
            value_30 = None
            try:
                value_32 = local_t2p_l64_adcd6ff785_23
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_31 = value_33
            except PortableFault as value_34:
                value_30 = value_34
                value_31 = None
            value_35 = local_t2p_l62_b3013a9588_6
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = 0.0
            if math.isnan(value_37):
                value_37 = 0
            elif math.isinf(value_37):
                value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
            else:
                value_37 = int(value_37)
            value_38 = int(value_37) & ((1 << 64) - 1)
            if value_38 < 0 or value_38 >= len(value_36.cells):
                raise PortableFault(1, None)
            value_39 = value_36.cells[value_38]
            value_39 = value_39._value if not value_39._state else value_39.get()
            value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
            if value_30 is not None:
                raise value_30
            value_31._cell(6).value = value_40
            value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_41)
        else:
            pass
        value_42 = local_t2p_l60_9f8a8b22eb_4
        if value_42:
            value_43 = local_t2p_l62_b3013a9588_6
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
            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
            if value_48:
                value_49 = local_t2p_l56_3eec12e389_0
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                value_52 = local_t2p_l63_db453540ac_10
                value_53 = local_t2p_l59_1390630493_3
                value_54 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_51, value_52, value_53, "", True)
            else:
                value_55 = local_t2p_l56_3eec12e389_0
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                value_58 = local_t2p_l63_db453540ac_10
                value_59 = local_t2p_l59_1390630493_3
                value_60 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, value_57, value_58, value_59, True)
            value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_61)
        else:
            pass
        value_62 = local_t2p_l58_6c79e4146d_2
        value_63 = value_62 == "value"
        value_64 = value_63
        if value_63:
            value_65 = local_t2p_l62_b3013a9588_6
            if value_65 is None:
                raise PortableFault(1, None)
            value_66 = value_65._value if not value_65._state else value_65.get()
            value_67 = 0.0
            if math.isnan(value_67):
                value_67 = 0
            elif math.isinf(value_67):
                value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
            else:
                value_67 = int(value_67)
            value_68 = int(value_67) & ((1 << 64) - 1)
            if value_68 < 0 or value_68 >= len(value_66.cells):
                raise PortableFault(1, None)
            value_69 = value_66.cells[value_68]
            value_69 = value_69._value if not value_69._state else value_69.get()
            value_70 = value_69.tag
            value_71 = value_70 == 1
            value_64 = value_71
        if value_64:
            value_72 = ""
        else:
            value_73 = local_t2p_l62_b3013a9588_6
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = 0.0
            if math.isnan(value_75):
                value_75 = 0
            elif math.isinf(value_75):
                value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
            else:
                value_75 = int(value_75)
            value_76 = int(value_75) & ((1 << 64) - 1)
            if value_76 < 0 or value_76 >= len(value_74.cells):
                raise PortableFault(1, None)
            value_77 = value_74.cells[value_76]
            value_77 = value_77._value if not value_77._state else value_77.get()
            value_78 = local_t2p_l58_6c79e4146d_2
            value_79 = "Failed to set the '" + value_78
            value_80 = value_79 + "' property on 'HTMLInputElement': "
            value_81 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_77, value_80, True)
            value_72 = value_81
        local_t2p_l65_f9c133897b_81 = value_72
        value_83 = local_t2p_l58_6c79e4146d_2
        value_84 = value_83 == "value"
        if value_84:
            value_85 = local_t2p_l57_b6d032597d_1
            value_86 = local_t2p_l63_db453540ac_10
            value_87 = fn_t2p_rt_browser_inputs_ts_state_1766____c6bcf878ea(state, value_85, value_86, True)
            local_t2p_l66_5e235f308e_87 = value_87
            value_89 = local_t2p_l66_5e235f308e_87
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_91 = (value_90._fields[1].get() if value_90._addressed & (1 << 1) else value_90._fields[1])
            if value_91:
                value_92 = local_t2p_l65_f9c133897b_81
                value_93 = value_92 != ""
                if value_93:
                    def value_94():
                        nonlocal local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, local_t2p_l60_9f8a8b22eb_4, local_t2p_l61_2f58a2b6a6_5, local_t2p_l62_b3013a9588_6, local_t2p_l63_db453540ac_10, local_t2p_l65_f9c133897b_81
                        value_95 = local_t2p_l56_3eec12e389_0
                        value_96 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_95, "InvalidStateError", "Failed to set the 'value' property on 'HTMLInputElement': This input element accepts a filename, which may only be programmatically set to the empty string.", True)
                        raise _Thrown("_exception_e18b50ad06c684", value_96, True)
                    value_94()
                else:
                    pass
                value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                raise _Return(value_97)
            else:
                pass
            value_98 = None
            try:
                value_100 = local_t2p_l66_5e235f308e_87
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100._value if not value_100._state else value_100.get()
                value_99 = value_101
            except PortableFault as value_102:
                value_98 = value_102
                value_99 = None
            if value_98 is not None:
                raise value_98
            value_99._cell(3).value = True
            value_103 = None
            try:
                value_105 = local_t2p_l66_5e235f308e_87
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105._value if not value_105._state else value_105.get()
                value_104 = value_106
            except PortableFault as value_107:
                value_103 = value_107
                value_104 = None
            value_108 = local_t2p_l65_f9c133897b_81
            value_109 = fn_t2p_rt_browser_inputs_ts_sanitize_2123___857a5eeeea(state, value_108, True)
            if value_103 is not None:
                raise value_103
            value_104._cell(4).value = value_109
        else:
            value_110 = local_t2p_l56_3eec12e389_0
            if value_110 is None:
                raise PortableFault(1, None)
            value_111 = value_110._value if not value_110._state else value_110.get()
            value_112 = (value_111._fields[0].get() if value_111._addressed & (1 << 0) else value_111._fields[0])
            value_113 = local_t2p_l63_db453540ac_10
            value_114 = local_t2p_l59_1390630493_3
            value_115 = local_t2p_l65_f9c133897b_81
            value_116 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_112, value_113, value_114, value_115, True)
        value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_117)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_4e6106111b = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_4e6106111b(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_4e6106111b"
    if not _by_value:
        local_t2p_l67_c324e1f797_0 = local_t2p_l67_c324e1f797_0._value if not local_t2p_l67_c324e1f797_0._state else local_t2p_l67_c324e1f797_0.get()
        local_t2p_l68_7c1e8a52bd_1 = local_t2p_l68_7c1e8a52bd_1._value if not local_t2p_l68_7c1e8a52bd_1._state else local_t2p_l68_7c1e8a52bd_1.get()
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_4e6106111b, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_4e6106111b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_4e6106111b = True
    try:
        local_t2p_l69_b7c6e616fa_2 = 0.0
        while True:
            value_4 = local_t2p_l69_b7c6e616fa_2
            value_5 = local_t2p_l67_c324e1f797_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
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
                value_14 = local_t2p_l68_7c1e8a52bd_1
                value_15 = value_14.tag
                value_16 = value_15 == 7
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l67_c324e1f797_0
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18._value if not value_18._state else value_18.get()
                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20._value if not value_20._state else value_20.get()
                    value_22 = local_t2p_l69_b7c6e616fa_2
                    value_23 = value_22
                    if math.isnan(value_23):
                        value_23 = 0
                    elif math.isinf(value_23):
                        value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                    else:
                        value_23 = int(value_23)
                    value_24 = int(value_23) & ((1 << 64) - 1)
                    if value_24 < 0 or value_24 >= len(value_21.cells):
                        raise PortableFault(1, None)
                    value_25 = value_21.cells[value_24]
                    value_25 = value_25._value if not value_25._state else value_25.get()
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25._value if not value_25._state else value_25.get()
                    value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                    value_28 = local_t2p_l68_7c1e8a52bd_1
                    value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_27, value_28, True)
                    value_17 = value_29
                if value_17:
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_30 = local_t2p_l69_b7c6e616fa_2
                value_31 = value_30 + 1.0
                local_t2p_l69_b7c6e616fa_2 = value_31
            except _Continue:
                continue
            except _Break:
                break
        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_38d66ecd23 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_38d66ecd23(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_38d66ecd23"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
        local_t2p_l71_410ee583b3_1 = local_t2p_l71_410ee583b3_1._value if not local_t2p_l71_410ee583b3_1._state else local_t2p_l71_410ee583b3_1.get()
        local_t2p_l72_8a8b358134_2 = local_t2p_l72_8a8b358134_2._value if not local_t2p_l72_8a8b358134_2._state else local_t2p_l72_8a8b358134_2.get()
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_38d66ecd23, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_38d66ecd23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_38d66ecd23 = True
    try:
        value_5 = local_t2p_l70_df915044d4_0
        value_6 = local_t2p_l70_df915044d4_0
        value_7 = local_t2p_l72_8a8b358134_2
        value_8 = fn_t2p_rt_browser_inputs_ts_index_2357____55dc3ec215(state, value_6, value_7, True)
        value_9 = fn_t2p_rt_browser_inputs_ts_state_1766____c6bcf878ea(state, value_5, value_8, True)
        local_t2p_l74_dfd2936577_9 = value_9
        value_11 = local_t2p_l74_dfd2936577_9
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        value_14 = not (value_13)
        if value_14:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            return value_15
        else:
            pass
        value_16 = local_t2p_l74_dfd2936577_9
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
        value_19 = value_18.tag
        value_20 = value_19 == 0
        if value_20:
            value_21 = None
            try:
                value_23 = local_t2p_l74_dfd2936577_9
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_22 = value_24
            except PortableFault as value_25:
                value_21 = value_25
                value_22 = None
            value_26 = local_t2p_l71_410ee583b3_1
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
            value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_26, value_27, True)
            value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_28, True)
            if value_21 is not None:
                raise value_21
            value_22._cell(2).value = value_29
            value_30 = local_t2p_l74_dfd2936577_9
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
            value_33 = value_32.tag
            value_34 = value_33 == 7
            if value_34:
                value_35 = None
                try:
                    value_37 = local_t2p_l74_dfd2936577_9
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                    if value_39.tag != 7:
                        raise PortableFault(1, None)
                    value_40 = (value_39._payload[0] if type(value_39._payload) is tuple else value_39._payload[0].get())
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_36 = value_41
                except PortableFault as value_42:
                    value_35 = value_42
                    value_36 = None
                if value_35 is not None:
                    raise value_35
                value_36._cell(10).value = True
            else:
                pass
        else:
            pass
        value_43 = local_t2p_l74_dfd2936577_9
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
        return value_45
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_1a8dd3570e = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_1a8dd3570e(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_1a8dd3570e"
    if not _by_value:
        local_t2p_l75_8904cfc5f1_0 = local_t2p_l75_8904cfc5f1_0._value if not local_t2p_l75_8904cfc5f1_0._state else local_t2p_l75_8904cfc5f1_0.get()
        local_t2p_l76_7abea40ec6_1 = local_t2p_l76_7abea40ec6_1._value if not local_t2p_l76_7abea40ec6_1._state else local_t2p_l76_7abea40ec6_1.get()
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_1a8dd3570e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_1a8dd3570e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_1a8dd3570e = True
    try:
        value_4 = local_t2p_l75_8904cfc5f1_0
        value_5 = local_t2p_l76_7abea40ec6_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_fac2f80419 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_fac2f80419(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_fac2f80419"
    if not _by_value:
        local_t2p_l78_74f2c69a00_0 = local_t2p_l78_74f2c69a00_0._value if not local_t2p_l78_74f2c69a00_0._state else local_t2p_l78_74f2c69a00_0.get()
        local_t2p_l79_e582939d8a_1 = local_t2p_l79_e582939d8a_1._value if not local_t2p_l79_e582939d8a_1._state else local_t2p_l79_e582939d8a_1.get()
        local_t2p_l80_57d75c6e32_2 = local_t2p_l80_57d75c6e32_2._value if not local_t2p_l80_57d75c6e32_2._state else local_t2p_l80_57d75c6e32_2.get()
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_fac2f80419, unit_4d89f1d7a209, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_fac2f80419:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_fac2f80419 = True
    try:
        value_4 = local_t2p_l78_74f2c69a00_0
        value_5 = local_t2p_l79_e582939d8a_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        value_7 = local_t2p_l80_57d75c6e32_2
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = value_11 == 0.0
        if value_12:
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to execute 'item' on 'FileList': 1 argument required, but only 0 present.", True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l80_57d75c6e32_2
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = 0.0
        if math.isnan(value_16):
            value_16 = 0
        elif math.isinf(value_16):
            value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
        else:
            value_16 = int(value_16)
        value_17 = int(value_16) & ((1 << 64) - 1)
        if value_17 < 0 or value_17 >= len(value_15.cells):
            raise PortableFault(1, None)
        value_18 = value_15.cells[value_17]
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_18, True)
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_7a9f2831c5 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_7a9f2831c5(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1, local_t2p_l83_8862fa430a_2, local_t2p_l84_b80febd6a6_3, local_t2p_l85_d19e62c43f_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_7a9f2831c5"
    if not _by_value:
        local_t2p_l81_ac80d6242e_0 = local_t2p_l81_ac80d6242e_0._value if not local_t2p_l81_ac80d6242e_0._state else local_t2p_l81_ac80d6242e_0.get()
        local_t2p_l82_620cd159b2_1 = local_t2p_l82_620cd159b2_1._value if not local_t2p_l82_620cd159b2_1._state else local_t2p_l82_620cd159b2_1.get()
        local_t2p_l83_8862fa430a_2 = local_t2p_l83_8862fa430a_2._value if not local_t2p_l83_8862fa430a_2._state else local_t2p_l83_8862fa430a_2.get()
        local_t2p_l84_b80febd6a6_3 = local_t2p_l84_b80febd6a6_3._value if not local_t2p_l84_b80febd6a6_3._state else local_t2p_l84_b80febd6a6_3.get()
        local_t2p_l85_d19e62c43f_4 = local_t2p_l85_d19e62c43f_4._value if not local_t2p_l85_d19e62c43f_4._state else local_t2p_l85_d19e62c43f_4.get()
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_7a9f2831c5, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_7a9f2831c5:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_7a9f2831c5 = True
    try:
        value_6 = local_t2p_l83_8862fa430a_2
        value_7 = local_t2p_l84_b80febd6a6_3
        value_8 = local_t2p_l85_d19e62c43f_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_9 = value_6.invoke(value_7, value_8)
        value_10 = local_t2p_l85_d19e62c43f_4
        value_11 = value_10 != "type"
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l81_ac80d6242e_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
            value_16 = local_t2p_l84_b80febd6a6_3
            value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_15, value_16, True)
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
            value_20 = value_19 != "input"
            value_12 = value_20
        if value_12:
            return None
        else:
            pass
        value_21 = local_t2p_l82_620cd159b2_1
        value_22 = local_t2p_l84_b80febd6a6_3
        value_23 = fn_t2p_rt_browser_inputs_ts_state_1766____c6bcf878ea(state, value_21, value_22, True)
        local_t2p_l86_e42fdd540d_23 = value_23
        value_25 = local_t2p_l82_620cd159b2_1
        value_26 = local_t2p_l84_b80febd6a6_3
        value_27 = fn_t2p_rt_browser_inputs_ts_kind_1262____5b9088452c(state, value_25, value_26, True)
        value_28 = value_27 == "file"
        local_t2p_l87_b8501ed3b0_28 = value_28
        value_30 = local_t2p_l86_e42fdd540d_23
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
        value_33 = local_t2p_l87_b8501ed3b0_28
        value_34 = value_32 != value_33
        if value_34:
            value_35 = None
            try:
                value_37 = local_t2p_l86_e42fdd540d_23
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_36 = value_38
            except PortableFault as value_39:
                value_35 = value_39
                value_36 = None
            if value_35 is not None:
                raise value_35
            value_36._cell(3).value = False
            value_40 = None
            try:
                value_42 = local_t2p_l86_e42fdd540d_23
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_41 = value_43
            except PortableFault as value_44:
                value_40 = value_44
                value_41 = None
            if value_40 is not None:
                raise value_40
            value_41._cell(4).value = ""
            value_45 = None
            try:
                value_47 = local_t2p_l86_e42fdd540d_23
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_46 = value_48
            except PortableFault as value_49:
                value_45 = value_49
                value_46 = None
            value_50 = local_t2p_l87_b8501ed3b0_28
            if value_45 is not None:
                raise value_45
            value_46._cell(1).value = value_50
        else:
            pass
        return None
    except _Return as returned:
        return returned.value
