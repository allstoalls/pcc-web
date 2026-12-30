# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_animation_css_ts_ElementA_ac11f69e3f(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f616e696d6174696f6e5f6373735f7473_s456c656d656e74416e696d6174696f6e735f353939"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_selected_d7cbbb688b(self):
        return self._cell(1)

    @property
    def _slot_states_923b4b90ea(self):
        return self._cell(2)

class Type_t2p_rt_browser_animation_css_ts_JsCssAni_f7bf0a5967(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f616e696d6174696f6e5f6373735f7473_s4a73437373416e696d6174696f6e735f373032"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_program_1310ca2c89(self):
        return self._cell(1)

    @property
    def _slot_env_b77349bf1f(self):
        return self._cell(2)

    @property
    def _slot_elements_b0b17893a5(self):
        return self._cell(3)

    @property
    def _slot_validate_133c8eb86c(self):
        return self._cell(4)

def fn_t2p_rt_browser_animation_css_ts_element__8c64371d13(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_css_ts_element__8c64371d13"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    try:
        local_t2p_l2_2f5406a576_2 = 0.0
        while True:
            value_4 = local_t2p_l2_2f5406a576_2
            value_5 = local_t2p_l0_f2d30b3280_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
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
                value_14 = local_t2p_l0_f2d30b3280_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l2_2f5406a576_2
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
                value_24 = local_t2p_l1_135d58562b_1
                value_25 = value_23 == value_24
                if value_25:
                    value_26 = local_t2p_l0_f2d30b3280_0
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l2_2f5406a576_2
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
                value_34 = local_t2p_l2_2f5406a576_2
                value_35 = value_34 + 1.0
                local_t2p_l2_2f5406a576_2 = value_35
            except _Continue:
                continue
            except _Break:
                break
        value_36 = local_t2p_l1_135d58562b_1
        value_37 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_37 = _Cell(value_37)
        value_39 = local_t2p_l3_4724bf89c3_37
        value_40 = value_39
        value_41 = _Vector([], 0)
        local_t2p_l4_683efe3e44_41 = _Cell(value_41)
        value_43 = local_t2p_l4_683efe3e44_41
        value_44 = value_43
        value_45 = Type_t2p_rt_browser_animation_css_ts_ElementA_ac11f69e3f(value_36, value_40, value_44)
        local_t2p_l5_b0cb50bf84_45 = _Cell(value_45)
        value_47 = local_t2p_l5_b0cb50bf84_45
        value_48 = value_47
        local_t2p_l6_67104717c4_48 = value_48
        value_50 = local_t2p_l0_f2d30b3280_0
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = local_t2p_l6_67104717c4_48
        value_55 = value_53.capacity
        try:
            value_53.cells.append(_Cell(value_54))
            value_56 = len(value_53.cells)
            value_53.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
            if value_53.capacity != value_55:
                value_53.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_57 = local_t2p_l6_67104717c4_48
        return value_57
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_animation_css_ts_same_109_78b8d80ab1(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_same_109_78b8d80ab1"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
    _leaf_result = None
    value_3 = local_t2p_l7_cf2c831fd4_0
    if value_3 is None:
        raise PortableFault(1, None)
    value_4 = value_3._value if not value_3._state else value_3.get()
    value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
    value_6 = local_t2p_l8_73d7c64049_1
    if value_6 is None:
        raise PortableFault(1, None)
    value_7 = value_6._value if not value_6._state else value_6.get()
    value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
    value_9 = value_5 == value_8
    value_10 = value_9
    if value_9:
        value_11 = local_t2p_l7_cf2c831fd4_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        value_14 = local_t2p_l8_73d7c64049_1
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
        value_17 = value_13 == value_16
        value_10 = value_17
    value_18 = value_10
    if value_10:
        value_19 = local_t2p_l7_cf2c831fd4_0
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
        value_22 = local_t2p_l8_73d7c64049_1
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
        value_25 = value_21 == value_24
        value_18 = value_25
    value_26 = value_18
    if value_18:
        value_27 = local_t2p_l7_cf2c831fd4_0
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = (value_28._fields[3].get() if value_28._addressed & (1 << 3) else value_28._fields[3])
        value_30 = local_t2p_l8_73d7c64049_1
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
        value_33 = value_29 == value_32
        value_26 = value_33
    value_34 = value_26
    if value_26:
        value_35 = local_t2p_l7_cf2c831fd4_0
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
        value_38 = local_t2p_l8_73d7c64049_1
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = (value_39._fields[4].get() if value_39._addressed & (1 << 4) else value_39._fields[4])
        value_41 = value_37 == value_40
        value_34 = value_41
    value_42 = value_34
    if value_34:
        value_43 = local_t2p_l7_cf2c831fd4_0
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = (value_44._fields[5].get() if value_44._addressed & (1 << 5) else value_44._fields[5])
        value_46 = local_t2p_l8_73d7c64049_1
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[5].get() if value_47._addressed & (1 << 5) else value_47._fields[5])
        value_49 = value_45 == value_48
        value_42 = value_49
    value_50 = value_42
    if value_42:
        value_51 = local_t2p_l7_cf2c831fd4_0
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = (value_52._fields[6].get() if value_52._addressed & (1 << 6) else value_52._fields[6])
        value_54 = local_t2p_l8_73d7c64049_1
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = (value_55._fields[6].get() if value_55._addressed & (1 << 6) else value_55._fields[6])
        value_57 = value_53 == value_56
        value_50 = value_57
    value_58 = value_50
    if value_50:
        value_59 = local_t2p_l7_cf2c831fd4_0
        if value_59 is None:
            raise PortableFault(1, None)
        value_60 = value_59._value if not value_59._state else value_59.get()
        value_61 = (value_60._fields[7].get() if value_60._addressed & (1 << 7) else value_60._fields[7])
        value_62 = local_t2p_l8_73d7c64049_1
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = (value_63._fields[7].get() if value_63._addressed & (1 << 7) else value_63._fields[7])
        value_65 = value_61 == value_64
        value_58 = value_65
    _leaf_result = value_58
    return _leaf_result

_linked_fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89 = False
def fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89(state, local_t2p_l9_48b1474cb7_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
    global _linked_fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89, unit_1724ceb56ad6
    if not _linked_fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        _linked_fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89 = True
    try:
        value_2 = local_t2p_l9_48b1474cb7_0
        value_3 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925(state, value_2, True)
        value_4 = None
        try:
            value_6 = local_t2p_l9_48b1474cb7_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_5 = value_7
        except PortableFault as value_8:
            value_4 = value_8
            value_5 = None
        if value_4 is not None:
            raise value_4
        value_5._cell(6).value = True
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2 = False
def fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
    global _linked_fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2, unit_1724ceb56ad6, unit_978244ecfe9e, unit_d5a03790730a
    if not _linked_fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import css_animation_style_5de016674b as unit_d5a03790730a
        _linked_fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2 = True
    try:
        value_3 = local_t2p_l10_bfb1783f2d_0
        value_4 = local_t2p_l11_3de17e38ad_1
        value_5 = fn_t2p_rt_browser_animation_css_ts_element__8c64371d13(state, value_3, value_4, True)
        local_t2p_l12_ce5cecb714_5 = value_5
        value_7 = local_t2p_l10_bfb1783f2d_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = local_t2p_l10_bfb1783f2d_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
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
        value_19 = local_t2p_l11_3de17e38ad_1
        value_20 = local_t2p_l10_bfb1783f2d_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[2].get() if value_21._addressed & (1 << 2) else value_21._fields[2])
        value_23 = unit_d5a03790730a.fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9(state, value_9, value_18, value_19, value_22, True)
        local_t2p_l13_7c5e0b83ce_23 = value_23
        value_25 = local_t2p_l13_7c5e0b83ce_23
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = len(value_26.cells)
        value_28 = int(value_27) & ((1 << 64) - 1)
        value_29 = float(value_28)
        value_30 = local_t2p_l12_ce5cecb714_5
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = len(value_33.cells)
        value_35 = int(value_34) & ((1 << 64) - 1)
        value_36 = float(value_35)
        value_37 = value_29 == value_36
        local_t2p_l14_1e0578a88a_37 = value_37
        value_39 = local_t2p_l14_1e0578a88a_37
        if value_39:
            local_t2p_l15_c11a0aeb31_39 = 0.0
            while True:
                value_41 = local_t2p_l15_c11a0aeb31_39
                value_42 = local_t2p_l13_7c5e0b83ce_23
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = len(value_43.cells)
                value_45 = int(value_44) & ((1 << 64) - 1)
                value_46 = float(value_45)
                value_47 = value_41 < value_46
                value_48 = value_47
                if not value_48:
                    break
                try:
                    value_49 = local_t2p_l13_7c5e0b83ce_23
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = local_t2p_l15_c11a0aeb31_39
                    value_52 = value_51
                    if math.isnan(value_52):
                        value_52 = 0
                    elif math.isinf(value_52):
                        value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                    else:
                        value_52 = int(value_52)
                    value_53 = int(value_52) & ((1 << 64) - 1)
                    if value_53 < 0 or value_53 >= len(value_50.cells):
                        raise PortableFault(1, None)
                    value_54 = value_50.cells[value_53]
                    value_54 = value_54._value if not value_54._state else value_54.get()
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54._value if not value_54._state else value_54.get()
                    value_56 = (value_55._fields[2].get() if value_55._addressed & (1 << 2) else value_55._fields[2])
                    value_57 = local_t2p_l12_ce5cecb714_5
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59._value if not value_59._state else value_59.get()
                    value_61 = local_t2p_l15_c11a0aeb31_39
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
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64._value if not value_64._state else value_64.get()
                    value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                    value_67 = value_56 != value_66
                    value_68 = value_67
                    if not value_67:
                        value_69 = local_t2p_l13_7c5e0b83ce_23
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69._value if not value_69._state else value_69.get()
                        value_71 = local_t2p_l15_c11a0aeb31_39
                        value_72 = value_71
                        if math.isnan(value_72):
                            value_72 = 0
                        elif math.isinf(value_72):
                            value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                        else:
                            value_72 = int(value_72)
                        value_73 = int(value_72) & ((1 << 64) - 1)
                        if value_73 < 0 or value_73 >= len(value_70.cells):
                            raise PortableFault(1, None)
                        value_74 = value_70.cells[value_73]
                        value_74 = value_74._value if not value_74._state else value_74.get()
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74._value if not value_74._state else value_74.get()
                        value_76 = (value_75._fields[1].get() if value_75._addressed & (1 << 1) else value_75._fields[1])
                        value_77 = local_t2p_l12_ce5cecb714_5
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77._value if not value_77._state else value_77.get()
                        value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_80 = value_79._value if not value_79._state else value_79.get()
                        value_81 = local_t2p_l15_c11a0aeb31_39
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
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84._value if not value_84._state else value_84.get()
                        value_86 = (value_85._fields[1].get() if value_85._addressed & (1 << 1) else value_85._fields[1])
                        value_87 = value_76 != value_86
                        value_68 = value_87
                    value_88 = value_68
                    if not value_68:
                        value_89 = local_t2p_l13_7c5e0b83ce_23
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89._value if not value_89._state else value_89.get()
                        value_91 = local_t2p_l15_c11a0aeb31_39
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
                        value_94 = value_90.cells[value_93]
                        value_94 = value_94._value if not value_94._state else value_94.get()
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_95 = value_94._value if not value_94._state else value_94.get()
                        value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
                        value_97 = local_t2p_l12_ce5cecb714_5
                        if value_97 is None:
                            raise PortableFault(1, None)
                        value_98 = value_97._value if not value_97._state else value_97.get()
                        value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
                        if value_99 is None:
                            raise PortableFault(1, None)
                        value_100 = value_99._value if not value_99._state else value_99.get()
                        value_101 = local_t2p_l15_c11a0aeb31_39
                        value_102 = value_101
                        if math.isnan(value_102):
                            value_102 = 0
                        elif math.isinf(value_102):
                            value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                        else:
                            value_102 = int(value_102)
                        value_103 = int(value_102) & ((1 << 64) - 1)
                        if value_103 < 0 or value_103 >= len(value_100.cells):
                            raise PortableFault(1, None)
                        value_104 = value_100.cells[value_103]
                        value_104 = value_104._value if not value_104._state else value_104.get()
                        if value_104 is None:
                            raise PortableFault(1, None)
                        value_105 = value_104._value if not value_104._state else value_104.get()
                        value_106 = (value_105._fields[0].get() if value_105._addressed & (1 << 0) else value_105._fields[0])
                        value_107 = fn_t2p_rt_browser_animation_css_ts_same_109_78b8d80ab1(state, value_96, value_106, True)
                        value_108 = not (value_107)
                        value_88 = value_108
                    if value_88:
                        local_t2p_l14_1e0578a88a_37 = False
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_109 = local_t2p_l15_c11a0aeb31_39
                    value_110 = value_109 + 1.0
                    local_t2p_l15_c11a0aeb31_39 = value_110
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_111 = local_t2p_l14_1e0578a88a_37
        if value_111:
            return None
        else:
            pass
        value_112 = _Vector([], 0)
        local_t2p_l16_0ee134e0ea_112 = _Cell(value_112)
        value_114 = local_t2p_l16_0ee134e0ea_112
        value_115 = value_114
        local_t2p_l17_abcbcd630c_115 = value_115
        value_117 = _Vector([], 0)
        local_t2p_l18_8601e4b9fd_117 = _Cell(value_117)
        value_119 = local_t2p_l18_8601e4b9fd_117
        value_120 = value_119
        local_t2p_l19_4c1a73dcb3_120 = value_120
        local_t2p_l20_414de710bd_121 = 0.0
        while True:
            value_123 = local_t2p_l20_414de710bd_121
            value_124 = local_t2p_l12_ce5cecb714_5
            if value_124 is None:
                raise PortableFault(1, None)
            value_125 = value_124._value if not value_124._state else value_124.get()
            value_126 = (value_125._fields[2].get() if value_125._addressed & (1 << 2) else value_125._fields[2])
            if value_126 is None:
                raise PortableFault(1, None)
            value_127 = value_126._value if not value_126._state else value_126.get()
            value_128 = len(value_127.cells)
            value_129 = int(value_128) & ((1 << 64) - 1)
            value_130 = float(value_129)
            value_131 = value_123 < value_130
            value_132 = value_131
            if not value_132:
                break
            try:
                value_133 = local_t2p_l19_4c1a73dcb3_120
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133._value if not value_133._state else value_133.get()
                value_135 = value_134.capacity
                try:
                    value_134.cells.append(_Cell(False))
                    value_136 = len(value_134.cells)
                    value_134.capacity = value_135 if value_136 <= value_135 else max(value_136, max(1, value_135 * 2))
                    if value_134.capacity != value_135:
                        value_134.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_137 = local_t2p_l20_414de710bd_121
                value_138 = value_137 + 1.0
                local_t2p_l20_414de710bd_121 = value_138
            except _Continue:
                continue
            except _Break:
                break
        value_139 = local_t2p_l13_7c5e0b83ce_23
        if value_139 is None:
            raise PortableFault(1, None)
        value_140 = value_139._value if not value_139._state else value_139.get()
        value_141 = len(value_140.cells)
        value_142 = int(value_141) & ((1 << 64) - 1)
        value_143 = float(value_142)
        value_144 = value_143 - 1.0
        local_t2p_l21_5df930dc86_144 = value_144
        while True:
            value_146 = local_t2p_l21_5df930dc86_144
            value_147 = value_146 >= 0.0
            value_148 = value_147
            if not value_148:
                break
            try:
                value_149 = local_t2p_l13_7c5e0b83ce_23
                if value_149 is None:
                    raise PortableFault(1, None)
                value_150 = value_149._value if not value_149._state else value_149.get()
                value_151 = local_t2p_l21_5df930dc86_144
                value_152 = value_151
                if math.isnan(value_152):
                    value_152 = 0
                elif math.isinf(value_152):
                    value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                else:
                    value_152 = int(value_152)
                value_153 = int(value_152) & ((1 << 64) - 1)
                if value_153 < 0 or value_153 >= len(value_150.cells):
                    raise PortableFault(1, None)
                value_154 = value_150.cells[value_153]
                value_154 = value_154._value if not value_154._state else value_154.get()
                local_t2p_l22_ac72df1520_154 = value_154
                value_156 = -(1.0)
                local_t2p_l23_70c7383ef8_156 = value_156
                value_158 = local_t2p_l12_ce5cecb714_5
                if value_158 is None:
                    raise PortableFault(1, None)
                value_159 = value_158._value if not value_158._state else value_158.get()
                value_160 = (value_159._fields[2].get() if value_159._addressed & (1 << 2) else value_159._fields[2])
                if value_160 is None:
                    raise PortableFault(1, None)
                value_161 = value_160._value if not value_160._state else value_160.get()
                value_162 = len(value_161.cells)
                value_163 = int(value_162) & ((1 << 64) - 1)
                value_164 = float(value_163)
                value_165 = value_164 - 1.0
                local_t2p_l24_80c640f929_165 = value_165
                while True:
                    value_167 = local_t2p_l24_80c640f929_165
                    value_168 = value_167 >= 0.0
                    value_169 = value_168
                    if not value_169:
                        break
                    try:
                        value_170 = local_t2p_l19_4c1a73dcb3_120
                        if value_170 is None:
                            raise PortableFault(1, None)
                        value_171 = value_170._value if not value_170._state else value_170.get()
                        value_172 = local_t2p_l24_80c640f929_165
                        value_173 = value_172
                        if math.isnan(value_173):
                            value_173 = 0
                        elif math.isinf(value_173):
                            value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                        else:
                            value_173 = int(value_173)
                        value_174 = int(value_173) & ((1 << 64) - 1)
                        if value_174 < 0 or value_174 >= len(value_171.cells):
                            raise PortableFault(1, None)
                        value_175 = value_171.cells[value_174]
                        value_175 = value_175._value if not value_175._state else value_175.get()
                        value_176 = not (value_175)
                        value_177 = value_176
                        if value_176:
                            value_178 = local_t2p_l12_ce5cecb714_5
                            if value_178 is None:
                                raise PortableFault(1, None)
                            value_179 = value_178._value if not value_178._state else value_178.get()
                            value_180 = (value_179._fields[2].get() if value_179._addressed & (1 << 2) else value_179._fields[2])
                            if value_180 is None:
                                raise PortableFault(1, None)
                            value_181 = value_180._value if not value_180._state else value_180.get()
                            value_182 = local_t2p_l24_80c640f929_165
                            value_183 = value_182
                            if math.isnan(value_183):
                                value_183 = 0
                            elif math.isinf(value_183):
                                value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                            else:
                                value_183 = int(value_183)
                            value_184 = int(value_183) & ((1 << 64) - 1)
                            if value_184 < 0 or value_184 >= len(value_181.cells):
                                raise PortableFault(1, None)
                            value_185 = value_181.cells[value_184]
                            value_185 = value_185._value if not value_185._state else value_185.get()
                            if value_185 is None:
                                raise PortableFault(1, None)
                            value_186 = value_185._value if not value_185._state else value_185.get()
                            value_187 = (value_186._fields[6].get() if value_186._addressed & (1 << 6) else value_186._fields[6])
                            value_188 = not (value_187)
                            value_177 = value_188
                        value_189 = value_177
                        if value_177:
                            value_190 = local_t2p_l12_ce5cecb714_5
                            if value_190 is None:
                                raise PortableFault(1, None)
                            value_191 = value_190._value if not value_190._state else value_190.get()
                            value_192 = (value_191._fields[2].get() if value_191._addressed & (1 << 2) else value_191._fields[2])
                            if value_192 is None:
                                raise PortableFault(1, None)
                            value_193 = value_192._value if not value_192._state else value_192.get()
                            value_194 = local_t2p_l24_80c640f929_165
                            value_195 = value_194
                            if math.isnan(value_195):
                                value_195 = 0
                            elif math.isinf(value_195):
                                value_195 = ((1 << 64) - 1) if value_195 > 0 else 0
                            else:
                                value_195 = int(value_195)
                            value_196 = int(value_195) & ((1 << 64) - 1)
                            if value_196 < 0 or value_196 >= len(value_193.cells):
                                raise PortableFault(1, None)
                            value_197 = value_193.cells[value_196]
                            value_197 = value_197._value if not value_197._state else value_197.get()
                            if value_197 is None:
                                raise PortableFault(1, None)
                            value_198 = value_197._value if not value_197._state else value_197.get()
                            value_199 = (value_198._fields[4].get() if value_198._addressed & (1 << 4) else value_198._fields[4])
                            if value_199 is None:
                                raise PortableFault(1, None)
                            value_200 = value_199._value if not value_199._state else value_199.get()
                            value_201 = (value_200._fields[0].get() if value_200._addressed & (1 << 0) else value_200._fields[0])
                            value_202 = local_t2p_l22_ac72df1520_154
                            if value_202 is None:
                                raise PortableFault(1, None)
                            value_203 = value_202._value if not value_202._state else value_202.get()
                            value_204 = (value_203._fields[0].get() if value_203._addressed & (1 << 0) else value_203._fields[0])
                            if value_204 is None:
                                raise PortableFault(1, None)
                            value_205 = value_204._value if not value_204._state else value_204.get()
                            value_206 = (value_205._fields[0].get() if value_205._addressed & (1 << 0) else value_205._fields[0])
                            value_207 = value_201 == value_206
                            value_189 = value_207
                        if value_189:
                            value_208 = local_t2p_l24_80c640f929_165
                            local_t2p_l23_70c7383ef8_156 = value_208
                            raise _Break()
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_209 = local_t2p_l24_80c640f929_165
                        value_210 = value_209 - 1.0
                        local_t2p_l24_80c640f929_165 = value_210
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_211 = local_t2p_l23_70c7383ef8_156
                value_212 = value_211 < 0.0
                if value_212:
                    value_213 = local_t2p_l17_abcbcd630c_115
                    if value_213 is None:
                        raise PortableFault(1, None)
                    value_214 = value_213._value if not value_213._state else value_213.get()
                    value_215 = local_t2p_l10_bfb1783f2d_0
                    if value_215 is None:
                        raise PortableFault(1, None)
                    value_216 = value_215._value if not value_215._state else value_215.get()
                    value_217 = (value_216._fields[0].get() if value_216._addressed & (1 << 0) else value_216._fields[0])
                    value_218 = local_t2p_l11_3de17e38ad_1
                    value_219 = local_t2p_l22_ac72df1520_154
                    if value_219 is None:
                        raise PortableFault(1, None)
                    value_220 = value_219._value if not value_219._state else value_219.get()
                    value_221 = (value_220._fields[0].get() if value_220._addressed & (1 << 0) else value_220._fields[0])
                    value_222 = local_t2p_l22_ac72df1520_154
                    if value_222 is None:
                        raise PortableFault(1, None)
                    value_223 = value_222._value if not value_222._state else value_222.get()
                    value_224 = (value_223._fields[2].get() if value_223._addressed & (1 << 2) else value_223._fields[2])
                    value_225 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31(state, value_217, value_218, value_221, True, value_224, True)
                    value_226 = value_214.capacity
                    try:
                        value_214.cells.append(_Cell(value_225))
                        value_227 = len(value_214.cells)
                        value_214.capacity = value_226 if value_227 <= value_226 else max(value_227, max(1, value_226 * 2))
                        if value_214.capacity != value_226:
                            value_214.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_228 = local_t2p_l12_ce5cecb714_5
                    if value_228 is None:
                        raise PortableFault(1, None)
                    value_229 = value_228._value if not value_228._state else value_228.get()
                    value_230 = (value_229._fields[2].get() if value_229._addressed & (1 << 2) else value_229._fields[2])
                    if value_230 is None:
                        raise PortableFault(1, None)
                    value_231 = value_230._value if not value_230._state else value_230.get()
                    value_232 = local_t2p_l23_70c7383ef8_156
                    value_233 = value_232
                    if math.isnan(value_233):
                        value_233 = 0
                    elif math.isinf(value_233):
                        value_233 = ((1 << 64) - 1) if value_233 > 0 else 0
                    else:
                        value_233 = int(value_233)
                    value_234 = int(value_233) & ((1 << 64) - 1)
                    if value_234 < 0 or value_234 >= len(value_231.cells):
                        raise PortableFault(1, None)
                    value_235 = value_231.cells[value_234]
                    value_235 = value_235._value if not value_235._state else value_235.get()
                    local_t2p_l25_e68f9c066f_235 = value_235
                    value_237 = None
                    try:
                        value_239 = local_t2p_l19_4c1a73dcb3_120
                        if value_239 is None:
                            raise PortableFault(1, None)
                        value_240 = value_239._value if not value_239._state else value_239.get()
                        value_238 = value_240
                    except PortableFault as value_241:
                        value_237 = value_241
                        value_238 = None
                    value_242 = local_t2p_l23_70c7383ef8_156
                    value_243 = value_242
                    if math.isnan(value_243):
                        value_243 = 0
                    elif math.isinf(value_243):
                        value_243 = ((1 << 64) - 1) if value_243 > 0 else 0
                    else:
                        value_243 = int(value_243)
                    value_244 = int(value_243) & ((1 << 64) - 1)
                    if value_237 is not None:
                        raise value_237
                    if value_244 < 0 or value_244 >= len(value_238.cells):
                        raise PortableFault(1, None)
                    value_238.cells[value_244].value = True
                    value_245 = local_t2p_l25_e68f9c066f_235
                    if value_245 is None:
                        raise PortableFault(1, None)
                    value_246 = value_245._value if not value_245._state else value_245.get()
                    value_247 = (value_246._fields[4].get() if value_246._addressed & (1 << 4) else value_246._fields[4])
                    if value_247 is None:
                        raise PortableFault(1, None)
                    value_248 = value_247._value if not value_247._state else value_247.get()
                    value_249 = (value_248._fields[7].get() if value_248._addressed & (1 << 7) else value_248._fields[7])
                    value_250 = local_t2p_l22_ac72df1520_154
                    if value_250 is None:
                        raise PortableFault(1, None)
                    value_251 = value_250._value if not value_250._state else value_250.get()
                    value_252 = (value_251._fields[0].get() if value_251._addressed & (1 << 0) else value_251._fields[0])
                    if value_252 is None:
                        raise PortableFault(1, None)
                    value_253 = value_252._value if not value_252._state else value_252.get()
                    value_254 = (value_253._fields[7].get() if value_253._addressed & (1 << 7) else value_253._fields[7])
                    value_255 = value_249 != value_254
                    if value_255:
                        value_256 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS play-state changes require their rendering task protocol", True)
                    else:
                        pass
                    value_257 = local_t2p_l22_ac72df1520_154
                    if value_257 is None:
                        raise PortableFault(1, None)
                    value_258 = value_257._value if not value_257._state else value_257.get()
                    value_259 = (value_258._fields[0].get() if value_258._addressed & (1 << 0) else value_258._fields[0])
                    value_260 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e(state, value_259, True)
                    value_261 = None
                    try:
                        value_263 = local_t2p_l25_e68f9c066f_235
                        if value_263 is None:
                            raise PortableFault(1, None)
                        value_264 = value_263._value if not value_263._state else value_263.get()
                        value_262 = value_264
                    except PortableFault as value_265:
                        value_261 = value_265
                        value_262 = None
                    value_266 = local_t2p_l22_ac72df1520_154
                    if value_266 is None:
                        raise PortableFault(1, None)
                    value_267 = value_266._value if not value_266._state else value_266.get()
                    value_268 = (value_267._fields[0].get() if value_267._addressed & (1 << 0) else value_267._fields[0])
                    if value_261 is not None:
                        raise value_261
                    value_262._cell(4).value = value_268
                    value_269 = None
                    try:
                        value_271 = local_t2p_l25_e68f9c066f_235
                        if value_271 is None:
                            raise PortableFault(1, None)
                        value_272 = value_271._value if not value_271._state else value_271.get()
                        value_270 = value_272
                    except PortableFault as value_273:
                        value_269 = value_273
                        value_270 = None
                    value_274 = local_t2p_l22_ac72df1520_154
                    if value_274 is None:
                        raise PortableFault(1, None)
                    value_275 = value_274._value if not value_274._state else value_274.get()
                    value_276 = (value_275._fields[2].get() if value_275._addressed & (1 << 2) else value_275._fields[2])
                    if value_269 is not None:
                        raise value_269
                    value_270._cell(17).value = value_276
                    value_277 = local_t2p_l17_abcbcd630c_115
                    if value_277 is None:
                        raise PortableFault(1, None)
                    value_278 = value_277._value if not value_277._state else value_277.get()
                    value_279 = local_t2p_l25_e68f9c066f_235
                    value_280 = value_278.capacity
                    try:
                        value_278.cells.append(_Cell(value_279))
                        value_281 = len(value_278.cells)
                        value_278.capacity = value_280 if value_281 <= value_280 else max(value_281, max(1, value_280 * 2))
                        if value_278.capacity != value_280:
                            value_278.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_282 = local_t2p_l21_5df930dc86_144
                value_283 = value_282 - 1.0
                local_t2p_l21_5df930dc86_144 = value_283
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l26_3953cfda15_283 = 0.0
        while True:
            value_285 = local_t2p_l26_3953cfda15_283
            value_286 = local_t2p_l12_ce5cecb714_5
            if value_286 is None:
                raise PortableFault(1, None)
            value_287 = value_286._value if not value_286._state else value_286.get()
            value_288 = (value_287._fields[2].get() if value_287._addressed & (1 << 2) else value_287._fields[2])
            if value_288 is None:
                raise PortableFault(1, None)
            value_289 = value_288._value if not value_288._state else value_288.get()
            value_290 = len(value_289.cells)
            value_291 = int(value_290) & ((1 << 64) - 1)
            value_292 = float(value_291)
            value_293 = value_285 < value_292
            value_294 = value_293
            if not value_294:
                break
            try:
                value_295 = local_t2p_l19_4c1a73dcb3_120
                if value_295 is None:
                    raise PortableFault(1, None)
                value_296 = value_295._value if not value_295._state else value_295.get()
                value_297 = local_t2p_l26_3953cfda15_283
                value_298 = value_297
                if math.isnan(value_298):
                    value_298 = 0
                elif math.isinf(value_298):
                    value_298 = ((1 << 64) - 1) if value_298 > 0 else 0
                else:
                    value_298 = int(value_298)
                value_299 = int(value_298) & ((1 << 64) - 1)
                if value_299 < 0 or value_299 >= len(value_296.cells):
                    raise PortableFault(1, None)
                value_300 = value_296.cells[value_299]
                value_300 = value_300._value if not value_300._state else value_300.get()
                value_301 = not (value_300)
                if value_301:
                    value_302 = local_t2p_l12_ce5cecb714_5
                    if value_302 is None:
                        raise PortableFault(1, None)
                    value_303 = value_302._value if not value_302._state else value_302.get()
                    value_304 = (value_303._fields[2].get() if value_303._addressed & (1 << 2) else value_303._fields[2])
                    if value_304 is None:
                        raise PortableFault(1, None)
                    value_305 = value_304._value if not value_304._state else value_304.get()
                    value_306 = local_t2p_l26_3953cfda15_283
                    value_307 = value_306
                    if math.isnan(value_307):
                        value_307 = 0
                    elif math.isinf(value_307):
                        value_307 = ((1 << 64) - 1) if value_307 > 0 else 0
                    else:
                        value_307 = int(value_307)
                    value_308 = int(value_307) & ((1 << 64) - 1)
                    if value_308 < 0 or value_308 >= len(value_305.cells):
                        raise PortableFault(1, None)
                    value_309 = value_305.cells[value_308]
                    value_309 = value_309._value if not value_309._state else value_309.get()
                    value_310 = fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89(state, value_309, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_311 = local_t2p_l26_3953cfda15_283
                value_312 = value_311 + 1.0
                local_t2p_l26_3953cfda15_283 = value_312
            except _Continue:
                continue
            except _Break:
                break
        value_313 = _Vector([], 0)
        local_t2p_l27_bbe1d21ecf_313 = _Cell(value_313)
        value_315 = local_t2p_l27_bbe1d21ecf_313
        value_316 = value_315
        local_t2p_l28_fa5f01525c_316 = value_316
        value_318 = local_t2p_l17_abcbcd630c_115
        if value_318 is None:
            raise PortableFault(1, None)
        value_319 = value_318._value if not value_318._state else value_318.get()
        value_320 = len(value_319.cells)
        value_321 = int(value_320) & ((1 << 64) - 1)
        value_322 = float(value_321)
        value_323 = value_322 - 1.0
        local_t2p_l29_4c5d1997b2_323 = value_323
        while True:
            value_325 = local_t2p_l29_4c5d1997b2_323
            value_326 = value_325 >= 0.0
            value_327 = value_326
            if not value_327:
                break
            try:
                value_328 = local_t2p_l28_fa5f01525c_316
                if value_328 is None:
                    raise PortableFault(1, None)
                value_329 = value_328._value if not value_328._state else value_328.get()
                value_330 = local_t2p_l17_abcbcd630c_115
                if value_330 is None:
                    raise PortableFault(1, None)
                value_331 = value_330._value if not value_330._state else value_330.get()
                value_332 = local_t2p_l29_4c5d1997b2_323
                value_333 = value_332
                if math.isnan(value_333):
                    value_333 = 0
                elif math.isinf(value_333):
                    value_333 = ((1 << 64) - 1) if value_333 > 0 else 0
                else:
                    value_333 = int(value_333)
                value_334 = int(value_333) & ((1 << 64) - 1)
                if value_334 < 0 or value_334 >= len(value_331.cells):
                    raise PortableFault(1, None)
                value_335 = value_331.cells[value_334]
                value_335 = value_335._value if not value_335._state else value_335.get()
                value_336 = value_329.capacity
                try:
                    value_329.cells.append(_Cell(value_335))
                    value_337 = len(value_329.cells)
                    value_329.capacity = value_336 if value_337 <= value_336 else max(value_337, max(1, value_336 * 2))
                    if value_329.capacity != value_336:
                        value_329.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_338 = local_t2p_l29_4c5d1997b2_323
                value_339 = value_338 - 1.0
                local_t2p_l29_4c5d1997b2_323 = value_339
            except _Continue:
                continue
            except _Break:
                break
        value_340 = None
        try:
            value_342 = local_t2p_l12_ce5cecb714_5
            if value_342 is None:
                raise PortableFault(1, None)
            value_343 = value_342._value if not value_342._state else value_342.get()
            value_341 = value_343
        except PortableFault as value_344:
            value_340 = value_344
            value_341 = None
        value_345 = local_t2p_l13_7c5e0b83ce_23
        if value_340 is not None:
            raise value_340
        value_341._cell(1).value = value_345
        value_346 = None
        try:
            value_348 = local_t2p_l12_ce5cecb714_5
            if value_348 is None:
                raise PortableFault(1, None)
            value_349 = value_348._value if not value_348._state else value_348.get()
            value_347 = value_349
        except PortableFault as value_350:
            value_346 = value_350
            value_347 = None
        value_351 = local_t2p_l28_fa5f01525c_316
        if value_346 is not None:
            raise value_346
        value_347._cell(2).value = value_351
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19 = False
def fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2, local_t2p_l33_2273933e52_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
        local_t2p_l32_adacdc6612_2 = local_t2p_l32_adacdc6612_2._value if not local_t2p_l32_adacdc6612_2._state else local_t2p_l32_adacdc6612_2.get()
        local_t2p_l33_2273933e52_3 = local_t2p_l33_2273933e52_3._value if not local_t2p_l33_2273933e52_3._state else local_t2p_l33_2273933e52_3.get()
    global _linked_fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19 = True
    try:
        value_5 = local_t2p_l30_f4b3324412_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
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
        value_14 = local_t2p_l31_c45a39a612_1
        value_15 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_13, value_14, True)
        local_t2p_l34_ff37ecc8ca_15 = value_15
        value_17 = local_t2p_l34_ff37ecc8ca_15
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
        value_20 = value_19 != ""
        if value_20:
            value_21 = local_t2p_l33_2273933e52_3
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = local_t2p_l31_c45a39a612_1
            value_24 = value_22.capacity
            try:
                value_22.cells.append(_Cell(value_23))
                value_25 = len(value_22.cells)
                value_22.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                if value_22.capacity != value_24:
                    value_22.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_26 = local_t2p_l32_adacdc6612_2
        if value_26:
            local_t2p_l35_b2aa569bbd_26 = 0.0
            while True:
                value_28 = local_t2p_l35_b2aa569bbd_26
                value_29 = local_t2p_l34_ff37ecc8ca_15
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_28 < value_35
                value_37 = value_36
                if not value_37:
                    break
                try:
                    value_38 = local_t2p_l30_f4b3324412_0
                    value_39 = local_t2p_l34_ff37ecc8ca_15
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = (value_40._fields[6].get() if value_40._addressed & (1 << 6) else value_40._fields[6])
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41._value if not value_41._state else value_41.get()
                    value_43 = local_t2p_l35_b2aa569bbd_26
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
                    value_47 = local_t2p_l33_2273933e52_3
                    value_48 = fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19(state, value_38, value_46, True, value_47, True)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_49 = local_t2p_l35_b2aa569bbd_26
                    value_50 = value_49 + 1.0
                    local_t2p_l35_b2aa569bbd_26 = value_50
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb = False
def fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
        local_t2p_l38_1ba6fabe56_2 = local_t2p_l38_1ba6fabe56_2._value if not local_t2p_l38_1ba6fabe56_2._state else local_t2p_l38_1ba6fabe56_2.get()
        local_t2p_l39_f5e4bdac94_3 = local_t2p_l39_f5e4bdac94_3._value if not local_t2p_l39_f5e4bdac94_3._state else local_t2p_l39_f5e4bdac94_3.get()
    global _linked_fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb, unit_79b938eedb28
    if not _linked_fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb:
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        _linked_fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb = True
    try:
        value_5 = local_t2p_l36_817f2a98e4_0
        value_6 = local_t2p_l37_91a9f6584d_1
        value_7 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssProgram_7710____0ca14f2e06(state, value_6, True)
        value_8 = local_t2p_l38_1ba6fabe56_2
        value_9 = _Vector([], 0)
        local_t2p_l40_8779ef86a9_9 = _Cell(value_9)
        value_11 = local_t2p_l40_8779ef86a9_9
        value_12 = value_11
        value_13 = local_t2p_l39_f5e4bdac94_3
        value_14 = Type_t2p_rt_browser_animation_css_ts_JsCssAni_f7bf0a5967(value_5, value_7, value_8, value_12, value_13)
        local_t2p_l41_2e65edf862_14 = _Cell(value_14)
        value_16 = local_t2p_l41_2e65edf862_14
        value_17 = value_16
        local_t2p_l42_cf6373f4d7_17 = value_17
        value_19 = None
        try:
            value_21 = local_t2p_l36_817f2a98e4_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_20 = value_22
        except PortableFault as value_23:
            value_19 = value_23
            value_20 = None
        def value_24():
            def invoke():
                return fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f(state)
            def clone():
                return value_24()
            return _Function(fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f), (state, ))
        value_25 = value_24()
        if value_19 is not None:
            raise value_19
        value_20._cell(12).value = value_25
        value_26 = None
        try:
            value_28 = local_t2p_l36_817f2a98e4_0
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_27 = value_29
        except PortableFault as value_30:
            value_26 = value_30
            value_27 = None
        value_31 = local_t2p_l42_cf6373f4d7_17
        value_32 = _Cell(value_31)
        def value_33(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_animation_css_ts_t2p_stat_09321f4838(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                return value_33(value_35)
            return _Function(fn_t2p_rt_browser_animation_css_ts_t2p_stat_09321f4838, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_css_ts_t2p_stat_09321f4838), (state, capture0,))
        value_36 = value_33(value_32)
        if value_26 is not None:
            raise value_26
        value_27._cell(10).value = value_36
        value_37 = None
        try:
            value_39 = local_t2p_l36_817f2a98e4_0
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_38 = value_40
        except PortableFault as value_41:
            value_37 = value_41
            value_38 = None
        value_42 = local_t2p_l36_817f2a98e4_0
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l42_cf6373f4d7_17
        value_45 = _Cell(value_44)
        def value_46(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _Cell(value_47)
                value_49 = capture1._value if not capture1._state else capture1.get()
                value_50 = _Cell(value_49)
                return value_46(value_48, value_50)
            return _Function(fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48), (state, capture0, capture1,))
        value_51 = value_46(value_43, value_45)
        if value_37 is not None:
            raise value_37
        value_38._cell(11).value = value_51
        value_52 = local_t2p_l36_817f2a98e4_0
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
        local_t2p_l43_afdf41e8b9_58 = value_58
        value_60 = local_t2p_l43_afdf41e8b9_58
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[7].get() if value_61._addressed & (1 << 7) else value_61._fields[7])
        local_t2p_l44_98e87f3811_62 = value_62
        value_64 = None
        try:
            value_66 = local_t2p_l43_afdf41e8b9_58
            if value_66 is None:
                raise PortableFault(1, None)
            value_67 = value_66._value if not value_66._state else value_66.get()
            value_65 = value_67
        except PortableFault as value_68:
            value_64 = value_68
            value_65 = None
        value_69 = local_t2p_l42_cf6373f4d7_17
        value_70 = _Cell(value_69)
        value_71 = local_t2p_l43_afdf41e8b9_58
        value_72 = _Cell(value_71)
        value_73 = local_t2p_l44_98e87f3811_62
        value_74 = _Cell(value_73)
        def value_75(capture0, capture1, capture2):
            def invoke(argument3):
                return fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_76 = capture0._value if not capture0._state else capture0.get()
                value_77 = _Cell(value_76)
                value_78 = capture1._value if not capture1._state else capture1.get()
                value_79 = _Cell(value_78)
                value_80 = capture2._value if not capture2._state else capture2.get()
                value_81 = value_80.clone() if value_80 is not None else None
                value_82 = _Cell(value_81)
                return value_75(value_77, value_79, value_82)
            return _Function(fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea), (state, capture0, capture1, capture2,))
        value_83 = value_75(value_70, value_72, value_74)
        if value_64 is not None:
            raise value_64
        value_65._cell(7).value = value_83
        value_84 = local_t2p_l42_cf6373f4d7_17
        return value_84
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f = False
def fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f(state) -> None:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f"
    global _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS rendering updates require native style/frame scheduling", True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_animation_css_ts_t2p_stat_09321f4838(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_t2p_stat_09321f4838"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
        local_t2p_l46_1d7e83e9bb_1 = local_t2p_l46_1d7e83e9bb_1._value if not local_t2p_l46_1d7e83e9bb_1._state else local_t2p_l46_1d7e83e9bb_1.get()
        local_t2p_l47_e24738c294_2 = local_t2p_l47_e24738c294_2._value if not local_t2p_l47_e24738c294_2._state else local_t2p_l47_e24738c294_2.get()
    try:
        value_4 = local_t2p_l45_43479e4ff3_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6.invoke()
        value_8 = _Vector([], 0)
        local_t2p_l48_6e13c3f6c3_8 = _Cell(value_8)
        value_10 = local_t2p_l48_6e13c3f6c3_8
        value_11 = value_10
        local_t2p_l49_dfa465f779_11 = value_11
        value_13 = local_t2p_l45_43479e4ff3_0
        value_14 = local_t2p_l46_1d7e83e9bb_1
        value_15 = local_t2p_l47_e24738c294_2
        value_16 = local_t2p_l49_dfa465f779_11
        value_17 = fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19(state, value_13, value_14, value_15, value_16, True)
        local_t2p_l50_a93244f920_17 = 0.0
        while True:
            value_19 = local_t2p_l50_a93244f920_17
            value_20 = local_t2p_l49_dfa465f779_11
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_19 < value_24
            value_26 = value_25
            if not value_26:
                break
            try:
                value_27 = local_t2p_l45_43479e4ff3_0
                value_28 = local_t2p_l49_dfa465f779_11
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = local_t2p_l50_a93244f920_17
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
                value_34 = fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2(state, value_27, value_33, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_35 = local_t2p_l50_a93244f920_17
                value_36 = value_35 + 1.0
                local_t2p_l50_a93244f920_17 = value_36
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48 = False
def fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l52_4223434bf1_1 = local_t2p_l52_4223434bf1_1._value if not local_t2p_l52_4223434bf1_1._state else local_t2p_l52_4223434bf1_1.get()
        local_t2p_l53_5fc9cb59f5_2 = local_t2p_l53_5fc9cb59f5_2._value if not local_t2p_l53_5fc9cb59f5_2._state else local_t2p_l53_5fc9cb59f5_2.get()
        local_t2p_l54_0591951947_3 = local_t2p_l54_0591951947_3._value if not local_t2p_l54_0591951947_3._state else local_t2p_l54_0591951947_3.get()
    global _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48 = True
    try:
        local_t2p_l55_88de113ff7_4 = 0.0
        while True:
            value_6 = local_t2p_l55_88de113ff7_4
            value_7 = local_t2p_l51_495981ac44_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[7].get() if value_8._addressed & (1 << 7) else value_8._fields[7])
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_6 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l51_495981ac44_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[7].get() if value_17._addressed & (1 << 7) else value_17._fields[7])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l55_88de113ff7_4
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_23 = value_19.cells[value_22]
                value_23 = value_23._value if not value_23._state else value_23.get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                value_26 = not (value_25)
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l51_495981ac44_0
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = (value_29._fields[7].get() if value_29._addressed & (1 << 7) else value_29._fields[7])
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = local_t2p_l55_88de113ff7_4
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
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = (value_36._fields[13].get() if value_36._addressed & (1 << 13) else value_36._fields[13])
                    value_38 = not (value_37)
                    value_27 = value_38
                if value_27:
                    value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: mixed script/CSS animation composite ordering requires admission", True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_40 = local_t2p_l55_88de113ff7_4
                value_41 = value_40 + 1.0
                local_t2p_l55_88de113ff7_4 = value_41
            except _Continue:
                continue
            except _Break:
                break
        value_42 = _Vector([], 0)
        local_t2p_l56_3eec12e389_42 = _Cell(value_42)
        value_44 = local_t2p_l56_3eec12e389_42
        value_45 = value_44
        local_t2p_l57_b6d032597d_45 = value_45
        value_47 = _Vector([], 0)
        local_t2p_l58_6c79e4146d_47 = _Cell(value_47)
        value_49 = local_t2p_l58_6c79e4146d_47
        value_50 = value_49
        local_t2p_l59_1390630493_50 = value_50
        value_52 = local_t2p_l52_4223434bf1_1
        value_53 = local_t2p_l53_5fc9cb59f5_2
        value_54 = local_t2p_l54_0591951947_3
        value_55 = local_t2p_l57_b6d032597d_45
        value_56 = fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19(state, value_52, value_53, value_54, value_55, True)
        local_t2p_l60_9f8a8b22eb_56 = 0.0
        while True:
            value_58 = local_t2p_l60_9f8a8b22eb_56
            value_59 = local_t2p_l57_b6d032597d_45
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_61 = len(value_60.cells)
            value_62 = int(value_61) & ((1 << 64) - 1)
            value_63 = float(value_62)
            value_64 = value_58 < value_63
            value_65 = value_64
            if not value_65:
                break
            try:
                value_66 = local_t2p_l52_4223434bf1_1
                value_67 = local_t2p_l57_b6d032597d_45
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = local_t2p_l60_9f8a8b22eb_56
                value_70 = value_69
                if math.isnan(value_70):
                    value_70 = 0
                elif math.isinf(value_70):
                    value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                else:
                    value_70 = int(value_70)
                value_71 = int(value_70) & ((1 << 64) - 1)
                if value_71 < 0 or value_71 >= len(value_68.cells):
                    raise PortableFault(1, None)
                value_72 = value_68.cells[value_71]
                value_72 = value_72._value if not value_72._state else value_72.get()
                value_73 = fn_t2p_rt_browser_animation_css_ts_element__8c64371d13(state, value_66, value_72, True)
                local_t2p_l61_2f58a2b6a6_73 = value_73
                local_t2p_l62_b3013a9588_74 = 0.0
                while True:
                    value_76 = local_t2p_l62_b3013a9588_74
                    value_77 = local_t2p_l61_2f58a2b6a6_73
                    if value_77 is None:
                        raise PortableFault(1, None)
                    value_78 = value_77._value if not value_77._state else value_77.get()
                    value_79 = (value_78._fields[2].get() if value_78._addressed & (1 << 2) else value_78._fields[2])
                    if value_79 is None:
                        raise PortableFault(1, None)
                    value_80 = value_79._value if not value_79._state else value_79.get()
                    value_81 = len(value_80.cells)
                    value_82 = int(value_81) & ((1 << 64) - 1)
                    value_83 = float(value_82)
                    value_84 = value_76 < value_83
                    value_85 = value_84
                    if not value_85:
                        break
                    try:
                        value_86 = local_t2p_l59_1390630493_50
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86._value if not value_86._state else value_86.get()
                        value_88 = local_t2p_l61_2f58a2b6a6_73
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88._value if not value_88._state else value_88.get()
                        value_90 = (value_89._fields[2].get() if value_89._addressed & (1 << 2) else value_89._fields[2])
                        if value_90 is None:
                            raise PortableFault(1, None)
                        value_91 = value_90._value if not value_90._state else value_90.get()
                        value_92 = local_t2p_l62_b3013a9588_74
                        value_93 = value_92
                        if math.isnan(value_93):
                            value_93 = 0
                        elif math.isinf(value_93):
                            value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                        else:
                            value_93 = int(value_93)
                        value_94 = int(value_93) & ((1 << 64) - 1)
                        if value_94 < 0 or value_94 >= len(value_91.cells):
                            raise PortableFault(1, None)
                        value_95 = value_91.cells[value_94]
                        value_95 = value_95._value if not value_95._state else value_95.get()
                        value_96 = value_87.capacity
                        try:
                            value_87.cells.append(_Cell(value_95))
                            value_97 = len(value_87.cells)
                            value_87.capacity = value_96 if value_97 <= value_96 else max(value_97, max(1, value_96 * 2))
                            if value_87.capacity != value_96:
                                value_87.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_98 = local_t2p_l62_b3013a9588_74
                        value_99 = value_98 + 1.0
                        local_t2p_l62_b3013a9588_74 = value_99
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_100 = local_t2p_l60_9f8a8b22eb_56
                value_101 = value_100 + 1.0
                local_t2p_l60_9f8a8b22eb_56 = value_101
            except _Continue:
                continue
            except _Break:
                break
        value_102 = local_t2p_l59_1390630493_50
        return value_102
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea = False
def fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea"
    if not _by_value:
        local_t2p_l63_db453540ac_0 = local_t2p_l63_db453540ac_0._value if not local_t2p_l63_db453540ac_0._state else local_t2p_l63_db453540ac_0.get()
        local_t2p_l64_adcd6ff785_1 = local_t2p_l64_adcd6ff785_1._value if not local_t2p_l64_adcd6ff785_1._state else local_t2p_l64_adcd6ff785_1.get()
        local_t2p_l65_f9c133897b_2 = local_t2p_l65_f9c133897b_2._value if not local_t2p_l65_f9c133897b_2._state else local_t2p_l65_f9c133897b_2.get()
        local_t2p_l66_5e235f308e_3 = local_t2p_l66_5e235f308e_3._value if not local_t2p_l66_5e235f308e_3._state else local_t2p_l66_5e235f308e_3.get()
    global _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea = True
    try:
        value_5 = local_t2p_l65_f9c133897b_2
        value_6 = local_t2p_l66_5e235f308e_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_7 = value_5.invoke(value_6)
        local_t2p_l67_c324e1f797_7 = 0.0
        while True:
            value_9 = local_t2p_l67_c324e1f797_7
            value_10 = local_t2p_l63_db453540ac_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[3].get() if value_11._addressed & (1 << 3) else value_11._fields[3])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_9 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l63_db453540ac_0
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l67_c324e1f797_7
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
                local_t2p_l68_7c1e8a52bd_26 = value_26
                value_28 = local_t2p_l68_7c1e8a52bd_26
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                local_t2p_l69_b7c6e616fa_30 = value_30
                local_t2p_l70_df915044d4_31 = False
                while True:
                    value_33 = local_t2p_l69_b7c6e616fa_30
                    value_34 = value_33 >= 0.0
                    value_35 = value_34
                    if not value_35:
                        break
                    try:
                        value_36 = local_t2p_l69_b7c6e616fa_30
                        value_37 = local_t2p_l66_5e235f308e_3
                        value_38 = value_36 == value_37
                        if value_38:
                            local_t2p_l70_df915044d4_31 = True
                            raise _Break()
                        else:
                            pass
                        value_39 = local_t2p_l64_adcd6ff785_1
                        value_40 = local_t2p_l69_b7c6e616fa_30
                        value_41 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_39, value_40, True)
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41._value if not value_41._state else value_41.get()
                        value_43 = (value_42._fields[5].get() if value_42._addressed & (1 << 5) else value_42._fields[5])
                        local_t2p_l69_b7c6e616fa_30 = value_43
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
                value_44 = local_t2p_l70_df915044d4_31
                if value_44:
                    local_t2p_l71_410ee583b3_44 = 0.0
                    while True:
                        value_46 = local_t2p_l71_410ee583b3_44
                        value_47 = local_t2p_l68_7c1e8a52bd_26
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47._value if not value_47._state else value_47.get()
                        value_49 = (value_48._fields[2].get() if value_48._addressed & (1 << 2) else value_48._fields[2])
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_51 = len(value_50.cells)
                        value_52 = int(value_51) & ((1 << 64) - 1)
                        value_53 = float(value_52)
                        value_54 = value_46 < value_53
                        value_55 = value_54
                        if not value_55:
                            break
                        try:
                            value_56 = local_t2p_l68_7c1e8a52bd_26
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56._value if not value_56._state else value_56.get()
                            value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
                            if value_58 is None:
                                raise PortableFault(1, None)
                            value_59 = value_58._value if not value_58._state else value_58.get()
                            value_60 = local_t2p_l71_410ee583b3_44
                            value_61 = value_60
                            if math.isnan(value_61):
                                value_61 = 0
                            elif math.isinf(value_61):
                                value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                            else:
                                value_61 = int(value_61)
                            value_62 = int(value_61) & ((1 << 64) - 1)
                            if value_62 < 0 or value_62 >= len(value_59.cells):
                                raise PortableFault(1, None)
                            value_63 = value_59.cells[value_62]
                            value_63 = value_63._value if not value_63._state else value_63.get()
                            value_64 = fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89(state, value_63, True)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_65 = local_t2p_l71_410ee583b3_44
                            value_66 = value_65 + 1.0
                            local_t2p_l71_410ee583b3_44 = value_66
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_67 = None
                    try:
                        value_69 = local_t2p_l68_7c1e8a52bd_26
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69._value if not value_69._state else value_69.get()
                        value_68 = value_70
                    except PortableFault as value_71:
                        value_67 = value_71
                        value_68 = None
                    value_72 = _Vector([], 0)
                    local_t2p_l72_8a8b358134_72 = _Cell(value_72)
                    value_74 = local_t2p_l72_8a8b358134_72
                    value_75 = value_74
                    if value_67 is not None:
                        raise value_67
                    value_68._cell(1).value = value_75
                    value_76 = None
                    try:
                        value_78 = local_t2p_l68_7c1e8a52bd_26
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78._value if not value_78._state else value_78.get()
                        value_77 = value_79
                    except PortableFault as value_80:
                        value_76 = value_80
                        value_77 = None
                    value_81 = _Vector([], 0)
                    local_t2p_l73_0c46b7f83c_81 = _Cell(value_81)
                    value_83 = local_t2p_l73_0c46b7f83c_81
                    value_84 = value_83
                    if value_76 is not None:
                        raise value_76
                    value_77._cell(2).value = value_84
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_85 = local_t2p_l67_c324e1f797_7
                value_86 = value_85 + 1.0
                local_t2p_l67_c324e1f797_7 = value_86
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value
