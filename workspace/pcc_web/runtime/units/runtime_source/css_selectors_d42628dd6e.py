# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f73656c6563746f72735f7473_s4373735765696768745f353832"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_ids_23466067f6(self):
        return self._cell(0)

    @property
    def _slot_classes_7b3bb6b022(self):
        return self._cell(1)

    @property
    def _slot_types_8d8460221b(self):
        return self._cell(2)

class Type_t2p_rt_css_selectors_ts_CssSelectorObser_57451bbd36(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f73656c6563746f72735f7473_s43737353656c6563746f724f62736572766174696f6e5f363530"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_known_7117fff2d0(self):
        return self._cell(0)

    @property
    def _slot_hover_7c8b29e7dc(self):
        return self._cell(1)

    @property
    def _slot_focus_c51faa1485(self):
        return self._cell(2)

    @property
    def _slot_focusVisible_87d80ce457(self):
        return self._cell(3)

    @property
    def _slot_active_9687961165(self):
        return self._cell(4)

class Type_t2p_rt_css_selectors_ts_CssAttributeRead_92f09c5f8a(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f73656c6563746f72735f7473_s437373417474726962757465526561645f32383630"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(1)

    @property
    def _slot_revision_2b214ddf33(self):
        return self._cell(2)

class Type_t2p_rt_css_selectors_ts_CssSelectorReads_df7c510418(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f73656c6563746f72735f7473_s43737353656c6563746f7252656164735f32393335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_subject_a9491f4c1b(self):
        return self._cell(0)

    @property
    def _slot_attributes_f1b4db36f9(self):
        return self._cell(1)

    @property
    def _slot_structure_520cdb563b(self):
        return self._cell(2)

    @property
    def _slot_focus_c51faa1485(self):
        return self._cell(3)

def fn_t2p_rt_css_selectors_ts_cssMatchesObserv_ad8a4dd80e(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, local_t2p_l7_cf2c831fd4_2, local_t2p_l8_73d7c64049_3, local_t2p_l9_48b1474cb7_4, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssMatchesObserv_ad8a4dd80e"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
        local_t2p_l7_cf2c831fd4_2 = local_t2p_l7_cf2c831fd4_2._value if not local_t2p_l7_cf2c831fd4_2._state else local_t2p_l7_cf2c831fd4_2.get()
        local_t2p_l8_73d7c64049_3 = local_t2p_l8_73d7c64049_3._value if not local_t2p_l8_73d7c64049_3._state else local_t2p_l8_73d7c64049_3.get()
        local_t2p_l9_48b1474cb7_4 = local_t2p_l9_48b1474cb7_4._value if not local_t2p_l9_48b1474cb7_4._state else local_t2p_l9_48b1474cb7_4.get()
    try:
        value_6 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c
        value_6 = value_6._value if not value_6._state else value_6.get()
        local_t2p_l10_bfb1783f2d_6 = value_6
        value_8 = local_t2p_l9_48b1474cb7_4
        state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.value = value_8
        value_9 = None
        try:
            try:
                value_11 = local_t2p_l5_b0cb50bf84_0
                value_12 = local_t2p_l6_67104717c4_1
                value_13 = local_t2p_l7_cf2c831fd4_2
                value_14 = local_t2p_l8_73d7c64049_3
                value_15 = fn_t2p_rt_css_selectors_ts_cssMatches_9799__3879410f48(state, value_11, value_12, value_13, value_14, True)
                raise _Return(value_15)
            except _Thrown as value_10:
                raise
        except BaseException as value_10:
            value_9 = value_10
        if not isinstance(value_9, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_9):
                    value_16 = local_t2p_l10_bfb1783f2d_6
                    state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.value = value_16
            except BaseException as value_10:
                value_9 = value_10
        if value_9 is not None:
            raise value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_selectors_ts_cssWeightGreater_9ad37091aa(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssWeightGreater_9ad37091aa"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
    try:
        value_3 = local_t2p_l11_3de17e38ad_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l12_ce5cecb714_1
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = value_5 != value_8
        if value_9:
            value_11 = local_t2p_l11_3de17e38ad_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
            value_14 = local_t2p_l12_ce5cecb714_1
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
            value_17 = value_13 > value_16
            value_10 = value_17
        else:
            value_18 = local_t2p_l11_3de17e38ad_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
            value_21 = local_t2p_l12_ce5cecb714_1
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
            value_24 = value_20 != value_23
            if value_24:
                value_26 = local_t2p_l11_3de17e38ad_0
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                value_29 = local_t2p_l12_ce5cecb714_1
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                value_32 = value_28 > value_31
                value_25 = value_32
            else:
                value_33 = local_t2p_l11_3de17e38ad_0
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                value_36 = local_t2p_l12_ce5cecb714_1
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
                value_39 = value_35 > value_38
                value_25 = value_39
            value_10 = value_25
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_selectors_ts_identifier_1446__dcc128cdd4 = False
def fn_t2p_rt_css_selectors_ts_identifier_1446__dcc128cdd4(state, local_t2p_l13_7c5e0b83ce_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_css_selectors_ts_identifier_1446__dcc128cdd4"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
    global _linked_fn_t2p_rt_css_selectors_ts_identifier_1446__dcc128cdd4, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_selectors_ts_identifier_1446__dcc128cdd4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_selectors_ts_identifier_1446__dcc128cdd4 = True
    try:
        value_2 = local_t2p_l13_7c5e0b83ce_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l14_1e0578a88a_5 = _Cell(value_5)
        value_7 = local_t2p_l14_1e0578a88a_5
        value_8 = value_7
        local_t2p_l15_c11a0aeb31_8 = value_8
        local_t2p_l16_0ee134e0ea_9 = 0.0
        while True:
            value_11 = local_t2p_l16_0ee134e0ea_9
            value_12 = local_t2p_l15_c11a0aeb31_8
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
                value_19 = local_t2p_l15_c11a0aeb31_8
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l16_0ee134e0ea_9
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
                value_26 = value_25
                if not value_25:
                    value_27 = local_t2p_l15_c11a0aeb31_8
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = local_t2p_l16_0ee134e0ea_9
                    value_30 = value_29
                    if math.isnan(value_30):
                        value_30 = 0
                    elif math.isinf(value_30):
                        value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                    else:
                        value_30 = int(value_30)
                    value_31 = int(value_30) & ((1 << 64) - 1)
                    if value_31 < 0 or value_31 >= len(value_28.cells):
                        raise PortableFault(1, None)
                    value_32 = value_28.cells[value_31]
                    value_32 = value_32._value if not value_32._state else value_32.get()
                    value_33 = value_32 == 124.0
                    value_26 = value_33
                if value_26:
                    value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: escaped or namespace CSS selectors require their original matching profile", True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_35 = local_t2p_l16_0ee134e0ea_9
                value_36 = value_35 + 1.0
                local_t2p_l16_0ee134e0ea_9 = value_36
            except _Continue:
                continue
            except _Break:
                break
        value_37 = local_t2p_l13_7c5e0b83ce_0
        return value_37
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_selectors_ts_whitespace_1701__1038ba1104(state, local_t2p_l17_abcbcd630c_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_whitespace_1701__1038ba1104"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
    _leaf_result = None
    value_2 = local_t2p_l17_abcbcd630c_0
    value_3 = value_2 == 9.0
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l17_abcbcd630c_0
        value_6 = value_5 == 10.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l17_abcbcd630c_0
        value_9 = value_8 == 12.0
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l17_abcbcd630c_0
        value_12 = value_11 == 13.0
        value_10 = value_12
    value_13 = value_10
    if not value_10:
        value_14 = local_t2p_l17_abcbcd630c_0
        value_15 = value_14 == 32.0
        value_13 = value_15
    _leaf_result = value_13
    return _leaf_result

def fn_t2p_rt_css_selectors_ts_word_1810____a0b5ae2a70(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_word_1810____a0b5ae2a70"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
        local_t2p_l19_4c1a73dcb3_1 = local_t2p_l19_4c1a73dcb3_1._value if not local_t2p_l19_4c1a73dcb3_1._state else local_t2p_l19_4c1a73dcb3_1.get()
    try:
        value_3 = local_t2p_l18_8601e4b9fd_0
        value_4 = value_3.encode('utf-16-le')
        def value_5(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_6 = value_5(value_4)
        local_t2p_l20_414de710bd_6 = _Cell(value_6)
        value_8 = local_t2p_l20_414de710bd_6
        value_9 = value_8
        local_t2p_l21_5df930dc86_9 = value_9
        local_t2p_l22_ac72df1520_10 = 0.0
        local_t2p_l23_70c7383ef8_11 = 0.0
        while True:
            value_13 = local_t2p_l23_70c7383ef8_11
            value_14 = local_t2p_l21_5df930dc86_9
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 <= value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l23_70c7383ef8_11
                value_22 = local_t2p_l21_5df930dc86_9
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = len(value_23.cells)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                value_27 = value_21 == value_26
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l21_5df930dc86_9
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = local_t2p_l23_70c7383ef8_11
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
                    value_35 = fn_t2p_rt_css_selectors_ts_whitespace_1701__1038ba1104(state, value_34, True)
                    value_28 = value_35
                if value_28:
                    value_36 = local_t2p_l23_70c7383ef8_11
                    value_37 = local_t2p_l22_ac72df1520_10
                    value_38 = value_36 > value_37
                    value_39 = value_38
                    if value_38:
                        value_40 = local_t2p_l21_5df930dc86_9
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40._value if not value_40._state else value_40.get()
                        value_42 = local_t2p_l22_ac72df1520_10
                        value_43 = value_42
                        if math.isnan(value_43):
                            value_43 = 0
                        elif math.isinf(value_43):
                            value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                        else:
                            value_43 = int(value_43)
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        value_45 = local_t2p_l23_70c7383ef8_11
                        value_46 = value_45
                        if math.isnan(value_46):
                            value_46 = 0
                        elif math.isinf(value_46):
                            value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                        else:
                            value_46 = int(value_46)
                        value_47 = int(value_46) & ((1 << 64) - 1)
                        if value_44 < 0 or value_47 < value_44 or value_47 > len(value_41.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_48 = bytearray()
                        for value_49 in range(value_44, value_47):
                            value_50 = value_41.cells[value_49]
                            value_50 = value_50._value if not value_50._state else value_50.get()
                            if not (0 <= value_50 <= 65535) or int(value_50) != value_50:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_51 = int(value_50)
                            value_48.append(value_51 & 255)
                            value_48.append(value_51 >> 8)
                        try:
                            value_52 = value_48.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_53 = local_t2p_l19_4c1a73dcb3_1
                        value_54 = value_52 == value_53
                        value_39 = value_54
                    if value_39:
                        return True
                    else:
                        pass
                    value_55 = local_t2p_l23_70c7383ef8_11
                    value_56 = value_55 + 1.0
                    local_t2p_l22_ac72df1520_10 = value_56
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_57 = local_t2p_l23_70c7383ef8_11
                value_58 = value_57 + 1.0
                local_t2p_l23_70c7383ef8_11 = value_58
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_selectors_ts_part_2086____c010741cc8(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_part_2086____c010741cc8"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l25_e68f9c066f_1 = local_t2p_l25_e68f9c066f_1._value if not local_t2p_l25_e68f9c066f_1._state else local_t2p_l25_e68f9c066f_1.get()
        local_t2p_l26_3953cfda15_2 = local_t2p_l26_3953cfda15_2._value if not local_t2p_l26_3953cfda15_2._state else local_t2p_l26_3953cfda15_2.get()
    try:
        value_4 = local_t2p_l26_3953cfda15_2
        value_5 = value_4 == "="
        if value_5:
            value_6 = local_t2p_l24_80c640f929_0
            value_7 = local_t2p_l25_e68f9c066f_1
            value_8 = value_6 == value_7
            return value_8
        else:
            pass
        value_9 = local_t2p_l26_3953cfda15_2
        value_10 = value_9 == "~="
        if value_10:
            value_11 = local_t2p_l25_e68f9c066f_1
            value_12 = value_11 != ""
            value_13 = value_12
            if value_12:
                value_14 = local_t2p_l24_80c640f929_0
                value_15 = local_t2p_l25_e68f9c066f_1
                value_16 = fn_t2p_rt_css_selectors_ts_word_1810____a0b5ae2a70(state, value_14, value_15, True)
                value_13 = value_16
            return value_13
        else:
            pass
        value_17 = local_t2p_l24_80c640f929_0
        value_18 = value_17.encode('utf-16-le')
        def value_19(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_20 = value_19(value_18)
        local_t2p_l27_bbe1d21ecf_20 = _Cell(value_20)
        value_22 = local_t2p_l27_bbe1d21ecf_20
        value_23 = value_22
        local_t2p_l28_fa5f01525c_23 = value_23
        value_25 = local_t2p_l25_e68f9c066f_1
        value_26 = value_25.encode('utf-16-le')
        def value_27(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_28 = value_27(value_26)
        local_t2p_l29_4c5d1997b2_28 = _Cell(value_28)
        value_30 = local_t2p_l29_4c5d1997b2_28
        value_31 = value_30
        local_t2p_l30_f4b3324412_31 = value_31
        value_33 = local_t2p_l30_f4b3324412_31
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = len(value_34.cells)
        value_36 = int(value_35) & ((1 << 64) - 1)
        value_37 = float(value_36)
        value_38 = value_37 == 0.0
        if value_38:
            value_39 = local_t2p_l26_3953cfda15_2
            value_40 = value_39 == "|="
            value_41 = value_40
            if value_40:
                value_42 = local_t2p_l28_fa5f01525c_23
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = len(value_43.cells)
                value_45 = int(value_44) & ((1 << 64) - 1)
                value_46 = float(value_45)
                value_47 = value_46 == 0.0
                value_48 = value_47
                if not value_47:
                    value_49 = local_t2p_l28_fa5f01525c_23
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = 0.0
                    if math.isnan(value_51):
                        value_51 = 0
                    elif math.isinf(value_51):
                        value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                    else:
                        value_51 = int(value_51)
                    value_52 = int(value_51) & ((1 << 64) - 1)
                    if value_52 < 0 or value_52 >= len(value_50.cells):
                        raise PortableFault(1, None)
                    value_53 = value_50.cells[value_52]
                    value_53 = value_53._value if not value_53._state else value_53.get()
                    value_54 = value_53 == 45.0
                    value_48 = value_54
                value_41 = value_48
            return value_41
        else:
            pass
        value_55 = local_t2p_l30_f4b3324412_31
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = len(value_56.cells)
        value_58 = int(value_57) & ((1 << 64) - 1)
        value_59 = float(value_58)
        value_60 = local_t2p_l28_fa5f01525c_23
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = len(value_61.cells)
        value_63 = int(value_62) & ((1 << 64) - 1)
        value_64 = float(value_63)
        value_65 = value_59 > value_64
        if value_65:
            return False
        else:
            pass
        local_t2p_l31_c45a39a612_65 = 0.0
        value_67 = local_t2p_l28_fa5f01525c_23
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = len(value_68.cells)
        value_70 = int(value_69) & ((1 << 64) - 1)
        value_71 = float(value_70)
        value_72 = local_t2p_l30_f4b3324412_31
        if value_72 is None:
            raise PortableFault(1, None)
        value_73 = value_72._value if not value_72._state else value_72.get()
        value_74 = len(value_73.cells)
        value_75 = int(value_74) & ((1 << 64) - 1)
        value_76 = float(value_75)
        value_77 = value_71 - value_76
        local_t2p_l32_adacdc6612_77 = value_77
        value_79 = local_t2p_l26_3953cfda15_2
        value_80 = value_79 == "^="
        value_81 = value_80
        if not value_80:
            value_82 = local_t2p_l26_3953cfda15_2
            value_83 = value_82 == "|="
            value_81 = value_83
        if value_81:
            local_t2p_l32_adacdc6612_77 = 0.0
        else:
            pass
        value_84 = local_t2p_l26_3953cfda15_2
        value_85 = value_84 == "$="
        if value_85:
            value_86 = local_t2p_l32_adacdc6612_77
            local_t2p_l31_c45a39a612_65 = value_86
        else:
            pass
        value_87 = local_t2p_l32_adacdc6612_77
        value_88 = value_87 < 0.0
        if value_88:
            return False
        else:
            pass
        value_89 = local_t2p_l31_c45a39a612_65
        local_t2p_l33_2273933e52_89 = value_89
        while True:
            value_91 = local_t2p_l33_2273933e52_89
            value_92 = local_t2p_l32_adacdc6612_77
            value_93 = value_91 <= value_92
            value_94 = value_93
            if not value_94:
                break
            try:
                local_t2p_l34_ff37ecc8ca_94 = True
                local_t2p_l35_b2aa569bbd_95 = 0.0
                while True:
                    value_97 = local_t2p_l35_b2aa569bbd_95
                    value_98 = local_t2p_l30_f4b3324412_31
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98._value if not value_98._state else value_98.get()
                    value_100 = len(value_99.cells)
                    value_101 = int(value_100) & ((1 << 64) - 1)
                    value_102 = float(value_101)
                    value_103 = value_97 < value_102
                    value_104 = value_103
                    if not value_104:
                        break
                    try:
                        value_105 = local_t2p_l28_fa5f01525c_23
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_106 = value_105._value if not value_105._state else value_105.get()
                        value_107 = local_t2p_l33_2273933e52_89
                        value_108 = local_t2p_l35_b2aa569bbd_95
                        value_109 = value_107 + value_108
                        value_110 = value_109
                        if math.isnan(value_110):
                            value_110 = 0
                        elif math.isinf(value_110):
                            value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                        else:
                            value_110 = int(value_110)
                        value_111 = int(value_110) & ((1 << 64) - 1)
                        if value_111 < 0 or value_111 >= len(value_106.cells):
                            raise PortableFault(1, None)
                        value_112 = value_106.cells[value_111]
                        value_112 = value_112._value if not value_112._state else value_112.get()
                        value_113 = local_t2p_l30_f4b3324412_31
                        if value_113 is None:
                            raise PortableFault(1, None)
                        value_114 = value_113._value if not value_113._state else value_113.get()
                        value_115 = local_t2p_l35_b2aa569bbd_95
                        value_116 = value_115
                        if math.isnan(value_116):
                            value_116 = 0
                        elif math.isinf(value_116):
                            value_116 = ((1 << 64) - 1) if value_116 > 0 else 0
                        else:
                            value_116 = int(value_116)
                        value_117 = int(value_116) & ((1 << 64) - 1)
                        if value_117 < 0 or value_117 >= len(value_114.cells):
                            raise PortableFault(1, None)
                        value_118 = value_114.cells[value_117]
                        value_118 = value_118._value if not value_118._state else value_118.get()
                        value_119 = value_112 != value_118
                        if value_119:
                            local_t2p_l34_ff37ecc8ca_94 = False
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_120 = local_t2p_l35_b2aa569bbd_95
                        value_121 = value_120 + 1.0
                        local_t2p_l35_b2aa569bbd_95 = value_121
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_122 = local_t2p_l34_ff37ecc8ca_94
                value_123 = value_122
                if value_122:
                    value_124 = local_t2p_l26_3953cfda15_2
                    value_125 = value_124 != "|="
                    value_126 = value_125
                    if not value_125:
                        value_127 = local_t2p_l28_fa5f01525c_23
                        if value_127 is None:
                            raise PortableFault(1, None)
                        value_128 = value_127._value if not value_127._state else value_127.get()
                        value_129 = len(value_128.cells)
                        value_130 = int(value_129) & ((1 << 64) - 1)
                        value_131 = float(value_130)
                        value_132 = local_t2p_l30_f4b3324412_31
                        if value_132 is None:
                            raise PortableFault(1, None)
                        value_133 = value_132._value if not value_132._state else value_132.get()
                        value_134 = len(value_133.cells)
                        value_135 = int(value_134) & ((1 << 64) - 1)
                        value_136 = float(value_135)
                        value_137 = value_131 == value_136
                        value_126 = value_137
                    value_138 = value_126
                    if not value_126:
                        value_139 = local_t2p_l28_fa5f01525c_23
                        if value_139 is None:
                            raise PortableFault(1, None)
                        value_140 = value_139._value if not value_139._state else value_139.get()
                        value_141 = local_t2p_l30_f4b3324412_31
                        if value_141 is None:
                            raise PortableFault(1, None)
                        value_142 = value_141._value if not value_141._state else value_141.get()
                        value_143 = len(value_142.cells)
                        value_144 = int(value_143) & ((1 << 64) - 1)
                        value_145 = float(value_144)
                        value_146 = value_145
                        if math.isnan(value_146):
                            value_146 = 0
                        elif math.isinf(value_146):
                            value_146 = ((1 << 64) - 1) if value_146 > 0 else 0
                        else:
                            value_146 = int(value_146)
                        value_147 = int(value_146) & ((1 << 64) - 1)
                        if value_147 < 0 or value_147 >= len(value_140.cells):
                            raise PortableFault(1, None)
                        value_148 = value_140.cells[value_147]
                        value_148 = value_148._value if not value_148._state else value_148.get()
                        value_149 = value_148 == 45.0
                        value_138 = value_149
                    value_123 = value_138
                if value_123:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_150 = local_t2p_l33_2273933e52_89
                value_151 = value_150 + 1.0
                local_t2p_l33_2273933e52_89 = value_151
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_27_c15953953e = False
def fn_t2p_rt_css_selectors_ts_stringOrEmpty_27_c15953953e(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_css_selectors_ts_stringOrEmpty_27_c15953953e"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
    global _linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_27_c15953953e, unit_0e067794d24b
    if not _linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_27_c15953953e:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        _linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_27_c15953953e = True
    try:
        value_3 = local_t2p_l37_91a9f6584d_1
        value_4 = value_3 < 0.0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l36_817f2a98e4_0
            value_7 = local_t2p_l37_91a9f6584d_1
            value_8 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_6, value_7, True)
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
            value_11 = value_10 == "null"
            value_5 = value_11
        if value_5:
            value_12 = ""
        else:
            value_13 = local_t2p_l36_817f2a98e4_0
            value_14 = local_t2p_l37_91a9f6584d_1
            value_15 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35(state, value_13, value_14, True)
            value_12 = value_15
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06 = False
def fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, _by_value=False):
    "Generated function: fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
        local_t2p_l39_f5e4bdac94_1 = local_t2p_l39_f5e4bdac94_1._value if not local_t2p_l39_f5e4bdac94_1._state else local_t2p_l39_f5e4bdac94_1.get()
    global _linked_fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06 = True
    try:
        value_3 = state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6
        value_3 = value_3._value if not value_3._state else value_3.get()
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = value_5 >= 0.0
        value_7 = value_6
        if value_6:
            value_8 = local_t2p_l39_f5e4bdac94_1
            value_9 = state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6
            value_9 = value_9._value if not value_9._state else value_9.get()
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
            value_12 = value_8 != value_11
            value_7 = value_12
        if value_7:
            local_t2p_l40_8779ef86a9_12 = False
            local_t2p_l41_2e65edf862_13 = 0.0
            while True:
                value_15 = local_t2p_l41_2e65edf862_13
                value_16 = state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6
                value_16 = value_16._value if not value_16._state else value_16.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = len(value_19.cells)
                value_21 = int(value_20) & ((1 << 64) - 1)
                value_22 = float(value_21)
                value_23 = value_15 < value_22
                value_24 = value_23
                if not value_24:
                    break
                try:
                    value_25 = state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6
                    value_25 = value_25._value if not value_25._state else value_25.get()
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25._value if not value_25._state else value_25.get()
                    value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = local_t2p_l41_2e65edf862_13
                    value_30 = value_29
                    if math.isnan(value_30):
                        value_30 = 0
                    elif math.isinf(value_30):
                        value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                    else:
                        value_30 = int(value_30)
                    value_31 = int(value_30) & ((1 << 64) - 1)
                    if value_31 < 0 or value_31 >= len(value_28.cells):
                        raise PortableFault(1, None)
                    value_32 = value_28.cells[value_31]
                    value_32 = value_32._value if not value_32._state else value_32.get()
                    value_33 = local_t2p_l39_f5e4bdac94_1
                    value_34 = value_32 == value_33
                    if value_34:
                        local_t2p_l40_8779ef86a9_12 = True
                        raise _Break()
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_35 = local_t2p_l41_2e65edf862_13
                    value_36 = value_35 + 1.0
                    local_t2p_l41_2e65edf862_13 = value_36
                except _Continue:
                    continue
                except _Break:
                    break
            value_37 = local_t2p_l40_8779ef86a9_12
            value_38 = not (value_37)
            if value_38:
                value_39 = state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6
                value_39 = value_39._value if not value_39._state else value_39.get()
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = local_t2p_l39_f5e4bdac94_1
                value_44 = value_42.capacity
                try:
                    value_42.cells.append(_Cell(value_43))
                    value_45 = len(value_42.cells)
                    value_42.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                    if value_42.capacity != value_44:
                        value_42.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            else:
                pass
        else:
            pass
        value_46 = local_t2p_l38_1ba6fabe56_0
        value_47 = local_t2p_l39_f5e4bdac94_1
        value_48 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_46, value_47, True)
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_selectors_ts_cssWithSelectorR_0fa0072e0e(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssWithSelectorR_0fa0072e0e"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_0 = local_t2p_l42_cf6373f4d7_0._value if not local_t2p_l42_cf6373f4d7_0._state else local_t2p_l42_cf6373f4d7_0.get()
        local_t2p_l43_afdf41e8b9_1 = local_t2p_l43_afdf41e8b9_1._value if not local_t2p_l43_afdf41e8b9_1._state else local_t2p_l43_afdf41e8b9_1.get()
    try:
        value_3 = state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6
        value_3 = value_3._value if not value_3._state else value_3.get()
        local_t2p_l44_98e87f3811_3 = value_3
        value_5 = local_t2p_l42_cf6373f4d7_0
        state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6.value = value_5
        value_6 = None
        try:
            try:
                value_8 = local_t2p_l43_afdf41e8b9_1
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.invoke()
                raise _Return(value_9)
            except _Thrown as value_7:
                raise
        except BaseException as value_7:
            value_6 = value_7
        if not isinstance(value_6, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_6):
                    value_10 = local_t2p_l44_98e87f3811_3
                    state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6.value = value_10
            except BaseException as value_7:
                value_6 = value_7
        if value_6 is not None:
            raise value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da = False
def fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, _by_value=False):
    "Generated function: fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
        local_t2p_l46_1d7e83e9bb_1 = local_t2p_l46_1d7e83e9bb_1._value if not local_t2p_l46_1d7e83e9bb_1._state else local_t2p_l46_1d7e83e9bb_1.get()
        local_t2p_l47_e24738c294_2 = local_t2p_l47_e24738c294_2._value if not local_t2p_l47_e24738c294_2._state else local_t2p_l47_e24738c294_2.get()
    global _linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da = True
    try:
        value_4 = state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6
        value_4 = value_4._value if not value_4._state else value_4.get()
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        value_7 = value_6 >= 0.0
        value_8 = value_7
        if value_7:
            value_9 = local_t2p_l46_1d7e83e9bb_1
            value_10 = state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6
            value_10 = value_10._value if not value_10._state else value_10.get()
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
            value_13 = value_9 != value_12
            value_8 = value_13
        if value_8:
            local_t2p_l48_6e13c3f6c3_13 = False
            local_t2p_l49_dfa465f779_14 = 0.0
            while True:
                value_16 = local_t2p_l49_dfa465f779_14
                value_17 = state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6
                value_17 = value_17._value if not value_17._state else value_17.get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_16 < value_23
                value_25 = value_24
                if not value_25:
                    break
                try:
                    value_26 = state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6
                    value_26 = value_26._value if not value_26._state else value_26.get()
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l49_dfa465f779_14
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
                    local_t2p_l50_a93244f920_33 = value_33
                    value_35 = local_t2p_l50_a93244f920_33
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                    value_38 = local_t2p_l46_1d7e83e9bb_1
                    value_39 = value_37 == value_38
                    value_40 = value_39
                    if value_39:
                        value_41 = local_t2p_l50_a93244f920_33
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41._value if not value_41._state else value_41.get()
                        value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                        value_44 = local_t2p_l47_e24738c294_2
                        value_45 = value_43 == value_44
                        value_40 = value_45
                    if value_40:
                        local_t2p_l48_6e13c3f6c3_13 = True
                        raise _Break()
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_46 = local_t2p_l49_dfa465f779_14
                    value_47 = value_46 + 1.0
                    local_t2p_l49_dfa465f779_14 = value_47
                except _Continue:
                    continue
                except _Break:
                    break
            value_48 = local_t2p_l48_6e13c3f6c3_13
            value_49 = not (value_48)
            if value_49:
                value_50 = state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6
                value_50 = value_50._value if not value_50._state else value_50.get()
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = local_t2p_l46_1d7e83e9bb_1
                value_55 = local_t2p_l47_e24738c294_2
                value_56 = local_t2p_l45_43479e4ff3_0
                value_57 = local_t2p_l46_1d7e83e9bb_1
                value_58 = local_t2p_l47_e24738c294_2
                value_59 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomAttributeRev_3abf667d6b(state, value_56, value_57, value_58, True)
                value_60 = Type_t2p_rt_css_selectors_ts_CssAttributeRead_92f09c5f8a(value_54, value_55, value_59)
                local_t2p_l51_495981ac44_60 = _Cell(value_60)
                value_62 = local_t2p_l51_495981ac44_60
                value_63 = value_62
                value_64 = value_53.capacity
                try:
                    value_53.cells.append(_Cell(value_63))
                    value_65 = len(value_53.cells)
                    value_53.capacity = value_64 if value_65 <= value_64 else max(value_65, max(1, value_64 * 2))
                    if value_53.capacity != value_64:
                        value_53.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            else:
                pass
        else:
            pass
        value_66 = local_t2p_l45_43479e4ff3_0
        value_67 = local_t2p_l46_1d7e83e9bb_1
        value_68 = local_t2p_l47_e24738c294_2
        value_69 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_66, value_67, value_68, True)
        return value_69
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_selectors_ts_cssControlState__9565962207 = False
def fn_t2p_rt_css_selectors_ts_cssControlState__9565962207(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssControlState__9565962207"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
    global _linked_fn_t2p_rt_css_selectors_ts_cssControlState__9565962207, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_selectors_ts_cssControlState__9565962207:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_selectors_ts_cssControlState__9565962207 = True
    try:
        value_3 = local_t2p_l52_4223434bf1_0
        value_4 = local_t2p_l53_5fc9cb59f5_1
        def value_5():
            def invoke(argument0, argument1):
                return fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06, invoke, clone, state._function_code(fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06), (state, ))
        value_6 = value_5()
        def value_7():
            def invoke(argument0, argument1, argument2):
                return fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
            def clone():
                return value_7()
            return _Function(fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da, invoke, clone, state._function_code(fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da), (state, ))
        value_8 = value_7()
        value_9 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomControlState_770dbd94bb(state, value_3, value_4, value_6, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_selectors_ts_attribute_4331___501d013d58 = False
def fn_t2p_rt_css_selectors_ts_attribute_4331___501d013d58(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2, local_t2p_l57_b6d032597d_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_attribute_4331___501d013d58"
    if not _by_value:
        local_t2p_l54_0591951947_0 = local_t2p_l54_0591951947_0._value if not local_t2p_l54_0591951947_0._state else local_t2p_l54_0591951947_0.get()
        local_t2p_l55_88de113ff7_1 = local_t2p_l55_88de113ff7_1._value if not local_t2p_l55_88de113ff7_1._state else local_t2p_l55_88de113ff7_1.get()
        local_t2p_l56_3eec12e389_2 = local_t2p_l56_3eec12e389_2._value if not local_t2p_l56_3eec12e389_2._state else local_t2p_l56_3eec12e389_2.get()
        local_t2p_l57_b6d032597d_3 = local_t2p_l57_b6d032597d_3._value if not local_t2p_l57_b6d032597d_3._state else local_t2p_l57_b6d032597d_3.get()
    global _linked_fn_t2p_rt_css_selectors_ts_attribute_4331___501d013d58, unit_0e067794d24b, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_selectors_ts_attribute_4331___501d013d58:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_selectors_ts_attribute_4331___501d013d58 = True
    try:
        value_5 = local_t2p_l54_0591951947_0
        value_6 = local_t2p_l54_0591951947_0
        value_7 = local_t2p_l55_88de113ff7_1
        value_8 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_6, value_7, "name", True)
        value_9 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_5, value_8, "name", True)
        value_10 = fn_t2p_rt_css_selectors_ts_identifier_1446__dcc128cdd4(state, value_9, True)
        local_t2p_l58_6c79e4146d_10 = value_10
        value_12 = local_t2p_l56_3eec12e389_2
        value_13 = local_t2p_l57_b6d032597d_3
        value_14 = local_t2p_l56_3eec12e389_2
        value_15 = local_t2p_l57_b6d032597d_3
        value_16 = fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, value_14, value_15, True)
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
        value_19 = value_18 == "http://www.w3.org/1999/xhtml"
        if value_19:
            value_21 = local_t2p_l58_6c79e4146d_10
            value_22 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_21, True)
            value_20 = value_22
        else:
            value_23 = local_t2p_l58_6c79e4146d_10
            value_20 = value_23
        value_24 = fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da(state, value_12, value_13, value_20, True)
        local_t2p_l59_1390630493_24 = value_24
        value_26 = local_t2p_l59_1390630493_24
        value_27 = value_26.tag
        value_28 = value_27 != 4
        if value_28:
            return False
        else:
            pass
        value_29 = local_t2p_l54_0591951947_0
        value_30 = local_t2p_l54_0591951947_0
        value_31 = local_t2p_l55_88de113ff7_1
        value_32 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_30, value_31, "matcher", True)
        value_33 = fn_t2p_rt_css_selectors_ts_stringOrEmpty_27_c15953953e(state, value_29, value_32, True)
        local_t2p_l60_9f8a8b22eb_33 = value_33
        value_35 = local_t2p_l60_9f8a8b22eb_33
        value_36 = value_35 == ""
        if value_36:
            return True
        else:
            pass
        value_37 = local_t2p_l54_0591951947_0
        value_38 = local_t2p_l55_88de113ff7_1
        value_39 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_37, value_38, "value", True)
        local_t2p_l61_2f58a2b6a6_39 = value_39
        value_41 = local_t2p_l54_0591951947_0
        value_42 = local_t2p_l61_2f58a2b6a6_39
        value_43 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_41, value_42, "type", True)
        local_t2p_l62_b3013a9588_43 = value_43
        value_45 = local_t2p_l54_0591951947_0
        value_46 = local_t2p_l61_2f58a2b6a6_39
        value_47 = local_t2p_l62_b3013a9588_43
        value_48 = value_47 == "String"
        if value_48:
            value_49 = "value"
        else:
            value_49 = "name"
        value_50 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_45, value_46, value_49, True)
        value_51 = fn_t2p_rt_css_selectors_ts_identifier_1446__dcc128cdd4(state, value_50, True)
        local_t2p_l63_db453540ac_51 = value_51
        value_53 = local_t2p_l59_1390630493_24
        if value_53.tag != 4:
            raise PortableFault(1, None)
        value_54 = (value_53._payload[0] if type(value_53._payload) is tuple else value_53._payload[0].get())
        local_t2p_l64_adcd6ff785_54 = value_54
        value_56 = local_t2p_l54_0591951947_0
        value_57 = local_t2p_l54_0591951947_0
        value_58 = local_t2p_l55_88de113ff7_1
        value_59 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_57, value_58, "flags", True)
        value_60 = fn_t2p_rt_css_selectors_ts_stringOrEmpty_27_c15953953e(state, value_56, value_59, True)
        local_t2p_l65_f9c133897b_60 = value_60
        value_62 = local_t2p_l65_f9c133897b_60
        value_63 = value_62 == "i"
        value_64 = value_63
        if not value_63:
            value_65 = local_t2p_l65_f9c133897b_60
            value_66 = value_65 == "I"
            value_64 = value_66
        if value_64:
            value_67 = local_t2p_l64_adcd6ff785_54
            value_68 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_67, True)
            local_t2p_l64_adcd6ff785_54 = value_68
            value_69 = local_t2p_l63_db453540ac_51
            value_70 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_69, True)
            local_t2p_l63_db453540ac_51 = value_70
        else:
            value_71 = local_t2p_l65_f9c133897b_60
            value_72 = value_71 != ""
            value_73 = value_72
            if value_72:
                value_74 = local_t2p_l65_f9c133897b_60
                value_75 = value_74 != "s"
                value_73 = value_75
            value_76 = value_73
            if value_73:
                value_77 = local_t2p_l65_f9c133897b_60
                value_78 = value_77 != "S"
                value_76 = value_78
            if value_76:
                value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS attribute comparison flags require their native profile", True)
            else:
                pass
        value_80 = local_t2p_l60_9f8a8b22eb_33
        value_81 = value_80 != "="
        value_82 = value_81
        if value_81:
            value_83 = local_t2p_l60_9f8a8b22eb_33
            value_84 = value_83 != "~="
            value_82 = value_84
        value_85 = value_82
        if value_82:
            value_86 = local_t2p_l60_9f8a8b22eb_33
            value_87 = value_86 != "|="
            value_85 = value_87
        value_88 = value_85
        if value_85:
            value_89 = local_t2p_l60_9f8a8b22eb_33
            value_90 = value_89 != "^="
            value_88 = value_90
        value_91 = value_88
        if value_88:
            value_92 = local_t2p_l60_9f8a8b22eb_33
            value_93 = value_92 != "$="
            value_91 = value_93
        value_94 = value_91
        if value_91:
            value_95 = local_t2p_l60_9f8a8b22eb_33
            value_96 = value_95 != "*="
            value_94 = value_96
        if value_94:
            value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: unknown native CSS attribute matcher", True)
        else:
            pass
        value_98 = local_t2p_l64_adcd6ff785_54
        value_99 = local_t2p_l63_db453540ac_51
        value_100 = local_t2p_l60_9f8a8b22eb_33
        value_101 = fn_t2p_rt_css_selectors_ts_part_2086____c010741cc8(state, value_98, value_99, value_100, True)
        return value_101
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_selectors_ts_simple_5364____d5bf5694e4 = False
def fn_t2p_rt_css_selectors_ts_simple_5364____d5bf5694e4(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_simple_5364____d5bf5694e4"
    if not _by_value:
        local_t2p_l66_5e235f308e_0 = local_t2p_l66_5e235f308e_0._value if not local_t2p_l66_5e235f308e_0._state else local_t2p_l66_5e235f308e_0.get()
        local_t2p_l67_c324e1f797_1 = local_t2p_l67_c324e1f797_1._value if not local_t2p_l67_c324e1f797_1._state else local_t2p_l67_c324e1f797_1.get()
        local_t2p_l68_7c1e8a52bd_2 = local_t2p_l68_7c1e8a52bd_2._value if not local_t2p_l68_7c1e8a52bd_2._state else local_t2p_l68_7c1e8a52bd_2.get()
        local_t2p_l69_b7c6e616fa_3 = local_t2p_l69_b7c6e616fa_3._value if not local_t2p_l69_b7c6e616fa_3._state else local_t2p_l69_b7c6e616fa_3.get()
    global _linked_fn_t2p_rt_css_selectors_ts_simple_5364____d5bf5694e4, unit_0e067794d24b, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_selectors_ts_simple_5364____d5bf5694e4:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_selectors_ts_simple_5364____d5bf5694e4 = True
    try:
        value_5 = local_t2p_l68_7c1e8a52bd_2
        value_6 = local_t2p_l69_b7c6e616fa_3
        value_7 = fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, value_5, value_6, True)
        local_t2p_l70_df915044d4_7 = value_7
        value_9 = local_t2p_l66_5e235f308e_0
        value_10 = local_t2p_l67_c324e1f797_1
        value_11 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_9, value_10, "type", True)
        local_t2p_l71_410ee583b3_11 = value_11
        value_13 = local_t2p_l71_410ee583b3_11
        value_14 = value_13 == "TypeSelector"
        if value_14:
            value_15 = local_t2p_l66_5e235f308e_0
            value_16 = local_t2p_l67_c324e1f797_1
            value_17 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_15, value_16, "name", True)
            value_18 = fn_t2p_rt_css_selectors_ts_identifier_1446__dcc128cdd4(state, value_17, True)
            local_t2p_l72_8a8b358134_18 = value_18
            value_20 = local_t2p_l72_8a8b358134_18
            value_21 = value_20 == "*"
            value_22 = value_21
            if not value_21:
                value_23 = local_t2p_l70_df915044d4_7
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                value_26 = local_t2p_l70_df915044d4_7
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
                value_29 = value_28 == "http://www.w3.org/1999/xhtml"
                if value_29:
                    value_31 = local_t2p_l72_8a8b358134_18
                    value_32 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_31, True)
                    value_30 = value_32
                else:
                    value_33 = local_t2p_l72_8a8b358134_18
                    value_30 = value_33
                value_34 = value_25 == value_30
                value_22 = value_34
            return value_22
        else:
            pass
        value_35 = local_t2p_l71_410ee583b3_11
        value_36 = value_35 == "ClassSelector"
        value_37 = value_36
        if not value_36:
            value_38 = local_t2p_l71_410ee583b3_11
            value_39 = value_38 == "IdSelector"
            value_37 = value_39
        if value_37:
            value_40 = local_t2p_l68_7c1e8a52bd_2
            value_41 = local_t2p_l69_b7c6e616fa_3
            value_42 = local_t2p_l71_410ee583b3_11
            value_43 = value_42 == "ClassSelector"
            if value_43:
                value_44 = "class"
            else:
                value_44 = "id"
            value_45 = fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da(state, value_40, value_41, value_44, True)
            local_t2p_l73_0c46b7f83c_45 = value_45
            value_47 = local_t2p_l66_5e235f308e_0
            value_48 = local_t2p_l67_c324e1f797_1
            value_49 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_47, value_48, "name", True)
            value_50 = fn_t2p_rt_css_selectors_ts_identifier_1446__dcc128cdd4(state, value_49, True)
            local_t2p_l74_dfd2936577_50 = value_50
            value_52 = local_t2p_l73_0c46b7f83c_45
            value_53 = value_52.tag
            value_54 = value_53 == 4
            value_55 = value_54
            if value_54:
                value_56 = local_t2p_l71_410ee583b3_11
                value_57 = value_56 == "ClassSelector"
                if value_57:
                    value_59 = local_t2p_l73_0c46b7f83c_45
                    if value_59.tag != 4:
                        raise PortableFault(1, None)
                    value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
                    value_61 = local_t2p_l74_dfd2936577_50
                    value_62 = fn_t2p_rt_css_selectors_ts_word_1810____a0b5ae2a70(state, value_60, value_61, True)
                    value_58 = value_62
                else:
                    value_63 = local_t2p_l73_0c46b7f83c_45
                    if value_63.tag != 4:
                        raise PortableFault(1, None)
                    value_64 = (value_63._payload[0] if type(value_63._payload) is tuple else value_63._payload[0].get())
                    value_65 = local_t2p_l74_dfd2936577_50
                    value_66 = value_64 == value_65
                    value_58 = value_66
                value_55 = value_58
            return value_55
        else:
            pass
        value_67 = local_t2p_l71_410ee583b3_11
        value_68 = value_67 == "AttributeSelector"
        if value_68:
            value_69 = local_t2p_l66_5e235f308e_0
            value_70 = local_t2p_l67_c324e1f797_1
            value_71 = local_t2p_l68_7c1e8a52bd_2
            value_72 = local_t2p_l69_b7c6e616fa_3
            value_73 = fn_t2p_rt_css_selectors_ts_attribute_4331___501d013d58(state, value_69, value_70, value_71, value_72, True)
            return value_73
        else:
            pass
        value_74 = local_t2p_l71_410ee583b3_11
        value_75 = value_74 == "PseudoElementSelector"
        if value_75:
            value_76 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c
            value_76 = value_76._value if not value_76._state else value_76.get()
            if value_76 is None:
                raise PortableFault(1, None)
            value_77 = value_76._value if not value_76._state else value_76.get()
            value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
            if value_78:
                return False
            else:
                pass
            value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS pseudo-element selection requires its generated element owner", True)
        else:
            pass
        value_80 = local_t2p_l71_410ee583b3_11
        value_81 = value_80 == "PseudoClassSelector"
        if value_81:
            value_82 = local_t2p_l66_5e235f308e_0
            value_83 = local_t2p_l67_c324e1f797_1
            value_84 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_82, value_83, "name", True)
            value_85 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_84, True)
            local_t2p_l75_8904cfc5f1_85 = value_85
            value_87 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c
            value_87 = value_87._value if not value_87._state else value_87.get()
            if value_87 is None:
                raise PortableFault(1, None)
            value_88 = value_87._value if not value_87._state else value_87.get()
            value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
            if value_89:
                value_90 = local_t2p_l75_8904cfc5f1_85
                value_91 = value_90 == "before"
                value_92 = value_91
                if not value_91:
                    value_93 = local_t2p_l75_8904cfc5f1_85
                    value_94 = value_93 == "after"
                    value_92 = value_94
                value_95 = value_92
                if not value_92:
                    value_96 = local_t2p_l75_8904cfc5f1_85
                    value_97 = value_96 == "first-line"
                    value_95 = value_97
                value_98 = value_95
                if not value_95:
                    value_99 = local_t2p_l75_8904cfc5f1_85
                    value_100 = value_99 == "first-letter"
                    value_98 = value_100
                if value_98:
                    return False
                else:
                    pass
                value_101 = local_t2p_l75_8904cfc5f1_85
                value_102 = value_101 == "hover"
                if value_102:
                    value_103 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c
                    value_103 = value_103._value if not value_103._state else value_103.get()
                    if value_103 is None:
                        raise PortableFault(1, None)
                    value_104 = value_103._value if not value_103._state else value_103.get()
                    value_105 = (value_104._fields[1].get() if value_104._addressed & (1 << 1) else value_104._fields[1])
                    local_t2p_l76_7abea40ec6_105 = value_105
                    while True:
                        value_107 = local_t2p_l76_7abea40ec6_105
                        value_108 = value_107 >= 0.0
                        value_109 = value_108
                        if not value_109:
                            break
                        try:
                            value_110 = local_t2p_l76_7abea40ec6_105
                            value_111 = local_t2p_l69_b7c6e616fa_3
                            value_112 = value_110 == value_111
                            if value_112:
                                return True
                            else:
                                pass
                            value_113 = local_t2p_l68_7c1e8a52bd_2
                            value_114 = local_t2p_l76_7abea40ec6_105
                            value_115 = fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, value_113, value_114, True)
                            if value_115 is None:
                                raise PortableFault(1, None)
                            value_116 = value_115._value if not value_115._state else value_115.get()
                            value_117 = (value_116._fields[5].get() if value_116._addressed & (1 << 5) else value_116._fields[5])
                            local_t2p_l76_7abea40ec6_105 = value_117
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
                else:
                    pass
                value_118 = local_t2p_l75_8904cfc5f1_85
                value_119 = value_118 == "active"
                if value_119:
                    value_120 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c
                    value_120 = value_120._value if not value_120._state else value_120.get()
                    if value_120 is None:
                        raise PortableFault(1, None)
                    value_121 = value_120._value if not value_120._state else value_120.get()
                    value_122 = (value_121._fields[4].get() if value_121._addressed & (1 << 4) else value_121._fields[4])
                    value_123 = local_t2p_l69_b7c6e616fa_3
                    value_124 = value_122 == value_123
                    return value_124
                else:
                    pass
                value_125 = state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6
                value_125 = value_125._value if not value_125._state else value_125.get()
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125._value if not value_125._state else value_125.get()
                value_127 = (value_126._fields[0].get() if value_126._addressed & (1 << 0) else value_126._fields[0])
                value_128 = value_127 >= 0.0
                value_129 = value_128
                if value_128:
                    value_130 = local_t2p_l75_8904cfc5f1_85
                    value_131 = value_130 == "focus"
                    value_132 = value_131
                    if not value_131:
                        value_133 = local_t2p_l75_8904cfc5f1_85
                        value_134 = value_133 == "focus-visible"
                        value_132 = value_134
                    value_129 = value_132
                if value_129:
                    value_135 = state.global_t2p_rt_css_selectors_ts_reads_3037____7ef83956e6
                    value_135 = value_135._value if not value_135._state else value_135.get()
                    if value_135 is None:
                        raise PortableFault(1, None)
                    value_136 = value_135._value if not value_135._state else value_135.get()
                    value_137 = (value_136._fields[3].get() if value_136._addressed & (1 << 3) else value_136._fields[3])
                    if value_137 is None:
                        raise PortableFault(1, None)
                    value_138 = value_137._value if not value_137._state else value_137.get()
                    value_139 = local_t2p_l69_b7c6e616fa_3
                    value_140 = value_138.capacity
                    try:
                        value_138.cells.append(_Cell(value_139))
                        value_141 = len(value_138.cells)
                        value_138.capacity = value_140 if value_141 <= value_140 else max(value_141, max(1, value_140 * 2))
                        if value_138.capacity != value_140:
                            value_138.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
                value_142 = local_t2p_l75_8904cfc5f1_85
                value_143 = value_142 == "focus"
                if value_143:
                    value_144 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c
                    value_144 = value_144._value if not value_144._state else value_144.get()
                    if value_144 is None:
                        raise PortableFault(1, None)
                    value_145 = value_144._value if not value_144._state else value_144.get()
                    value_146 = (value_145._fields[2].get() if value_145._addressed & (1 << 2) else value_145._fields[2])
                    value_147 = local_t2p_l69_b7c6e616fa_3
                    value_148 = value_146 == value_147
                    return value_148
                else:
                    pass
                value_149 = local_t2p_l75_8904cfc5f1_85
                value_150 = value_149 == "focus-visible"
                if value_150:
                    value_151 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c
                    value_151 = value_151._value if not value_151._state else value_151.get()
                    if value_151 is None:
                        raise PortableFault(1, None)
                    value_152 = value_151._value if not value_151._state else value_151.get()
                    value_153 = (value_152._fields[2].get() if value_152._addressed & (1 << 2) else value_152._fields[2])
                    value_154 = local_t2p_l69_b7c6e616fa_3
                    value_155 = value_153 == value_154
                    value_156 = value_155
                    if value_155:
                        value_157 = state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c
                        value_157 = value_157._value if not value_157._state else value_157.get()
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157._value if not value_157._state else value_157.get()
                        value_159 = (value_158._fields[3].get() if value_158._addressed & (1 << 3) else value_158._fields[3])
                        value_156 = value_159
                    return value_156
                else:
                    pass
                value_160 = local_t2p_l75_8904cfc5f1_85
                value_161 = value_160 == "disabled"
                value_162 = value_161
                if not value_161:
                    value_163 = local_t2p_l75_8904cfc5f1_85
                    value_164 = value_163 == "enabled"
                    value_162 = value_164
                if value_162:
                    value_165 = local_t2p_l68_7c1e8a52bd_2
                    value_166 = local_t2p_l69_b7c6e616fa_3
                    value_167 = fn_t2p_rt_css_selectors_ts_cssControlState__9565962207(state, value_165, value_166, True)
                    value_168 = local_t2p_l75_8904cfc5f1_85
                    value_169 = value_168 == "disabled"
                    if value_169:
                        value_170 = 1.0
                    else:
                        value_170 = 0.0
                    value_171 = value_167 == value_170
                    return value_171
                else:
                    pass
                value_172 = local_t2p_l75_8904cfc5f1_85
                value_173 = value_172 == "lang"
                if value_173:
                    value_174 = local_t2p_l66_5e235f308e_0
                    value_175 = local_t2p_l66_5e235f308e_0
                    value_176 = local_t2p_l67_c324e1f797_1
                    value_177 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_175, value_176, "children", True)
                    value_178 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_174, value_177, True)
                    local_t2p_l77_93acd82ba8_178 = value_178
                    value_180 = local_t2p_l77_93acd82ba8_178
                    if value_180 is None:
                        raise PortableFault(1, None)
                    value_181 = value_180._value if not value_180._state else value_180.get()
                    value_182 = len(value_181.cells)
                    value_183 = int(value_182) & ((1 << 64) - 1)
                    value_184 = float(value_183)
                    value_185 = value_184 != 1.0
                    if value_185:
                        value_186 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: language selector lists require their native matching profile", True)
                    else:
                        pass
                    value_187 = local_t2p_l77_93acd82ba8_178
                    if value_187 is None:
                        raise PortableFault(1, None)
                    value_188 = value_187._value if not value_187._state else value_187.get()
                    value_189 = 0.0
                    if math.isnan(value_189):
                        value_189 = 0
                    elif math.isinf(value_189):
                        value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                    else:
                        value_189 = int(value_189)
                    value_190 = int(value_189) & ((1 << 64) - 1)
                    if value_190 < 0 or value_190 >= len(value_188.cells):
                        raise PortableFault(1, None)
                    value_191 = value_188.cells[value_190]
                    value_191 = value_191._value if not value_191._state else value_191.get()
                    local_t2p_l78_74f2c69a00_191 = value_191
                    value_193 = local_t2p_l66_5e235f308e_0
                    value_194 = local_t2p_l78_74f2c69a00_191
                    value_195 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_193, value_194, "type", True)
                    local_t2p_l79_e582939d8a_195 = value_195
                    value_197 = local_t2p_l66_5e235f308e_0
                    value_198 = local_t2p_l78_74f2c69a00_191
                    value_199 = local_t2p_l79_e582939d8a_195
                    value_200 = value_199 == "String"
                    if value_200:
                        value_201 = "value"
                    else:
                        value_201 = "name"
                    value_202 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_197, value_198, value_201, True)
                    value_203 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_202, True)
                    local_t2p_l80_57d75c6e32_203 = value_203
                    value_205 = local_t2p_l69_b7c6e616fa_3
                    local_t2p_l81_ac80d6242e_205 = value_205
                    while True:
                        value_207 = local_t2p_l81_ac80d6242e_205
                        value_208 = value_207 >= 0.0
                        value_209 = value_208
                        if not value_209:
                            break
                        try:
                            value_210 = local_t2p_l68_7c1e8a52bd_2
                            value_211 = local_t2p_l81_ac80d6242e_205
                            value_212 = fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da(state, value_210, value_211, "lang", True)
                            local_t2p_l82_620cd159b2_212 = value_212
                            value_214 = local_t2p_l82_620cd159b2_212
                            value_215 = value_214.tag
                            value_216 = value_215 == 4
                            if value_216:
                                def value_217():
                                    nonlocal local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, local_t2p_l71_410ee583b3_11, local_t2p_l75_8904cfc5f1_85, local_t2p_l78_74f2c69a00_191, local_t2p_l79_e582939d8a_195, local_t2p_l80_57d75c6e32_203, local_t2p_l81_ac80d6242e_205
                                    value_218 = local_t2p_l82_620cd159b2_212
                                    if value_218.tag != 4:
                                        raise PortableFault(1, None)
                                    value_219 = (value_218._payload[0] if type(value_218._payload) is tuple else value_218._payload[0].get())
                                    value_220 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_219, True)
                                    value_221 = local_t2p_l80_57d75c6e32_203
                                    value_222 = fn_t2p_rt_css_selectors_ts_part_2086____c010741cc8(state, value_220, value_221, "|=", True)
                                    return (value_222,)
                                _forwarded = value_217()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                pass
                            value_223 = local_t2p_l68_7c1e8a52bd_2
                            value_224 = local_t2p_l81_ac80d6242e_205
                            value_225 = fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, value_223, value_224, True)
                            if value_225 is None:
                                raise PortableFault(1, None)
                            value_226 = value_225._value if not value_225._state else value_225.get()
                            value_227 = (value_226._fields[5].get() if value_226._addressed & (1 << 5) else value_226._fields[5])
                            local_t2p_l81_ac80d6242e_205 = value_227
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
                else:
                    pass
            else:
                pass
            value_228 = local_t2p_l75_8904cfc5f1_85
            value_229 = value_228 == "root"
            if value_229:
                value_230 = local_t2p_l70_df915044d4_7
                if value_230 is None:
                    raise PortableFault(1, None)
                value_231 = value_230._value if not value_230._state else value_230.get()
                value_232 = (value_231._fields[5].get() if value_231._addressed & (1 << 5) else value_231._fields[5])
                value_233 = value_232 == 0.0
                return value_233
            else:
                pass
            value_234 = local_t2p_l75_8904cfc5f1_85
            value_235 = value_234 == "empty"
            if value_235:
                local_t2p_l83_8862fa430a_235 = 0.0
                while True:
                    value_237 = local_t2p_l83_8862fa430a_235
                    value_238 = local_t2p_l70_df915044d4_7
                    if value_238 is None:
                        raise PortableFault(1, None)
                    value_239 = value_238._value if not value_238._state else value_238.get()
                    value_240 = (value_239._fields[6].get() if value_239._addressed & (1 << 6) else value_239._fields[6])
                    if value_240 is None:
                        raise PortableFault(1, None)
                    value_241 = value_240._value if not value_240._state else value_240.get()
                    value_242 = len(value_241.cells)
                    value_243 = int(value_242) & ((1 << 64) - 1)
                    value_244 = float(value_243)
                    value_245 = value_237 < value_244
                    value_246 = value_245
                    if not value_246:
                        break
                    try:
                        value_247 = local_t2p_l68_7c1e8a52bd_2
                        value_248 = local_t2p_l70_df915044d4_7
                        if value_248 is None:
                            raise PortableFault(1, None)
                        value_249 = value_248._value if not value_248._state else value_248.get()
                        value_250 = (value_249._fields[6].get() if value_249._addressed & (1 << 6) else value_249._fields[6])
                        if value_250 is None:
                            raise PortableFault(1, None)
                        value_251 = value_250._value if not value_250._state else value_250.get()
                        value_252 = local_t2p_l83_8862fa430a_235
                        value_253 = value_252
                        if math.isnan(value_253):
                            value_253 = 0
                        elif math.isinf(value_253):
                            value_253 = ((1 << 64) - 1) if value_253 > 0 else 0
                        else:
                            value_253 = int(value_253)
                        value_254 = int(value_253) & ((1 << 64) - 1)
                        if value_254 < 0 or value_254 >= len(value_251.cells):
                            raise PortableFault(1, None)
                        value_255 = value_251.cells[value_254]
                        value_255 = value_255._value if not value_255._state else value_255.get()
                        value_256 = fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, value_247, value_255, True)
                        local_t2p_l84_b80febd6a6_256 = value_256
                        value_258 = local_t2p_l84_b80febd6a6_256
                        if value_258 is None:
                            raise PortableFault(1, None)
                        value_259 = value_258._value if not value_258._state else value_258.get()
                        value_260 = (value_259._fields[2].get() if value_259._addressed & (1 << 2) else value_259._fields[2])
                        value_261 = value_260 != ""
                        value_262 = value_261
                        if not value_261:
                            value_263 = local_t2p_l84_b80febd6a6_256
                            if value_263 is None:
                                raise PortableFault(1, None)
                            value_264 = value_263._value if not value_263._state else value_263.get()
                            value_265 = (value_264._fields[1].get() if value_264._addressed & (1 << 1) else value_264._fields[1])
                            value_266 = value_265 == "#text"
                            value_267 = value_266
                            if value_266:
                                value_268 = local_t2p_l84_b80febd6a6_256
                                if value_268 is None:
                                    raise PortableFault(1, None)
                                value_269 = value_268._value if not value_268._state else value_268.get()
                                value_270 = (value_269._fields[4].get() if value_269._addressed & (1 << 4) else value_269._fields[4])
                                value_271 = value_270 != ""
                                value_267 = value_271
                            value_262 = value_267
                        if value_262:
                            return False
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_272 = local_t2p_l83_8862fa430a_235
                        value_273 = value_272 + 1.0
                        local_t2p_l83_8862fa430a_235 = value_273
                    except _Continue:
                        continue
                    except _Break:
                        break
                return True
            else:
                pass
            value_274 = local_t2p_l75_8904cfc5f1_85
            value_275 = value_274 == "not"
            value_276 = value_275
            if not value_275:
                value_277 = local_t2p_l75_8904cfc5f1_85
                value_278 = value_277 == "is"
                value_276 = value_278
            value_279 = value_276
            if not value_276:
                value_280 = local_t2p_l75_8904cfc5f1_85
                value_281 = value_280 == "where"
                value_279 = value_281
            if value_279:
                value_282 = local_t2p_l66_5e235f308e_0
                value_283 = local_t2p_l66_5e235f308e_0
                value_284 = local_t2p_l67_c324e1f797_1
                value_285 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_283, value_284, "children", True)
                value_286 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_282, value_285, True)
                local_t2p_l85_d19e62c43f_286 = value_286
                value_288 = local_t2p_l85_d19e62c43f_286
                if value_288 is None:
                    raise PortableFault(1, None)
                value_289 = value_288._value if not value_288._state else value_288.get()
                value_290 = len(value_289.cells)
                value_291 = int(value_290) & ((1 << 64) - 1)
                value_292 = float(value_291)
                value_293 = value_292 != 1.0
                value_294 = value_293
                if not value_293:
                    value_295 = local_t2p_l66_5e235f308e_0
                    value_296 = local_t2p_l85_d19e62c43f_286
                    if value_296 is None:
                        raise PortableFault(1, None)
                    value_297 = value_296._value if not value_296._state else value_296.get()
                    value_298 = 0.0
                    if math.isnan(value_298):
                        value_298 = 0
                    elif math.isinf(value_298):
                        value_298 = ((1 << 64) - 1) if value_298 > 0 else 0
                    else:
                        value_298 = int(value_298)
                    value_299 = int(value_298) & ((1 << 64) - 1)
                    if value_299 < 0 or value_299 >= len(value_297.cells):
                        raise PortableFault(1, None)
                    value_300 = value_297.cells[value_299]
                    value_300 = value_300._value if not value_300._state else value_300.get()
                    value_301 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_295, value_300, "type", True)
                    value_302 = value_301 != "SelectorList"
                    value_294 = value_302
                if value_294:
                    value_303 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS selector function requires its original list", True)
                else:
                    pass
                value_304 = local_t2p_l66_5e235f308e_0
                value_305 = local_t2p_l85_d19e62c43f_286
                if value_305 is None:
                    raise PortableFault(1, None)
                value_306 = value_305._value if not value_305._state else value_305.get()
                value_307 = 0.0
                if math.isnan(value_307):
                    value_307 = 0
                elif math.isinf(value_307):
                    value_307 = ((1 << 64) - 1) if value_307 > 0 else 0
                else:
                    value_307 = int(value_307)
                value_308 = int(value_307) & ((1 << 64) - 1)
                if value_308 < 0 or value_308 >= len(value_306.cells):
                    raise PortableFault(1, None)
                value_309 = value_306.cells[value_308]
                value_309 = value_309._value if not value_309._state else value_309.get()
                value_310 = local_t2p_l68_7c1e8a52bd_2
                value_311 = local_t2p_l69_b7c6e616fa_3
                value_312 = fn_t2p_rt_css_selectors_ts_cssMatchesList_1_60f6ad6279(state, value_304, value_309, value_310, value_311, True)
                local_t2p_l86_e42fdd540d_312 = value_312
                value_314 = local_t2p_l75_8904cfc5f1_85
                value_315 = value_314 == "not"
                if value_315:
                    value_317 = local_t2p_l86_e42fdd540d_312
                    value_318 = not (value_317)
                    value_316 = value_318
                else:
                    value_319 = local_t2p_l86_e42fdd540d_312
                    value_316 = value_319
                return value_316
            else:
                pass
            value_320 = local_t2p_l75_8904cfc5f1_85
            value_321 = "t2p: CSS dynamic selector requires its original state: " + value_320
            value_322 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_321, True)
        else:
            pass
        value_323 = local_t2p_l71_410ee583b3_11
        value_324 = "t2p: CSS selector syntax is not admitted: " + value_323
        value_325 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_324, True)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_selectors_ts_previous_8437____5a1389dea2(state, local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_css_selectors_ts_previous_8437____5a1389dea2"
    if not _by_value:
        local_t2p_l87_b8501ed3b0_0 = local_t2p_l87_b8501ed3b0_0._value if not local_t2p_l87_b8501ed3b0_0._state else local_t2p_l87_b8501ed3b0_0.get()
        local_t2p_l88_53a4f681e3_1 = local_t2p_l88_53a4f681e3_1._value if not local_t2p_l88_53a4f681e3_1._state else local_t2p_l88_53a4f681e3_1.get()
    try:
        value_3 = local_t2p_l87_b8501ed3b0_0
        value_4 = local_t2p_l88_53a4f681e3_1
        value_5 = fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, value_3, value_4, True)
        local_t2p_l89_8ab40717a2_5 = value_5
        value_7 = local_t2p_l89_8ab40717a2_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
        value_10 = value_9 < 0.0
        if value_10:
            value_11 = -(1.0)
            return value_11
        else:
            pass
        value_12 = local_t2p_l87_b8501ed3b0_0
        value_13 = local_t2p_l89_8ab40717a2_5
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
        value_16 = fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, value_12, value_15, True)
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[6].get() if value_17._addressed & (1 << 6) else value_17._fields[6])
        local_t2p_l90_7eadb0def4_18 = value_18
        value_20 = -(1.0)
        local_t2p_l91_73f9084c56_20 = value_20
        local_t2p_l92_887e886a3b_21 = 0.0
        while True:
            value_23 = local_t2p_l92_887e886a3b_21
            value_24 = local_t2p_l90_7eadb0def4_18
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = len(value_25.cells)
            value_27 = int(value_26) & ((1 << 64) - 1)
            value_28 = float(value_27)
            value_29 = value_23 < value_28
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l90_7eadb0def4_18
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l92_887e886a3b_21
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
                value_37 = local_t2p_l88_53a4f681e3_1
                value_38 = value_36 == value_37
                if value_38:
                    value_39 = local_t2p_l91_73f9084c56_20
                    return value_39
                else:
                    pass
                value_40 = local_t2p_l87_b8501ed3b0_0
                value_41 = local_t2p_l90_7eadb0def4_18
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = local_t2p_l92_887e886a3b_21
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
                value_47 = fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, value_40, value_46, True)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = (value_48._fields[2].get() if value_48._addressed & (1 << 2) else value_48._fields[2])
                value_50 = value_49 != ""
                if value_50:
                    value_51 = local_t2p_l90_7eadb0def4_18
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = local_t2p_l92_887e886a3b_21
                    value_54 = value_53
                    if math.isnan(value_54):
                        value_54 = 0
                    elif math.isinf(value_54):
                        value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                    else:
                        value_54 = int(value_54)
                    value_55 = int(value_54) & ((1 << 64) - 1)
                    if value_55 < 0 or value_55 >= len(value_52.cells):
                        raise PortableFault(1, None)
                    value_56 = value_52.cells[value_55]
                    value_56 = value_56._value if not value_56._state else value_56.get()
                    local_t2p_l91_73f9084c56_20 = value_56
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_57 = local_t2p_l92_887e886a3b_21
                value_58 = value_57 + 1.0
                local_t2p_l92_887e886a3b_21 = value_58
            except _Continue:
                continue
            except _Break:
                break
        value_59 = -(1.0)
        return value_59
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_selectors_ts_matchAt_8764____467b921540 = False
def fn_t2p_rt_css_selectors_ts_matchAt_8764____467b921540(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2, local_t2p_l96_15cb31a92e_3, local_t2p_l97_710aa6b62f_4, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_matchAt_8764____467b921540"
    if not _by_value:
        local_t2p_l93_bae8f70828_0 = local_t2p_l93_bae8f70828_0._value if not local_t2p_l93_bae8f70828_0._state else local_t2p_l93_bae8f70828_0.get()
        local_t2p_l94_457d2acd90_1 = local_t2p_l94_457d2acd90_1._value if not local_t2p_l94_457d2acd90_1._state else local_t2p_l94_457d2acd90_1.get()
        local_t2p_l95_83189293b8_2 = local_t2p_l95_83189293b8_2._value if not local_t2p_l95_83189293b8_2._state else local_t2p_l95_83189293b8_2.get()
        local_t2p_l96_15cb31a92e_3 = local_t2p_l96_15cb31a92e_3._value if not local_t2p_l96_15cb31a92e_3._state else local_t2p_l96_15cb31a92e_3.get()
        local_t2p_l97_710aa6b62f_4 = local_t2p_l97_710aa6b62f_4._value if not local_t2p_l97_710aa6b62f_4._state else local_t2p_l97_710aa6b62f_4.get()
    global _linked_fn_t2p_rt_css_selectors_ts_matchAt_8764____467b921540, unit_0e067794d24b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_selectors_ts_matchAt_8764____467b921540:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_selectors_ts_matchAt_8764____467b921540 = True
    try:
        value_6 = local_t2p_l97_710aa6b62f_4
        value_7 = value_6 < 0.0
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l96_15cb31a92e_3
            value_10 = local_t2p_l97_710aa6b62f_4
            value_11 = fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, value_9, value_10, True)
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
            value_14 = value_13 == ""
            value_8 = value_14
        if value_8:
            return False
        else:
            pass
        value_15 = local_t2p_l95_83189293b8_2
        local_t2p_l98_fb80d8a83a_15 = value_15
        while True:
            value_17 = local_t2p_l98_fb80d8a83a_15
            value_18 = value_17 > 0.0
            value_19 = value_18
            if value_18:
                value_20 = local_t2p_l93_bae8f70828_0
                value_21 = local_t2p_l94_457d2acd90_1
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l98_fb80d8a83a_15
                value_24 = value_23 - 1.0
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_22.cells):
                    raise PortableFault(1, None)
                value_27 = value_22.cells[value_26]
                value_27 = value_27._value if not value_27._state else value_27.get()
                value_28 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_20, value_27, "type", True)
                value_29 = value_28 != "Combinator"
                value_19 = value_29
            value_30 = value_19
            if not value_30:
                break
            try:
                value_31 = local_t2p_l98_fb80d8a83a_15
                value_32 = value_31 - 1.0
                local_t2p_l98_fb80d8a83a_15 = value_32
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
        value_33 = local_t2p_l98_fb80d8a83a_15
        local_t2p_l99_92f082e013_33 = value_33
        while True:
            value_35 = local_t2p_l99_92f082e013_33
            value_36 = local_t2p_l95_83189293b8_2
            value_37 = value_35 < value_36
            value_38 = value_37
            if not value_38:
                break
            try:
                value_39 = local_t2p_l93_bae8f70828_0
                value_40 = local_t2p_l94_457d2acd90_1
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = local_t2p_l99_92f082e013_33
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
                value_46 = local_t2p_l96_15cb31a92e_3
                value_47 = local_t2p_l97_710aa6b62f_4
                value_48 = fn_t2p_rt_css_selectors_ts_simple_5364____d5bf5694e4(state, value_39, value_45, value_46, value_47, True)
                value_49 = not (value_48)
                if value_49:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_50 = local_t2p_l99_92f082e013_33
                value_51 = value_50 + 1.0
                local_t2p_l99_92f082e013_33 = value_51
            except _Continue:
                continue
            except _Break:
                break
        value_52 = local_t2p_l98_fb80d8a83a_15
        value_53 = value_52 == 0.0
        if value_53:
            return True
        else:
            pass
        value_54 = local_t2p_l93_bae8f70828_0
        value_55 = local_t2p_l94_457d2acd90_1
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = local_t2p_l98_fb80d8a83a_15
        value_58 = value_57 - 1.0
        value_59 = value_58
        if math.isnan(value_59):
            value_59 = 0
        elif math.isinf(value_59):
            value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
        else:
            value_59 = int(value_59)
        value_60 = int(value_59) & ((1 << 64) - 1)
        if value_60 < 0 or value_60 >= len(value_56.cells):
            raise PortableFault(1, None)
        value_61 = value_56.cells[value_60]
        value_61 = value_61._value if not value_61._state else value_61.get()
        value_62 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_54, value_61, "name", True)
        local_t2p_l100_b145b592de_62 = value_62
        value_64 = local_t2p_l98_fb80d8a83a_15
        value_65 = value_64 - 1.0
        local_t2p_l101_11840e347f_65 = value_65
        value_67 = local_t2p_l100_b145b592de_62
        value_68 = value_67 == ">"
        if value_68:
            value_69 = local_t2p_l93_bae8f70828_0
            value_70 = local_t2p_l94_457d2acd90_1
            value_71 = local_t2p_l101_11840e347f_65
            value_72 = local_t2p_l96_15cb31a92e_3
            value_73 = local_t2p_l96_15cb31a92e_3
            value_74 = local_t2p_l97_710aa6b62f_4
            value_75 = fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, value_73, value_74, True)
            if value_75 is None:
                raise PortableFault(1, None)
            value_76 = value_75._value if not value_75._state else value_75.get()
            value_77 = (value_76._fields[5].get() if value_76._addressed & (1 << 5) else value_76._fields[5])
            value_78 = fn_t2p_rt_css_selectors_ts_matchAt_8764____467b921540(state, value_69, value_70, value_71, value_72, value_77, True)
            return value_78
        else:
            pass
        value_79 = local_t2p_l100_b145b592de_62
        value_80 = value_79 == " "
        if value_80:
            value_81 = local_t2p_l96_15cb31a92e_3
            value_82 = local_t2p_l97_710aa6b62f_4
            value_83 = fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, value_81, value_82, True)
            if value_83 is None:
                raise PortableFault(1, None)
            value_84 = value_83._value if not value_83._state else value_83.get()
            value_85 = (value_84._fields[5].get() if value_84._addressed & (1 << 5) else value_84._fields[5])
            local_t2p_l102_cfdbf1cea5_85 = value_85
            while True:
                value_87 = local_t2p_l102_cfdbf1cea5_85
                value_88 = value_87 >= 0.0
                value_89 = value_88
                if not value_89:
                    break
                try:
                    value_90 = local_t2p_l93_bae8f70828_0
                    value_91 = local_t2p_l94_457d2acd90_1
                    value_92 = local_t2p_l101_11840e347f_65
                    value_93 = local_t2p_l96_15cb31a92e_3
                    value_94 = local_t2p_l102_cfdbf1cea5_85
                    value_95 = fn_t2p_rt_css_selectors_ts_matchAt_8764____467b921540(state, value_90, value_91, value_92, value_93, value_94, True)
                    if value_95:
                        return True
                    else:
                        pass
                    value_96 = local_t2p_l96_15cb31a92e_3
                    value_97 = local_t2p_l102_cfdbf1cea5_85
                    value_98 = fn_t2p_rt_css_selectors_ts_readNode_3267____22db929f06(state, value_96, value_97, True)
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98._value if not value_98._state else value_98.get()
                    value_100 = (value_99._fields[5].get() if value_99._addressed & (1 << 5) else value_99._fields[5])
                    local_t2p_l102_cfdbf1cea5_85 = value_100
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
        else:
            pass
        value_101 = local_t2p_l100_b145b592de_62
        value_102 = value_101 == "+"
        if value_102:
            value_103 = local_t2p_l93_bae8f70828_0
            value_104 = local_t2p_l94_457d2acd90_1
            value_105 = local_t2p_l101_11840e347f_65
            value_106 = local_t2p_l96_15cb31a92e_3
            value_107 = local_t2p_l96_15cb31a92e_3
            value_108 = local_t2p_l97_710aa6b62f_4
            value_109 = fn_t2p_rt_css_selectors_ts_previous_8437____5a1389dea2(state, value_107, value_108, True)
            value_110 = fn_t2p_rt_css_selectors_ts_matchAt_8764____467b921540(state, value_103, value_104, value_105, value_106, value_109, True)
            return value_110
        else:
            pass
        value_111 = local_t2p_l100_b145b592de_62
        value_112 = value_111 == "~"
        if value_112:
            value_113 = local_t2p_l96_15cb31a92e_3
            value_114 = local_t2p_l97_710aa6b62f_4
            value_115 = fn_t2p_rt_css_selectors_ts_previous_8437____5a1389dea2(state, value_113, value_114, True)
            local_t2p_l103_c6600a5705_115 = value_115
            while True:
                value_117 = local_t2p_l103_c6600a5705_115
                value_118 = value_117 >= 0.0
                value_119 = value_118
                if not value_119:
                    break
                try:
                    value_120 = local_t2p_l93_bae8f70828_0
                    value_121 = local_t2p_l94_457d2acd90_1
                    value_122 = local_t2p_l101_11840e347f_65
                    value_123 = local_t2p_l96_15cb31a92e_3
                    value_124 = local_t2p_l103_c6600a5705_115
                    value_125 = fn_t2p_rt_css_selectors_ts_matchAt_8764____467b921540(state, value_120, value_121, value_122, value_123, value_124, True)
                    if value_125:
                        return True
                    else:
                        pass
                    value_126 = local_t2p_l96_15cb31a92e_3
                    value_127 = local_t2p_l103_c6600a5705_115
                    value_128 = fn_t2p_rt_css_selectors_ts_previous_8437____5a1389dea2(state, value_126, value_127, True)
                    local_t2p_l103_c6600a5705_115 = value_128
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
        else:
            pass
        value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS combinator requires its original protocol", True)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_selectors_ts_cssMatches_9799__3879410f48 = False
