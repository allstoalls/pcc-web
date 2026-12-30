# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_css_animation_values_ts_CssAnimat_de6fc25680(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f616e696d6174696f6e5f76616c7565735f7473_s437373416e696d6174696f6e537065635f343331"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_duration_caa79af4db(self):
        return self._cell(1)

    @property
    def _slot_delay_6e16db1022(self):
        return self._cell(2)

    @property
    def _slot_iterations_2a09eb92d4(self):
        return self._cell(3)

    @property
    def _slot_direction_93c4abe27c(self):
        return self._cell(4)

    @property
    def _slot_fill_dcd32479a7(self):
        return self._cell(5)

    @property
    def _slot_easing_5d22b78816(self):
        return self._cell(6)

    @property
    def _slot_paused_a7a9dc5bcf(self):
        return self._cell(7)

class Type_t2p_rt_css_animation_values_ts_CssAnimat_e473d7ca90(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f616e696d6174696f6e5f76616c7565735f7473_s437373416e696d6174696f6e56616c7565735f353834"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_valid_ec654fac95(self):
        return self._cell(0)

    @property
    def _slot_wide_0abaa40b10(self):
        return self._cell(1)

    @property
    def _slot_values_89445ea08b(self):
        return self._cell(2)

class Type_t2p_rt_css_animation_values_ts_Group_667_acc69dcdea(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f616e696d6174696f6e5f76616c7565735f7473_s47726f75705f363637"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_tokens_c51e455b41(self):
        return self._cell(0)

def fn_t2p_rt_css_animation_values_ts_cssAnimat_0bfe9de917(state):
    "Generated function: fn_t2p_rt_css_animation_values_ts_cssAnimat_0bfe9de917"
    try:
        value_1 = Type_t2p_rt_css_animation_values_ts_CssAnimat_de6fc25680("", 0.0, 0.0, 1.0, "normal", "none", "ease", False)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049 = False
def fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049(state, local_t2p_l1_135d58562b_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049 = True
    try:
        value_2 = local_t2p_l1_135d58562b_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l2_2f5406a576_5 = _Cell(value_5)
        value_7 = local_t2p_l2_2f5406a576_5
        value_8 = value_7
        local_t2p_l3_4724bf89c3_8 = value_8
        local_t2p_l4_683efe3e44_9 = 0.0
        while True:
            value_11 = local_t2p_l4_683efe3e44_9
            value_12 = local_t2p_l3_4724bf89c3_8
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_11 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l3_4724bf89c3_8
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l4_683efe3e44_9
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
                value_25 = value_24 == 92.0
                if value_25:
                    value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: escaped CSS animation names require native identifier decoding", True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_27 = local_t2p_l4_683efe3e44_9
                value_28 = value_27 + 1.0
                local_t2p_l4_683efe3e44_9 = value_28
            except _Continue:
                continue
            except _Break:
                break
        value_29 = local_t2p_l1_135d58562b_0
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a = False
def fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
    global _linked_fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a, unit_0e067794d24b, unit_978244ecfe9e, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a = True
    try:
        value_3 = local_t2p_l5_b0cb50bf84_0
        value_4 = local_t2p_l6_67104717c4_1
        value_5 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_3, value_4, "value", True)
        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_5, True)
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_6, True)
        local_t2p_l7_cf2c831fd4_7 = value_7
        value_9 = local_t2p_l7_cf2c831fd4_7
        value_10 = local_t2p_l7_cf2c831fd4_7
        value_11 = value_9 != value_10
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l7_cf2c831fd4_7
            if 0.0 == 0.0:
                value_14 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
            else:
                value_14 = 1.0 / 0.0
            value_15 = value_13 == value_14
            value_12 = value_15
        value_16 = value_12
        if not value_12:
            value_17 = local_t2p_l7_cf2c831fd4_7
            value_18 = -(1.0)
            if 0.0 == 0.0:
                value_19 = float('nan') if value_18 == 0.0 or math.isnan(value_18) else math.copysign(float('inf'), value_18 * math.copysign(1.0, 0.0))
            else:
                value_19 = value_18 / 0.0
            value_20 = value_17 == value_19
            value_16 = value_20
        if value_16:
            value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: non-finite CSS numeric values need their native range profile", True)
        else:
            pass
        value_22 = local_t2p_l7_cf2c831fd4_7
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78 = False
def fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78"
    if not _by_value:
        local_t2p_l8_73d7c64049_0 = local_t2p_l8_73d7c64049_0._value if not local_t2p_l8_73d7c64049_0._state else local_t2p_l8_73d7c64049_0.get()
        local_t2p_l9_48b1474cb7_1 = local_t2p_l9_48b1474cb7_1._value if not local_t2p_l9_48b1474cb7_1._state else local_t2p_l9_48b1474cb7_1.get()
    global _linked_fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78, unit_0e067794d24b, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78 = True
    try:
        value_3 = local_t2p_l8_73d7c64049_0
        value_4 = local_t2p_l9_48b1474cb7_1
        value_5 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_3, value_4, "unit", True)
        value_6 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_5, True)
        local_t2p_l10_bfb1783f2d_6 = value_6
        value_8 = local_t2p_l10_bfb1783f2d_6
        value_9 = value_8 != "s"
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l10_bfb1783f2d_6
            value_12 = value_11 != "ms"
            value_10 = value_12
        if value_10:
            value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS animation time needs its original unit", True)
        else:
            pass
        value_14 = local_t2p_l8_73d7c64049_0
        value_15 = local_t2p_l9_48b1474cb7_1
        value_16 = fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a(state, value_14, value_15, True)
        value_17 = local_t2p_l10_bfb1783f2d_6
        value_18 = value_17 == "s"
        if value_18:
            value_19 = 1000.0
        else:
            value_19 = 1.0
        value_20 = value_16 * value_19
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_animation_values_ts_direction_c0c4a8f644(state, local_t2p_l11_3de17e38ad_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_animation_values_ts_direction_c0c4a8f644"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
    _leaf_result = None
    value_2 = local_t2p_l11_3de17e38ad_0
    value_3 = value_2 == "normal"
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l11_3de17e38ad_0
        value_6 = value_5 == "reverse"
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l11_3de17e38ad_0
        value_9 = value_8 == "alternate"
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l11_3de17e38ad_0
        value_12 = value_11 == "alternate-reverse"
        value_10 = value_12
    _leaf_result = value_10
    return _leaf_result

def fn_t2p_rt_css_animation_values_ts_fill_1715_e0580cbd30(state, local_t2p_l12_ce5cecb714_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_animation_values_ts_fill_1715_e0580cbd30"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
    _leaf_result = None
    value_2 = local_t2p_l12_ce5cecb714_0
    value_3 = value_2 == "none"
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l12_ce5cecb714_0
        value_6 = value_5 == "forwards"
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l12_ce5cecb714_0
        value_9 = value_8 == "backwards"
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l12_ce5cecb714_0
        value_12 = value_11 == "both"
        value_10 = value_12
    _leaf_result = value_10
    return _leaf_result

def fn_t2p_rt_css_animation_values_ts_easing_18_ec876df60c(state, local_t2p_l13_7c5e0b83ce_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_animation_values_ts_easing_18_ec876df60c"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
    _leaf_result = None
    value_2 = local_t2p_l13_7c5e0b83ce_0
    value_3 = value_2 == "linear"
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l13_7c5e0b83ce_0
        value_6 = value_5 == "ease"
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l13_7c5e0b83ce_0
        value_9 = value_8 == "ease-in"
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l13_7c5e0b83ce_0
        value_12 = value_11 == "ease-out"
        value_10 = value_12
    value_13 = value_10
    if not value_10:
        value_14 = local_t2p_l13_7c5e0b83ce_0
        value_15 = value_14 == "ease-in-out"
        value_13 = value_15
    value_16 = value_13
    if not value_13:
        value_17 = local_t2p_l13_7c5e0b83ce_0
        value_18 = value_17 == "step-start"
        value_16 = value_18
    value_19 = value_16
    if not value_16:
        value_20 = local_t2p_l13_7c5e0b83ce_0
        value_21 = value_20 == "step-end"
        value_19 = value_21
    _leaf_result = value_19
    return _leaf_result

def fn_t2p_rt_css_animation_values_ts_reserved__ce5cb62ae5(state, local_t2p_l14_1e0578a88a_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_animation_values_ts_reserved__ce5cb62ae5"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
    _leaf_result = None
    value_2 = local_t2p_l14_1e0578a88a_0
    value_3 = value_2 == "initial"
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l14_1e0578a88a_0
        value_6 = value_5 == "inherit"
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l14_1e0578a88a_0
        value_9 = value_8 == "unset"
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l14_1e0578a88a_0
        value_12 = value_11 == "revert"
        value_10 = value_12
    value_13 = value_10
    if not value_10:
        value_14 = local_t2p_l14_1e0578a88a_0
        value_15 = value_14 == "revert-layer"
        value_13 = value_15
    value_16 = value_13
    if not value_13:
        value_17 = local_t2p_l14_1e0578a88a_0
        value_18 = value_17 == "default"
        value_16 = value_18
    _leaf_result = value_16
    return _leaf_result

_linked_fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60 = False
def fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, _by_value=False):
    "Generated function: fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
    global _linked_fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60, unit_0e067794d24b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60 = True
    try:
        value_3 = local_t2p_l15_c11a0aeb31_0
        value_4 = local_t2p_l16_0ee134e0ea_1
        value_5 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_3, value_4, "value", True)
        local_t2p_l17_abcbcd630c_5 = value_5
        value_7 = local_t2p_l15_c11a0aeb31_0
        value_8 = local_t2p_l17_abcbcd630c_5
        value_9 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_7, value_8, "type", True)
        value_10 = value_9 != "Value"
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS animation value needs original parsed syntax", True)
        else:
            pass
        value_12 = local_t2p_l15_c11a0aeb31_0
        value_13 = local_t2p_l15_c11a0aeb31_0
        value_14 = local_t2p_l17_abcbcd630c_5
        value_15 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_13, value_14, "children", True)
        value_16 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_12, value_15, True)
        local_t2p_l18_8601e4b9fd_16 = value_16
        value_18 = _Vector([], 0)
        local_t2p_l19_4c1a73dcb3_18 = _Cell(value_18)
        value_20 = local_t2p_l19_4c1a73dcb3_18
        value_21 = value_20
        local_t2p_l20_414de710bd_21 = value_21
        value_23 = _Vector([], 0)
        local_t2p_l21_5df930dc86_23 = _Cell(value_23)
        value_25 = local_t2p_l21_5df930dc86_23
        value_26 = value_25
        value_27 = Type_t2p_rt_css_animation_values_ts_Group_667_acc69dcdea(value_26)
        local_t2p_l22_ac72df1520_27 = _Cell(value_27)
        value_29 = local_t2p_l22_ac72df1520_27
        value_30 = value_29
        local_t2p_l23_70c7383ef8_30 = _Cell(value_30)
        local_t2p_l24_80c640f929_31 = 0.0
        while True:
            value_33 = local_t2p_l24_80c640f929_31
            value_34 = local_t2p_l18_8601e4b9fd_16
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = len(value_35.cells)
            value_37 = int(value_36) & ((1 << 64) - 1)
            value_38 = float(value_37)
            value_39 = value_33 < value_38
            value_40 = value_39
            if not value_40:
                break
            try:
                value_41 = local_t2p_l15_c11a0aeb31_0
                value_42 = local_t2p_l18_8601e4b9fd_16
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = local_t2p_l24_80c640f929_31
                value_45 = value_44
                if math.isnan(value_45):
                    value_45 = 0
                elif math.isinf(value_45):
                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                else:
                    value_45 = int(value_45)
                value_46 = int(value_45) & ((1 << 64) - 1)
                if value_46 < 0 or value_46 >= len(value_43.cells):
                    raise PortableFault(1, None)
                value_47 = value_43.cells[value_46]
                value_47 = value_47._value if not value_47._state else value_47.get()
                value_48 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_41, value_47, "type", True)
                value_49 = value_48 == "Operator"
                value_50 = value_49
                if value_49:
                    value_51 = local_t2p_l15_c11a0aeb31_0
                    value_52 = local_t2p_l18_8601e4b9fd_16
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = local_t2p_l24_80c640f929_31
                    value_55 = value_54
                    if math.isnan(value_55):
                        value_55 = 0
                    elif math.isinf(value_55):
                        value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                    else:
                        value_55 = int(value_55)
                    value_56 = int(value_55) & ((1 << 64) - 1)
                    if value_56 < 0 or value_56 >= len(value_53.cells):
                        raise PortableFault(1, None)
                    value_57 = value_53.cells[value_56]
                    value_57 = value_57._value if not value_57._state else value_57.get()
                    value_58 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_51, value_57, "value", True)
                    value_59 = value_58 == ","
                    value_50 = value_59
                if value_50:
                    value_60 = local_t2p_l20_414de710bd_21
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = local_t2p_l23_70c7383ef8_30._value if not local_t2p_l23_70c7383ef8_30._state else local_t2p_l23_70c7383ef8_30.get()
                    value_63 = value_61.capacity
                    try:
                        value_61.cells.append(_Cell(value_62))
                        value_64 = len(value_61.cells)
                        value_61.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                        if value_61.capacity != value_63:
                            value_61.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_65 = _Vector([], 0)
                    local_t2p_l25_e68f9c066f_65 = _Cell(value_65)
                    value_67 = local_t2p_l25_e68f9c066f_65
                    value_68 = value_67
                    value_69 = Type_t2p_rt_css_animation_values_ts_Group_667_acc69dcdea(value_68)
                    local_t2p_l26_3953cfda15_69 = _Cell(value_69)
                    value_71 = local_t2p_l26_3953cfda15_69
                    value_72 = value_71
                    local_t2p_l23_70c7383ef8_30._value = value_72
                    local_t2p_l23_70c7383ef8_30._state = 0
                else:
                    value_73 = local_t2p_l23_70c7383ef8_30._value if not local_t2p_l23_70c7383ef8_30._state else local_t2p_l23_70c7383ef8_30.get()
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73._value if not value_73._state else value_73.get()
                    value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75._value if not value_75._state else value_75.get()
                    value_77 = local_t2p_l18_8601e4b9fd_16
                    if value_77 is None:
                        raise PortableFault(1, None)
                    value_78 = value_77._value if not value_77._state else value_77.get()
                    value_79 = local_t2p_l24_80c640f929_31
                    value_80 = value_79
                    if math.isnan(value_80):
                        value_80 = 0
                    elif math.isinf(value_80):
                        value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                    else:
                        value_80 = int(value_80)
                    value_81 = int(value_80) & ((1 << 64) - 1)
                    if value_81 < 0 or value_81 >= len(value_78.cells):
                        raise PortableFault(1, None)
                    value_82 = value_78.cells[value_81]
                    value_82 = value_82._value if not value_82._state else value_82.get()
                    value_83 = value_76.capacity
                    try:
                        value_76.cells.append(_Cell(value_82))
                        value_84 = len(value_76.cells)
                        value_76.capacity = value_83 if value_84 <= value_83 else max(value_84, max(1, value_83 * 2))
                        if value_76.capacity != value_83:
                            value_76.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_85 = local_t2p_l24_80c640f929_31
                value_86 = value_85 + 1.0
                local_t2p_l24_80c640f929_31 = value_86
            except _Continue:
                continue
            except _Break:
                break
        value_87 = local_t2p_l20_414de710bd_21
        if value_87 is None:
            raise PortableFault(1, None)
        value_88 = value_87._value if not value_87._state else value_87.get()
        value_89 = local_t2p_l23_70c7383ef8_30._value if not local_t2p_l23_70c7383ef8_30._state else local_t2p_l23_70c7383ef8_30.get()
        value_90 = value_88.capacity
        try:
            value_88.cells.append(_Cell(value_89))
            value_91 = len(value_88.cells)
            value_88.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
            if value_88.capacity != value_90:
                value_88.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_92 = local_t2p_l20_414de710bd_21
        return value_92
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6 = False
def fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, _by_value=False):
    "Generated function: fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
        local_t2p_l28_fa5f01525c_1 = local_t2p_l28_fa5f01525c_1._value if not local_t2p_l28_fa5f01525c_1._state else local_t2p_l28_fa5f01525c_1.get()
    global _linked_fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6, unit_0e067794d24b, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6 = True
    try:
        value_3 = local_t2p_l27_bbe1d21ecf_0
        value_4 = local_t2p_l28_fa5f01525c_1
        value_5 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_3, value_4, "property", True)
        value_6 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_5, True)
        local_t2p_l29_4c5d1997b2_6 = value_6
        value_8 = local_t2p_l27_bbe1d21ecf_0
        value_9 = local_t2p_l28_fa5f01525c_1
        value_10 = fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60(state, value_8, value_9, True)
        local_t2p_l30_f4b3324412_10 = value_10
        value_12 = _Vector([], 0)
        local_t2p_l31_c45a39a612_12 = _Cell(value_12)
        value_14 = local_t2p_l31_c45a39a612_12
        value_15 = value_14
        value_16 = Type_t2p_rt_css_animation_values_ts_CssAnimat_e473d7ca90(True, "", value_15)
        local_t2p_l32_adacdc6612_16 = _Cell(value_16)
        value_18 = local_t2p_l32_adacdc6612_16
        value_19 = value_18
        local_t2p_l33_2273933e52_19 = value_19
        value_21 = local_t2p_l30_f4b3324412_10
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = len(value_22.cells)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = float(value_24)
        value_26 = value_25 == 1.0
        value_27 = value_26
        if value_26:
            value_28 = local_t2p_l30_f4b3324412_10
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = 0.0
            if math.isnan(value_30):
                value_30 = 0
            elif math.isinf(value_30):
                value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
            else:
                value_30 = int(value_30)
            value_31 = int(value_30) & ((1 << 64) - 1)
            if value_31 < 0 or value_31 >= len(value_29.cells):
                raise PortableFault(1, None)
            value_32 = value_29.cells[value_31]
            value_32 = value_32._value if not value_32._state else value_32.get()
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = len(value_35.cells)
            value_37 = int(value_36) & ((1 << 64) - 1)
            value_38 = float(value_37)
            value_39 = value_38 == 1.0
            value_27 = value_39
        value_40 = value_27
        if value_27:
            value_41 = local_t2p_l27_bbe1d21ecf_0
            value_42 = local_t2p_l30_f4b3324412_10
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = 0.0
            if math.isnan(value_44):
                value_44 = 0
            elif math.isinf(value_44):
                value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
            else:
                value_44 = int(value_44)
            value_45 = int(value_44) & ((1 << 64) - 1)
            if value_45 < 0 or value_45 >= len(value_43.cells):
                raise PortableFault(1, None)
            value_46 = value_43.cells[value_45]
            value_46 = value_46._value if not value_46._state else value_46.get()
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = 0.0
            if math.isnan(value_50):
                value_50 = 0
            elif math.isinf(value_50):
                value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
            else:
                value_50 = int(value_50)
            value_51 = int(value_50) & ((1 << 64) - 1)
            if value_51 < 0 or value_51 >= len(value_49.cells):
                raise PortableFault(1, None)
            value_52 = value_49.cells[value_51]
            value_52 = value_52._value if not value_52._state else value_52.get()
            value_53 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_41, value_52, "type", True)
            value_54 = value_53 == "Identifier"
            value_40 = value_54
        if value_40:
            value_55 = local_t2p_l27_bbe1d21ecf_0
            value_56 = local_t2p_l30_f4b3324412_10
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_58 = 0.0
            if math.isnan(value_58):
                value_58 = 0
            elif math.isinf(value_58):
                value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
            else:
                value_58 = int(value_58)
            value_59 = int(value_58) & ((1 << 64) - 1)
            if value_59 < 0 or value_59 >= len(value_57.cells):
                raise PortableFault(1, None)
            value_60 = value_57.cells[value_59]
            value_60 = value_60._value if not value_60._state else value_60.get()
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = 0.0
            if math.isnan(value_64):
                value_64 = 0
            elif math.isinf(value_64):
                value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
            else:
                value_64 = int(value_64)
            value_65 = int(value_64) & ((1 << 64) - 1)
            if value_65 < 0 or value_65 >= len(value_63.cells):
                raise PortableFault(1, None)
            value_66 = value_63.cells[value_65]
            value_66 = value_66._value if not value_66._state else value_66.get()
            value_67 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_55, value_66, "name", True)
            value_68 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_67, True)
            local_t2p_l34_ff37ecc8ca_68 = value_68
            value_70 = local_t2p_l34_ff37ecc8ca_68
            value_71 = value_70 == "initial"
            value_72 = value_71
            if not value_71:
                value_73 = local_t2p_l34_ff37ecc8ca_68
                value_74 = value_73 == "unset"
                value_72 = value_74
            value_75 = value_72
            if not value_72:
                value_76 = local_t2p_l34_ff37ecc8ca_68
                value_77 = value_76 == "inherit"
                value_75 = value_77
            if value_75:
                value_78 = None
                try:
                    value_80 = local_t2p_l33_2273933e52_19
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80._value if not value_80._state else value_80.get()
                    value_79 = value_81
                except PortableFault as value_82:
                    value_78 = value_82
                    value_79 = None
                value_83 = local_t2p_l34_ff37ecc8ca_68
                if value_78 is not None:
                    raise value_78
                value_79._cell(1).value = value_83
                value_84 = local_t2p_l33_2273933e52_19
                return value_84
            else:
                pass
            value_85 = local_t2p_l34_ff37ecc8ca_68
            value_86 = value_85 == "revert"
            value_87 = value_86
            if not value_86:
                value_88 = local_t2p_l34_ff37ecc8ca_68
                value_89 = value_88 == "revert-layer"
                value_87 = value_89
            if value_87:
                value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS animation revert needs its original origin/layer cascade", True)
            else:
                pass
        else:
            pass
        local_t2p_l35_b2aa569bbd_90 = 0.0
        while True:
            value_92 = local_t2p_l35_b2aa569bbd_90
            value_93 = local_t2p_l30_f4b3324412_10
            if value_93 is None:
                raise PortableFault(1, None)
            value_94 = value_93._value if not value_93._state else value_93.get()
            value_95 = len(value_94.cells)
            value_96 = int(value_95) & ((1 << 64) - 1)
            value_97 = float(value_96)
            value_98 = value_92 < value_97
            value_99 = value_98
            if not value_99:
                break
            try:
                value_100 = fn_t2p_rt_css_animation_values_ts_cssAnimat_0bfe9de917(state)
                local_t2p_l36_817f2a98e4_100 = value_100
                value_102 = local_t2p_l30_f4b3324412_10
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102._value if not value_102._state else value_102.get()
                value_104 = local_t2p_l35_b2aa569bbd_90
                value_105 = value_104
                if math.isnan(value_105):
                    value_105 = 0
                elif math.isinf(value_105):
                    value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                else:
                    value_105 = int(value_105)
                value_106 = int(value_105) & ((1 << 64) - 1)
                if value_106 < 0 or value_106 >= len(value_103.cells):
                    raise PortableFault(1, None)
                value_107 = value_103.cells[value_106]
                value_107 = value_107._value if not value_107._state else value_107.get()
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107._value if not value_107._state else value_107.get()
                value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                local_t2p_l37_91a9f6584d_109 = value_109
                value_111 = local_t2p_l37_91a9f6584d_109
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111._value if not value_111._state else value_111.get()
                value_113 = len(value_112.cells)
                value_114 = int(value_113) & ((1 << 64) - 1)
                value_115 = float(value_114)
                value_116 = value_115 == 0.0
                if value_116:
                    value_117 = None
                    try:
                        value_119 = local_t2p_l33_2273933e52_19
                        if value_119 is None:
                            raise PortableFault(1, None)
                        value_120 = value_119._value if not value_119._state else value_119.get()
                        value_118 = value_120
                    except PortableFault as value_121:
                        value_117 = value_121
                        value_118 = None
                    if value_117 is not None:
                        raise value_117
                    value_118._cell(0).value = False
                    value_122 = local_t2p_l33_2273933e52_19
                    return value_122
                else:
                    pass
                local_t2p_l38_1ba6fabe56_122 = 0.0
                local_t2p_l39_f5e4bdac94_123 = False
                local_t2p_l40_8779ef86a9_124 = False
                local_t2p_l41_2e65edf862_125 = False
                local_t2p_l42_cf6373f4d7_126 = False
                local_t2p_l43_afdf41e8b9_127 = False
                local_t2p_l44_98e87f3811_128 = False
                value_130 = local_t2p_l29_4c5d1997b2_6
                value_131 = value_130 != "animation"
                value_132 = value_131
                if value_131:
                    value_133 = local_t2p_l37_91a9f6584d_109
                    if value_133 is None:
                        raise PortableFault(1, None)
                    value_134 = value_133._value if not value_133._state else value_133.get()
                    value_135 = len(value_134.cells)
                    value_136 = int(value_135) & ((1 << 64) - 1)
                    value_137 = float(value_136)
                    value_138 = value_137 != 1.0
                    value_132 = value_138
                if value_132:
                    value_139 = None
                    try:
                        value_141 = local_t2p_l33_2273933e52_19
                        if value_141 is None:
                            raise PortableFault(1, None)
                        value_142 = value_141._value if not value_141._state else value_141.get()
                        value_140 = value_142
                    except PortableFault as value_143:
                        value_139 = value_143
                        value_140 = None
                    if value_139 is not None:
                        raise value_139
                    value_140._cell(0).value = False
                    value_144 = local_t2p_l33_2273933e52_19
                    return value_144
                else:
                    pass
                local_t2p_l45_43479e4ff3_144 = 0.0
                while True:
                    value_146 = local_t2p_l45_43479e4ff3_144
                    value_147 = local_t2p_l37_91a9f6584d_109
                    if value_147 is None:
                        raise PortableFault(1, None)
                    value_148 = value_147._value if not value_147._state else value_147.get()
                    value_149 = len(value_148.cells)
                    value_150 = int(value_149) & ((1 << 64) - 1)
                    value_151 = float(value_150)
                    value_152 = value_146 < value_151
                    value_153 = value_152
                    if not value_153:
                        break
                    try:
                        value_154 = local_t2p_l37_91a9f6584d_109
                        if value_154 is None:
                            raise PortableFault(1, None)
                        value_155 = value_154._value if not value_154._state else value_154.get()
                        value_156 = local_t2p_l45_43479e4ff3_144
                        value_157 = value_156
                        if math.isnan(value_157):
                            value_157 = 0
                        elif math.isinf(value_157):
                            value_157 = ((1 << 64) - 1) if value_157 > 0 else 0
                        else:
                            value_157 = int(value_157)
                        value_158 = int(value_157) & ((1 << 64) - 1)
                        if value_158 < 0 or value_158 >= len(value_155.cells):
                            raise PortableFault(1, None)
                        value_159 = value_155.cells[value_158]
                        value_159 = value_159._value if not value_159._state else value_159.get()
                        local_t2p_l46_1d7e83e9bb_159 = value_159
                        value_161 = local_t2p_l27_bbe1d21ecf_0
                        value_162 = local_t2p_l46_1d7e83e9bb_159
                        value_163 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_161, value_162, "type", True)
                        local_t2p_l47_e24738c294_163 = value_163
                        value_165 = local_t2p_l47_e24738c294_163
                        value_166 = value_165 == "Function"
                        value_167 = value_166
                        if not value_166:
                            value_168 = local_t2p_l47_e24738c294_163
                            value_169 = value_168 == "String"
                            value_167 = value_169
                        if value_167:
                            value_170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS animation functions/quoted names need their original computed-value profile", True)
                        else:
                            pass
                        value_171 = local_t2p_l29_4c5d1997b2_6
                        value_172 = value_171 == "animation"
                        if value_172:
                            value_173 = local_t2p_l47_e24738c294_163
                            value_174 = value_173 == "Dimension"
                            if value_174:
                                def value_175():
                                    nonlocal local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_6, local_t2p_l35_b2aa569bbd_90, local_t2p_l38_1ba6fabe56_122, local_t2p_l39_f5e4bdac94_123, local_t2p_l40_8779ef86a9_124, local_t2p_l41_2e65edf862_125, local_t2p_l42_cf6373f4d7_126, local_t2p_l43_afdf41e8b9_127, local_t2p_l44_98e87f3811_128, local_t2p_l45_43479e4ff3_144, local_t2p_l46_1d7e83e9bb_159, local_t2p_l47_e24738c294_163
                                    value_176 = local_t2p_l27_bbe1d21ecf_0
                                    value_177 = local_t2p_l46_1d7e83e9bb_159
                                    value_178 = fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78(state, value_176, value_177, True)
                                    local_t2p_l48_6e13c3f6c3_178 = value_178
                                    value_180 = local_t2p_l38_1ba6fabe56_122
                                    value_181 = value_180 == 0.0
                                    if value_181:
                                        value_182 = local_t2p_l48_6e13c3f6c3_178
                                        value_183 = value_182 < 0.0
                                        if value_183:
                                            value_184 = None
                                            try:
                                                value_186 = local_t2p_l33_2273933e52_19
                                                if value_186 is None:
                                                    raise PortableFault(1, None)
                                                value_187 = value_186._value if not value_186._state else value_186.get()
                                                value_185 = value_187
                                            except PortableFault as value_188:
                                                value_184 = value_188
                                                value_185 = None
                                            if value_184 is not None:
                                                raise value_184
                                            value_185._cell(0).value = False
                                            value_189 = local_t2p_l33_2273933e52_19
                                            return (value_189,)
                                        else:
                                            pass
                                        value_190 = None
                                        try:
                                            value_192 = local_t2p_l36_817f2a98e4_100
                                            if value_192 is None:
                                                raise PortableFault(1, None)
                                            value_193 = value_192._value if not value_192._state else value_192.get()
                                            value_191 = value_193
                                        except PortableFault as value_194:
                                            value_190 = value_194
                                            value_191 = None
                                        value_195 = local_t2p_l48_6e13c3f6c3_178
                                        if value_190 is not None:
                                            raise value_190
                                        value_191._cell(1).value = value_195
                                    else:
                                        value_196 = local_t2p_l38_1ba6fabe56_122
                                        value_197 = value_196 == 1.0
                                        if value_197:
                                            value_198 = None
                                            try:
                                                value_200 = local_t2p_l36_817f2a98e4_100
                                                if value_200 is None:
                                                    raise PortableFault(1, None)
                                                value_201 = value_200._value if not value_200._state else value_200.get()
                                                value_199 = value_201
                                            except PortableFault as value_202:
                                                value_198 = value_202
                                                value_199 = None
                                            value_203 = local_t2p_l48_6e13c3f6c3_178
                                            if value_198 is not None:
                                                raise value_198
                                            value_199._cell(2).value = value_203
                                        else:
                                            value_204 = None
                                            try:
                                                value_206 = local_t2p_l33_2273933e52_19
                                                if value_206 is None:
                                                    raise PortableFault(1, None)
                                                value_207 = value_206._value if not value_206._state else value_206.get()
                                                value_205 = value_207
                                            except PortableFault as value_208:
                                                value_204 = value_208
                                                value_205 = None
                                            if value_204 is not None:
                                                raise value_204
                                            value_205._cell(0).value = False
                                            value_209 = local_t2p_l33_2273933e52_19
                                            return (value_209,)
                                    value_210 = local_t2p_l38_1ba6fabe56_122
                                    value_211 = value_210 + 1.0
                                    local_t2p_l38_1ba6fabe56_122 = value_211
                                    raise _Continue()
                                _forwarded = value_175()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                pass
                            value_212 = local_t2p_l47_e24738c294_163
                            value_213 = value_212 == "Number"
                            value_214 = value_213
                            if value_213:
                                value_215 = local_t2p_l40_8779ef86a9_124
                                value_216 = not (value_215)
                                value_214 = value_216
                            if value_214:
                                def value_217():
                                    nonlocal local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_6, local_t2p_l35_b2aa569bbd_90, local_t2p_l38_1ba6fabe56_122, local_t2p_l39_f5e4bdac94_123, local_t2p_l40_8779ef86a9_124, local_t2p_l41_2e65edf862_125, local_t2p_l42_cf6373f4d7_126, local_t2p_l43_afdf41e8b9_127, local_t2p_l44_98e87f3811_128, local_t2p_l45_43479e4ff3_144, local_t2p_l46_1d7e83e9bb_159, local_t2p_l47_e24738c294_163
                                    value_218 = local_t2p_l27_bbe1d21ecf_0
                                    value_219 = local_t2p_l46_1d7e83e9bb_159
                                    value_220 = fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a(state, value_218, value_219, True)
                                    local_t2p_l49_dfa465f779_220 = value_220
                                    value_222 = local_t2p_l49_dfa465f779_220
                                    value_223 = value_222 < 0.0
                                    if value_223:
                                        value_224 = None
                                        try:
                                            value_226 = local_t2p_l33_2273933e52_19
                                            if value_226 is None:
                                                raise PortableFault(1, None)
                                            value_227 = value_226._value if not value_226._state else value_226.get()
                                            value_225 = value_227
                                        except PortableFault as value_228:
                                            value_224 = value_228
                                            value_225 = None
                                        if value_224 is not None:
                                            raise value_224
                                        value_225._cell(0).value = False
                                        value_229 = local_t2p_l33_2273933e52_19
                                        return (value_229,)
                                    else:
                                        pass
                                    value_230 = None
                                    try:
                                        value_232 = local_t2p_l36_817f2a98e4_100
                                        if value_232 is None:
                                            raise PortableFault(1, None)
                                        value_233 = value_232._value if not value_232._state else value_232.get()
                                        value_231 = value_233
                                    except PortableFault as value_234:
                                        value_230 = value_234
                                        value_231 = None
                                    value_235 = local_t2p_l49_dfa465f779_220
                                    if value_230 is not None:
                                        raise value_230
                                    value_231._cell(3).value = value_235
                                    local_t2p_l40_8779ef86a9_124 = True
                                    raise _Continue()
                                _forwarded = value_217()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                pass
                            value_236 = local_t2p_l47_e24738c294_163
                            value_237 = value_236 != "Identifier"
                            if value_237:
                                def value_238():
                                    nonlocal local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_6, local_t2p_l35_b2aa569bbd_90, local_t2p_l38_1ba6fabe56_122, local_t2p_l39_f5e4bdac94_123, local_t2p_l40_8779ef86a9_124, local_t2p_l41_2e65edf862_125, local_t2p_l42_cf6373f4d7_126, local_t2p_l43_afdf41e8b9_127, local_t2p_l44_98e87f3811_128, local_t2p_l45_43479e4ff3_144, local_t2p_l46_1d7e83e9bb_159, local_t2p_l47_e24738c294_163
                                    value_239 = None
                                    try:
                                        value_241 = local_t2p_l33_2273933e52_19
                                        if value_241 is None:
                                            raise PortableFault(1, None)
                                        value_242 = value_241._value if not value_241._state else value_241.get()
                                        value_240 = value_242
                                    except PortableFault as value_243:
                                        value_239 = value_243
                                        value_240 = None
                                    if value_239 is not None:
                                        raise value_239
                                    value_240._cell(0).value = False
                                    value_244 = local_t2p_l33_2273933e52_19
                                    return (value_244,)
                                _forwarded = value_238()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                pass
                            value_245 = local_t2p_l27_bbe1d21ecf_0
                            value_246 = local_t2p_l46_1d7e83e9bb_159
                            value_247 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_245, value_246, "name", True)
                            value_248 = fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049(state, value_247, True)
                            local_t2p_l50_a93244f920_248 = value_248
                            value_250 = local_t2p_l50_a93244f920_248
                            value_251 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_250, True)
                            local_t2p_l51_495981ac44_251 = value_251
                            value_253 = local_t2p_l51_495981ac44_251
                            value_254 = fn_t2p_rt_css_animation_values_ts_reserved__ce5cb62ae5(state, value_253, True)
                            if value_254:
                                def value_255():
                                    nonlocal local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_6, local_t2p_l35_b2aa569bbd_90, local_t2p_l38_1ba6fabe56_122, local_t2p_l39_f5e4bdac94_123, local_t2p_l40_8779ef86a9_124, local_t2p_l41_2e65edf862_125, local_t2p_l42_cf6373f4d7_126, local_t2p_l43_afdf41e8b9_127, local_t2p_l44_98e87f3811_128, local_t2p_l45_43479e4ff3_144, local_t2p_l46_1d7e83e9bb_159, local_t2p_l47_e24738c294_163, local_t2p_l50_a93244f920_248, local_t2p_l51_495981ac44_251
                                    value_256 = None
                                    try:
                                        value_258 = local_t2p_l33_2273933e52_19
                                        if value_258 is None:
                                            raise PortableFault(1, None)
                                        value_259 = value_258._value if not value_258._state else value_258.get()
                                        value_257 = value_259
                                    except PortableFault as value_260:
                                        value_256 = value_260
                                        value_257 = None
                                    if value_256 is not None:
                                        raise value_256
                                    value_257._cell(0).value = False
                                    value_261 = local_t2p_l33_2273933e52_19
                                    return (value_261,)
                                _forwarded = value_255()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                pass
                            value_262 = local_t2p_l51_495981ac44_251
                            value_263 = value_262 == "infinite"
                            value_264 = value_263
                            if value_263:
                                value_265 = local_t2p_l40_8779ef86a9_124
                                value_266 = not (value_265)
                                value_264 = value_266
                            if value_264:
                                def value_267():
                                    nonlocal local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_6, local_t2p_l35_b2aa569bbd_90, local_t2p_l38_1ba6fabe56_122, local_t2p_l39_f5e4bdac94_123, local_t2p_l40_8779ef86a9_124, local_t2p_l41_2e65edf862_125, local_t2p_l42_cf6373f4d7_126, local_t2p_l43_afdf41e8b9_127, local_t2p_l44_98e87f3811_128, local_t2p_l45_43479e4ff3_144, local_t2p_l46_1d7e83e9bb_159, local_t2p_l47_e24738c294_163, local_t2p_l50_a93244f920_248, local_t2p_l51_495981ac44_251
                                    value_268 = None
                                    try:
                                        value_270 = local_t2p_l36_817f2a98e4_100
                                        if value_270 is None:
                                            raise PortableFault(1, None)
                                        value_271 = value_270._value if not value_270._state else value_270.get()
                                        value_269 = value_271
                                    except PortableFault as value_272:
                                        value_268 = value_272
                                        value_269 = None
                                    if 0.0 == 0.0:
                                        value_273 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                                    else:
                                        value_273 = 1.0 / 0.0
                                    if value_268 is not None:
                                        raise value_268
                                    value_269._cell(3).value = value_273
                                    local_t2p_l40_8779ef86a9_124 = True
                                value_267()
                            else:
                                def value_274():
                                    nonlocal local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_6, local_t2p_l35_b2aa569bbd_90, local_t2p_l38_1ba6fabe56_122, local_t2p_l39_f5e4bdac94_123, local_t2p_l40_8779ef86a9_124, local_t2p_l41_2e65edf862_125, local_t2p_l42_cf6373f4d7_126, local_t2p_l43_afdf41e8b9_127, local_t2p_l44_98e87f3811_128, local_t2p_l45_43479e4ff3_144, local_t2p_l46_1d7e83e9bb_159, local_t2p_l47_e24738c294_163, local_t2p_l50_a93244f920_248, local_t2p_l51_495981ac44_251
                                    value_275 = local_t2p_l51_495981ac44_251
                                    value_276 = fn_t2p_rt_css_animation_values_ts_direction_c0c4a8f644(state, value_275, True)
                                    value_277 = value_276
                                    if value_276:
                                        value_278 = local_t2p_l41_2e65edf862_125
                                        value_279 = not (value_278)
                                        value_277 = value_279
                                    if value_277:
                                        value_280 = None
                                        try:
                                            value_282 = local_t2p_l36_817f2a98e4_100
                                            if value_282 is None:
                                                raise PortableFault(1, None)
                                            value_283 = value_282._value if not value_282._state else value_282.get()
                                            value_281 = value_283
                                        except PortableFault as value_284:
                                            value_280 = value_284
                                            value_281 = None
                                        value_285 = local_t2p_l51_495981ac44_251
                                        if value_280 is not None:
                                            raise value_280
                                        value_281._cell(4).value = value_285
                                        local_t2p_l41_2e65edf862_125 = True
                                    else:
                                        value_286 = local_t2p_l51_495981ac44_251
                                        value_287 = fn_t2p_rt_css_animation_values_ts_fill_1715_e0580cbd30(state, value_286, True)
                                        value_288 = value_287
                                        if value_287:
                                            value_289 = local_t2p_l42_cf6373f4d7_126
                                            value_290 = not (value_289)
                                            value_288 = value_290
                                        if value_288:
                                            value_291 = None
                                            try:
                                                value_293 = local_t2p_l36_817f2a98e4_100
                                                if value_293 is None:
                                                    raise PortableFault(1, None)
                                                value_294 = value_293._value if not value_293._state else value_293.get()
                                                value_292 = value_294
                                            except PortableFault as value_295:
                                                value_291 = value_295
                                                value_292 = None
                                            value_296 = local_t2p_l51_495981ac44_251
                                            if value_291 is not None:
                                                raise value_291
                                            value_292._cell(5).value = value_296
                                            local_t2p_l42_cf6373f4d7_126 = True
                                        else:
                                            value_297 = local_t2p_l51_495981ac44_251
                                            value_298 = fn_t2p_rt_css_animation_values_ts_easing_18_ec876df60c(state, value_297, True)
                                            value_299 = value_298
                                            if value_298:
                                                value_300 = local_t2p_l43_afdf41e8b9_127
                                                value_301 = not (value_300)
                                                value_299 = value_301
                                            if value_299:
                                                value_302 = None
                                                try:
                                                    value_304 = local_t2p_l36_817f2a98e4_100
                                                    if value_304 is None:
                                                        raise PortableFault(1, None)
                                                    value_305 = value_304._value if not value_304._state else value_304.get()
                                                    value_303 = value_305
                                                except PortableFault as value_306:
                                                    value_302 = value_306
                                                    value_303 = None
                                                value_307 = local_t2p_l51_495981ac44_251
                                                if value_302 is not None:
                                                    raise value_302
                                                value_303._cell(6).value = value_307
                                                local_t2p_l43_afdf41e8b9_127 = True
                                            else:
                                                value_308 = local_t2p_l51_495981ac44_251
                                                value_309 = value_308 == "running"
                                                value_310 = value_309
                                                if not value_309:
                                                    value_311 = local_t2p_l51_495981ac44_251
                                                    value_312 = value_311 == "paused"
                                                    value_310 = value_312
                                                value_313 = value_310
                                                if value_310:
                                                    value_314 = local_t2p_l44_98e87f3811_128
                                                    value_315 = not (value_314)
                                                    value_313 = value_315
                                                if value_313:
                                                    value_316 = None
                                                    try:
                                                        value_318 = local_t2p_l36_817f2a98e4_100
                                                        if value_318 is None:
                                                            raise PortableFault(1, None)
                                                        value_319 = value_318._value if not value_318._state else value_318.get()
                                                        value_317 = value_319
                                                    except PortableFault as value_320:
                                                        value_316 = value_320
                                                        value_317 = None
                                                    value_321 = local_t2p_l51_495981ac44_251
                                                    value_322 = value_321 == "paused"
                                                    if value_316 is not None:
                                                        raise value_316
                                                    value_317._cell(7).value = value_322
                                                    local_t2p_l44_98e87f3811_128 = True
                                                else:
                                                    value_323 = local_t2p_l39_f5e4bdac94_123
                                                    value_324 = not (value_323)
                                                    if value_324:
                                                        value_325 = None
                                                        try:
                                                            value_327 = local_t2p_l36_817f2a98e4_100
                                                            if value_327 is None:
                                                                raise PortableFault(1, None)
                                                            value_328 = value_327._value if not value_327._state else value_327.get()
                                                            value_326 = value_328
                                                        except PortableFault as value_329:
                                                            value_325 = value_329
                                                            value_326 = None
                                                        value_330 = local_t2p_l51_495981ac44_251
                                                        value_331 = value_330 == "none"
                                                        if value_331:
                                                            value_332 = ""
                                                        else:
                                                            value_333 = local_t2p_l50_a93244f920_248
                                                            value_332 = value_333
                                                        if value_325 is not None:
                                                            raise value_325
                                                        value_326._cell(0).value = value_332
                                                        local_t2p_l39_f5e4bdac94_123 = True
                                                    else:
                                                        value_334 = None
                                                        try:
                                                            value_336 = local_t2p_l33_2273933e52_19
                                                            if value_336 is None:
                                                                raise PortableFault(1, None)
                                                            value_337 = value_336._value if not value_336._state else value_336.get()
                                                            value_335 = value_337
                                                        except PortableFault as value_338:
                                                            value_334 = value_338
                                                            value_335 = None
                                                        if value_334 is not None:
                                                            raise value_334
                                                        value_335._cell(0).value = False
                                                        value_339 = local_t2p_l33_2273933e52_19
                                                        return (value_339,)
                                _forwarded = value_274()
                                if _forwarded is not None:
                                    return _forwarded[0]
                        else:
                            value_340 = local_t2p_l29_4c5d1997b2_6
                            value_341 = value_340 == "animation-name"
                            if value_341:
                                def value_342():
                                    nonlocal local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_6, local_t2p_l35_b2aa569bbd_90, local_t2p_l38_1ba6fabe56_122, local_t2p_l39_f5e4bdac94_123, local_t2p_l40_8779ef86a9_124, local_t2p_l41_2e65edf862_125, local_t2p_l42_cf6373f4d7_126, local_t2p_l43_afdf41e8b9_127, local_t2p_l44_98e87f3811_128, local_t2p_l45_43479e4ff3_144, local_t2p_l46_1d7e83e9bb_159, local_t2p_l47_e24738c294_163
                                    value_343 = local_t2p_l47_e24738c294_163
                                    value_344 = value_343 != "Identifier"
                                    if value_344:
                                        value_345 = None
                                        try:
                                            value_347 = local_t2p_l33_2273933e52_19
                                            if value_347 is None:
                                                raise PortableFault(1, None)
                                            value_348 = value_347._value if not value_347._state else value_347.get()
                                            value_346 = value_348
                                        except PortableFault as value_349:
                                            value_345 = value_349
                                            value_346 = None
                                        if value_345 is not None:
                                            raise value_345
                                        value_346._cell(0).value = False
                                        value_350 = local_t2p_l33_2273933e52_19
                                        return (value_350,)
                                    else:
                                        pass
                                    value_351 = local_t2p_l27_bbe1d21ecf_0
                                    value_352 = local_t2p_l46_1d7e83e9bb_159
                                    value_353 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_351, value_352, "name", True)
                                    value_354 = fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049(state, value_353, True)
                                    local_t2p_l52_4223434bf1_354 = value_354
                                    value_356 = local_t2p_l52_4223434bf1_354
                                    value_357 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_356, True)
                                    local_t2p_l53_5fc9cb59f5_357 = value_357
                                    value_359 = local_t2p_l53_5fc9cb59f5_357
                                    value_360 = fn_t2p_rt_css_animation_values_ts_reserved__ce5cb62ae5(state, value_359, True)
                                    if value_360:
                                        value_361 = None
                                        try:
                                            value_363 = local_t2p_l33_2273933e52_19
                                            if value_363 is None:
                                                raise PortableFault(1, None)
                                            value_364 = value_363._value if not value_363._state else value_363.get()
                                            value_362 = value_364
                                        except PortableFault as value_365:
                                            value_361 = value_365
                                            value_362 = None
                                        if value_361 is not None:
                                            raise value_361
                                        value_362._cell(0).value = False
                                        value_366 = local_t2p_l33_2273933e52_19
                                        return (value_366,)
                                    else:
                                        pass
                                    value_367 = None
                                    try:
                                        value_369 = local_t2p_l36_817f2a98e4_100
                                        if value_369 is None:
                                            raise PortableFault(1, None)
                                        value_370 = value_369._value if not value_369._state else value_369.get()
                                        value_368 = value_370
                                    except PortableFault as value_371:
                                        value_367 = value_371
                                        value_368 = None
                                    value_372 = local_t2p_l53_5fc9cb59f5_357
                                    value_373 = value_372 == "none"
                                    if value_373:
                                        value_374 = ""
                                    else:
                                        value_375 = local_t2p_l52_4223434bf1_354
                                        value_374 = value_375
                                    if value_367 is not None:
                                        raise value_367
                                    value_368._cell(0).value = value_374
                                _forwarded = value_342()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                def value_376():
                                    nonlocal local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_6, local_t2p_l35_b2aa569bbd_90, local_t2p_l38_1ba6fabe56_122, local_t2p_l39_f5e4bdac94_123, local_t2p_l40_8779ef86a9_124, local_t2p_l41_2e65edf862_125, local_t2p_l42_cf6373f4d7_126, local_t2p_l43_afdf41e8b9_127, local_t2p_l44_98e87f3811_128, local_t2p_l45_43479e4ff3_144, local_t2p_l46_1d7e83e9bb_159, local_t2p_l47_e24738c294_163
                                    value_377 = local_t2p_l29_4c5d1997b2_6
                                    value_378 = value_377 == "animation-duration"
                                    value_379 = value_378
                                    if not value_378:
                                        value_380 = local_t2p_l29_4c5d1997b2_6
                                        value_381 = value_380 == "animation-delay"
                                        value_379 = value_381
                                    if value_379:
                                        value_382 = local_t2p_l47_e24738c294_163
                                        value_383 = value_382 != "Dimension"
                                        if value_383:
                                            value_384 = None
                                            try:
                                                value_386 = local_t2p_l33_2273933e52_19
                                                if value_386 is None:
                                                    raise PortableFault(1, None)
                                                value_387 = value_386._value if not value_386._state else value_386.get()
                                                value_385 = value_387
                                            except PortableFault as value_388:
                                                value_384 = value_388
                                                value_385 = None
                                            if value_384 is not None:
                                                raise value_384
                                            value_385._cell(0).value = False
                                            value_389 = local_t2p_l33_2273933e52_19
                                            return (value_389,)
                                        else:
                                            pass
                                        value_390 = local_t2p_l27_bbe1d21ecf_0
                                        value_391 = local_t2p_l46_1d7e83e9bb_159
                                        value_392 = fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78(state, value_390, value_391, True)
                                        local_t2p_l54_0591951947_392 = value_392
                                        value_394 = local_t2p_l29_4c5d1997b2_6
                                        value_395 = value_394 == "animation-duration"
                                        if value_395:
                                            value_396 = local_t2p_l54_0591951947_392
                                            value_397 = value_396 < 0.0
                                            if value_397:
                                                value_398 = None
                                                try:
                                                    value_400 = local_t2p_l33_2273933e52_19
                                                    if value_400 is None:
                                                        raise PortableFault(1, None)
                                                    value_401 = value_400._value if not value_400._state else value_400.get()
                                                    value_399 = value_401
                                                except PortableFault as value_402:
                                                    value_398 = value_402
                                                    value_399 = None
                                                if value_398 is not None:
                                                    raise value_398
                                                value_399._cell(0).value = False
                                                value_403 = local_t2p_l33_2273933e52_19
                                                return (value_403,)
                                            else:
                                                pass
                                            value_404 = None
                                            try:
                                                value_406 = local_t2p_l36_817f2a98e4_100
                                                if value_406 is None:
                                                    raise PortableFault(1, None)
                                                value_407 = value_406._value if not value_406._state else value_406.get()
                                                value_405 = value_407
                                            except PortableFault as value_408:
                                                value_404 = value_408
                                                value_405 = None
                                            value_409 = local_t2p_l54_0591951947_392
                                            if value_404 is not None:
                                                raise value_404
                                            value_405._cell(1).value = value_409
                                        else:
                                            value_410 = None
                                            try:
                                                value_412 = local_t2p_l36_817f2a98e4_100
                                                if value_412 is None:
                                                    raise PortableFault(1, None)
                                                value_413 = value_412._value if not value_412._state else value_412.get()
                                                value_411 = value_413
                                            except PortableFault as value_414:
                                                value_410 = value_414
                                                value_411 = None
                                            value_415 = local_t2p_l54_0591951947_392
                                            if value_410 is not None:
                                                raise value_410
                                            value_411._cell(2).value = value_415
                                    else:
                                        value_416 = local_t2p_l29_4c5d1997b2_6
                                        value_417 = value_416 == "animation-iteration-count"
                                        if value_417:
                                            value_418 = local_t2p_l47_e24738c294_163
                                            value_419 = value_418 == "Identifier"
                                            value_420 = value_419
                                            if value_419:
                                                value_421 = local_t2p_l27_bbe1d21ecf_0
                                                value_422 = local_t2p_l46_1d7e83e9bb_159
                                                value_423 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_421, value_422, "name", True)
                                                value_424 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_423, True)
                                                value_425 = value_424 == "infinite"
                                                value_420 = value_425
                                            if value_420:
                                                value_426 = None
                                                try:
                                                    value_428 = local_t2p_l36_817f2a98e4_100
                                                    if value_428 is None:
                                                        raise PortableFault(1, None)
                                                    value_429 = value_428._value if not value_428._state else value_428.get()
                                                    value_427 = value_429
                                                except PortableFault as value_430:
                                                    value_426 = value_430
                                                    value_427 = None
                                                if 0.0 == 0.0:
                                                    value_431 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                                                else:
                                                    value_431 = 1.0 / 0.0
                                                if value_426 is not None:
                                                    raise value_426
                                                value_427._cell(3).value = value_431
                                            else:
                                                value_432 = local_t2p_l47_e24738c294_163
                                                value_433 = value_432 == "Number"
                                                if value_433:
                                                    value_434 = local_t2p_l27_bbe1d21ecf_0
                                                    value_435 = local_t2p_l46_1d7e83e9bb_159
                                                    value_436 = fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a(state, value_434, value_435, True)
                                                    local_t2p_l55_88de113ff7_436 = value_436
                                                    value_438 = local_t2p_l55_88de113ff7_436
                                                    value_439 = value_438 < 0.0
                                                    if value_439:
                                                        value_440 = None
                                                        try:
                                                            value_442 = local_t2p_l33_2273933e52_19
                                                            if value_442 is None:
                                                                raise PortableFault(1, None)
                                                            value_443 = value_442._value if not value_442._state else value_442.get()
                                                            value_441 = value_443
                                                        except PortableFault as value_444:
                                                            value_440 = value_444
                                                            value_441 = None
                                                        if value_440 is not None:
                                                            raise value_440
                                                        value_441._cell(0).value = False
                                                        value_445 = local_t2p_l33_2273933e52_19
                                                        return (value_445,)
                                                    else:
                                                        pass
                                                    value_446 = None
                                                    try:
                                                        value_448 = local_t2p_l36_817f2a98e4_100
                                                        if value_448 is None:
                                                            raise PortableFault(1, None)
                                                        value_449 = value_448._value if not value_448._state else value_448.get()
                                                        value_447 = value_449
                                                    except PortableFault as value_450:
                                                        value_446 = value_450
                                                        value_447 = None
                                                    value_451 = local_t2p_l55_88de113ff7_436
                                                    if value_446 is not None:
                                                        raise value_446
                                                    value_447._cell(3).value = value_451
                                                else:
                                                    value_452 = None
                                                    try:
                                                        value_454 = local_t2p_l33_2273933e52_19
                                                        if value_454 is None:
                                                            raise PortableFault(1, None)
                                                        value_455 = value_454._value if not value_454._state else value_454.get()
                                                        value_453 = value_455
                                                    except PortableFault as value_456:
                                                        value_452 = value_456
                                                        value_453 = None
                                                    if value_452 is not None:
                                                        raise value_452
                                                    value_453._cell(0).value = False
                                                    value_457 = local_t2p_l33_2273933e52_19
                                                    return (value_457,)
                                        else:
                                            value_458 = local_t2p_l47_e24738c294_163
                                            value_459 = value_458 == "Identifier"
                                            if value_459:
                                                value_460 = local_t2p_l27_bbe1d21ecf_0
                                                value_461 = local_t2p_l46_1d7e83e9bb_159
                                                value_462 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_460, value_461, "name", True)
                                                value_463 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_462, True)
                                                local_t2p_l56_3eec12e389_463 = value_463
                                                value_465 = local_t2p_l29_4c5d1997b2_6
                                                value_466 = value_465 == "animation-direction"
                                                value_467 = value_466
                                                if value_466:
                                                    value_468 = local_t2p_l56_3eec12e389_463
                                                    value_469 = fn_t2p_rt_css_animation_values_ts_direction_c0c4a8f644(state, value_468, True)
                                                    value_467 = value_469
                                                if value_467:
                                                    value_470 = None
                                                    try:
                                                        value_472 = local_t2p_l36_817f2a98e4_100
                                                        if value_472 is None:
                                                            raise PortableFault(1, None)
                                                        value_473 = value_472._value if not value_472._state else value_472.get()
                                                        value_471 = value_473
                                                    except PortableFault as value_474:
                                                        value_470 = value_474
                                                        value_471 = None
                                                    value_475 = local_t2p_l56_3eec12e389_463
                                                    if value_470 is not None:
                                                        raise value_470
                                                    value_471._cell(4).value = value_475
                                                else:
                                                    value_476 = local_t2p_l29_4c5d1997b2_6
                                                    value_477 = value_476 == "animation-fill-mode"
                                                    value_478 = value_477
                                                    if value_477:
                                                        value_479 = local_t2p_l56_3eec12e389_463
                                                        value_480 = fn_t2p_rt_css_animation_values_ts_fill_1715_e0580cbd30(state, value_479, True)
                                                        value_478 = value_480
                                                    if value_478:
                                                        value_481 = None
                                                        try:
                                                            value_483 = local_t2p_l36_817f2a98e4_100
                                                            if value_483 is None:
                                                                raise PortableFault(1, None)
                                                            value_484 = value_483._value if not value_483._state else value_483.get()
                                                            value_482 = value_484
                                                        except PortableFault as value_485:
                                                            value_481 = value_485
                                                            value_482 = None
                                                        value_486 = local_t2p_l56_3eec12e389_463
                                                        if value_481 is not None:
                                                            raise value_481
                                                        value_482._cell(5).value = value_486
                                                    else:
                                                        value_487 = local_t2p_l29_4c5d1997b2_6
                                                        value_488 = value_487 == "animation-play-state"
                                                        value_489 = value_488
                                                        if value_488:
                                                            value_490 = local_t2p_l56_3eec12e389_463
                                                            value_491 = value_490 == "paused"
                                                            value_492 = value_491
                                                            if not value_491:
                                                                value_493 = local_t2p_l56_3eec12e389_463
                                                                value_494 = value_493 == "running"
                                                                value_492 = value_494
                                                            value_489 = value_492
                                                        if value_489:
                                                            value_495 = None
                                                            try:
                                                                value_497 = local_t2p_l36_817f2a98e4_100
                                                                if value_497 is None:
                                                                    raise PortableFault(1, None)
                                                                value_498 = value_497._value if not value_497._state else value_497.get()
                                                                value_496 = value_498
                                                            except PortableFault as value_499:
                                                                value_495 = value_499
                                                                value_496 = None
                                                            value_500 = local_t2p_l56_3eec12e389_463
                                                            value_501 = value_500 == "paused"
                                                            if value_495 is not None:
                                                                raise value_495
                                                            value_496._cell(7).value = value_501
                                                        else:
                                                            value_502 = local_t2p_l29_4c5d1997b2_6
                                                            value_503 = value_502 == "animation-timing-function"
                                                            value_504 = value_503
                                                            if value_503:
                                                                value_505 = local_t2p_l56_3eec12e389_463
                                                                value_506 = fn_t2p_rt_css_animation_values_ts_easing_18_ec876df60c(state, value_505, True)
                                                                value_504 = value_506
                                                            if value_504:
                                                                value_507 = None
                                                                try:
                                                                    value_509 = local_t2p_l36_817f2a98e4_100
                                                                    if value_509 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_510 = value_509._value if not value_509._state else value_509.get()
                                                                    value_508 = value_510
                                                                except PortableFault as value_511:
                                                                    value_507 = value_511
                                                                    value_508 = None
                                                                value_512 = local_t2p_l56_3eec12e389_463
                                                                if value_507 is not None:
                                                                    raise value_507
                                                                value_508._cell(6).value = value_512
                                                            else:
                                                                value_513 = None
                                                                try:
                                                                    value_515 = local_t2p_l33_2273933e52_19
                                                                    if value_515 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_516 = value_515._value if not value_515._state else value_515.get()
                                                                    value_514 = value_516
                                                                except PortableFault as value_517:
                                                                    value_513 = value_517
                                                                    value_514 = None
                                                                if value_513 is not None:
                                                                    raise value_513
                                                                value_514._cell(0).value = False
                                                                value_518 = local_t2p_l33_2273933e52_19
                                                                return (value_518,)
                                            else:
                                                value_519 = None
                                                try:
                                                    value_521 = local_t2p_l33_2273933e52_19
                                                    if value_521 is None:
                                                        raise PortableFault(1, None)
                                                    value_522 = value_521._value if not value_521._state else value_521.get()
                                                    value_520 = value_522
                                                except PortableFault as value_523:
                                                    value_519 = value_523
                                                    value_520 = None
                                                if value_519 is not None:
                                                    raise value_519
                                                value_520._cell(0).value = False
                                                value_524 = local_t2p_l33_2273933e52_19
                                                return (value_524,)
                                _forwarded = value_376()
                                if _forwarded is not None:
                                    return _forwarded[0]
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_525 = local_t2p_l45_43479e4ff3_144
                        value_526 = value_525 + 1.0
                        local_t2p_l45_43479e4ff3_144 = value_526
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_527 = local_t2p_l33_2273933e52_19
                if value_527 is None:
                    raise PortableFault(1, None)
                value_528 = value_527._value if not value_527._state else value_527.get()
                value_529 = (value_528._fields[2].get() if value_528._addressed & (1 << 2) else value_528._fields[2])
                if value_529 is None:
                    raise PortableFault(1, None)
                value_530 = value_529._value if not value_529._state else value_529.get()
                value_531 = local_t2p_l36_817f2a98e4_100
                value_532 = value_530.capacity
                try:
                    value_530.cells.append(_Cell(value_531))
                    value_533 = len(value_530.cells)
                    value_530.capacity = value_532 if value_533 <= value_532 else max(value_533, max(1, value_532 * 2))
                    if value_530.capacity != value_532:
                        value_530.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_534 = local_t2p_l35_b2aa569bbd_90
                value_535 = value_534 + 1.0
                local_t2p_l35_b2aa569bbd_90 = value_535
            except _Continue:
                continue
            except _Break:
                break
        value_536 = local_t2p_l33_2273933e52_19
        return value_536
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_animation_values_ts_cssAnimat_c6592efd69(state, local_t2p_l57_b6d032597d_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_animation_values_ts_cssAnimat_c6592efd69"
    if not _by_value:
        local_t2p_l57_b6d032597d_0 = local_t2p_l57_b6d032597d_0._value if not local_t2p_l57_b6d032597d_0._state else local_t2p_l57_b6d032597d_0.get()
    _leaf_result = None
    value_2 = local_t2p_l57_b6d032597d_0
    value_3 = value_2 == "animation"
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l57_b6d032597d_0
        value_6 = value_5 == "animation-name"
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l57_b6d032597d_0
        value_9 = value_8 == "animation-duration"
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l57_b6d032597d_0
        value_12 = value_11 == "animation-delay"
        value_10 = value_12
    value_13 = value_10
    if not value_10:
        value_14 = local_t2p_l57_b6d032597d_0
        value_15 = value_14 == "animation-iteration-count"
        value_13 = value_15
    value_16 = value_13
    if not value_13:
        value_17 = local_t2p_l57_b6d032597d_0
        value_18 = value_17 == "animation-direction"
        value_16 = value_18
    value_19 = value_16
    if not value_16:
        value_20 = local_t2p_l57_b6d032597d_0
        value_21 = value_20 == "animation-fill-mode"
        value_19 = value_21
    value_22 = value_19
    if not value_19:
        value_23 = local_t2p_l57_b6d032597d_0
        value_24 = value_23 == "animation-play-state"
        value_22 = value_24
    value_25 = value_22
    if not value_22:
        value_26 = local_t2p_l57_b6d032597d_0
        value_27 = value_26 == "animation-timing-function"
        value_25 = value_27
    _leaf_result = value_25
    return _leaf_result