def fn_t2p_rt_css_selectors_ts_cssMatches_9799__3879410f48(state, local_t2p_l104_7e36effbcb_0, local_t2p_l105_94afa48e74_1, local_t2p_l106_ce297db04e_2, local_t2p_l107_4e12ac27c8_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssMatches_9799__3879410f48"
    if not _by_value:
        local_t2p_l104_7e36effbcb_0 = local_t2p_l104_7e36effbcb_0._value if not local_t2p_l104_7e36effbcb_0._state else local_t2p_l104_7e36effbcb_0.get()
        local_t2p_l105_94afa48e74_1 = local_t2p_l105_94afa48e74_1._value if not local_t2p_l105_94afa48e74_1._state else local_t2p_l105_94afa48e74_1.get()
        local_t2p_l106_ce297db04e_2 = local_t2p_l106_ce297db04e_2._value if not local_t2p_l106_ce297db04e_2._state else local_t2p_l106_ce297db04e_2.get()
        local_t2p_l107_4e12ac27c8_3 = local_t2p_l107_4e12ac27c8_3._value if not local_t2p_l107_4e12ac27c8_3._state else local_t2p_l107_4e12ac27c8_3.get()
    global _linked_fn_t2p_rt_css_selectors_ts_cssMatches_9799__3879410f48, unit_0e067794d24b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_selectors_ts_cssMatches_9799__3879410f48:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_selectors_ts_cssMatches_9799__3879410f48 = True
    try:
        value_5 = local_t2p_l106_ce297db04e_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
        value_8 = value_7 != "no-quirks"
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS selector matching requires the admitted document mode", True)
        else:
            pass
        value_10 = local_t2p_l104_7e36effbcb_0
        value_11 = local_t2p_l105_94afa48e74_1
        value_12 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_10, value_11, "type", True)
        value_13 = value_12 != "Selector"
        if value_13:
            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native CSS selector node missing", True)
        else:
            pass
        value_15 = local_t2p_l104_7e36effbcb_0
        value_16 = local_t2p_l104_7e36effbcb_0
        value_17 = local_t2p_l105_94afa48e74_1
        value_18 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_16, value_17, "children", True)
        value_19 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_15, value_18, True)
        local_t2p_l108_d9cd7b3475_19 = value_19
        value_21 = local_t2p_l108_d9cd7b3475_19
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = len(value_22.cells)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = float(value_24)
        value_26 = value_25 != 0.0
        value_27 = value_26
        if value_26:
            value_28 = local_t2p_l104_7e36effbcb_0
            value_29 = local_t2p_l108_d9cd7b3475_19
            value_30 = local_t2p_l108_d9cd7b3475_19
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = len(value_31.cells)
            value_33 = int(value_32) & ((1 << 64) - 1)
            value_34 = float(value_33)
            value_35 = local_t2p_l106_ce297db04e_2
            value_36 = local_t2p_l107_4e12ac27c8_3
            value_37 = fn_t2p_rt_css_selectors_ts_matchAt_8764____467b921540(state, value_28, value_29, value_34, value_35, value_36, True)
            value_27 = value_37
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_1_60f6ad6279 = False
def fn_t2p_rt_css_selectors_ts_cssMatchesList_1_60f6ad6279(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssMatchesList_1_60f6ad6279"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
        local_t2p_l110_ea352cdc7a_1 = local_t2p_l110_ea352cdc7a_1._value if not local_t2p_l110_ea352cdc7a_1._state else local_t2p_l110_ea352cdc7a_1.get()
        local_t2p_l111_90fcc95819_2 = local_t2p_l111_90fcc95819_2._value if not local_t2p_l111_90fcc95819_2._state else local_t2p_l111_90fcc95819_2.get()
        local_t2p_l112_d2555c70f0_3 = local_t2p_l112_d2555c70f0_3._value if not local_t2p_l112_d2555c70f0_3._state else local_t2p_l112_d2555c70f0_3.get()
    global _linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_1_60f6ad6279, unit_0e067794d24b
    if not _linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_1_60f6ad6279:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        _linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_1_60f6ad6279 = True
    try:
        value_5 = local_t2p_l109_9cb708f1bd_0
        value_6 = local_t2p_l109_9cb708f1bd_0
        value_7 = local_t2p_l110_ea352cdc7a_1
        value_8 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_6, value_7, "children", True)
        value_9 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_5, value_8, True)
        local_t2p_l113_2af19f2002_9 = value_9
        local_t2p_l114_c1b047f1d0_10 = 0.0
        while True:
            value_12 = local_t2p_l114_c1b047f1d0_10
            value_13 = local_t2p_l113_2af19f2002_9
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = len(value_14.cells)
            value_16 = int(value_15) & ((1 << 64) - 1)
            value_17 = float(value_16)
            value_18 = value_12 < value_17
            value_19 = value_18
            if not value_19:
                break
            try:
                value_20 = local_t2p_l109_9cb708f1bd_0
                value_21 = local_t2p_l113_2af19f2002_9
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l114_c1b047f1d0_10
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
                value_27 = local_t2p_l111_90fcc95819_2
                value_28 = local_t2p_l112_d2555c70f0_3
                value_29 = fn_t2p_rt_css_selectors_ts_cssMatches_9799__3879410f48(state, value_20, value_26, value_27, value_28, True)
                if value_29:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_30 = local_t2p_l114_c1b047f1d0_10
                value_31 = value_30 + 1.0
                local_t2p_l114_c1b047f1d0_10 = value_31
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_4812aeedf1 = False
def fn_t2p_rt_css_selectors_ts_cssSpecificity_1_4812aeedf1(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, _by_value=False):
    "Generated function: fn_t2p_rt_css_selectors_ts_cssSpecificity_1_4812aeedf1"
    if not _by_value:
        local_t2p_l115_7d3eede67d_0 = local_t2p_l115_7d3eede67d_0._value if not local_t2p_l115_7d3eede67d_0._state else local_t2p_l115_7d3eede67d_0.get()
        local_t2p_l116_1b5eaeac14_1 = local_t2p_l116_1b5eaeac14_1._value if not local_t2p_l116_1b5eaeac14_1._state else local_t2p_l116_1b5eaeac14_1.get()
    global _linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_4812aeedf1, unit_0e067794d24b, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_4812aeedf1:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_4812aeedf1 = True
    try:
        value_3 = Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(0.0, 0.0, 0.0)
        local_t2p_l117_eddef7ff3e_3 = _Cell(value_3)
        value_5 = local_t2p_l117_eddef7ff3e_3
        value_6 = value_5
        local_t2p_l118_0f6ac37989_6 = value_6
        value_8 = local_t2p_l115_7d3eede67d_0
        value_9 = local_t2p_l115_7d3eede67d_0
        value_10 = local_t2p_l116_1b5eaeac14_1
        value_11 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_9, value_10, "children", True)
        value_12 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_8, value_11, True)
        local_t2p_l119_ee62bc8e3f_12 = value_12
        local_t2p_l120_83e9545801_13 = 0.0
        while True:
            value_15 = local_t2p_l120_83e9545801_13
            value_16 = local_t2p_l119_ee62bc8e3f_12
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_15 < value_20
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l119_ee62bc8e3f_12
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = local_t2p_l120_83e9545801_13
                value_26 = value_25
                if math.isnan(value_26):
                    value_26 = 0
                elif math.isinf(value_26):
                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                else:
                    value_26 = int(value_26)
                value_27 = int(value_26) & ((1 << 64) - 1)
                if value_27 < 0 or value_27 >= len(value_24.cells):
                    raise PortableFault(1, None)
                value_28 = value_24.cells[value_27]
                value_28 = value_28._value if not value_28._state else value_28.get()
                local_t2p_l121_e79894b9e9_28 = value_28
                value_30 = local_t2p_l115_7d3eede67d_0
                value_31 = local_t2p_l121_e79894b9e9_28
                value_32 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_30, value_31, "type", True)
                local_t2p_l122_6062ad4e09_32 = value_32
                value_34 = local_t2p_l122_6062ad4e09_32
                value_35 = value_34 == "IdSelector"
                if value_35:
                    value_36 = None
                    try:
                        value_38 = local_t2p_l118_0f6ac37989_6
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38._value if not value_38._state else value_38.get()
                        value_37 = value_39
                    except PortableFault as value_40:
                        value_36 = value_40
                        value_37 = None
                    value_41 = local_t2p_l118_0f6ac37989_6
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41._value if not value_41._state else value_41.get()
                    value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                    value_44 = value_43 + 1.0
                    if value_36 is not None:
                        raise value_36
                    value_37._cell(0).value = value_44
                else:
                    value_45 = local_t2p_l122_6062ad4e09_32
                    value_46 = value_45 == "ClassSelector"
                    value_47 = value_46
                    if not value_46:
                        value_48 = local_t2p_l122_6062ad4e09_32
                        value_49 = value_48 == "AttributeSelector"
                        value_47 = value_49
                    if value_47:
                        value_50 = None
                        try:
                            value_52 = local_t2p_l118_0f6ac37989_6
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52._value if not value_52._state else value_52.get()
                            value_51 = value_53
                        except PortableFault as value_54:
                            value_50 = value_54
                            value_51 = None
                        value_55 = local_t2p_l118_0f6ac37989_6
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55._value if not value_55._state else value_55.get()
                        value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                        value_58 = value_57 + 1.0
                        if value_50 is not None:
                            raise value_50
                        value_51._cell(1).value = value_58
                    else:
                        value_59 = local_t2p_l122_6062ad4e09_32
                        value_60 = value_59 == "TypeSelector"
                        if value_60:
                            value_61 = local_t2p_l115_7d3eede67d_0
                            value_62 = local_t2p_l121_e79894b9e9_28
                            value_63 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_61, value_62, "name", True)
                            value_64 = value_63 != "*"
                            if value_64:
                                value_65 = None
                                try:
                                    value_67 = local_t2p_l118_0f6ac37989_6
                                    if value_67 is None:
                                        raise PortableFault(1, None)
                                    value_68 = value_67._value if not value_67._state else value_67.get()
                                    value_66 = value_68
                                except PortableFault as value_69:
                                    value_65 = value_69
                                    value_66 = None
                                value_70 = local_t2p_l118_0f6ac37989_6
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70._value if not value_70._state else value_70.get()
                                value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                                value_73 = value_72 + 1.0
                                if value_65 is not None:
                                    raise value_65
                                value_66._cell(2).value = value_73
                            else:
                                pass
                        else:
                            value_74 = local_t2p_l122_6062ad4e09_32
                            value_75 = value_74 == "PseudoElementSelector"
                            if value_75:
                                value_76 = None
                                try:
                                    value_78 = local_t2p_l118_0f6ac37989_6
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78._value if not value_78._state else value_78.get()
                                    value_77 = value_79
                                except PortableFault as value_80:
                                    value_76 = value_80
                                    value_77 = None
                                value_81 = local_t2p_l118_0f6ac37989_6
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81._value if not value_81._state else value_81.get()
                                value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
                                value_84 = value_83 + 1.0
                                if value_76 is not None:
                                    raise value_76
                                value_77._cell(2).value = value_84
                            else:
                                value_85 = local_t2p_l122_6062ad4e09_32
                                value_86 = value_85 == "PseudoClassSelector"
                                if value_86:
                                    def value_87():
                                        nonlocal local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, local_t2p_l120_83e9545801_13, local_t2p_l121_e79894b9e9_28, local_t2p_l122_6062ad4e09_32
                                        value_88 = local_t2p_l115_7d3eede67d_0
                                        value_89 = local_t2p_l121_e79894b9e9_28
                                        value_90 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_88, value_89, "name", True)
                                        value_91 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_90, True)
                                        local_t2p_l123_b768544202_91 = value_91
                                        value_93 = local_t2p_l123_b768544202_91
                                        value_94 = value_93 == "where"
                                        if value_94:
                                            raise _Continue()
                                        else:
                                            pass
                                        value_95 = local_t2p_l123_b768544202_91
                                        value_96 = value_95 == "is"
                                        value_97 = value_96
                                        if not value_96:
                                            value_98 = local_t2p_l123_b768544202_91
                                            value_99 = value_98 == "not"
                                            value_97 = value_99
                                        if value_97:
                                            value_100 = local_t2p_l115_7d3eede67d_0
                                            value_101 = local_t2p_l115_7d3eede67d_0
                                            value_102 = local_t2p_l121_e79894b9e9_28
                                            value_103 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_101, value_102, "children", True)
                                            value_104 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_100, value_103, True)
                                            local_t2p_l124_90f030d837_104 = value_104
                                            value_106 = local_t2p_l115_7d3eede67d_0
                                            value_107 = local_t2p_l115_7d3eede67d_0
                                            value_108 = local_t2p_l124_90f030d837_104
                                            if value_108 is None:
                                                raise PortableFault(1, None)
                                            value_109 = value_108._value if not value_108._state else value_108.get()
                                            value_110 = 0.0
                                            if math.isnan(value_110):
                                                value_110 = 0
                                            elif math.isinf(value_110):
                                                value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                                            else:
                                                value_110 = int(value_110)
                                            value_111 = int(value_110) & ((1 << 64) - 1)
                                            if value_111 < 0 or value_111 >= len(value_109.cells):
                                                raise PortableFault(1, None)
                                            value_112 = value_109.cells[value_111]
                                            value_112 = value_112._value if not value_112._state else value_112.get()
                                            value_113 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_107, value_112, "children", True)
                                            value_114 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_106, value_113, True)
                                            local_t2p_l125_dfc203f750_114 = value_114
                                            value_116 = Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(0.0, 0.0, 0.0)
                                            local_t2p_l126_a538c967b7_116 = _Cell(value_116)
                                            value_118 = local_t2p_l126_a538c967b7_116
                                            value_119 = value_118
                                            local_t2p_l127_ca7e0756c7_119 = _Cell(value_119)
                                            local_t2p_l128_3a025aedb1_120 = 0.0
                                            while True:
                                                value_122 = local_t2p_l128_3a025aedb1_120
                                                value_123 = local_t2p_l125_dfc203f750_114
                                                if value_123 is None:
                                                    raise PortableFault(1, None)
                                                value_124 = value_123._value if not value_123._state else value_123.get()
                                                value_125 = len(value_124.cells)
                                                value_126 = int(value_125) & ((1 << 64) - 1)
                                                value_127 = float(value_126)
                                                value_128 = value_122 < value_127
                                                value_129 = value_128
                                                if not value_129:
                                                    break
                                                try:
                                                    value_130 = local_t2p_l115_7d3eede67d_0
                                                    value_131 = local_t2p_l125_dfc203f750_114
                                                    if value_131 is None:
                                                        raise PortableFault(1, None)
                                                    value_132 = value_131._value if not value_131._state else value_131.get()
                                                    value_133 = local_t2p_l128_3a025aedb1_120
                                                    value_134 = value_133
                                                    if math.isnan(value_134):
                                                        value_134 = 0
                                                    elif math.isinf(value_134):
                                                        value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                                                    else:
                                                        value_134 = int(value_134)
                                                    value_135 = int(value_134) & ((1 << 64) - 1)
                                                    if value_135 < 0 or value_135 >= len(value_132.cells):
                                                        raise PortableFault(1, None)
                                                    value_136 = value_132.cells[value_135]
                                                    value_136 = value_136._value if not value_136._state else value_136.get()
                                                    value_137 = fn_t2p_rt_css_selectors_ts_cssSpecificity_1_4812aeedf1(state, value_130, value_136, True)
                                                    local_t2p_l129_56603719a4_137 = value_137
                                                    value_139 = local_t2p_l129_56603719a4_137
                                                    value_140 = local_t2p_l127_ca7e0756c7_119._value if not local_t2p_l127_ca7e0756c7_119._state else local_t2p_l127_ca7e0756c7_119.get()
                                                    value_141 = fn_t2p_rt_css_selectors_ts_cssWeightGreater_9ad37091aa(state, value_139, value_140, True)
                                                    if value_141:
                                                        value_142 = local_t2p_l129_56603719a4_137
                                                        local_t2p_l127_ca7e0756c7_119._value = value_142
                                                        local_t2p_l127_ca7e0756c7_119._state = 0
                                                    else:
                                                        pass
                                                except _Continue:
                                                    pass
                                                except _Break:
                                                    break
                                                try:
                                                    value_143 = local_t2p_l128_3a025aedb1_120
                                                    value_144 = value_143 + 1.0
                                                    local_t2p_l128_3a025aedb1_120 = value_144
                                                except _Continue:
                                                    continue
                                                except _Break:
                                                    break
                                            value_145 = None
                                            try:
                                                value_147 = local_t2p_l118_0f6ac37989_6
                                                if value_147 is None:
                                                    raise PortableFault(1, None)
                                                value_148 = value_147._value if not value_147._state else value_147.get()
                                                value_146 = value_148
                                            except PortableFault as value_149:
                                                value_145 = value_149
                                                value_146 = None
                                            value_150 = local_t2p_l118_0f6ac37989_6
                                            if value_150 is None:
                                                raise PortableFault(1, None)
                                            value_151 = value_150._value if not value_150._state else value_150.get()
                                            value_152 = (value_151._fields[0].get() if value_151._addressed & (1 << 0) else value_151._fields[0])
                                            value_153 = local_t2p_l127_ca7e0756c7_119._value if not local_t2p_l127_ca7e0756c7_119._state else local_t2p_l127_ca7e0756c7_119.get()
                                            if value_153 is None:
                                                raise PortableFault(1, None)
                                            value_154 = value_153._value if not value_153._state else value_153.get()
                                            value_155 = (value_154._fields[0].get() if value_154._addressed & (1 << 0) else value_154._fields[0])
                                            value_156 = value_152 + value_155
                                            if value_145 is not None:
                                                raise value_145
                                            value_146._cell(0).value = value_156
                                            value_157 = None
                                            try:
                                                value_159 = local_t2p_l118_0f6ac37989_6
                                                if value_159 is None:
                                                    raise PortableFault(1, None)
                                                value_160 = value_159._value if not value_159._state else value_159.get()
                                                value_158 = value_160
                                            except PortableFault as value_161:
                                                value_157 = value_161
                                                value_158 = None
                                            value_162 = local_t2p_l118_0f6ac37989_6
                                            if value_162 is None:
                                                raise PortableFault(1, None)
                                            value_163 = value_162._value if not value_162._state else value_162.get()
                                            value_164 = (value_163._fields[1].get() if value_163._addressed & (1 << 1) else value_163._fields[1])
                                            value_165 = local_t2p_l127_ca7e0756c7_119._value if not local_t2p_l127_ca7e0756c7_119._state else local_t2p_l127_ca7e0756c7_119.get()
                                            if value_165 is None:
                                                raise PortableFault(1, None)
                                            value_166 = value_165._value if not value_165._state else value_165.get()
                                            value_167 = (value_166._fields[1].get() if value_166._addressed & (1 << 1) else value_166._fields[1])
                                            value_168 = value_164 + value_167
                                            if value_157 is not None:
                                                raise value_157
                                            value_158._cell(1).value = value_168
                                            value_169 = None
                                            try:
                                                value_171 = local_t2p_l118_0f6ac37989_6
                                                if value_171 is None:
                                                    raise PortableFault(1, None)
                                                value_172 = value_171._value if not value_171._state else value_171.get()
                                                value_170 = value_172
                                            except PortableFault as value_173:
                                                value_169 = value_173
                                                value_170 = None
                                            value_174 = local_t2p_l118_0f6ac37989_6
                                            if value_174 is None:
                                                raise PortableFault(1, None)
                                            value_175 = value_174._value if not value_174._state else value_174.get()
                                            value_176 = (value_175._fields[2].get() if value_175._addressed & (1 << 2) else value_175._fields[2])
                                            value_177 = local_t2p_l127_ca7e0756c7_119._value if not local_t2p_l127_ca7e0756c7_119._state else local_t2p_l127_ca7e0756c7_119.get()
                                            if value_177 is None:
                                                raise PortableFault(1, None)
                                            value_178 = value_177._value if not value_177._state else value_177.get()
                                            value_179 = (value_178._fields[2].get() if value_178._addressed & (1 << 2) else value_178._fields[2])
                                            value_180 = value_176 + value_179
                                            if value_169 is not None:
                                                raise value_169
                                            value_170._cell(2).value = value_180
                                        else:
                                            value_181 = None
                                            try:
                                                value_183 = local_t2p_l118_0f6ac37989_6
                                                if value_183 is None:
                                                    raise PortableFault(1, None)
                                                value_184 = value_183._value if not value_183._state else value_183.get()
                                                value_182 = value_184
                                            except PortableFault as value_185:
                                                value_181 = value_185
                                                value_182 = None
                                            value_186 = local_t2p_l118_0f6ac37989_6
                                            if value_186 is None:
                                                raise PortableFault(1, None)
                                            value_187 = value_186._value if not value_186._state else value_186.get()
                                            value_188 = (value_187._fields[1].get() if value_187._addressed & (1 << 1) else value_187._fields[1])
                                            value_189 = value_188 + 1.0
                                            if value_181 is not None:
                                                raise value_181
                                            value_182._cell(1).value = value_189
                                    value_87()
                                else:
                                    def value_190():
                                        nonlocal local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, local_t2p_l120_83e9545801_13, local_t2p_l121_e79894b9e9_28, local_t2p_l122_6062ad4e09_32
                                        value_191 = local_t2p_l122_6062ad4e09_32
                                        value_192 = value_191 != "Combinator"
                                        if value_192:
                                            value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS specificity syntax requires admission", True)
                                        else:
                                            pass
                                    value_190()
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_194 = local_t2p_l120_83e9545801_13
                value_195 = value_194 + 1.0
                local_t2p_l120_83e9545801_13 = value_195
            except _Continue:
                continue
            except _Break:
                break
        value_196 = local_t2p_l118_0f6ac37989_6
        return value_196
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_selectors_ts_observation_754__c640282e7a(state):
    "Generated function: fn_t2p_rt_css_selectors_ts_observation_754__c640282e7a"
    try:
        value_1 = -(1.0)
        value_2 = -(1.0)
        value_3 = -(1.0)
        value_4 = Type_t2p_rt_css_selectors_ts_CssSelectorObser_57451bbd36(False, value_1, value_2, False, value_3)
        local_t2p_l0_f2d30b3280_4 = _Cell(value_4)
        value_6 = local_t2p_l0_f2d30b3280_4
        value_7 = value_6
        return value_7
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_selectors_ts_reads_3037___ini_8a05180108(state):
    "Generated function: fn_t2p_rt_css_selectors_ts_reads_3037___ini_8a05180108"
    try:
        value_1 = -(1.0)
        value_2 = _Vector([], 0)
        local_t2p_l1_135d58562b_2 = _Cell(value_2)
        value_4 = local_t2p_l1_135d58562b_2
        value_5 = value_4
        value_6 = _Vector([], 0)
        local_t2p_l2_2f5406a576_6 = _Cell(value_6)
        value_8 = local_t2p_l2_2f5406a576_6
        value_9 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_10 = _Cell(value_10)
        value_12 = local_t2p_l3_4724bf89c3_10
        value_13 = value_12
        value_14 = Type_t2p_rt_css_selectors_ts_CssSelectorReads_df7c510418(value_1, value_5, value_9, value_13)
        local_t2p_l4_683efe3e44_14 = _Cell(value_14)
        value_16 = local_t2p_l4_683efe3e44_14
        value_17 = value_16
        return value_17
        return None
    except _Return as returned:
        return returned.value
