# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_dom_ts_JsBrowserDom_1377__60ce6a7f1b(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f6d5f7473_s4a7342726f77736572446f6d5f31333737"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_state_4ba69735ca(self):
        return self._cell(0)

    @property
    def _slot_names_aeb2405681(self):
        return self._cell(1)

    @property
    def _slot_prototypes_d27b16f8b5(self):
        return self._cell(2)

    @property
    def _slot_constructors_ea19bbb04b(self):
        return self._cell(3)

    @property
    def _slot_wrappers_d42192f34f(self):
        return self._cell(4)

    @property
    def _slot_errors_be4bd56772(self):
        return self._cell(5)

    @property
    def _slot_view_2bcb43cbc8(self):
        return self._cell(6)

    @property
    def _slot_focused_b0185429c6(self):
        return self._cell(7)

class Type_t2p_rt_browser_dom_ts_JsBrowserDomError__a12cff0ad6(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f6d5f7473_s4a7342726f77736572446f6d4572726f725f31363336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(1)

    @property
    def _slot_message_ab530a13e4(self):
        return self._cell(2)

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(3)

class Type_t2p_rt_browser_dom_ts_NodeOwner_3058____2d20d68ca8(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f6d5f7473_s4e6f64654f776e65725f33303538"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_dom_7e6e9877ff(self):
        return self._cell(0)

    @property
    def _slot_index_1bc04b5291(self):
        return self._cell(1)

class Type_t2p_rt_browser_dom_ts_SimpleFilter_13767_4f40a44673(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f6d5f7473_s53696d706c6546696c7465725f3133373637"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_mode_e642b12901(self):
        return self._cell(1)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(2)

class Type_t2p_rt_browser_dom_ts_CompoundFilter_138_6d1882ffcc(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f6d5f7473_s436f6d706f756e6446696c7465725f3133383239"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_tag_2a1073a6e6(self):
        return self._cell(0)

    @property
    def _slot_filters_47e2276771(self):
        return self._cell(1)

    @property
    def _slot_relation_fc8fbb48a3(self):
        return self._cell(2)

    @property
    def _slot_scope_5f161c9149(self):
        return self._cell(3)

    @property
    def _slot_focus_c51faa1485(self):
        return self._cell(4)

    @property
    def _slot_empty_2e1cfa82b0(self):
        return self._cell(5)

    @property
    def _slot_control_0fcd568a5c(self):
        return self._cell(6)

    @property
    def _slot_exclusions_71c760cfb6(self):
        return self._cell(7)

_linked_fn_t2p_rt_browser_dom_ts_object_1812____57b2ce28fa = False
def fn_t2p_rt_browser_dom_ts_object_1812____57b2ce28fa(state, local_t2p_l0_f2d30b3280_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_object_1812____57b2ce28fa"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_browser_dom_ts_object_1812____57b2ce28fa, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_browser_dom_ts_object_1812____57b2ce28fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_browser_dom_ts_object_1812____57b2ce28fa = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_5 = local_t2p_l0_f2d30b3280_0
            if value_5.tag != 7:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            return value_6
        else:
            pass
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: DOM object storage missing", True)
        value_8 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_8 = value_8._value if not value_8._state else value_8.get()
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991 = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
        local_t2p_l3_4724bf89c3_2 = local_t2p_l3_4724bf89c3_2._value if not local_t2p_l3_4724bf89c3_2._state else local_t2p_l3_4724bf89c3_2.get()
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991 = True
    try:
        local_t2p_l4_683efe3e44_3 = 0.0
        while True:
            value_5 = local_t2p_l4_683efe3e44_3
            value_6 = local_t2p_l1_135d58562b_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = len(value_9.cells)
            value_11 = int(value_10) & ((1 << 64) - 1)
            value_12 = float(value_11)
            value_13 = value_5 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l1_135d58562b_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l4_683efe3e44_3
                value_20 = value_19
                if math.isnan(value_20):
                    value_20 = 0
                elif math.isinf(value_20):
                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                else:
                    value_20 = int(value_20)
                value_21 = int(value_20) & ((1 << 64) - 1)
                if value_21 < 0 or value_21 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_22 = value_18.cells[value_21]
                value_22 = value_22._value if not value_22._state else value_22.get()
                value_23 = local_t2p_l2_2f5406a576_1
                value_24 = value_22 == value_23
                if value_24:
                    value_25 = local_t2p_l3_4724bf89c3_2
                    if value_25:
                        value_27 = local_t2p_l1_135d58562b_0
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27._value if not value_27._state else value_27.get()
                        value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29._value if not value_29._state else value_29.get()
                        value_31 = local_t2p_l4_683efe3e44_3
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
                        value_26 = value_34
                    else:
                        value_35 = local_t2p_l1_135d58562b_0
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35._value if not value_35._state else value_35.get()
                        value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37._value if not value_37._state else value_37.get()
                        value_39 = local_t2p_l4_683efe3e44_3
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
                        value_26 = value_42
                    return value_26
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_43 = local_t2p_l4_683efe3e44_3
                value_44 = value_43 + 1.0
                local_t2p_l4_683efe3e44_3 = value_44
            except _Continue:
                continue
            except _Break:
                break
        value_45 = local_t2p_l2_2f5406a576_1
        value_46 = "t2p: original DOM class is not in the captured profile: " + value_45
        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_46, True)
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_parent_2267____4bfd038a18 = False
def fn_t2p_rt_browser_dom_ts_parent_2267____4bfd038a18(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_parent_2267____4bfd038a18"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
    global _linked_fn_t2p_rt_browser_dom_ts_parent_2267____4bfd038a18, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_dom_ts_parent_2267____4bfd038a18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_dom_ts_parent_2267____4bfd038a18 = True
    try:
        value_3 = local_t2p_l6_67104717c4_1
        value_4 = value_3 == "Object.prototype"
        if value_4:
            value_5 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
            value_5 = value_5._value if not value_5._state else value_5.get()
            value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_5, True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l6_67104717c4_1
        value_8 = value_7 == "Function.prototype"
        if value_8:
            value_9 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
            value_9 = value_9._value if not value_9._state else value_9.get()
            value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_9, True)
            return value_10
        else:
            pass
        value_11 = local_t2p_l6_67104717c4_1
        value_12 = value_11 == "null"
        if value_12:
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            return value_13
        else:
            pass
        local_t2p_l7_cf2c831fd4_13 = 0.0
        while True:
            value_15 = local_t2p_l7_cf2c831fd4_13
            value_16 = local_t2p_l5_b0cb50bf84_0
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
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
                value_25 = local_t2p_l6_67104717c4_1
                value_26 = local_t2p_l5_b0cb50bf84_0
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = local_t2p_l7_cf2c831fd4_13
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
                value_34 = value_33 + ".prototype"
                value_35 = value_25 == value_34
                if value_35:
                    value_36 = local_t2p_l5_b0cb50bf84_0
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = local_t2p_l7_cf2c831fd4_13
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
                    return value_43
                else:
                    pass
                value_44 = local_t2p_l6_67104717c4_1
                value_45 = local_t2p_l5_b0cb50bf84_0
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = local_t2p_l7_cf2c831fd4_13
                value_50 = value_49
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 64) - 1)
                if value_51 < 0 or value_51 >= len(value_48.cells):
                    raise PortableFault(1, None)
                value_52 = value_48.cells[value_51]
                value_52 = value_52._value if not value_52._state else value_52.get()
                value_53 = value_52 + ".constructor"
                value_54 = value_44 == value_53
                if value_54:
                    value_55 = local_t2p_l5_b0cb50bf84_0
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = local_t2p_l7_cf2c831fd4_13
                    value_60 = value_59
                    if math.isnan(value_60):
                        value_60 = 0
                    elif math.isinf(value_60):
                        value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                    else:
                        value_60 = int(value_60)
                    value_61 = int(value_60) & ((1 << 64) - 1)
                    if value_61 < 0 or value_61 >= len(value_58.cells):
                        raise PortableFault(1, None)
                    value_62 = value_58.cells[value_61]
                    value_62 = value_62._value if not value_62._state else value_62.get()
                    return value_62
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_63 = local_t2p_l7_cf2c831fd4_13
                value_64 = value_63 + 1.0
                local_t2p_l7_cf2c831fd4_13 = value_64
            except _Continue:
                continue
            except _Break:
                break
        value_65 = local_t2p_l6_67104717c4_1
        value_66 = value_65 == "Error.prototype"
        if value_66:
            value_67 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
            value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "prototype", True)
            return value_68
        else:
            pass
        value_69 = local_t2p_l6_67104717c4_1
        value_70 = "t2p: original DOM parent is not bound: " + value_69
        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_70, True)
        return value_71
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_nodeOwner_3448____a8528fabb6(state, local_t2p_l8_73d7c64049_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_nodeOwner_3448____a8528fabb6"
    if not _by_value:
        local_t2p_l8_73d7c64049_0 = local_t2p_l8_73d7c64049_0._value if not local_t2p_l8_73d7c64049_0._state else local_t2p_l8_73d7c64049_0.get()
    try:
        value_2 = _Vector([], 0)
        local_t2p_l9_48b1474cb7_2 = _Cell(value_2)
        value_4 = local_t2p_l9_48b1474cb7_2
        value_5 = value_4
        local_t2p_l10_bfb1783f2d_5 = value_5
        value_7 = local_t2p_l8_73d7c64049_0
        value_8 = value_7.tag
        value_9 = value_8 == 7
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l8_73d7c64049_0
            if value_11.tag != 7:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
            value_15 = _storage._read_tag_f170232bf178d6(value_14, None)
            value_16 = value_15 == 37
            value_10 = value_16
        if value_10:
            value_18 = state.global_t2p_rt_browser_dom_ts_nodeOwners_3384____f48a2340df
            value_18 = value_18._value if not value_18._state else value_18.get()
            value_19 = local_t2p_l8_73d7c64049_0
            if value_19.tag != 7:
                raise PortableFault(1, None)
            value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
            value_21 = local_t2p_l10_bfb1783f2d_5
            if not isinstance(value_18, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_18.check(state._heap, value_20, 1, "t2p: invalid weak-table handle")
            value_22 = value_18.entries.get(id(value_20))
            if value_22 is None:
                value_23 = value_21
            else:
                value_23 = value_22[1]
            value_24 = value_23
            value_17 = value_24
        else:
            value_25 = local_t2p_l10_bfb1783f2d_5
            value_17 = value_25
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36 = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36 = True
    try:
        value_3 = local_t2p_l12_ce5cecb714_1
        value_4 = fn_t2p_rt_browser_dom_ts_nodeOwner_3448____a8528fabb6(state, value_3, True)
        local_t2p_l13_7c5e0b83ce_4 = value_4
        value_6 = local_t2p_l13_7c5e0b83ce_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = len(value_7.cells)
        value_9 = int(value_8) & ((1 << 64) - 1)
        value_10 = float(value_9)
        value_11 = value_10 == 0.0
        if value_11:
            value_12 = local_t2p_l11_3de17e38ad_0
            return value_12
        else:
            pass
        value_13 = local_t2p_l13_7c5e0b83ce_4
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = 0.0
        if math.isnan(value_15):
            value_15 = 0
        elif math.isinf(value_15):
            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
        else:
            value_15 = int(value_15)
        value_16 = int(value_15) & ((1 << 64) - 1)
        if value_16 < 0 or value_16 >= len(value_14.cells):
            raise PortableFault(1, None)
        value_17 = value_14.cells[value_16]
        value_17 = value_17._value if not value_17._state else value_17.get()
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
        local_t2p_l14_1e0578a88a_19 = value_19
        value_21 = local_t2p_l14_1e0578a88a_19
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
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
        value_27 = value_24.cells[value_26]
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = local_t2p_l11_3de17e38ad_0
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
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
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_27, value_34, True)
        value_36 = not (value_35)
        if value_36:
            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: cross-document DOM receiver needs its original realm/adoption protocol", True)
        else:
            pass
        value_38 = local_t2p_l14_1e0578a88a_19
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_localNode_3988____a11fd13425 = False
def fn_t2p_rt_browser_dom_ts_localNode_3988____a11fd13425(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_dom_ts_localNode_3988____a11fd13425"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
    global _linked_fn_t2p_rt_browser_dom_ts_localNode_3988____a11fd13425, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_dom_ts_localNode_3988____a11fd13425:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_dom_ts_localNode_3988____a11fd13425 = True
    try:
        value_3 = local_t2p_l16_0ee134e0ea_1
        value_4 = fn_t2p_rt_browser_dom_ts_nodeOwner_3448____a8528fabb6(state, value_3, True)
        local_t2p_l17_abcbcd630c_4 = value_4
        value_6 = local_t2p_l17_abcbcd630c_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = len(value_7.cells)
        value_9 = int(value_8) & ((1 << 64) - 1)
        value_10 = float(value_9)
        value_11 = value_10 == 0.0
        if value_11:
            value_12 = -(1.0)
            return value_12
        else:
            pass
        value_13 = local_t2p_l17_abcbcd630c_4
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = 0.0
        if math.isnan(value_15):
            value_15 = 0
        elif math.isinf(value_15):
            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
        else:
            value_15 = int(value_15)
        value_16 = int(value_15) & ((1 << 64) - 1)
        if value_16 < 0 or value_16 >= len(value_14.cells):
            raise PortableFault(1, None)
        value_17 = value_14.cells[value_16]
        value_17 = value_17._value if not value_17._state else value_17.get()
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
        local_t2p_l18_8601e4b9fd_19 = value_19
        value_21 = local_t2p_l18_8601e4b9fd_19
        value_22 = local_t2p_l15_c11a0aeb31_0
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[4].get() if value_23._addressed & (1 << 4) else value_23._fields[4])
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = len(value_25.cells)
        value_27 = int(value_26) & ((1 << 64) - 1)
        value_28 = float(value_27)
        value_29 = value_21 < value_28
        value_30 = value_29
        if value_29:
            value_31 = local_t2p_l15_c11a0aeb31_0
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[4].get() if value_32._addressed & (1 << 4) else value_32._fields[4])
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = local_t2p_l18_8601e4b9fd_19
            value_36 = value_35
            if math.isnan(value_36):
                value_36 = 0
            elif math.isinf(value_36):
                value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
            else:
                value_36 = int(value_36)
            value_37 = int(value_36) & ((1 << 64) - 1)
            if value_37 < 0 or value_37 >= len(value_34.cells):
                raise PortableFault(1, None)
            value_38 = value_34.cells[value_37]
            value_38 = value_38._value if not value_38._state else value_38.get()
            value_39 = local_t2p_l16_0ee134e0ea_1
            value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_38, value_39, True)
            value_30 = value_40
        if value_30:
            value_42 = local_t2p_l18_8601e4b9fd_19
            value_41 = value_42
        else:
            value_43 = -(1.0)
            value_41 = value_43
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserXmlDocume_dd6b626e42 = False
def fn_t2p_rt_browser_dom_ts_jsBrowserXmlDocume_dd6b626e42(state, local_t2p_l19_4c1a73dcb3_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserXmlDocume_dd6b626e42"
    if not _by_value:
        local_t2p_l19_4c1a73dcb3_0 = local_t2p_l19_4c1a73dcb3_0._value if not local_t2p_l19_4c1a73dcb3_0._state else local_t2p_l19_4c1a73dcb3_0.get()
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserXmlDocume_dd6b626e42, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserXmlDocume_dd6b626e42:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserXmlDocume_dd6b626e42 = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l20_414de710bd_2 = _Cell(value_2)
        value_4 = local_t2p_l20_414de710bd_2
        value_5 = value_4
        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        def value_7():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_dom_ts_t2p_static_fn_4391_5e072db5ca(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_7()
            return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_4391_5e072db5ca, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_4391_5e072db5ca), (state, ))
        value_8 = value_7()
        def value_9():
            def invoke(argument0):
                return fn_t2p_rt_browser_dom_ts_t2p_static_fn_4440_51455fc80b(state, _Cell(argument0))
            def clone():
                return value_9()
            return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_4440_51455fc80b, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_4440_51455fc80b), (state, ))
        value_10 = value_9()
        def value_11():
            def invoke(argument0):
                return fn_t2p_rt_browser_dom_ts_t2p_static_fn_4471_e00068acfe(state, _Cell(argument0))
            def clone():
                return value_11()
            return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_4471_e00068acfe, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_4471_e00068acfe), (state, ))
        value_12 = value_11()
        value_13 = unit_bc6bfd611a40.Type_t2p_rt_dom_document_ts_JsDomDocument_943_04ff2fc668(value_12, value_5, "no-quirks", value_6, 0.0, 0.0, value_8, value_10)
        local_t2p_l21_5df930dc86_13 = _Cell(value_13)
        value_15 = local_t2p_l21_5df930dc86_13
        value_16 = value_15
        local_t2p_l22_ac72df1520_16 = value_16
        value_18 = local_t2p_l22_ac72df1520_16
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = -(1.0)
        value_23 = _Vector([], 0)
        local_t2p_l23_70c7383ef8_23 = _Cell(value_23)
        value_25 = local_t2p_l23_70c7383ef8_23
        value_26 = value_25
        value_27 = _Vector([], 0)
        local_t2p_l24_80c640f929_27 = _Cell(value_27)
        value_29 = local_t2p_l24_80c640f929_27
        value_30 = value_29
        value_31 = -(1.0)
        value_32 = unit_bc6bfd611a40.Type_t2p_rt_dom_document_ts_JsDomNode_450____3dc3f0fa36(0.0, "#document", "", "", "", value_22, value_26, 0.0, value_30, value_31)
        local_t2p_l25_e68f9c066f_32 = _Cell(value_32)
        value_34 = local_t2p_l25_e68f9c066f_32
        value_35 = value_34
        value_36 = value_21.capacity
        try:
            value_21.cells.append(_Cell(value_35))
            value_37 = len(value_21.cells)
            value_21.capacity = value_36 if value_37 <= value_36 else max(value_37, max(1, value_36 * 2))
            if value_21.capacity != value_36:
                value_21.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_38 = local_t2p_l22_ac72df1520_16
        value_39 = local_t2p_l19_4c1a73dcb3_0
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
        value_42 = local_t2p_l19_4c1a73dcb3_0
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
        value_45 = local_t2p_l19_4c1a73dcb3_0
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
        value_48 = _Vector([], 0)
        local_t2p_l26_3953cfda15_48 = _Cell(value_48)
        value_50 = local_t2p_l26_3953cfda15_48
        value_51 = value_50
        value_52 = local_t2p_l19_4c1a73dcb3_0
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[5].get() if value_53._addressed & (1 << 5) else value_53._fields[5])
        value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        def value_56():
            def invoke(argument0):
                return fn_t2p_rt_browser_dom_ts_t2p_static_fn_4802_3d946209ae(state, _Cell(argument0))
            def clone():
                return value_56()
            return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_4802_3d946209ae, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_4802_3d946209ae), (state, ))
        value_57 = value_56()
        value_58 = Type_t2p_rt_browser_dom_ts_JsBrowserDom_1377__60ce6a7f1b(value_38, value_41, value_44, value_47, value_51, value_54, value_55, value_57)
        local_t2p_l27_bbe1d21ecf_58 = _Cell(value_58)
        value_60 = local_t2p_l27_bbe1d21ecf_58
        value_61 = value_60
        return value_61
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1 = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
        local_t2p_l30_f4b3324412_2 = local_t2p_l30_f4b3324412_2._value if not local_t2p_l30_f4b3324412_2._state else local_t2p_l30_f4b3324412_2.get()
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1, unit_978244ecfe9e, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1 = True
    try:
        value_4 = local_t2p_l28_fa5f01525c_0
        value_5 = local_t2p_l29_4c5d1997b2_1
        value_6 = fn_t2p_rt_browser_dom_ts_localNode_3988____a11fd13425(state, value_4, value_5, True)
        local_t2p_l31_c45a39a612_6 = value_6
        value_8 = local_t2p_l31_c45a39a612_6
        value_9 = value_8 >= 0.0
        if value_9:
            value_10 = local_t2p_l28_fa5f01525c_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
            value_13 = local_t2p_l31_c45a39a612_6
            value_14 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_12, value_13, True)
            local_t2p_l32_adacdc6612_14 = value_14
            value_16 = local_t2p_l30_f4b3324412_2
            value_17 = value_16 == "Node"
            value_18 = value_17
            if not value_17:
                value_19 = local_t2p_l30_f4b3324412_2
                value_20 = value_19 == "Document"
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l31_c45a39a612_6
                    value_23 = value_22 == 0.0
                    value_21 = value_23
                value_18 = value_21
            value_24 = value_18
            if not value_18:
                value_25 = local_t2p_l30_f4b3324412_2
                value_26 = value_25 == "DocumentFragment"
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l32_adacdc6612_14
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                    value_31 = value_30 == "#document-fragment"
                    value_27 = value_31
                value_24 = value_27
            value_32 = value_24
            if not value_24:
                value_33 = local_t2p_l30_f4b3324412_2
                value_34 = value_33 == "Element"
                value_35 = value_34
                if value_34:
                    value_36 = local_t2p_l32_adacdc6612_14
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
                    value_39 = value_38 != ""
                    value_35 = value_39
                value_32 = value_35
            value_40 = value_32
            if not value_32:
                value_41 = local_t2p_l30_f4b3324412_2
                value_42 = value_41 == "CharacterData"
                value_43 = value_42
                if value_42:
                    value_44 = local_t2p_l32_adacdc6612_14
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                    value_47 = value_46 == "#text"
                    value_48 = value_47
                    if not value_47:
                        value_49 = local_t2p_l32_adacdc6612_14
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                        value_52 = value_51 == "#comment"
                        value_48 = value_52
                    value_43 = value_48
                value_40 = value_43
            value_53 = value_40
            if not value_40:
                value_54 = local_t2p_l30_f4b3324412_2
                value_55 = value_54 == "Text"
                value_56 = value_55
                if value_55:
                    value_57 = local_t2p_l32_adacdc6612_14
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                    value_60 = value_59 == "#text"
                    value_56 = value_60
                value_53 = value_56
            if value_53:
                value_61 = local_t2p_l31_c45a39a612_6
                return value_61
            else:
                pass
            value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            value_63 = -(1.0)
            return value_63
        else:
            pass
        value_64 = local_t2p_l29_4c5d1997b2_1
        value_65 = value_64.tag
        value_66 = value_65 == 7
        value_67 = value_66
        if value_66:
            value_68 = local_t2p_l29_4c5d1997b2_1
            if value_68.tag != 7:
                raise PortableFault(1, None)
            value_69 = (value_68._payload[0] if type(value_68._payload) is tuple else value_68._payload[0].get())
            if value_69 is None:
                raise PortableFault(1, None)
            value_70 = value_69._value if not value_69._state else value_69.get()
            value_71 = (value_70._fields[6].get() if value_70._addressed & (1 << 6) else value_70._fields[6])
            value_72 = _storage._read_tag_f170232bf178d6(value_71, None)
            value_73 = value_72 == 37
            value_67 = value_73
        if value_67:
            value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: cross-document DOM receiver needs its original realm/adoption protocol", True)
        else:
            pass
        value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        value_76 = -(1.0)
        return value_76
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_getter_5539____ac5491bfc8 = False
def fn_t2p_rt_browser_dom_ts_getter_5539____ac5491bfc8(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_getter_5539____ac5491bfc8"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
        local_t2p_l35_b2aa569bbd_2 = local_t2p_l35_b2aa569bbd_2._value if not local_t2p_l35_b2aa569bbd_2._state else local_t2p_l35_b2aa569bbd_2.get()
        local_t2p_l36_817f2a98e4_3 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
    global _linked_fn_t2p_rt_browser_dom_ts_getter_5539____ac5491bfc8, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_de618a50001c, unit_e4b3e2c7752e, unit_eb89fb697373, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_dom_ts_getter_5539____ac5491bfc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_namespace_379bd08760 as unit_e4b3e2c7752e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_dom_ts_getter_5539____ac5491bfc8 = True
    try:
        value_5 = local_t2p_l35_b2aa569bbd_2
        value_6 = value_5 == "DOMException"
        if value_6:
            local_t2p_l37_91a9f6584d_6 = 0.0
            while True:
                value_8 = local_t2p_l37_91a9f6584d_6
                value_9 = local_t2p_l33_2273933e52_0
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9._value if not value_9._state else value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_8 < value_15
                value_17 = value_16
                if not value_17:
                    break
                try:
                    value_18 = local_t2p_l34_ff37ecc8ca_1
                    value_19 = local_t2p_l33_2273933e52_0
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19._value if not value_19._state else value_19.get()
                    value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21._value if not value_21._state else value_21.get()
                    value_23 = local_t2p_l37_91a9f6584d_6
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
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                    value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_18, value_28, True)
                    if value_29:
                        value_30 = local_t2p_l33_2273933e52_0
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30._value if not value_30._state else value_30.get()
                        value_32 = (value_31._fields[5].get() if value_31._addressed & (1 << 5) else value_31._fields[5])
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32._value if not value_32._state else value_32.get()
                        value_34 = local_t2p_l37_91a9f6584d_6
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
                        local_t2p_l38_1ba6fabe56_37 = value_37
                        value_39 = local_t2p_l36_817f2a98e4_3
                        value_40 = value_39 == "code"
                        if value_40:
                            value_42 = local_t2p_l38_1ba6fabe56_37
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42._value if not value_42._state else value_42.get()
                            value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                            value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_44, True)
                            value_41 = value_45
                        else:
                            value_46 = local_t2p_l36_817f2a98e4_3
                            value_47 = value_46 == "name"
                            if value_47:
                                value_49 = local_t2p_l38_1ba6fabe56_37
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49._value if not value_49._state else value_49.get()
                                value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                                value_48 = value_51
                            else:
                                value_52 = local_t2p_l38_1ba6fabe56_37
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_53 = value_52._value if not value_52._state else value_52.get()
                                value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                                value_48 = value_54
                            value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_48, True)
                            value_41 = value_55
                        return value_41
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_56 = local_t2p_l37_91a9f6584d_6
                    value_57 = value_56 + 1.0
                    local_t2p_l37_91a9f6584d_6 = value_57
                except _Continue:
                    continue
                except _Break:
                    break
            value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_58
        else:
            pass
        value_59 = local_t2p_l33_2273933e52_0
        value_60 = local_t2p_l34_ff37ecc8ca_1
        value_61 = local_t2p_l35_b2aa569bbd_2
        value_62 = fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_59, value_60, value_61, True)
        local_t2p_l39_f5e4bdac94_62 = value_62
        value_64 = local_t2p_l33_2273933e52_0
        if value_64 is None:
            raise PortableFault(1, None)
        value_65 = value_64._value if not value_64._state else value_64.get()
        value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
        value_67 = local_t2p_l39_f5e4bdac94_62
        value_68 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_66, value_67, True)
        local_t2p_l40_8779ef86a9_68 = value_68
        value_70 = local_t2p_l35_b2aa569bbd_2
        value_71 = value_70 == "Document"
        if value_71:
            value_72 = local_t2p_l36_817f2a98e4_3
            value_73 = value_72 == "compatMode"
            if value_73:
                value_74 = local_t2p_l33_2273933e52_0
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74._value if not value_74._state else value_74.get()
                value_76 = (value_75._fields[0].get() if value_75._addressed & (1 << 0) else value_75._fields[0])
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76._value if not value_76._state else value_76.get()
                value_78 = (value_77._fields[2].get() if value_77._addressed & (1 << 2) else value_77._fields[2])
                local_t2p_l41_2e65edf862_78 = value_78
                value_80 = local_t2p_l41_2e65edf862_78
                value_81 = value_80 == "no-quirks"
                value_82 = value_81
                if not value_81:
                    value_83 = local_t2p_l41_2e65edf862_78
                    value_84 = value_83 == "limited-quirks"
                    value_82 = value_84
                if value_82:
                    value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "CSS1Compat", True)
                    return value_85
                else:
                    pass
                value_86 = local_t2p_l41_2e65edf862_78
                value_87 = value_86 == "quirks"
                if value_87:
                    value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "BackCompat", True)
                    return value_88
                else:
                    pass
                value_89 = local_t2p_l41_2e65edf862_78
                value_90 = "t2p: unknown HTML document mode: " + value_89
                value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_90, True)
                return value_91
            else:
                pass
            value_92 = local_t2p_l33_2273933e52_0
            if value_92 is None:
                raise PortableFault(1, None)
            value_93 = value_92._value if not value_92._state else value_92.get()
            value_94 = (value_93._fields[0].get() if value_93._addressed & (1 << 0) else value_93._fields[0])
            value_95 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_94, 0.0, "html", True)
            local_t2p_l42_cf6373f4d7_95 = value_95
            value_97 = local_t2p_l36_817f2a98e4_3
            value_98 = value_97 == "documentElement"
            if value_98:
                local_t2p_l43_afdf41e8b9_98 = 0.0
                while True:
                    value_100 = local_t2p_l43_afdf41e8b9_98
                    value_101 = local_t2p_l40_8779ef86a9_68
                    if value_101 is None:
                        raise PortableFault(1, None)
                    value_102 = value_101._value if not value_101._state else value_101.get()
                    value_103 = (value_102._fields[6].get() if value_102._addressed & (1 << 6) else value_102._fields[6])
                    if value_103 is None:
                        raise PortableFault(1, None)
                    value_104 = value_103._value if not value_103._state else value_103.get()
                    value_105 = len(value_104.cells)
                    value_106 = int(value_105) & ((1 << 64) - 1)
                    value_107 = float(value_106)
                    value_108 = value_100 < value_107
                    value_109 = value_108
                    if not value_109:
                        break
                    try:
                        value_110 = local_t2p_l33_2273933e52_0
                        if value_110 is None:
                            raise PortableFault(1, None)
                        value_111 = value_110._value if not value_110._state else value_110.get()
                        value_112 = (value_111._fields[0].get() if value_111._addressed & (1 << 0) else value_111._fields[0])
                        value_113 = local_t2p_l40_8779ef86a9_68
                        if value_113 is None:
                            raise PortableFault(1, None)
                        value_114 = value_113._value if not value_113._state else value_113.get()
                        value_115 = (value_114._fields[6].get() if value_114._addressed & (1 << 6) else value_114._fields[6])
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_116 = value_115._value if not value_115._state else value_115.get()
                        value_117 = local_t2p_l43_afdf41e8b9_98
                        value_118 = value_117
                        if math.isnan(value_118):
                            value_118 = 0
                        elif math.isinf(value_118):
                            value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                        else:
                            value_118 = int(value_118)
                        value_119 = int(value_118) & ((1 << 64) - 1)
                        if value_119 < 0 or value_119 >= len(value_116.cells):
                            raise PortableFault(1, None)
                        value_120 = value_116.cells[value_119]
                        value_120 = value_120._value if not value_120._state else value_120.get()
                        value_121 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_112, value_120, True)
                        if value_121 is None:
                            raise PortableFault(1, None)
                        value_122 = value_121._value if not value_121._state else value_121.get()
                        value_123 = (value_122._fields[2].get() if value_122._addressed & (1 << 2) else value_122._fields[2])
                        value_124 = value_123 != ""
                        if value_124:
                            value_125 = local_t2p_l33_2273933e52_0
                            value_126 = local_t2p_l40_8779ef86a9_68
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126._value if not value_126._state else value_126.get()
                            value_128 = (value_127._fields[6].get() if value_127._addressed & (1 << 6) else value_127._fields[6])
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_129 = value_128._value if not value_128._state else value_128.get()
                            value_130 = local_t2p_l43_afdf41e8b9_98
                            value_131 = value_130
                            if math.isnan(value_131):
                                value_131 = 0
                            elif math.isinf(value_131):
                                value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                            else:
                                value_131 = int(value_131)
                            value_132 = int(value_131) & ((1 << 64) - 1)
                            if value_132 < 0 or value_132 >= len(value_129.cells):
                                raise PortableFault(1, None)
                            value_133 = value_129.cells[value_132]
                            value_133 = value_133._value if not value_133._state else value_133.get()
                            value_134 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_125, value_133, True)
                            return value_134
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_135 = local_t2p_l43_afdf41e8b9_98
                        value_136 = value_135 + 1.0
                        local_t2p_l43_afdf41e8b9_98 = value_136
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_137 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                return value_137
            else:
                pass
            value_138 = local_t2p_l36_817f2a98e4_3
            value_139 = value_138 == "head"
            value_140 = value_139
            if not value_139:
                value_141 = local_t2p_l36_817f2a98e4_3
                value_142 = value_141 == "body"
                value_140 = value_142
            if value_140:
                value_143 = local_t2p_l33_2273933e52_0
                value_144 = local_t2p_l42_cf6373f4d7_95
                value_145 = value_144 < 0.0
                if value_145:
                    value_147 = -(1.0)
                    value_146 = value_147
                else:
                    value_148 = local_t2p_l33_2273933e52_0
                    if value_148 is None:
                        raise PortableFault(1, None)
                    value_149 = value_148._value if not value_148._state else value_148.get()
                    value_150 = (value_149._fields[0].get() if value_149._addressed & (1 << 0) else value_149._fields[0])
                    value_151 = local_t2p_l42_cf6373f4d7_95
                    value_152 = local_t2p_l36_817f2a98e4_3
                    value_153 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_150, value_151, value_152, True)
                    value_146 = value_153
                value_154 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_143, value_146, True)
                return value_154
            else:
                pass
            value_155 = local_t2p_l36_817f2a98e4_3
            value_156 = value_155 == "defaultView"
            if value_156:
                value_157 = local_t2p_l33_2273933e52_0
                if value_157 is None:
                    raise PortableFault(1, None)
                value_158 = value_157._value if not value_157._state else value_157.get()
                value_159 = (value_158._fields[6].get() if value_158._addressed & (1 << 6) else value_158._fields[6])
                return value_159
            else:
                pass
        else:
            pass
        value_160 = local_t2p_l35_b2aa569bbd_2
        value_161 = value_160 == "Node"
        value_162 = value_161
        if value_161:
            value_163 = local_t2p_l36_817f2a98e4_3
            value_164 = value_163 == "baseURI"
            value_162 = value_164
        if value_162:
            value_165 = local_t2p_l33_2273933e52_0
            if value_165 is None:
                raise PortableFault(1, None)
            value_166 = value_165._value if not value_165._state else value_165.get()
            value_167 = (value_166._fields[6].get() if value_166._addressed & (1 << 6) else value_166._fields[6])
            value_168 = value_167.tag
            value_169 = value_168 == 1
            if value_169:
                value_170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: base URI requires an assigned document URL", True)
                return value_170
            else:
                pass
            local_t2p_l44_98e87f3811_170 = 1.0
            while True:
                value_172 = local_t2p_l44_98e87f3811_170
                value_173 = local_t2p_l33_2273933e52_0
                if value_173 is None:
                    raise PortableFault(1, None)
                value_174 = value_173._value if not value_173._state else value_173.get()
                value_175 = (value_174._fields[0].get() if value_174._addressed & (1 << 0) else value_174._fields[0])
                if value_175 is None:
                    raise PortableFault(1, None)
                value_176 = value_175._value if not value_175._state else value_175.get()
                value_177 = (value_176._fields[1].get() if value_176._addressed & (1 << 1) else value_176._fields[1])
                if value_177 is None:
                    raise PortableFault(1, None)
                value_178 = value_177._value if not value_177._state else value_177.get()
                value_179 = len(value_178.cells)
                value_180 = int(value_179) & ((1 << 64) - 1)
                value_181 = float(value_180)
                value_182 = value_172 < value_181
                value_183 = value_182
                if not value_183:
                    break
                try:
                    value_184 = local_t2p_l33_2273933e52_0
                    if value_184 is None:
                        raise PortableFault(1, None)
                    value_185 = value_184._value if not value_184._state else value_184.get()
                    value_186 = (value_185._fields[0].get() if value_185._addressed & (1 << 0) else value_185._fields[0])
                    value_187 = local_t2p_l44_98e87f3811_170
                    value_188 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_186, value_187, True)
                    local_t2p_l45_43479e4ff3_188 = value_188
                    value_190 = local_t2p_l45_43479e4ff3_188
                    if value_190 is None:
                        raise PortableFault(1, None)
                    value_191 = value_190._value if not value_190._state else value_190.get()
                    value_192 = (value_191._fields[2].get() if value_191._addressed & (1 << 2) else value_191._fields[2])
                    value_193 = value_192 != "base"
                    value_194 = value_193
                    if not value_193:
                        value_195 = local_t2p_l45_43479e4ff3_188
                        if value_195 is None:
                            raise PortableFault(1, None)
                        value_196 = value_195._value if not value_195._state else value_195.get()
                        value_197 = (value_196._fields[3].get() if value_196._addressed & (1 << 3) else value_196._fields[3])
                        value_198 = value_197 != "http://www.w3.org/1999/xhtml"
                        value_194 = value_198
                    value_199 = value_194
                    if not value_194:
                        value_200 = local_t2p_l33_2273933e52_0
                        if value_200 is None:
                            raise PortableFault(1, None)
                        value_201 = value_200._value if not value_200._state else value_200.get()
                        value_202 = (value_201._fields[0].get() if value_201._addressed & (1 << 0) else value_201._fields[0])
                        value_203 = local_t2p_l44_98e87f3811_170
                        value_204 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_202, value_203, "href", True)
                        value_205 = value_204.tag
                        value_206 = value_205 == 1
                        value_199 = value_206
                    if value_199:
                        raise _Continue()
                    else:
                        pass
                    value_207 = local_t2p_l45_43479e4ff3_188
                    if value_207 is None:
                        raise PortableFault(1, None)
                    value_208 = value_207._value if not value_207._state else value_207.get()
                    value_209 = (value_208._fields[5].get() if value_208._addressed & (1 << 5) else value_208._fields[5])
                    local_t2p_l46_1d7e83e9bb_209 = value_209
                    while True:
                        value_211 = local_t2p_l46_1d7e83e9bb_209
                        value_212 = value_211 > 0.0
                        value_213 = value_212
                        if not value_213:
                            break
                        try:
                            value_214 = local_t2p_l33_2273933e52_0
                            if value_214 is None:
                                raise PortableFault(1, None)
                            value_215 = value_214._value if not value_214._state else value_214.get()
                            value_216 = (value_215._fields[0].get() if value_215._addressed & (1 << 0) else value_215._fields[0])
                            value_217 = local_t2p_l46_1d7e83e9bb_209
                            value_218 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_216, value_217, True)
                            if value_218 is None:
                                raise PortableFault(1, None)
                            value_219 = value_218._value if not value_218._state else value_218.get()
                            value_220 = (value_219._fields[5].get() if value_219._addressed & (1 << 5) else value_219._fields[5])
                            local_t2p_l46_1d7e83e9bb_209 = value_220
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
                    value_221 = local_t2p_l46_1d7e83e9bb_209
                    value_222 = value_221 == 0.0
                    if value_222:
                        value_223 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: HTML base href needs original URL resolution", True)
                        return value_223
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_224 = local_t2p_l44_98e87f3811_170
                    value_225 = value_224 + 1.0
                    local_t2p_l44_98e87f3811_170 = value_225
                except _Continue:
                    continue
                except _Break:
                    break
            value_226 = local_t2p_l33_2273933e52_0
            if value_226 is None:
                raise PortableFault(1, None)
            value_227 = value_226._value if not value_226._state else value_226.get()
            value_228 = (value_227._fields[6].get() if value_227._addressed & (1 << 6) else value_227._fields[6])
            value_229 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_228, "location", True)
            value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_229, "href", True)
            return value_230
        else:
            pass
        value_231 = local_t2p_l35_b2aa569bbd_2
        value_232 = value_231 == "Node"
        value_233 = value_232
        if value_232:
            value_234 = local_t2p_l36_817f2a98e4_3
            value_235 = value_234 == "nodeType"
            value_233 = value_235
        if value_233:
            value_236 = local_t2p_l40_8779ef86a9_68
            if value_236 is None:
                raise PortableFault(1, None)
            value_237 = value_236._value if not value_236._state else value_236.get()
            value_238 = (value_237._fields[2].get() if value_237._addressed & (1 << 2) else value_237._fields[2])
            value_239 = value_238 != ""
            if value_239:
                value_240 = 1.0
            else:
                value_241 = local_t2p_l40_8779ef86a9_68
                if value_241 is None:
                    raise PortableFault(1, None)
                value_242 = value_241._value if not value_241._state else value_241.get()
                value_243 = (value_242._fields[1].get() if value_242._addressed & (1 << 1) else value_242._fields[1])
                value_244 = value_243 == "#document"
                if value_244:
                    value_245 = 9.0
                else:
                    value_246 = local_t2p_l40_8779ef86a9_68
                    if value_246 is None:
                        raise PortableFault(1, None)
                    value_247 = value_246._value if not value_246._state else value_246.get()
                    value_248 = (value_247._fields[1].get() if value_247._addressed & (1 << 1) else value_247._fields[1])
                    value_249 = value_248 == "#documentType"
                    if value_249:
                        value_250 = 10.0
                    else:
                        value_251 = local_t2p_l40_8779ef86a9_68
                        if value_251 is None:
                            raise PortableFault(1, None)
                        value_252 = value_251._value if not value_251._state else value_251.get()
                        value_253 = (value_252._fields[1].get() if value_252._addressed & (1 << 1) else value_252._fields[1])
                        value_254 = value_253 == "#text"
                        if value_254:
                            value_255 = 3.0
                        else:
                            value_256 = local_t2p_l40_8779ef86a9_68
                            if value_256 is None:
                                raise PortableFault(1, None)
                            value_257 = value_256._value if not value_256._state else value_256.get()
                            value_258 = (value_257._fields[1].get() if value_257._addressed & (1 << 1) else value_257._fields[1])
                            value_259 = value_258 == "#comment"
                            if value_259:
                                value_260 = 8.0
                            else:
                                value_260 = 11.0
                            value_255 = value_260
                        value_250 = value_255
                    value_245 = value_250
                value_240 = value_245
            value_261 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_240, True)
            return value_261
        else:
            pass
        value_262 = local_t2p_l35_b2aa569bbd_2
        value_263 = value_262 == "Node"
        value_264 = value_263
        if value_263:
            value_265 = local_t2p_l36_817f2a98e4_3
            value_266 = value_265 == "textContent"
            value_264 = value_266
        if value_264:
            value_267 = local_t2p_l33_2273933e52_0
            if value_267 is None:
                raise PortableFault(1, None)
            value_268 = value_267._value if not value_267._state else value_267.get()
            value_269 = (value_268._fields[0].get() if value_268._addressed & (1 << 0) else value_268._fields[0])
            value_270 = local_t2p_l39_f5e4bdac94_62
            value_271 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962(state, value_269, value_270, True)
            return value_271
        else:
            pass
        value_272 = local_t2p_l35_b2aa569bbd_2
        value_273 = value_272 == "Node"
        value_274 = value_273
        if value_273:
            value_275 = local_t2p_l36_817f2a98e4_3
            value_276 = value_275 == "nodeValue"
            value_274 = value_276
        if value_274:
            value_277 = local_t2p_l40_8779ef86a9_68
            if value_277 is None:
                raise PortableFault(1, None)
            value_278 = value_277._value if not value_277._state else value_277.get()
            value_279 = (value_278._fields[1].get() if value_278._addressed & (1 << 1) else value_278._fields[1])
            value_280 = value_279 == "#text"
            value_281 = value_280
            if not value_280:
                value_282 = local_t2p_l40_8779ef86a9_68
                if value_282 is None:
                    raise PortableFault(1, None)
                value_283 = value_282._value if not value_282._state else value_282.get()
                value_284 = (value_283._fields[1].get() if value_283._addressed & (1 << 1) else value_283._fields[1])
                value_285 = value_284 == "#comment"
                value_281 = value_285
            if value_281:
                value_287 = local_t2p_l40_8779ef86a9_68
                if value_287 is None:
                    raise PortableFault(1, None)
                value_288 = value_287._value if not value_287._state else value_287.get()
                value_289 = (value_288._fields[4].get() if value_288._addressed & (1 << 4) else value_288._fields[4])
                value_290 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_289, True)
                value_286 = value_290
            else:
                value_291 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_286 = value_291
            return value_286
        else:
            pass
        value_292 = local_t2p_l35_b2aa569bbd_2
        value_293 = value_292 == "CharacterData"
        if value_293:
            value_294 = local_t2p_l36_817f2a98e4_3
            value_295 = value_294 == "length"
            if value_295:
                value_297 = local_t2p_l40_8779ef86a9_68
                if value_297 is None:
                    raise PortableFault(1, None)
                value_298 = value_297._value if not value_297._state else value_297.get()
                value_299 = (value_298._fields[4].get() if value_298._addressed & (1 << 4) else value_298._fields[4])
                value_300 = len(value_299.encode('utf-16-le')) // 2
                value_301 = int(value_300) & ((1 << 64) - 1)
                value_302 = float(value_301)
                value_303 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_302, True)
                value_296 = value_303
            else:
                value_304 = local_t2p_l40_8779ef86a9_68
                if value_304 is None:
                    raise PortableFault(1, None)
                value_305 = value_304._value if not value_304._state else value_304.get()
                value_306 = (value_305._fields[4].get() if value_305._addressed & (1 << 4) else value_305._fields[4])
                value_307 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_306, True)
                value_296 = value_307
            return value_296
        else:
            pass
        value_308 = local_t2p_l35_b2aa569bbd_2
        value_309 = value_308 == "Node"
        if value_309:
            value_310 = local_t2p_l36_817f2a98e4_3
            value_311 = value_310 == "parentNode"
            if value_311:
                value_312 = local_t2p_l33_2273933e52_0
                value_313 = local_t2p_l40_8779ef86a9_68
                if value_313 is None:
                    raise PortableFault(1, None)
                value_314 = value_313._value if not value_313._state else value_313.get()
                value_315 = (value_314._fields[5].get() if value_314._addressed & (1 << 5) else value_314._fields[5])
                value_316 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_312, value_315, True)
                return value_316
            else:
                pass
            value_317 = local_t2p_l36_817f2a98e4_3
            value_318 = value_317 == "parentElement"
            if value_318:
                value_319 = local_t2p_l33_2273933e52_0
                value_320 = local_t2p_l40_8779ef86a9_68
                if value_320 is None:
                    raise PortableFault(1, None)
                value_321 = value_320._value if not value_320._state else value_320.get()
                value_322 = (value_321._fields[5].get() if value_321._addressed & (1 << 5) else value_321._fields[5])
                value_323 = value_322 >= 0.0
                value_324 = value_323
                if value_323:
                    value_325 = local_t2p_l33_2273933e52_0
                    if value_325 is None:
                        raise PortableFault(1, None)
                    value_326 = value_325._value if not value_325._state else value_325.get()
                    value_327 = (value_326._fields[0].get() if value_326._addressed & (1 << 0) else value_326._fields[0])
                    value_328 = local_t2p_l40_8779ef86a9_68
                    if value_328 is None:
                        raise PortableFault(1, None)
                    value_329 = value_328._value if not value_328._state else value_328.get()
                    value_330 = (value_329._fields[5].get() if value_329._addressed & (1 << 5) else value_329._fields[5])
                    value_331 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_327, value_330, True)
                    if value_331 is None:
                        raise PortableFault(1, None)
                    value_332 = value_331._value if not value_331._state else value_331.get()
                    value_333 = (value_332._fields[2].get() if value_332._addressed & (1 << 2) else value_332._fields[2])
                    value_334 = value_333 != ""
                    value_324 = value_334
                if value_324:
                    value_336 = local_t2p_l40_8779ef86a9_68
                    if value_336 is None:
                        raise PortableFault(1, None)
                    value_337 = value_336._value if not value_336._state else value_336.get()
                    value_338 = (value_337._fields[5].get() if value_337._addressed & (1 << 5) else value_337._fields[5])
                    value_335 = value_338
                else:
                    value_339 = -(1.0)
                    value_335 = value_339
                value_340 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_319, value_335, True)
                return value_340
            else:
                pass
            value_341 = local_t2p_l36_817f2a98e4_3
            value_342 = value_341 == "ownerDocument"
            if value_342:
                value_343 = local_t2p_l39_f5e4bdac94_62
                value_344 = value_343 == 0.0
                if value_344:
                    value_346 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                    value_345 = value_346
                else:
                    value_347 = local_t2p_l33_2273933e52_0
                    value_348 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_347, 0.0, True)
                    value_345 = value_348
                return value_345
            else:
                pass
            value_349 = local_t2p_l36_817f2a98e4_3
            value_350 = value_349 == "firstChild"
            value_351 = value_350
            if not value_350:
                value_352 = local_t2p_l36_817f2a98e4_3
                value_353 = value_352 == "lastChild"
                value_351 = value_353
            if value_351:
                value_354 = local_t2p_l33_2273933e52_0
                value_355 = local_t2p_l40_8779ef86a9_68
                if value_355 is None:
                    raise PortableFault(1, None)
                value_356 = value_355._value if not value_355._state else value_355.get()
                value_357 = (value_356._fields[6].get() if value_356._addressed & (1 << 6) else value_356._fields[6])
                if value_357 is None:
                    raise PortableFault(1, None)
                value_358 = value_357._value if not value_357._state else value_357.get()
                value_359 = len(value_358.cells)
                value_360 = int(value_359) & ((1 << 64) - 1)
                value_361 = float(value_360)
                value_362 = value_361 == 0.0
                if value_362:
                    value_364 = -(1.0)
                    value_363 = value_364
                else:
                    value_365 = local_t2p_l40_8779ef86a9_68
                    if value_365 is None:
                        raise PortableFault(1, None)
                    value_366 = value_365._value if not value_365._state else value_365.get()
                    value_367 = (value_366._fields[6].get() if value_366._addressed & (1 << 6) else value_366._fields[6])
                    if value_367 is None:
                        raise PortableFault(1, None)
                    value_368 = value_367._value if not value_367._state else value_367.get()
                    value_369 = local_t2p_l36_817f2a98e4_3
                    value_370 = value_369 == "firstChild"
                    if value_370:
                        value_371 = 0.0
                    else:
                        value_372 = local_t2p_l40_8779ef86a9_68
                        if value_372 is None:
                            raise PortableFault(1, None)
                        value_373 = value_372._value if not value_372._state else value_372.get()
                        value_374 = (value_373._fields[6].get() if value_373._addressed & (1 << 6) else value_373._fields[6])
                        if value_374 is None:
                            raise PortableFault(1, None)
                        value_375 = value_374._value if not value_374._state else value_374.get()
                        value_376 = len(value_375.cells)
                        value_377 = int(value_376) & ((1 << 64) - 1)
                        value_378 = float(value_377)
                        value_379 = value_378 - 1.0
                        value_371 = value_379
                    value_380 = value_371
                    if math.isnan(value_380):
                        value_380 = 0
                    elif math.isinf(value_380):
                        value_380 = ((1 << 64) - 1) if value_380 > 0 else 0
                    else:
                        value_380 = int(value_380)
                    value_381 = int(value_380) & ((1 << 64) - 1)
                    if value_381 < 0 or value_381 >= len(value_368.cells):
                        raise PortableFault(1, None)
                    value_382 = value_368.cells[value_381]
                    value_382 = value_382._value if not value_382._state else value_382.get()
                    value_363 = value_382
                value_383 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_354, value_363, True)
                return value_383
            else:
                pass
            value_384 = local_t2p_l36_817f2a98e4_3
            value_385 = value_384 == "nextSibling"
            value_386 = value_385
            if not value_385:
                value_387 = local_t2p_l36_817f2a98e4_3
                value_388 = value_387 == "previousSibling"
                value_386 = value_388
            if value_386:
                value_389 = local_t2p_l40_8779ef86a9_68
                if value_389 is None:
                    raise PortableFault(1, None)
                value_390 = value_389._value if not value_389._state else value_389.get()
                value_391 = (value_390._fields[5].get() if value_390._addressed & (1 << 5) else value_390._fields[5])
                value_392 = value_391 < 0.0
                if value_392:
                    value_393 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                    return value_393
                else:
                    pass
                value_394 = local_t2p_l33_2273933e52_0
                if value_394 is None:
                    raise PortableFault(1, None)
                value_395 = value_394._value if not value_394._state else value_394.get()
                value_396 = (value_395._fields[0].get() if value_395._addressed & (1 << 0) else value_395._fields[0])
                value_397 = local_t2p_l40_8779ef86a9_68
                if value_397 is None:
                    raise PortableFault(1, None)
                value_398 = value_397._value if not value_397._state else value_397.get()
                value_399 = (value_398._fields[5].get() if value_398._addressed & (1 << 5) else value_398._fields[5])
                value_400 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_396, value_399, True)
                if value_400 is None:
                    raise PortableFault(1, None)
                value_401 = value_400._value if not value_400._state else value_400.get()
                value_402 = (value_401._fields[6].get() if value_401._addressed & (1 << 6) else value_401._fields[6])
                local_t2p_l47_e24738c294_402 = value_402
                local_t2p_l48_6e13c3f6c3_403 = 0.0
                while True:
                    value_405 = local_t2p_l48_6e13c3f6c3_403
                    value_406 = local_t2p_l47_e24738c294_402
                    if value_406 is None:
                        raise PortableFault(1, None)
                    value_407 = value_406._value if not value_406._state else value_406.get()
                    value_408 = len(value_407.cells)
                    value_409 = int(value_408) & ((1 << 64) - 1)
                    value_410 = float(value_409)
                    value_411 = value_405 < value_410
                    value_412 = value_411
                    if not value_412:
                        break
                    try:
                        value_413 = local_t2p_l47_e24738c294_402
                        if value_413 is None:
                            raise PortableFault(1, None)
                        value_414 = value_413._value if not value_413._state else value_413.get()
                        value_415 = local_t2p_l48_6e13c3f6c3_403
                        value_416 = value_415
                        if math.isnan(value_416):
                            value_416 = 0
                        elif math.isinf(value_416):
                            value_416 = ((1 << 64) - 1) if value_416 > 0 else 0
                        else:
                            value_416 = int(value_416)
                        value_417 = int(value_416) & ((1 << 64) - 1)
                        if value_417 < 0 or value_417 >= len(value_414.cells):
                            raise PortableFault(1, None)
                        value_418 = value_414.cells[value_417]
                        value_418 = value_418._value if not value_418._state else value_418.get()
                        value_419 = local_t2p_l39_f5e4bdac94_62
                        value_420 = value_418 == value_419
                        if value_420:
                            value_421 = local_t2p_l36_817f2a98e4_3
                            value_422 = value_421 == "nextSibling"
                            if value_422:
                                value_424 = local_t2p_l48_6e13c3f6c3_403
                                value_425 = value_424 + 1.0
                                value_423 = value_425
                            else:
                                value_426 = local_t2p_l48_6e13c3f6c3_403
                                value_427 = value_426 - 1.0
                                value_423 = value_427
                            local_t2p_l49_dfa465f779_427 = value_423
                            value_429 = local_t2p_l33_2273933e52_0
                            value_430 = local_t2p_l49_dfa465f779_427
                            value_431 = value_430 >= 0.0
                            value_432 = value_431
                            if value_431:
                                value_433 = local_t2p_l49_dfa465f779_427
                                value_434 = local_t2p_l47_e24738c294_402
                                if value_434 is None:
                                    raise PortableFault(1, None)
                                value_435 = value_434._value if not value_434._state else value_434.get()
                                value_436 = len(value_435.cells)
                                value_437 = int(value_436) & ((1 << 64) - 1)
                                value_438 = float(value_437)
                                value_439 = value_433 < value_438
                                value_432 = value_439
                            if value_432:
                                value_441 = local_t2p_l47_e24738c294_402
                                if value_441 is None:
                                    raise PortableFault(1, None)
                                value_442 = value_441._value if not value_441._state else value_441.get()
                                value_443 = local_t2p_l49_dfa465f779_427
                                value_444 = value_443
                                if math.isnan(value_444):
                                    value_444 = 0
                                elif math.isinf(value_444):
                                    value_444 = ((1 << 64) - 1) if value_444 > 0 else 0
                                else:
                                    value_444 = int(value_444)
                                value_445 = int(value_444) & ((1 << 64) - 1)
                                if value_445 < 0 or value_445 >= len(value_442.cells):
                                    raise PortableFault(1, None)
                                value_446 = value_442.cells[value_445]
                                value_446 = value_446._value if not value_446._state else value_446.get()
                                value_440 = value_446
                            else:
                                value_447 = -(1.0)
                                value_440 = value_447
                            value_448 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_429, value_440, True)
                            return value_448
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_449 = local_t2p_l48_6e13c3f6c3_403
                        value_450 = value_449 + 1.0
                        local_t2p_l48_6e13c3f6c3_403 = value_450
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_451 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                return value_451
            else:
                pass
            value_452 = local_t2p_l36_817f2a98e4_3
            value_453 = value_452 == "isConnected"
            if value_453:
                value_454 = local_t2p_l39_f5e4bdac94_62
                local_t2p_l50_a93244f920_454 = value_454
                while True:
                    value_456 = local_t2p_l50_a93244f920_454
                    value_457 = value_456 >= 0.0
                    value_458 = value_457
                    if not value_458:
                        break
                    try:
                        value_459 = local_t2p_l50_a93244f920_454
                        value_460 = value_459 == 0.0
                        if value_460:
                            value_461 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
                            return value_461
                        else:
                            pass
                        value_462 = local_t2p_l33_2273933e52_0
                        if value_462 is None:
                            raise PortableFault(1, None)
                        value_463 = value_462._value if not value_462._state else value_462.get()
                        value_464 = (value_463._fields[0].get() if value_463._addressed & (1 << 0) else value_463._fields[0])
                        value_465 = local_t2p_l50_a93244f920_454
                        value_466 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_464, value_465, True)
                        if value_466 is None:
                            raise PortableFault(1, None)
                        value_467 = value_466._value if not value_466._state else value_466.get()
                        value_468 = (value_467._fields[5].get() if value_467._addressed & (1 << 5) else value_467._fields[5])
                        local_t2p_l50_a93244f920_454 = value_468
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
                value_469 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
                return value_469
            else:
                pass
            value_470 = local_t2p_l36_817f2a98e4_3
            value_471 = value_470 == "nodeName"
            if value_471:
                value_472 = local_t2p_l40_8779ef86a9_68
                if value_472 is None:
                    raise PortableFault(1, None)
                value_473 = value_472._value if not value_472._state else value_472.get()
                value_474 = (value_473._fields[1].get() if value_473._addressed & (1 << 1) else value_473._fields[1])
                value_475 = value_474 == "#documentType"
                if value_475:
                    value_476 = local_t2p_l33_2273933e52_0
                    if value_476 is None:
                        raise PortableFault(1, None)
                    value_477 = value_476._value if not value_476._state else value_476.get()
                    value_478 = (value_477._fields[0].get() if value_477._addressed & (1 << 0) else value_477._fields[0])
                    if value_478 is None:
                        raise PortableFault(1, None)
                    value_479 = value_478._value if not value_478._state else value_478.get()
                    value_480 = (value_479._fields[3].get() if value_479._addressed & (1 << 3) else value_479._fields[3])
                    value_481 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_480, "nodes", True)
                    value_482 = local_t2p_l39_f5e4bdac94_62
                    value_483 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_481, value_482, True)
                    value_484 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_483, "doctype", True)
                    value_485 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_484, "name", True)
                    return value_485
                else:
                    pass
                value_486 = local_t2p_l40_8779ef86a9_68
                if value_486 is None:
                    raise PortableFault(1, None)
                value_487 = value_486._value if not value_486._state else value_486.get()
                value_488 = (value_487._fields[2].get() if value_487._addressed & (1 << 2) else value_487._fields[2])
                value_489 = value_488 != ""
                value_490 = value_489
                if value_489:
                    value_491 = local_t2p_l40_8779ef86a9_68
                    if value_491 is None:
                        raise PortableFault(1, None)
                    value_492 = value_491._value if not value_491._state else value_491.get()
                    value_493 = (value_492._fields[3].get() if value_492._addressed & (1 << 3) else value_492._fields[3])
                    value_494 = value_493 == "http://www.w3.org/1999/xhtml"
                    value_490 = value_494
                if value_490:
                    value_496 = local_t2p_l40_8779ef86a9_68
                    if value_496 is None:
                        raise PortableFault(1, None)
                    value_497 = value_496._value if not value_496._state else value_496.get()
                    value_498 = (value_497._fields[1].get() if value_497._addressed & (1 << 1) else value_497._fields[1])
                    value_499 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba(state, value_498, True)
                    value_495 = value_499
                else:
                    value_500 = local_t2p_l40_8779ef86a9_68
                    if value_500 is None:
                        raise PortableFault(1, None)
                    value_501 = value_500._value if not value_500._state else value_500.get()
                    value_502 = (value_501._fields[1].get() if value_501._addressed & (1 << 1) else value_501._fields[1])
                    value_495 = value_502
                value_503 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_495, True)
                return value_503
            else:
                pass
        else:
            pass
        value_504 = local_t2p_l35_b2aa569bbd_2
        value_505 = value_504 == "Element"
        value_506 = value_505
        if value_505:
            value_507 = local_t2p_l36_817f2a98e4_3
            value_508 = value_507 == "shadowRoot"
            value_506 = value_508
        if value_506:
            value_509 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            return value_509
        else:
            pass
        value_510 = local_t2p_l35_b2aa569bbd_2
        value_511 = value_510 == "Element"
        value_512 = value_511
        if not value_511:
            value_513 = local_t2p_l35_b2aa569bbd_2
            value_514 = value_513 == "Text"
            value_512 = value_514
        value_515 = value_512
        if value_512:
            value_516 = local_t2p_l36_817f2a98e4_3
            value_517 = value_516 == "assignedSlot"
            value_515 = value_517
        if value_515:
            value_518 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            return value_518
        else:
            pass
        value_519 = local_t2p_l35_b2aa569bbd_2
        value_520 = value_519 == "Element"
        value_521 = value_520
        if value_520:
            value_522 = local_t2p_l36_817f2a98e4_3
            value_523 = value_522 == "tagName"
            value_521 = value_523
        if value_521:
            value_524 = local_t2p_l40_8779ef86a9_68
            if value_524 is None:
                raise PortableFault(1, None)
            value_525 = value_524._value if not value_524._state else value_524.get()
            value_526 = (value_525._fields[3].get() if value_525._addressed & (1 << 3) else value_525._fields[3])
            value_527 = value_526 == "http://www.w3.org/1999/xhtml"
            if value_527:
                value_529 = local_t2p_l40_8779ef86a9_68
                if value_529 is None:
                    raise PortableFault(1, None)
                value_530 = value_529._value if not value_529._state else value_529.get()
                value_531 = (value_530._fields[1].get() if value_530._addressed & (1 << 1) else value_530._fields[1])
                value_532 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba(state, value_531, True)
                value_528 = value_532
            else:
                value_533 = local_t2p_l40_8779ef86a9_68
                if value_533 is None:
                    raise PortableFault(1, None)
                value_534 = value_533._value if not value_533._state else value_533.get()
                value_535 = (value_534._fields[1].get() if value_534._addressed & (1 << 1) else value_534._fields[1])
                value_528 = value_535
            value_536 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_528, True)
            return value_536
        else:
            pass
        value_537 = local_t2p_l35_b2aa569bbd_2
        value_538 = value_537 == "Element"
        value_539 = value_538
        if value_538:
            value_540 = local_t2p_l36_817f2a98e4_3
            value_541 = value_540 == "prefix"
            value_539 = value_541
        if value_539:
            value_542 = local_t2p_l40_8779ef86a9_68
            if value_542 is None:
                raise PortableFault(1, None)
            value_543 = value_542._value if not value_542._state else value_542.get()
            value_544 = (value_543._fields[1].get() if value_543._addressed & (1 << 1) else value_543._fields[1])
            value_545 = local_t2p_l40_8779ef86a9_68
            if value_545 is None:
                raise PortableFault(1, None)
            value_546 = value_545._value if not value_545._state else value_545.get()
            value_547 = (value_546._fields[2].get() if value_546._addressed & (1 << 2) else value_546._fields[2])
            value_548 = unit_e4b3e2c7752e.fn_t2p_rt_browser_namespace_ts_jsBrowserPre_c3531421ef(state, value_544, value_547, True)
            local_t2p_l51_495981ac44_548 = value_548
            value_550 = local_t2p_l51_495981ac44_548
            value_551 = value_550 == ""
            if value_551:
                value_553 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_552 = value_553
            else:
                value_554 = local_t2p_l51_495981ac44_548
                value_555 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_554, True)
                value_552 = value_555
            return value_552
        else:
            pass
        value_556 = local_t2p_l35_b2aa569bbd_2
        value_557 = value_556 == "Element"
        value_558 = value_557
        if value_557:
            value_559 = local_t2p_l36_817f2a98e4_3
            value_560 = value_559 == "innerHTML"
            value_558 = value_560
        if value_558:
            value_561 = local_t2p_l33_2273933e52_0
            value_562 = local_t2p_l39_f5e4bdac94_62
            value_563 = fn_t2p_rt_browser_dom_ts_innerMarkup_11098__fc647c0065(state, value_561, value_562, True)
            return value_563
        else:
            pass
        value_564 = local_t2p_l35_b2aa569bbd_2
        value_565 = value_564 == "Element"
        value_566 = value_565
        if value_565:
            value_567 = local_t2p_l36_817f2a98e4_3
            value_568 = value_567 == "namespaceURI"
            value_566 = value_568
        if value_566:
            value_569 = local_t2p_l40_8779ef86a9_68
            if value_569 is None:
                raise PortableFault(1, None)
            value_570 = value_569._value if not value_569._state else value_569.get()
            value_571 = (value_570._fields[3].get() if value_570._addressed & (1 << 3) else value_570._fields[3])
            value_572 = value_571 == ""
            if value_572:
                value_574 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_573 = value_574
            else:
                value_575 = local_t2p_l40_8779ef86a9_68
                if value_575 is None:
                    raise PortableFault(1, None)
                value_576 = value_575._value if not value_575._state else value_575.get()
                value_577 = (value_576._fields[3].get() if value_576._addressed & (1 << 3) else value_576._fields[3])
                value_578 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_577, True)
                value_573 = value_578
            return value_573
        else:
            pass
        value_579 = local_t2p_l35_b2aa569bbd_2
        value_580 = value_579 == "Element"
        value_581 = value_580
        if value_580:
            value_582 = local_t2p_l36_817f2a98e4_3
            value_583 = value_582 == "localName"
            value_581 = value_583
        if value_581:
            value_584 = local_t2p_l40_8779ef86a9_68
            if value_584 is None:
                raise PortableFault(1, None)
            value_585 = value_584._value if not value_584._state else value_584.get()
            value_586 = (value_585._fields[2].get() if value_585._addressed & (1 << 2) else value_585._fields[2])
            value_587 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_586, True)
            return value_587
        else:
            pass
        value_588 = local_t2p_l35_b2aa569bbd_2
        value_589 = value_588 == "Element"
        value_590 = value_589
        if value_589:
            value_591 = local_t2p_l36_817f2a98e4_3
            value_592 = value_591 == "id"
            value_593 = value_592
            if not value_592:
                value_594 = local_t2p_l36_817f2a98e4_3
                value_595 = value_594 == "className"
                value_593 = value_595
            value_590 = value_593
        if value_590:
            value_596 = local_t2p_l33_2273933e52_0
            if value_596 is None:
                raise PortableFault(1, None)
            value_597 = value_596._value if not value_596._state else value_596.get()
            value_598 = (value_597._fields[0].get() if value_597._addressed & (1 << 0) else value_597._fields[0])
            value_599 = local_t2p_l39_f5e4bdac94_62
            value_600 = local_t2p_l36_817f2a98e4_3
            value_601 = value_600 == "id"
            if value_601:
                value_602 = "id"
            else:
                value_602 = "class"
            value_603 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_598, value_599, value_602, True)
            local_t2p_l52_4223434bf1_603 = value_603
            value_605 = local_t2p_l52_4223434bf1_603
            value_606 = value_605.tag
            value_607 = value_606 == 1
            if value_607:
                value_609 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
                value_608 = value_609
            else:
                value_610 = local_t2p_l52_4223434bf1_603
                value_608 = value_610
            return value_608
        else:
            pass
        value_611 = local_t2p_l35_b2aa569bbd_2
        value_612 = "t2p: original DOM getter is not admitted: " + value_611
        value_613 = value_612 + "."
        value_614 = local_t2p_l36_817f2a98e4_3
        value_615 = value_613 + value_614
        value_616 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_615, True)
        return value_616
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_markupEscape_10310_ed02529a4d(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_dom_ts_markupEscape_10310_ed02529a4d"
    if not _by_value:
        local_t2p_l53_5fc9cb59f5_0 = local_t2p_l53_5fc9cb59f5_0._value if not local_t2p_l53_5fc9cb59f5_0._state else local_t2p_l53_5fc9cb59f5_0.get()
        local_t2p_l54_0591951947_1 = local_t2p_l54_0591951947_1._value if not local_t2p_l54_0591951947_1._state else local_t2p_l54_0591951947_1.get()
    try:
        value_3 = local_t2p_l53_5fc9cb59f5_0
        value_4 = value_3.encode('utf-16-le')
        def value_5(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_6 = value_5(value_4)
        local_t2p_l55_88de113ff7_6 = _Cell(value_6)
        value_8 = local_t2p_l55_88de113ff7_6
        value_9 = value_8
        local_t2p_l56_3eec12e389_9 = value_9
        local_t2p_l57_b6d032597d_10 = 0.0
        local_t2p_l58_6c79e4146d_11 = ""
        local_t2p_l59_1390630493_12 = 0.0
        while True:
            value_14 = local_t2p_l59_1390630493_12
            value_15 = local_t2p_l56_3eec12e389_9
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = len(value_16.cells)
            value_18 = int(value_17) & ((1 << 64) - 1)
            value_19 = float(value_18)
            value_20 = value_14 < value_19
            value_21 = value_20
            if not value_21:
                break
            try:
                value_22 = local_t2p_l56_3eec12e389_9
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l59_1390630493_12
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_27 = value_23.cells[value_26]
                value_27 = value_27._value if not value_27._state else value_27.get()
                local_t2p_l60_9f8a8b22eb_27 = value_27
                local_t2p_l61_2f58a2b6a6_28 = ""
                value_30 = local_t2p_l60_9f8a8b22eb_27
                value_31 = value_30 == 38.0
                if value_31:
                    local_t2p_l61_2f58a2b6a6_28 = "&amp;"
                else:
                    value_32 = local_t2p_l60_9f8a8b22eb_27
                    value_33 = value_32 == 160.0
                    if value_33:
                        local_t2p_l61_2f58a2b6a6_28 = "&nbsp;"
                    else:
                        value_34 = local_t2p_l54_0591951947_1
                        value_35 = value_34
                        if value_34:
                            value_36 = local_t2p_l60_9f8a8b22eb_27
                            value_37 = value_36 == 34.0
                            value_35 = value_37
                        if value_35:
                            local_t2p_l61_2f58a2b6a6_28 = "&quot;"
                        else:
                            value_38 = local_t2p_l60_9f8a8b22eb_27
                            value_39 = value_38 == 60.0
                            if value_39:
                                local_t2p_l61_2f58a2b6a6_28 = "&lt;"
                            else:
                                value_40 = local_t2p_l60_9f8a8b22eb_27
                                value_41 = value_40 == 62.0
                                if value_41:
                                    def value_42():
                                        nonlocal local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l57_b6d032597d_10, local_t2p_l58_6c79e4146d_11, local_t2p_l59_1390630493_12, local_t2p_l60_9f8a8b22eb_27, local_t2p_l61_2f58a2b6a6_28
                                        local_t2p_l61_2f58a2b6a6_28 = "&gt;"
                                    value_42()
                                else:
                                    pass
                value_43 = local_t2p_l61_2f58a2b6a6_28
                value_44 = value_43 != ""
                if value_44:
                    value_45 = local_t2p_l58_6c79e4146d_11
                    value_46 = local_t2p_l56_3eec12e389_9
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = local_t2p_l57_b6d032597d_10
                    value_49 = value_48
                    if math.isnan(value_49):
                        value_49 = 0
                    elif math.isinf(value_49):
                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                    else:
                        value_49 = int(value_49)
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    value_51 = local_t2p_l59_1390630493_12
                    value_52 = value_51
                    if math.isnan(value_52):
                        value_52 = 0
                    elif math.isinf(value_52):
                        value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                    else:
                        value_52 = int(value_52)
                    value_53 = int(value_52) & ((1 << 64) - 1)
                    if value_50 < 0 or value_53 < value_50 or value_53 > len(value_47.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_54 = bytearray()
                    for value_55 in range(value_50, value_53):
                        value_56 = value_47.cells[value_55]
                        value_56 = value_56._value if not value_56._state else value_56.get()
                        if not (0 <= value_56 <= 65535) or int(value_56) != value_56:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_57 = int(value_56)
                        value_54.append(value_57 & 255)
                        value_54.append(value_57 >> 8)
                    try:
                        value_58 = value_54.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_59 = local_t2p_l61_2f58a2b6a6_28
                    value_60 = value_58 + value_59
                    value_61 = value_45 + value_60
                    local_t2p_l58_6c79e4146d_11 = value_61
                    value_62 = local_t2p_l59_1390630493_12
                    value_63 = value_62 + 1.0
                    local_t2p_l57_b6d032597d_10 = value_63
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_64 = local_t2p_l59_1390630493_12
                value_65 = value_64 + 1.0
                local_t2p_l59_1390630493_12 = value_65
            except _Continue:
                continue
            except _Break:
                break
        value_66 = local_t2p_l58_6c79e4146d_11
        value_67 = local_t2p_l56_3eec12e389_9
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = local_t2p_l57_b6d032597d_10
        value_70 = value_69
        if math.isnan(value_70):
            value_70 = 0
        elif math.isinf(value_70):
            value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
        else:
            value_70 = int(value_70)
        value_71 = int(value_70) & ((1 << 64) - 1)
        value_72 = local_t2p_l56_3eec12e389_9
        if value_72 is None:
            raise PortableFault(1, None)
        value_73 = value_72._value if not value_72._state else value_72.get()
        value_74 = len(value_73.cells)
        value_75 = int(value_74) & ((1 << 64) - 1)
        value_76 = float(value_75)
        value_77 = value_76
        if math.isnan(value_77):
            value_77 = 0
        elif math.isinf(value_77):
            value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
        else:
            value_77 = int(value_77)
        value_78 = int(value_77) & ((1 << 64) - 1)
        if value_71 < 0 or value_78 < value_71 or value_78 > len(value_68.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_79 = bytearray()
        for value_80 in range(value_71, value_78):
            value_81 = value_68.cells[value_80]
            value_81 = value_81._value if not value_81._state else value_81.get()
            if not (0 <= value_81 <= 65535) or int(value_81) != value_81:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_82 = int(value_81)
            value_79.append(value_82 & 255)
            value_79.append(value_82 >> 8)
        try:
            value_83 = value_79.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_84 = value_66 + value_83
        return value_84
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_voidHtml_10854____f6f3011f1b(state, local_t2p_l62_b3013a9588_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_dom_ts_voidHtml_10854____f6f3011f1b"
    if not _by_value:
        local_t2p_l62_b3013a9588_0 = local_t2p_l62_b3013a9588_0._value if not local_t2p_l62_b3013a9588_0._state else local_t2p_l62_b3013a9588_0.get()
    _leaf_result = None
    value_2 = local_t2p_l62_b3013a9588_0
    value_3 = value_2 == "area"
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l62_b3013a9588_0
        value_6 = value_5 == "base"
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l62_b3013a9588_0
        value_9 = value_8 == "br"
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l62_b3013a9588_0
        value_12 = value_11 == "col"
        value_10 = value_12
    value_13 = value_10
    if not value_10:
        value_14 = local_t2p_l62_b3013a9588_0
        value_15 = value_14 == "embed"
        value_13 = value_15
    value_16 = value_13
    if not value_13:
        value_17 = local_t2p_l62_b3013a9588_0
        value_18 = value_17 == "hr"
        value_16 = value_18
    value_19 = value_16
    if not value_16:
        value_20 = local_t2p_l62_b3013a9588_0
        value_21 = value_20 == "img"
        value_19 = value_21
    value_22 = value_19
    if not value_19:
        value_23 = local_t2p_l62_b3013a9588_0
        value_24 = value_23 == "input"
        value_22 = value_24
    value_25 = value_22
    if not value_22:
        value_26 = local_t2p_l62_b3013a9588_0
        value_27 = value_26 == "link"
        value_25 = value_27
    value_28 = value_25
    if not value_25:
        value_29 = local_t2p_l62_b3013a9588_0
        value_30 = value_29 == "meta"
        value_28 = value_30
    value_31 = value_28
    if not value_28:
        value_32 = local_t2p_l62_b3013a9588_0
        value_33 = value_32 == "param"
        value_31 = value_33
    value_34 = value_31
    if not value_31:
        value_35 = local_t2p_l62_b3013a9588_0
        value_36 = value_35 == "source"
        value_34 = value_36
    value_37 = value_34
    if not value_34:
        value_38 = local_t2p_l62_b3013a9588_0
        value_39 = value_38 == "track"
        value_37 = value_39
    value_40 = value_37
    if not value_37:
        value_41 = local_t2p_l62_b3013a9588_0
        value_42 = value_41 == "wbr"
        value_40 = value_42
    _leaf_result = value_40
    return _leaf_result

_linked_fn_t2p_rt_browser_dom_ts_innerMarkup_11098__fc647c0065 = False
def fn_t2p_rt_browser_dom_ts_innerMarkup_11098__fc647c0065(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_innerMarkup_11098__fc647c0065"
    if not _by_value:
        local_t2p_l63_db453540ac_0 = local_t2p_l63_db453540ac_0._value if not local_t2p_l63_db453540ac_0._state else local_t2p_l63_db453540ac_0.get()
        local_t2p_l64_adcd6ff785_1 = local_t2p_l64_adcd6ff785_1._value if not local_t2p_l64_adcd6ff785_1._state else local_t2p_l64_adcd6ff785_1.get()
    global _linked_fn_t2p_rt_browser_dom_ts_innerMarkup_11098__fc647c0065, unit_978244ecfe9e, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_dom_ts_innerMarkup_11098__fc647c0065:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_dom_ts_innerMarkup_11098__fc647c0065 = True
    try:
        value_3 = local_t2p_l63_db453540ac_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l64_adcd6ff785_1
        value_7 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_6, True)
        local_t2p_l65_f9c133897b_7 = value_7
        value_9 = local_t2p_l65_f9c133897b_7
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[3].get() if value_10._addressed & (1 << 3) else value_10._fields[3])
        value_12 = value_11 != "http://www.w3.org/1999/xhtml"
        if value_12:
            value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: markup needs the original namespace serializer", True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l65_f9c133897b_7
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
        value_17 = fn_t2p_rt_browser_dom_ts_voidHtml_10854____f6f3011f1b(state, value_16, True)
        if value_17:
            value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
            return value_18
        else:
            pass
        value_19 = local_t2p_l64_adcd6ff785_1
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l66_5e235f308e_21 = _Cell(value_21)
        value_23 = local_t2p_l66_5e235f308e_21
        value_24 = value_23
        local_t2p_l67_c324e1f797_24 = value_24
        value_26 = _Cell(0.0)
        value_27 = _Vector([value_26], 1)
        local_t2p_l68_7c1e8a52bd_27 = _Cell(value_27)
        value_29 = local_t2p_l68_7c1e8a52bd_27
        value_30 = value_29
        local_t2p_l69_b7c6e616fa_30 = value_30
        local_t2p_l70_df915044d4_31 = ""
        while True:
            value_33 = local_t2p_l67_c324e1f797_24
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = len(value_34.cells)
            value_36 = int(value_35) & ((1 << 64) - 1)
            value_37 = float(value_36)
            value_38 = value_37 > 0.0
            value_39 = value_38
            if not value_39:
                break
            try:
                value_40 = local_t2p_l67_c324e1f797_24
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = len(value_41.cells)
                value_43 = int(value_42) & ((1 << 64) - 1)
                value_44 = float(value_43)
                value_45 = value_44 - 1.0
                local_t2p_l71_410ee583b3_45 = value_45
                value_47 = local_t2p_l63_db453540ac_0
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                value_50 = local_t2p_l67_c324e1f797_24
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = local_t2p_l71_410ee583b3_45
                value_53 = value_52
                if math.isnan(value_53):
                    value_53 = 0
                elif math.isinf(value_53):
                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                else:
                    value_53 = int(value_53)
                value_54 = int(value_53) & ((1 << 64) - 1)
                if value_54 < 0 or value_54 >= len(value_51.cells):
                    raise PortableFault(1, None)
                value_55 = value_51.cells[value_54]
                value_55 = value_55._value if not value_55._state else value_55.get()
                value_56 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_49, value_55, True)
                local_t2p_l72_8a8b358134_56 = value_56
                value_58 = local_t2p_l72_8a8b358134_56
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = (value_59._fields[9].get() if value_59._addressed & (1 << 9) else value_59._fields[9])
                value_61 = value_60 < 0.0
                if value_61:
                    value_63 = local_t2p_l72_8a8b358134_56
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63._value if not value_63._state else value_63.get()
                    value_65 = (value_64._fields[6].get() if value_64._addressed & (1 << 6) else value_64._fields[6])
                    value_62 = value_65
                else:
                    value_66 = local_t2p_l63_db453540ac_0
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66._value if not value_66._state else value_66.get()
                    value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                    value_69 = local_t2p_l72_8a8b358134_56
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69._value if not value_69._state else value_69.get()
                    value_71 = (value_70._fields[9].get() if value_70._addressed & (1 << 9) else value_70._fields[9])
                    value_72 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_68, value_71, True)
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72._value if not value_72._state else value_72.get()
                    value_74 = (value_73._fields[6].get() if value_73._addressed & (1 << 6) else value_73._fields[6])
                    value_62 = value_74
                local_t2p_l73_0c46b7f83c_74 = value_62
                value_76 = local_t2p_l69_b7c6e616fa_30
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76._value if not value_76._state else value_76.get()
                value_78 = local_t2p_l71_410ee583b3_45
                value_79 = value_78
                if math.isnan(value_79):
                    value_79 = 0
                elif math.isinf(value_79):
                    value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                else:
                    value_79 = int(value_79)
                value_80 = int(value_79) & ((1 << 64) - 1)
                if value_80 < 0 or value_80 >= len(value_77.cells):
                    raise PortableFault(1, None)
                value_81 = value_77.cells[value_80]
                value_81 = value_81._value if not value_81._state else value_81.get()
                local_t2p_l74_dfd2936577_81 = value_81
                value_83 = local_t2p_l74_dfd2936577_81
                value_84 = local_t2p_l73_0c46b7f83c_74
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84._value if not value_84._state else value_84.get()
                value_86 = len(value_85.cells)
                value_87 = int(value_86) & ((1 << 64) - 1)
                value_88 = float(value_87)
                value_89 = value_83 >= value_88
                if value_89:
                    value_90 = local_t2p_l71_410ee583b3_45
                    value_91 = value_90 > 0.0
                    if value_91:
                        value_92 = local_t2p_l70_df915044d4_31
                        value_93 = local_t2p_l72_8a8b358134_56
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93._value if not value_93._state else value_93.get()
                        value_95 = (value_94._fields[2].get() if value_94._addressed & (1 << 2) else value_94._fields[2])
                        value_96 = "</" + value_95
                        value_97 = value_96 + ">"
                        value_98 = value_92 + value_97
                        local_t2p_l70_df915044d4_31 = value_98
                    else:
                        pass
                    value_99 = local_t2p_l67_c324e1f797_24
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99._value if not value_99._state else value_99.get()
                    value_101 = len(value_100.cells)
                    value_102 = int(value_101) & ((1 << 64) - 1)
                    value_103 = value_102 > 0
                    if value_103:
                        value_104 = local_t2p_l67_c324e1f797_24
                        value_105 = local_t2p_l67_c324e1f797_24
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_106 = value_105._value if not value_105._state else value_105.get()
                        value_107 = len(value_106.cells)
                        value_108 = int(value_107) & ((1 << 64) - 1)
                        value_109 = value_108 - 1
                        value_110 = int(value_109) & ((1 << 64) - 1)
                        if value_104 is None:
                            raise PortableFault(1, None)
                        value_111 = value_104._value if not value_104._state else value_104.get()
                        if value_110 < 0 or value_110 > len(value_111.cells):
                            raise PortableFault(1, None)
                        for value_112 in value_111.cells[value_110:]:
                            value_112.clear()
                        del value_111.cells[value_110:]
                    else:
                        pass
                    value_113 = local_t2p_l69_b7c6e616fa_30
                    if value_113 is None:
                        raise PortableFault(1, None)
                    value_114 = value_113._value if not value_113._state else value_113.get()
                    value_115 = len(value_114.cells)
                    value_116 = int(value_115) & ((1 << 64) - 1)
                    value_117 = value_116 > 0
                    if value_117:
                        value_118 = local_t2p_l69_b7c6e616fa_30
                        value_119 = local_t2p_l69_b7c6e616fa_30
                        if value_119 is None:
                            raise PortableFault(1, None)
                        value_120 = value_119._value if not value_119._state else value_119.get()
                        value_121 = len(value_120.cells)
                        value_122 = int(value_121) & ((1 << 64) - 1)
                        value_123 = value_122 - 1
                        value_124 = int(value_123) & ((1 << 64) - 1)
                        if value_118 is None:
                            raise PortableFault(1, None)
                        value_125 = value_118._value if not value_118._state else value_118.get()
                        if value_124 < 0 or value_124 > len(value_125.cells):
                            raise PortableFault(1, None)
                        for value_126 in value_125.cells[value_124:]:
                            value_126.clear()
                        del value_125.cells[value_124:]
                    else:
                        pass
                    raise _Continue()
                else:
                    pass
                value_127 = None
                try:
                    value_129 = local_t2p_l69_b7c6e616fa_30
                    if value_129 is None:
                        raise PortableFault(1, None)
                    value_130 = value_129._value if not value_129._state else value_129.get()
                    value_128 = value_130
                except PortableFault as value_131:
                    value_127 = value_131
                    value_128 = None
                value_132 = local_t2p_l71_410ee583b3_45
                value_133 = value_132
                if math.isnan(value_133):
                    value_133 = 0
                elif math.isinf(value_133):
                    value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                else:
                    value_133 = int(value_133)
                value_134 = int(value_133) & ((1 << 64) - 1)
                value_135 = local_t2p_l74_dfd2936577_81
                value_136 = value_135 + 1.0
                if value_127 is not None:
                    raise value_127
                if value_134 < 0 or value_134 >= len(value_128.cells):
                    raise PortableFault(1, None)
                value_128.cells[value_134].value = value_136
                value_137 = local_t2p_l63_db453540ac_0
                if value_137 is None:
                    raise PortableFault(1, None)
                value_138 = value_137._value if not value_137._state else value_137.get()
                value_139 = (value_138._fields[0].get() if value_138._addressed & (1 << 0) else value_138._fields[0])
                value_140 = local_t2p_l73_0c46b7f83c_74
                if value_140 is None:
                    raise PortableFault(1, None)
                value_141 = value_140._value if not value_140._state else value_140.get()
                value_142 = local_t2p_l74_dfd2936577_81
                value_143 = value_142
                if math.isnan(value_143):
                    value_143 = 0
                elif math.isinf(value_143):
                    value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
                else:
                    value_143 = int(value_143)
                value_144 = int(value_143) & ((1 << 64) - 1)
                if value_144 < 0 or value_144 >= len(value_141.cells):
                    raise PortableFault(1, None)
                value_145 = value_141.cells[value_144]
                value_145 = value_145._value if not value_145._state else value_145.get()
                value_146 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_139, value_145, True)
                local_t2p_l75_8904cfc5f1_146 = value_146
                value_148 = local_t2p_l75_8904cfc5f1_146
                if value_148 is None:
                    raise PortableFault(1, None)
                value_149 = value_148._value if not value_148._state else value_148.get()
                value_150 = (value_149._fields[1].get() if value_149._addressed & (1 << 1) else value_149._fields[1])
                value_151 = value_150 == "#text"
                if value_151:
                    value_152 = local_t2p_l72_8a8b358134_56
                    if value_152 is None:
                        raise PortableFault(1, None)
                    value_153 = value_152._value if not value_152._state else value_152.get()
                    value_154 = (value_153._fields[2].get() if value_153._addressed & (1 << 2) else value_153._fields[2])
                    local_t2p_l76_7abea40ec6_154 = value_154
                    value_156 = local_t2p_l76_7abea40ec6_154
                    value_157 = value_156 == "script"
                    value_158 = value_157
                    if not value_157:
                        value_159 = local_t2p_l76_7abea40ec6_154
                        value_160 = value_159 == "style"
                        value_158 = value_160
                    value_161 = value_158
                    if not value_158:
                        value_162 = local_t2p_l76_7abea40ec6_154
                        value_163 = value_162 == "xmp"
                        value_161 = value_163
                    value_164 = value_161
                    if not value_161:
                        value_165 = local_t2p_l76_7abea40ec6_154
                        value_166 = value_165 == "iframe"
                        value_164 = value_166
                    value_167 = value_164
                    if not value_164:
                        value_168 = local_t2p_l76_7abea40ec6_154
                        value_169 = value_168 == "noembed"
                        value_167 = value_169
                    value_170 = value_167
                    if not value_167:
                        value_171 = local_t2p_l76_7abea40ec6_154
                        value_172 = value_171 == "noframes"
                        value_170 = value_172
                    value_173 = value_170
                    if not value_170:
                        value_174 = local_t2p_l76_7abea40ec6_154
                        value_175 = value_174 == "plaintext"
                        value_173 = value_175
                    local_t2p_l77_93acd82ba8_175 = value_173
                    value_177 = local_t2p_l70_df915044d4_31
                    value_178 = local_t2p_l77_93acd82ba8_175
                    if value_178:
                        value_180 = local_t2p_l75_8904cfc5f1_146
                        if value_180 is None:
                            raise PortableFault(1, None)
                        value_181 = value_180._value if not value_180._state else value_180.get()
                        value_182 = (value_181._fields[4].get() if value_181._addressed & (1 << 4) else value_181._fields[4])
                        value_179 = value_182
                    else:
                        value_183 = local_t2p_l75_8904cfc5f1_146
                        if value_183 is None:
                            raise PortableFault(1, None)
                        value_184 = value_183._value if not value_183._state else value_183.get()
                        value_185 = (value_184._fields[4].get() if value_184._addressed & (1 << 4) else value_184._fields[4])
                        value_186 = fn_t2p_rt_browser_dom_ts_markupEscape_10310_ed02529a4d(state, value_185, False, True)
                        value_179 = value_186
                    value_187 = value_177 + value_179
                    local_t2p_l70_df915044d4_31 = value_187
                else:
                    value_188 = local_t2p_l75_8904cfc5f1_146
                    if value_188 is None:
                        raise PortableFault(1, None)
                    value_189 = value_188._value if not value_188._state else value_188.get()
                    value_190 = (value_189._fields[1].get() if value_189._addressed & (1 << 1) else value_189._fields[1])
                    value_191 = value_190 == "#comment"
                    if value_191:
                        value_192 = local_t2p_l70_df915044d4_31
                        value_193 = local_t2p_l75_8904cfc5f1_146
                        if value_193 is None:
                            raise PortableFault(1, None)
                        value_194 = value_193._value if not value_193._state else value_193.get()
                        value_195 = (value_194._fields[4].get() if value_194._addressed & (1 << 4) else value_194._fields[4])
                        value_196 = "<!--" + value_195
                        value_197 = value_196 + "-->"
                        value_198 = value_192 + value_197
                        local_t2p_l70_df915044d4_31 = value_198
                    else:
                        value_199 = local_t2p_l75_8904cfc5f1_146
                        if value_199 is None:
                            raise PortableFault(1, None)
                        value_200 = value_199._value if not value_199._state else value_199.get()
                        value_201 = (value_200._fields[2].get() if value_200._addressed & (1 << 2) else value_200._fields[2])
                        value_202 = value_201 == ""
                        value_203 = value_202
                        if not value_202:
                            value_204 = local_t2p_l75_8904cfc5f1_146
                            if value_204 is None:
                                raise PortableFault(1, None)
                            value_205 = value_204._value if not value_204._state else value_204.get()
                            value_206 = (value_205._fields[3].get() if value_205._addressed & (1 << 3) else value_205._fields[3])
                            value_207 = value_206 != "http://www.w3.org/1999/xhtml"
                            value_203 = value_207
                        if value_203:
                            value_208 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: markup requires an HTML element", True)
                            return value_208
                        else:
                            pass
                        value_209 = local_t2p_l70_df915044d4_31
                        value_210 = local_t2p_l75_8904cfc5f1_146
                        if value_210 is None:
                            raise PortableFault(1, None)
                        value_211 = value_210._value if not value_210._state else value_210.get()
                        value_212 = (value_211._fields[2].get() if value_211._addressed & (1 << 2) else value_211._fields[2])
                        value_213 = "<" + value_212
                        value_214 = value_209 + value_213
                        local_t2p_l70_df915044d4_31 = value_214
                        local_t2p_l78_74f2c69a00_214 = 0.0
                        while True:
                            value_216 = local_t2p_l78_74f2c69a00_214
                            value_217 = local_t2p_l75_8904cfc5f1_146
                            if value_217 is None:
                                raise PortableFault(1, None)
                            value_218 = value_217._value if not value_217._state else value_217.get()
                            value_219 = (value_218._fields[8].get() if value_218._addressed & (1 << 8) else value_218._fields[8])
                            if value_219 is None:
                                raise PortableFault(1, None)
                            value_220 = value_219._value if not value_219._state else value_219.get()
                            value_221 = len(value_220.cells)
                            value_222 = int(value_221) & ((1 << 64) - 1)
                            value_223 = float(value_222)
                            value_224 = value_216 < value_223
                            value_225 = value_224
                            if not value_225:
                                break
                            try:
                                value_226 = local_t2p_l75_8904cfc5f1_146
                                if value_226 is None:
                                    raise PortableFault(1, None)
                                value_227 = value_226._value if not value_226._state else value_226.get()
                                value_228 = (value_227._fields[8].get() if value_227._addressed & (1 << 8) else value_227._fields[8])
                                if value_228 is None:
                                    raise PortableFault(1, None)
                                value_229 = value_228._value if not value_228._state else value_228.get()
                                value_230 = local_t2p_l78_74f2c69a00_214
                                value_231 = value_230
                                if math.isnan(value_231):
                                    value_231 = 0
                                elif math.isinf(value_231):
                                    value_231 = ((1 << 64) - 1) if value_231 > 0 else 0
                                else:
                                    value_231 = int(value_231)
                                value_232 = int(value_231) & ((1 << 64) - 1)
                                if value_232 < 0 or value_232 >= len(value_229.cells):
                                    raise PortableFault(1, None)
                                value_233 = value_229.cells[value_232]
                                value_233 = value_233._value if not value_233._state else value_233.get()
                                local_t2p_l79_e582939d8a_233 = value_233
                                value_235 = local_t2p_l79_e582939d8a_233
                                if value_235 is None:
                                    raise PortableFault(1, None)
                                value_236 = value_235._value if not value_235._state else value_235.get()
                                value_237 = (value_236._fields[2].get() if value_236._addressed & (1 << 2) else value_236._fields[2])
                                value_238 = value_237 != ""
                                if value_238:
                                    def value_239():
                                        nonlocal local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l70_df915044d4_31, local_t2p_l71_410ee583b3_45, local_t2p_l74_dfd2936577_81, local_t2p_l78_74f2c69a00_214
                                        value_240 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: namespaced attribute serialization is not admitted", True)
                                        return (value_240,)
                                    _forwarded = value_239()
                                    if _forwarded is not None:
                                        return _forwarded[0]
                                else:
                                    pass
                                value_241 = local_t2p_l70_df915044d4_31
                                value_242 = local_t2p_l79_e582939d8a_233
                                if value_242 is None:
                                    raise PortableFault(1, None)
                                value_243 = value_242._value if not value_242._state else value_242.get()
                                value_244 = (value_243._fields[0].get() if value_243._addressed & (1 << 0) else value_243._fields[0])
                                value_245 = " " + value_244
                                value_246 = value_245 + "=\""
                                value_247 = local_t2p_l79_e582939d8a_233
                                if value_247 is None:
                                    raise PortableFault(1, None)
                                value_248 = value_247._value if not value_247._state else value_247.get()
                                value_249 = (value_248._fields[1].get() if value_248._addressed & (1 << 1) else value_248._fields[1])
                                value_250 = fn_t2p_rt_browser_dom_ts_markupEscape_10310_ed02529a4d(state, value_249, True, True)
                                value_251 = value_246 + value_250
                                value_252 = value_251 + "\""
                                value_253 = value_241 + value_252
                                local_t2p_l70_df915044d4_31 = value_253
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_254 = local_t2p_l78_74f2c69a00_214
                                value_255 = value_254 + 1.0
                                local_t2p_l78_74f2c69a00_214 = value_255
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_256 = local_t2p_l70_df915044d4_31
                        value_257 = value_256 + ">"
                        local_t2p_l70_df915044d4_31 = value_257
                        value_258 = local_t2p_l75_8904cfc5f1_146
                        if value_258 is None:
                            raise PortableFault(1, None)
                        value_259 = value_258._value if not value_258._state else value_258.get()
                        value_260 = (value_259._fields[2].get() if value_259._addressed & (1 << 2) else value_259._fields[2])
                        value_261 = fn_t2p_rt_browser_dom_ts_voidHtml_10854____f6f3011f1b(state, value_260, True)
                        value_262 = not (value_261)
                        if value_262:
                            value_263 = local_t2p_l67_c324e1f797_24
                            if value_263 is None:
                                raise PortableFault(1, None)
                            value_264 = value_263._value if not value_263._state else value_263.get()
                            value_265 = local_t2p_l75_8904cfc5f1_146
                            if value_265 is None:
                                raise PortableFault(1, None)
                            value_266 = value_265._value if not value_265._state else value_265.get()
                            value_267 = (value_266._fields[0].get() if value_266._addressed & (1 << 0) else value_266._fields[0])
                            value_268 = value_264.capacity
                            try:
                                value_264.cells.append(_Cell(value_267))
                                value_269 = len(value_264.cells)
                                value_264.capacity = value_268 if value_269 <= value_268 else max(value_269, max(1, value_268 * 2))
                                if value_264.capacity != value_268:
                                    value_264.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                            value_270 = local_t2p_l69_b7c6e616fa_30
                            if value_270 is None:
                                raise PortableFault(1, None)
                            value_271 = value_270._value if not value_270._state else value_270.get()
                            value_272 = value_271.capacity
                            try:
                                value_271.cells.append(_Cell(0.0))
                                value_273 = len(value_271.cells)
                                value_271.capacity = value_272 if value_273 <= value_272 else max(value_273, max(1, value_272 * 2))
                                if value_271.capacity != value_272:
                                    value_271.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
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
        value_274 = local_t2p_l70_df915044d4_31
        value_275 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_274, True)
        return value_275
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_gettable_12681____86fc883d27(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_dom_ts_gettable_12681____86fc883d27"
    if not _by_value:
        local_t2p_l80_57d75c6e32_0 = local_t2p_l80_57d75c6e32_0._value if not local_t2p_l80_57d75c6e32_0._state else local_t2p_l80_57d75c6e32_0.get()
        local_t2p_l81_ac80d6242e_1 = local_t2p_l81_ac80d6242e_1._value if not local_t2p_l81_ac80d6242e_1._state else local_t2p_l81_ac80d6242e_1.get()
    try:
        value_3 = local_t2p_l80_57d75c6e32_0
        value_4 = value_3 == "Element"
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l80_57d75c6e32_0
            value_7 = value_6 == "Text"
            value_5 = value_7
        value_8 = value_5
        if value_5:
            value_9 = local_t2p_l81_ac80d6242e_1
            value_10 = value_9 == "assignedSlot"
            value_8 = value_10
        if value_8:
            return True
        else:
            pass
        value_11 = local_t2p_l80_57d75c6e32_0
        value_12 = value_11 == "Element"
        value_13 = value_12
        if value_12:
            value_14 = local_t2p_l81_ac80d6242e_1
            value_15 = value_14 == "innerHTML"
            value_13 = value_15
        if value_13:
            return True
        else:
            pass
        value_16 = local_t2p_l80_57d75c6e32_0
        value_17 = value_16 == "Document"
        value_18 = value_17
        if value_17:
            value_19 = local_t2p_l81_ac80d6242e_1
            value_20 = value_19 == "documentElement"
            value_21 = value_20
            if not value_20:
                value_22 = local_t2p_l81_ac80d6242e_1
                value_23 = value_22 == "head"
                value_21 = value_23
            value_24 = value_21
            if not value_21:
                value_25 = local_t2p_l81_ac80d6242e_1
                value_26 = value_25 == "body"
                value_24 = value_26
            value_27 = value_24
            if not value_24:
                value_28 = local_t2p_l81_ac80d6242e_1
                value_29 = value_28 == "defaultView"
                value_27 = value_29
            value_30 = value_27
            if not value_27:
                value_31 = local_t2p_l81_ac80d6242e_1
                value_32 = value_31 == "compatMode"
                value_30 = value_32
            value_18 = value_30
        value_33 = value_18
        if not value_18:
            value_34 = local_t2p_l80_57d75c6e32_0
            value_35 = value_34 == "Node"
            value_36 = value_35
            if value_35:
                value_37 = local_t2p_l81_ac80d6242e_1
                value_38 = value_37 == "baseURI"
                value_39 = value_38
                if not value_38:
                    value_40 = local_t2p_l81_ac80d6242e_1
                    value_41 = value_40 == "nodeType"
                    value_39 = value_41
                value_42 = value_39
                if not value_39:
                    value_43 = local_t2p_l81_ac80d6242e_1
                    value_44 = value_43 == "textContent"
                    value_42 = value_44
                value_45 = value_42
                if not value_42:
                    value_46 = local_t2p_l81_ac80d6242e_1
                    value_47 = value_46 == "nodeValue"
                    value_45 = value_47
                value_48 = value_45
                if not value_45:
                    value_49 = local_t2p_l81_ac80d6242e_1
                    value_50 = value_49 == "parentNode"
                    value_48 = value_50
                value_51 = value_48
                if not value_48:
                    value_52 = local_t2p_l81_ac80d6242e_1
                    value_53 = value_52 == "parentElement"
                    value_51 = value_53
                value_54 = value_51
                if not value_51:
                    value_55 = local_t2p_l81_ac80d6242e_1
                    value_56 = value_55 == "ownerDocument"
                    value_54 = value_56
                value_57 = value_54
                if not value_54:
                    value_58 = local_t2p_l81_ac80d6242e_1
                    value_59 = value_58 == "firstChild"
                    value_57 = value_59
                value_60 = value_57
                if not value_57:
                    value_61 = local_t2p_l81_ac80d6242e_1
                    value_62 = value_61 == "lastChild"
                    value_60 = value_62
                value_63 = value_60
                if not value_60:
                    value_64 = local_t2p_l81_ac80d6242e_1
                    value_65 = value_64 == "nextSibling"
                    value_63 = value_65
                value_66 = value_63
                if not value_63:
                    value_67 = local_t2p_l81_ac80d6242e_1
                    value_68 = value_67 == "previousSibling"
                    value_66 = value_68
                value_69 = value_66
                if not value_66:
                    value_70 = local_t2p_l81_ac80d6242e_1
                    value_71 = value_70 == "isConnected"
                    value_69 = value_71
                value_72 = value_69
                if not value_69:
                    value_73 = local_t2p_l81_ac80d6242e_1
                    value_74 = value_73 == "nodeName"
                    value_72 = value_74
                value_36 = value_72
            value_33 = value_36
        value_75 = value_33
        if not value_33:
            value_76 = local_t2p_l80_57d75c6e32_0
            value_77 = value_76 == "Element"
            value_78 = value_77
            if value_77:
                value_79 = local_t2p_l81_ac80d6242e_1
                value_80 = value_79 == "shadowRoot"
                value_81 = value_80
                if not value_80:
                    value_82 = local_t2p_l81_ac80d6242e_1
                    value_83 = value_82 == "id"
                    value_81 = value_83
                value_84 = value_81
                if not value_81:
                    value_85 = local_t2p_l81_ac80d6242e_1
                    value_86 = value_85 == "className"
                    value_84 = value_86
                value_87 = value_84
                if not value_84:
                    value_88 = local_t2p_l81_ac80d6242e_1
                    value_89 = value_88 == "tagName"
                    value_87 = value_89
                value_90 = value_87
                if not value_87:
                    value_91 = local_t2p_l81_ac80d6242e_1
                    value_92 = value_91 == "namespaceURI"
                    value_90 = value_92
                value_93 = value_90
                if not value_90:
                    value_94 = local_t2p_l81_ac80d6242e_1
                    value_95 = value_94 == "localName"
                    value_93 = value_95
                value_96 = value_93
                if not value_93:
                    value_97 = local_t2p_l81_ac80d6242e_1
                    value_98 = value_97 == "prefix"
                    value_96 = value_98
                value_78 = value_96
            value_75 = value_78
        value_99 = value_75
        if not value_75:
            value_100 = local_t2p_l80_57d75c6e32_0
            value_101 = value_100 == "CharacterData"
            value_102 = value_101
            if value_101:
                value_103 = local_t2p_l81_ac80d6242e_1
                value_104 = value_103 == "data"
                value_105 = value_104
                if not value_104:
                    value_106 = local_t2p_l81_ac80d6242e_1
                    value_107 = value_106 == "length"
                    value_105 = value_107
                value_102 = value_105
            value_99 = value_102
        value_108 = value_99
        if not value_99:
            value_109 = local_t2p_l80_57d75c6e32_0
            value_110 = value_109 == "DOMException"
            value_111 = value_110
            if value_110:
                value_112 = local_t2p_l81_ac80d6242e_1
                value_113 = value_112 == "name"
                value_114 = value_113
                if not value_113:
                    value_115 = local_t2p_l81_ac80d6242e_1
                    value_116 = value_115 == "message"
                    value_114 = value_116
                value_117 = value_114
                if not value_114:
                    value_118 = local_t2p_l81_ac80d6242e_1
                    value_119 = value_118 == "code"
                    value_117 = value_119
                value_111 = value_117
            value_108 = value_111
        return value_108
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_space_13687____f3d566cf04(state, local_t2p_l82_620cd159b2_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_dom_ts_space_13687____f3d566cf04"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
    _leaf_result = None
    value_2 = local_t2p_l82_620cd159b2_0
    value_3 = value_2 == 32.0
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l82_620cd159b2_0
        value_6 = value_5 == 9.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l82_620cd159b2_0
        value_9 = value_8 == 10.0
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l82_620cd159b2_0
        value_12 = value_11 == 12.0
        value_10 = value_12
    value_13 = value_10
    if not value_10:
        value_14 = local_t2p_l82_620cd159b2_0
        value_15 = value_14 == 13.0
        value_13 = value_15
    _leaf_result = value_13
    return _leaf_result

def fn_t2p_rt_browser_dom_ts_identifierChar_139_0662e15448(state, local_t2p_l83_8862fa430a_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_dom_ts_identifierChar_139_0662e15448"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
    _leaf_result = None
    value_2 = local_t2p_l83_8862fa430a_0
    value_3 = value_2 == 45.0
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l83_8862fa430a_0
        value_6 = value_5 == 95.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l83_8862fa430a_0
        value_9 = value_8 >= 48.0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l83_8862fa430a_0
            value_12 = value_11 <= 57.0
            value_10 = value_12
        value_7 = value_10
    value_13 = value_7
    if not value_7:
        value_14 = local_t2p_l83_8862fa430a_0
        value_15 = value_14 >= 65.0
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l83_8862fa430a_0
            value_18 = value_17 <= 90.0
            value_16 = value_18
        value_13 = value_16
    value_19 = value_13
    if not value_13:
        value_20 = local_t2p_l83_8862fa430a_0
        value_21 = value_20 >= 97.0
        value_22 = value_21
        if value_21:
            value_23 = local_t2p_l83_8862fa430a_0
            value_24 = value_23 <= 122.0
            value_22 = value_24
        value_19 = value_22
    _leaf_result = value_19
    return _leaf_result

_linked_fn_t2p_rt_browser_dom_ts_selectorList_14104_4080977502 = False
def fn_t2p_rt_browser_dom_ts_selectorList_14104_4080977502(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_selectorList_14104_4080977502"
    if not _by_value:
        local_t2p_l84_b80febd6a6_0 = local_t2p_l84_b80febd6a6_0._value if not local_t2p_l84_b80febd6a6_0._state else local_t2p_l84_b80febd6a6_0.get()
        local_t2p_l85_d19e62c43f_1 = local_t2p_l85_d19e62c43f_1._value if not local_t2p_l85_d19e62c43f_1._state else local_t2p_l85_d19e62c43f_1.get()
    global _linked_fn_t2p_rt_browser_dom_ts_selectorList_14104_4080977502, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_dom_ts_selectorList_14104_4080977502:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_dom_ts_selectorList_14104_4080977502 = True
    try:
        value_3 = local_t2p_l85_d19e62c43f_1
        value_4 = value_3.encode('utf-16-le')
        def value_5(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_6 = value_5(value_4)
        local_t2p_l86_e42fdd540d_6 = _Cell(value_6)
        value_8 = local_t2p_l86_e42fdd540d_6
        value_9 = value_8
        local_t2p_l87_b8501ed3b0_9 = value_9
        value_11 = _Vector([], 0)
        local_t2p_l88_53a4f681e3_11 = _Cell(value_11)
        value_13 = local_t2p_l88_53a4f681e3_11
        value_14 = value_13
        local_t2p_l89_8ab40717a2_14 = value_14
        local_t2p_l90_7eadb0def4_15 = 0.0
        local_t2p_l91_73f9084c56_16 = 0.0
        while True:
            value_18 = True
            if not value_18:
                break
            try:
                while True:
                    value_19 = local_t2p_l90_7eadb0def4_15
                    value_20 = local_t2p_l87_b8501ed3b0_9
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20._value if not value_20._state else value_20.get()
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = value_19 < value_24
                    value_26 = value_25
                    if value_25:
                        value_27 = local_t2p_l87_b8501ed3b0_9
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27._value if not value_27._state else value_27.get()
                        value_29 = local_t2p_l90_7eadb0def4_15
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
                        value_33 = fn_t2p_rt_browser_dom_ts_space_13687____f3d566cf04(state, value_32, True)
                        value_26 = value_33
                    value_34 = value_26
                    if not value_34:
                        break
                    try:
                        def value_35():
                            nonlocal local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l90_7eadb0def4_15, local_t2p_l91_73f9084c56_16
                            value_36 = local_t2p_l90_7eadb0def4_15
                            value_37 = value_36 + 1.0
                            local_t2p_l90_7eadb0def4_15 = value_37
                        value_35()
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
                local_t2p_l92_887e886a3b_37 = False
                local_t2p_l93_bae8f70828_38 = False
                local_t2p_l94_457d2acd90_39 = False
                value_41 = -(1.0)
                local_t2p_l95_83189293b8_41 = value_41
                value_43 = _Vector([], 0)
                local_t2p_l96_15cb31a92e_43 = _Cell(value_43)
                value_45 = local_t2p_l96_15cb31a92e_43
                value_46 = value_45
                local_t2p_l97_710aa6b62f_46 = value_46
                local_t2p_l98_fb80d8a83a_47 = ""
                value_49 = local_t2p_l90_7eadb0def4_15
                value_50 = local_t2p_l87_b8501ed3b0_9
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = len(value_51.cells)
                value_53 = int(value_52) & ((1 << 64) - 1)
                value_54 = float(value_53)
                value_55 = value_49 < value_54
                value_56 = value_55
                if value_55:
                    value_57 = local_t2p_l87_b8501ed3b0_9
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = local_t2p_l90_7eadb0def4_15
                    value_60 = value_59
                    if math.isnan(value_60):
                        value_60 = 0
                    elif math.isinf(value_60):
                        value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                    else:
                        value_60 = int(value_60)
                    value_61 = int(value_60) & ((1 << 64) - 1)
                    if value_61 < 0 or value_61 >= len(value_58.cells):
                        raise PortableFault(1, None)
                    value_62 = value_58.cells[value_61]
                    value_62 = value_62._value if not value_62._state else value_62.get()
                    value_63 = value_62 == 42.0
                    value_56 = value_63
                if value_56:
                    def value_64():
                        nonlocal local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l90_7eadb0def4_15, local_t2p_l91_73f9084c56_16, local_t2p_l92_887e886a3b_37, local_t2p_l93_bae8f70828_38, local_t2p_l94_457d2acd90_39, local_t2p_l95_83189293b8_41, local_t2p_l98_fb80d8a83a_47
                        local_t2p_l98_fb80d8a83a_47 = "*"
                        value_65 = local_t2p_l90_7eadb0def4_15
                        value_66 = value_65 + 1.0
                        local_t2p_l90_7eadb0def4_15 = value_66
                    value_64()
                else:
                    def value_67():
                        nonlocal local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l90_7eadb0def4_15, local_t2p_l91_73f9084c56_16, local_t2p_l92_887e886a3b_37, local_t2p_l93_bae8f70828_38, local_t2p_l94_457d2acd90_39, local_t2p_l95_83189293b8_41, local_t2p_l98_fb80d8a83a_47
                        value_68 = local_t2p_l90_7eadb0def4_15
                        local_t2p_l99_92f082e013_68 = value_68
                        while True:
                            value_70 = local_t2p_l90_7eadb0def4_15
                            value_71 = local_t2p_l87_b8501ed3b0_9
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71._value if not value_71._state else value_71.get()
                            value_73 = len(value_72.cells)
                            value_74 = int(value_73) & ((1 << 64) - 1)
                            value_75 = float(value_74)
                            value_76 = value_70 < value_75
                            value_77 = value_76
                            if value_76:
                                value_78 = local_t2p_l87_b8501ed3b0_9
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78._value if not value_78._state else value_78.get()
                                value_80 = local_t2p_l90_7eadb0def4_15
                                value_81 = value_80
                                if math.isnan(value_81):
                                    value_81 = 0
                                elif math.isinf(value_81):
                                    value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                                else:
                                    value_81 = int(value_81)
                                value_82 = int(value_81) & ((1 << 64) - 1)
                                if value_82 < 0 or value_82 >= len(value_79.cells):
                                    raise PortableFault(1, None)
                                value_83 = value_79.cells[value_82]
                                value_83 = value_83._value if not value_83._state else value_83.get()
                                value_84 = fn_t2p_rt_browser_dom_ts_identifierChar_139_0662e15448(state, value_83, True)
                                value_77 = value_84
                            value_85 = value_77
                            if not value_85:
                                break
                            try:
                                value_86 = local_t2p_l90_7eadb0def4_15
                                value_87 = value_86 + 1.0
                                local_t2p_l90_7eadb0def4_15 = value_87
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
                        value_88 = local_t2p_l90_7eadb0def4_15
                        value_89 = local_t2p_l99_92f082e013_68
                        value_90 = value_88 > value_89
                        if value_90:
                            value_91 = local_t2p_l87_b8501ed3b0_9
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91._value if not value_91._state else value_91.get()
                            value_93 = local_t2p_l99_92f082e013_68
                            value_94 = value_93
                            if math.isnan(value_94):
                                value_94 = 0
                            elif math.isinf(value_94):
                                value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                            else:
                                value_94 = int(value_94)
                            value_95 = int(value_94) & ((1 << 64) - 1)
                            value_96 = local_t2p_l90_7eadb0def4_15
                            value_97 = value_96
                            if math.isnan(value_97):
                                value_97 = 0
                            elif math.isinf(value_97):
                                value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                            else:
                                value_97 = int(value_97)
                            value_98 = int(value_97) & ((1 << 64) - 1)
                            if value_95 < 0 or value_98 < value_95 or value_98 > len(value_92.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_99 = bytearray()
                            for value_100 in range(value_95, value_98):
                                value_101 = value_92.cells[value_100]
                                value_101 = value_101._value if not value_101._state else value_101.get()
                                if not (0 <= value_101 <= 65535) or int(value_101) != value_101:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_102 = int(value_101)
                                value_99.append(value_102 & 255)
                                value_99.append(value_102 >> 8)
                            try:
                                value_103 = value_99.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            local_t2p_l98_fb80d8a83a_47 = value_103
                        else:
                            pass
                    value_67()
                value_104 = _Vector([], 0)
                local_t2p_l100_b145b592de_104 = _Cell(value_104)
                value_106 = local_t2p_l100_b145b592de_104
                value_107 = value_106
                local_t2p_l101_11840e347f_107 = value_107
                while True:
                    value_109 = local_t2p_l90_7eadb0def4_15
                    value_110 = local_t2p_l87_b8501ed3b0_9
                    if value_110 is None:
                        raise PortableFault(1, None)
                    value_111 = value_110._value if not value_110._state else value_110.get()
                    value_112 = len(value_111.cells)
                    value_113 = int(value_112) & ((1 << 64) - 1)
                    value_114 = float(value_113)
                    value_115 = value_109 < value_114
                    value_116 = value_115
                    if value_115:
                        value_117 = local_t2p_l87_b8501ed3b0_9
                        if value_117 is None:
                            raise PortableFault(1, None)
                        value_118 = value_117._value if not value_117._state else value_117.get()
                        value_119 = local_t2p_l90_7eadb0def4_15
                        value_120 = value_119
                        if math.isnan(value_120):
                            value_120 = 0
                        elif math.isinf(value_120):
                            value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
                        else:
                            value_120 = int(value_120)
                        value_121 = int(value_120) & ((1 << 64) - 1)
                        if value_121 < 0 or value_121 >= len(value_118.cells):
                            raise PortableFault(1, None)
                        value_122 = value_118.cells[value_121]
                        value_122 = value_122._value if not value_122._state else value_122.get()
                        value_123 = value_122 == 46.0
                        value_124 = value_123
                        if not value_123:
                            value_125 = local_t2p_l87_b8501ed3b0_9
                            if value_125 is None:
                                raise PortableFault(1, None)
                            value_126 = value_125._value if not value_125._state else value_125.get()
                            value_127 = local_t2p_l90_7eadb0def4_15
                            value_128 = value_127
                            if math.isnan(value_128):
                                value_128 = 0
                            elif math.isinf(value_128):
                                value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                            else:
                                value_128 = int(value_128)
                            value_129 = int(value_128) & ((1 << 64) - 1)
                            if value_129 < 0 or value_129 >= len(value_126.cells):
                                raise PortableFault(1, None)
                            value_130 = value_126.cells[value_129]
                            value_130 = value_130._value if not value_130._state else value_130.get()
                            value_131 = value_130 == 35.0
                            value_124 = value_131
                        value_132 = value_124
                        if not value_124:
                            value_133 = local_t2p_l87_b8501ed3b0_9
                            if value_133 is None:
                                raise PortableFault(1, None)
                            value_134 = value_133._value if not value_133._state else value_133.get()
                            value_135 = local_t2p_l90_7eadb0def4_15
                            value_136 = value_135
                            if math.isnan(value_136):
                                value_136 = 0
                            elif math.isinf(value_136):
                                value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                            else:
                                value_136 = int(value_136)
                            value_137 = int(value_136) & ((1 << 64) - 1)
                            if value_137 < 0 or value_137 >= len(value_134.cells):
                                raise PortableFault(1, None)
                            value_138 = value_134.cells[value_137]
                            value_138 = value_138._value if not value_138._state else value_138.get()
                            value_139 = value_138 == 91.0
                            value_132 = value_139
                        value_140 = value_132
                        if not value_132:
                            value_141 = local_t2p_l87_b8501ed3b0_9
                            if value_141 is None:
                                raise PortableFault(1, None)
                            value_142 = value_141._value if not value_141._state else value_141.get()
                            value_143 = local_t2p_l90_7eadb0def4_15
                            value_144 = value_143
                            if math.isnan(value_144):
                                value_144 = 0
                            elif math.isinf(value_144):
                                value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                            else:
                                value_144 = int(value_144)
                            value_145 = int(value_144) & ((1 << 64) - 1)
                            if value_145 < 0 or value_145 >= len(value_142.cells):
                                raise PortableFault(1, None)
                            value_146 = value_142.cells[value_145]
                            value_146 = value_146._value if not value_146._state else value_146.get()
                            value_147 = value_146 == 58.0
                            value_140 = value_147
                        value_116 = value_140
                    value_148 = value_116
                    if not value_148:
                        break
                    try:
                        def value_149():
                            nonlocal local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l90_7eadb0def4_15, local_t2p_l91_73f9084c56_16, local_t2p_l92_887e886a3b_37, local_t2p_l93_bae8f70828_38, local_t2p_l94_457d2acd90_39, local_t2p_l95_83189293b8_41, local_t2p_l98_fb80d8a83a_47
                            value_150 = local_t2p_l87_b8501ed3b0_9
                            if value_150 is None:
                                raise PortableFault(1, None)
                            value_151 = value_150._value if not value_150._state else value_150.get()
                            value_152 = local_t2p_l90_7eadb0def4_15
                            value_153 = value_152
                            if math.isnan(value_153):
                                value_153 = 0
                            elif math.isinf(value_153):
                                value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                            else:
                                value_153 = int(value_153)
                            value_154 = int(value_153) & ((1 << 64) - 1)
                            if value_154 < 0 or value_154 >= len(value_151.cells):
                                raise PortableFault(1, None)
                            value_155 = value_151.cells[value_154]
                            value_155 = value_155._value if not value_155._state else value_155.get()
                            local_t2p_l102_cfdbf1cea5_155 = value_155
                            value_157 = local_t2p_l90_7eadb0def4_15
                            value_158 = value_157 + 1.0
                            local_t2p_l90_7eadb0def4_15 = value_158
                            value_159 = local_t2p_l102_cfdbf1cea5_155
                            value_160 = value_159 == 91.0
                            if value_160:
                                while True:
                                    value_161 = local_t2p_l90_7eadb0def4_15
                                    value_162 = local_t2p_l87_b8501ed3b0_9
                                    if value_162 is None:
                                        raise PortableFault(1, None)
                                    value_163 = value_162._value if not value_162._state else value_162.get()
                                    value_164 = len(value_163.cells)
                                    value_165 = int(value_164) & ((1 << 64) - 1)
                                    value_166 = float(value_165)
                                    value_167 = value_161 < value_166
                                    value_168 = value_167
                                    if value_167:
                                        value_169 = local_t2p_l87_b8501ed3b0_9
                                        if value_169 is None:
                                            raise PortableFault(1, None)
                                        value_170 = value_169._value if not value_169._state else value_169.get()
                                        value_171 = local_t2p_l90_7eadb0def4_15
                                        value_172 = value_171
                                        if math.isnan(value_172):
                                            value_172 = 0
                                        elif math.isinf(value_172):
                                            value_172 = ((1 << 64) - 1) if value_172 > 0 else 0
                                        else:
                                            value_172 = int(value_172)
                                        value_173 = int(value_172) & ((1 << 64) - 1)
                                        if value_173 < 0 or value_173 >= len(value_170.cells):
                                            raise PortableFault(1, None)
                                        value_174 = value_170.cells[value_173]
                                        value_174 = value_174._value if not value_174._state else value_174.get()
                                        value_175 = fn_t2p_rt_browser_dom_ts_space_13687____f3d566cf04(state, value_174, True)
                                        value_168 = value_175
                                    value_176 = value_168
                                    if not value_176:
                                        break
                                    try:
                                        value_177 = local_t2p_l90_7eadb0def4_15
                                        value_178 = value_177 + 1.0
                                        local_t2p_l90_7eadb0def4_15 = value_178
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
                            else:
                                pass
                            value_179 = local_t2p_l90_7eadb0def4_15
                            local_t2p_l103_c6600a5705_179 = value_179
                            while True:
                                value_181 = local_t2p_l90_7eadb0def4_15
                                value_182 = local_t2p_l87_b8501ed3b0_9
                                if value_182 is None:
                                    raise PortableFault(1, None)
                                value_183 = value_182._value if not value_182._state else value_182.get()
                                value_184 = len(value_183.cells)
                                value_185 = int(value_184) & ((1 << 64) - 1)
                                value_186 = float(value_185)
                                value_187 = value_181 < value_186
                                value_188 = value_187
                                if value_187:
                                    value_189 = local_t2p_l87_b8501ed3b0_9
                                    if value_189 is None:
                                        raise PortableFault(1, None)
                                    value_190 = value_189._value if not value_189._state else value_189.get()
                                    value_191 = local_t2p_l90_7eadb0def4_15
                                    value_192 = value_191
                                    if math.isnan(value_192):
                                        value_192 = 0
                                    elif math.isinf(value_192):
                                        value_192 = ((1 << 64) - 1) if value_192 > 0 else 0
                                    else:
                                        value_192 = int(value_192)
                                    value_193 = int(value_192) & ((1 << 64) - 1)
                                    if value_193 < 0 or value_193 >= len(value_190.cells):
                                        raise PortableFault(1, None)
                                    value_194 = value_190.cells[value_193]
                                    value_194 = value_194._value if not value_194._state else value_194.get()
                                    value_195 = fn_t2p_rt_browser_dom_ts_identifierChar_139_0662e15448(state, value_194, True)
                                    value_188 = value_195
                                value_196 = value_188
                                if not value_196:
                                    break
                                try:
                                    value_197 = local_t2p_l90_7eadb0def4_15
                                    value_198 = value_197 + 1.0
                                    local_t2p_l90_7eadb0def4_15 = value_198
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
                            value_199 = local_t2p_l90_7eadb0def4_15
                            value_200 = local_t2p_l103_c6600a5705_179
                            value_201 = value_199 == value_200
                            if value_201:
                                value_202 = local_t2p_l84_b80febd6a6_0
                                value_203 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_202, "SyntaxError", "Invalid selector", True)
                                raise _Thrown("_exception_e18b50ad06c684", value_203, True)
                            else:
                                pass
                            value_204 = local_t2p_l87_b8501ed3b0_9
                            if value_204 is None:
                                raise PortableFault(1, None)
                            value_205 = value_204._value if not value_204._state else value_204.get()
                            value_206 = local_t2p_l103_c6600a5705_179
                            value_207 = value_206
                            if math.isnan(value_207):
                                value_207 = 0
                            elif math.isinf(value_207):
                                value_207 = ((1 << 64) - 1) if value_207 > 0 else 0
                            else:
                                value_207 = int(value_207)
                            value_208 = int(value_207) & ((1 << 64) - 1)
                            value_209 = local_t2p_l90_7eadb0def4_15
                            value_210 = value_209
                            if math.isnan(value_210):
                                value_210 = 0
                            elif math.isinf(value_210):
                                value_210 = ((1 << 64) - 1) if value_210 > 0 else 0
                            else:
                                value_210 = int(value_210)
                            value_211 = int(value_210) & ((1 << 64) - 1)
                            if value_208 < 0 or value_211 < value_208 or value_211 > len(value_205.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_212 = bytearray()
                            for value_213 in range(value_208, value_211):
                                value_214 = value_205.cells[value_213]
                                value_214 = value_214._value if not value_214._state else value_214.get()
                                if not (0 <= value_214 <= 65535) or int(value_214) != value_214:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_215 = int(value_214)
                                value_212.append(value_215 & 255)
                                value_212.append(value_215 >> 8)
                            try:
                                value_216 = value_212.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            local_t2p_l104_7e36effbcb_216 = value_216
                            value_218 = local_t2p_l102_cfdbf1cea5_155
                            value_219 = value_218 == 58.0
                            if value_219:
                                value_220 = local_t2p_l104_7e36effbcb_216
                                value_221 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_220, True)
                                local_t2p_l105_94afa48e74_221 = value_221
                                value_223 = local_t2p_l105_94afa48e74_221
                                value_224 = value_223 == "scope"
                                if value_224:
                                    local_t2p_l92_887e886a3b_37 = True
                                else:
                                    value_225 = local_t2p_l105_94afa48e74_221
                                    value_226 = value_225 == "focus"
                                    if value_226:
                                        local_t2p_l93_bae8f70828_38 = True
                                    else:
                                        value_227 = local_t2p_l105_94afa48e74_221
                                        value_228 = value_227 == "empty"
                                        if value_228:
                                            local_t2p_l94_457d2acd90_39 = True
                                        else:
                                            value_229 = local_t2p_l105_94afa48e74_221
                                            value_230 = value_229 == "disabled"
                                            value_231 = value_230
                                            if not value_230:
                                                value_232 = local_t2p_l105_94afa48e74_221
                                                value_233 = value_232 == "enabled"
                                                value_231 = value_233
                                            if value_231:
                                                def value_234():
                                                    nonlocal local_t2p_l102_cfdbf1cea5_155, local_t2p_l103_c6600a5705_179, local_t2p_l104_7e36effbcb_216, local_t2p_l105_94afa48e74_221, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l90_7eadb0def4_15, local_t2p_l91_73f9084c56_16, local_t2p_l92_887e886a3b_37, local_t2p_l93_bae8f70828_38, local_t2p_l94_457d2acd90_39, local_t2p_l95_83189293b8_41, local_t2p_l98_fb80d8a83a_47
                                                    value_235 = local_t2p_l105_94afa48e74_221
                                                    value_236 = value_235 == "disabled"
                                                    if value_236:
                                                        value_237 = 1.0
                                                    else:
                                                        value_237 = 0.0
                                                    local_t2p_l106_ce297db04e_237 = value_237
                                                    value_239 = local_t2p_l95_83189293b8_41
                                                    value_240 = value_239 < 0.0
                                                    value_241 = value_240
                                                    if not value_240:
                                                        value_242 = local_t2p_l95_83189293b8_41
                                                        value_243 = local_t2p_l106_ce297db04e_237
                                                        value_244 = value_242 == value_243
                                                        value_241 = value_244
                                                    if value_241:
                                                        value_246 = local_t2p_l106_ce297db04e_237
                                                        value_245 = value_246
                                                    else:
                                                        value_245 = 2.0
                                                    local_t2p_l95_83189293b8_41 = value_245
                                                value_234()
                                            else:
                                                def value_247():
                                                    nonlocal local_t2p_l102_cfdbf1cea5_155, local_t2p_l103_c6600a5705_179, local_t2p_l104_7e36effbcb_216, local_t2p_l105_94afa48e74_221, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l90_7eadb0def4_15, local_t2p_l91_73f9084c56_16, local_t2p_l92_887e886a3b_37, local_t2p_l93_bae8f70828_38, local_t2p_l94_457d2acd90_39, local_t2p_l95_83189293b8_41, local_t2p_l98_fb80d8a83a_47
                                                    value_248 = local_t2p_l105_94afa48e74_221
                                                    value_249 = value_248 == "not"
                                                    if value_249:
                                                        value_250 = local_t2p_l90_7eadb0def4_15
                                                        value_251 = local_t2p_l87_b8501ed3b0_9
                                                        if value_251 is None:
                                                            raise PortableFault(1, None)
                                                        value_252 = value_251._value if not value_251._state else value_251.get()
                                                        value_253 = len(value_252.cells)
                                                        value_254 = int(value_253) & ((1 << 64) - 1)
                                                        value_255 = float(value_254)
                                                        value_256 = value_250 >= value_255
                                                        value_257 = value_256
                                                        if not value_256:
                                                            value_258 = local_t2p_l87_b8501ed3b0_9
                                                            if value_258 is None:
                                                                raise PortableFault(1, None)
                                                            value_259 = value_258._value if not value_258._state else value_258.get()
                                                            value_260 = local_t2p_l90_7eadb0def4_15
                                                            value_261 = value_260
                                                            if math.isnan(value_261):
                                                                value_261 = 0
                                                            elif math.isinf(value_261):
                                                                value_261 = ((1 << 64) - 1) if value_261 > 0 else 0
                                                            else:
                                                                value_261 = int(value_261)
                                                            value_262 = int(value_261) & ((1 << 64) - 1)
                                                            if value_262 < 0 or value_262 >= len(value_259.cells):
                                                                raise PortableFault(1, None)
                                                            value_263 = value_259.cells[value_262]
                                                            value_263 = value_263._value if not value_263._state else value_263.get()
                                                            value_264 = value_263 != 40.0
                                                            value_257 = value_264
                                                        if value_257:
                                                            value_265 = local_t2p_l84_b80febd6a6_0
                                                            value_266 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_265, "SyntaxError", "Invalid selector", True)
                                                            raise _Thrown("_exception_e18b50ad06c684", value_266, True)
                                                        else:
                                                            pass
                                                        value_267 = local_t2p_l90_7eadb0def4_15
                                                        value_268 = value_267 + 1.0
                                                        local_t2p_l90_7eadb0def4_15 = value_268
                                                        value_269 = local_t2p_l90_7eadb0def4_15
                                                        local_t2p_l107_4e12ac27c8_269 = value_269
                                                        local_t2p_l108_d9cd7b3475_270 = 0.0
                                                        local_t2p_l109_9cb708f1bd_271 = 1.0
                                                        while True:
                                                            value_273 = local_t2p_l90_7eadb0def4_15
                                                            value_274 = local_t2p_l87_b8501ed3b0_9
                                                            if value_274 is None:
                                                                raise PortableFault(1, None)
                                                            value_275 = value_274._value if not value_274._state else value_274.get()
                                                            value_276 = len(value_275.cells)
                                                            value_277 = int(value_276) & ((1 << 64) - 1)
                                                            value_278 = float(value_277)
                                                            value_279 = value_273 < value_278
                                                            value_280 = value_279
                                                            if not value_280:
                                                                break
                                                            try:
                                                                value_281 = local_t2p_l87_b8501ed3b0_9
                                                                if value_281 is None:
                                                                    raise PortableFault(1, None)
                                                                value_282 = value_281._value if not value_281._state else value_281.get()
                                                                value_283 = local_t2p_l90_7eadb0def4_15
                                                                value_284 = value_283
                                                                if math.isnan(value_284):
                                                                    value_284 = 0
                                                                elif math.isinf(value_284):
                                                                    value_284 = ((1 << 64) - 1) if value_284 > 0 else 0
                                                                else:
                                                                    value_284 = int(value_284)
                                                                value_285 = int(value_284) & ((1 << 64) - 1)
                                                                if value_285 < 0 or value_285 >= len(value_282.cells):
                                                                    raise PortableFault(1, None)
                                                                value_286 = value_282.cells[value_285]
                                                                value_286 = value_286._value if not value_286._state else value_286.get()
                                                                local_t2p_l110_ea352cdc7a_286 = value_286
                                                                value_288 = local_t2p_l110_ea352cdc7a_286
                                                                value_289 = value_288 == 92.0
                                                                if value_289:
                                                                    value_290 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS selector escapes need tokenization", True)
                                                                else:
                                                                    pass
                                                                value_291 = local_t2p_l108_d9cd7b3475_270
                                                                value_292 = value_291 != 0.0
                                                                if value_292:
                                                                    value_293 = local_t2p_l108_d9cd7b3475_270
                                                                    value_294 = local_t2p_l110_ea352cdc7a_286
                                                                    value_295 = value_293 == value_294
                                                                    if value_295:
                                                                        local_t2p_l108_d9cd7b3475_270 = 0.0
                                                                    else:
                                                                        pass
                                                                else:
                                                                    value_296 = local_t2p_l110_ea352cdc7a_286
                                                                    value_297 = value_296 == 34.0
                                                                    value_298 = value_297
                                                                    if not value_297:
                                                                        value_299 = local_t2p_l110_ea352cdc7a_286
                                                                        value_300 = value_299 == 39.0
                                                                        value_298 = value_300
                                                                    if value_298:
                                                                        value_301 = local_t2p_l110_ea352cdc7a_286
                                                                        local_t2p_l108_d9cd7b3475_270 = value_301
                                                                    else:
                                                                        value_302 = local_t2p_l110_ea352cdc7a_286
                                                                        value_303 = value_302 == 40.0
                                                                        if value_303:
                                                                            def value_304():
                                                                                nonlocal local_t2p_l102_cfdbf1cea5_155, local_t2p_l103_c6600a5705_179, local_t2p_l104_7e36effbcb_216, local_t2p_l105_94afa48e74_221, local_t2p_l107_4e12ac27c8_269, local_t2p_l108_d9cd7b3475_270, local_t2p_l109_9cb708f1bd_271, local_t2p_l110_ea352cdc7a_286, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l90_7eadb0def4_15, local_t2p_l91_73f9084c56_16, local_t2p_l92_887e886a3b_37, local_t2p_l93_bae8f70828_38, local_t2p_l94_457d2acd90_39, local_t2p_l95_83189293b8_41, local_t2p_l98_fb80d8a83a_47
                                                                                value_305 = local_t2p_l109_9cb708f1bd_271
                                                                                value_306 = value_305 + 1.0
                                                                                local_t2p_l109_9cb708f1bd_271 = value_306
                                                                            value_304()
                                                                        else:
                                                                            def value_307():
                                                                                nonlocal local_t2p_l102_cfdbf1cea5_155, local_t2p_l103_c6600a5705_179, local_t2p_l104_7e36effbcb_216, local_t2p_l105_94afa48e74_221, local_t2p_l107_4e12ac27c8_269, local_t2p_l108_d9cd7b3475_270, local_t2p_l109_9cb708f1bd_271, local_t2p_l110_ea352cdc7a_286, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l90_7eadb0def4_15, local_t2p_l91_73f9084c56_16, local_t2p_l92_887e886a3b_37, local_t2p_l93_bae8f70828_38, local_t2p_l94_457d2acd90_39, local_t2p_l95_83189293b8_41, local_t2p_l98_fb80d8a83a_47
                                                                                value_308 = local_t2p_l110_ea352cdc7a_286
                                                                                value_309 = value_308 == 41.0
                                                                                if value_309:
                                                                                    value_310 = local_t2p_l109_9cb708f1bd_271
                                                                                    value_311 = value_310 - 1.0
                                                                                    local_t2p_l109_9cb708f1bd_271 = value_311
                                                                                    value_312 = local_t2p_l109_9cb708f1bd_271
                                                                                    value_313 = value_312 == 0.0
                                                                                    if value_313:
                                                                                        raise _Break()
                                                                                    else:
                                                                                        pass
                                                                                else:
                                                                                    pass
                                                                            value_307()
                                                                value_314 = local_t2p_l90_7eadb0def4_15
                                                                value_315 = value_314 + 1.0
                                                                local_t2p_l90_7eadb0def4_15 = value_315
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
                                                        value_316 = local_t2p_l90_7eadb0def4_15
                                                        value_317 = local_t2p_l87_b8501ed3b0_9
                                                        if value_317 is None:
                                                            raise PortableFault(1, None)
                                                        value_318 = value_317._value if not value_317._state else value_317.get()
                                                        value_319 = len(value_318.cells)
                                                        value_320 = int(value_319) & ((1 << 64) - 1)
                                                        value_321 = float(value_320)
                                                        value_322 = value_316 == value_321
                                                        if value_322:
                                                            value_323 = local_t2p_l84_b80febd6a6_0
                                                            value_324 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_323, "SyntaxError", "Invalid selector", True)
                                                            raise _Thrown("_exception_e18b50ad06c684", value_324, True)
                                                        else:
                                                            pass
                                                        value_325 = local_t2p_l97_710aa6b62f_46
                                                        if value_325 is None:
                                                            raise PortableFault(1, None)
                                                        value_326 = value_325._value if not value_325._state else value_325.get()
                                                        value_327 = local_t2p_l84_b80febd6a6_0
                                                        value_328 = local_t2p_l87_b8501ed3b0_9
                                                        if value_328 is None:
                                                            raise PortableFault(1, None)
                                                        value_329 = value_328._value if not value_328._state else value_328.get()
                                                        value_330 = local_t2p_l107_4e12ac27c8_269
                                                        value_331 = value_330
                                                        if math.isnan(value_331):
                                                            value_331 = 0
                                                        elif math.isinf(value_331):
                                                            value_331 = ((1 << 64) - 1) if value_331 > 0 else 0
                                                        else:
                                                            value_331 = int(value_331)
                                                        value_332 = int(value_331) & ((1 << 64) - 1)
                                                        value_333 = local_t2p_l90_7eadb0def4_15
                                                        value_334 = value_333
                                                        if math.isnan(value_334):
                                                            value_334 = 0
                                                        elif math.isinf(value_334):
                                                            value_334 = ((1 << 64) - 1) if value_334 > 0 else 0
                                                        else:
                                                            value_334 = int(value_334)
                                                        value_335 = int(value_334) & ((1 << 64) - 1)
                                                        if value_332 < 0 or value_335 < value_332 or value_335 > len(value_329.cells):
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_336 = bytearray()
                                                        for value_337 in range(value_332, value_335):
                                                            value_338 = value_329.cells[value_337]
                                                            value_338 = value_338._value if not value_338._state else value_338.get()
                                                            if not (0 <= value_338 <= 65535) or int(value_338) != value_338:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_339 = int(value_338)
                                                            value_336.append(value_339 & 255)
                                                            value_336.append(value_339 >> 8)
                                                        try:
                                                            value_340 = value_336.decode('utf-16-le')
                                                        except UnicodeDecodeError:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_341 = fn_t2p_rt_browser_dom_ts_selectorList_14104_4080977502(state, value_327, value_340, True)
                                                        value_342 = value_326.capacity
                                                        try:
                                                            value_326.cells.append(_Cell(value_341))
                                                            value_343 = len(value_326.cells)
                                                            value_326.capacity = value_342 if value_343 <= value_342 else max(value_343, max(1, value_342 * 2))
                                                            if value_326.capacity != value_342:
                                                                value_326.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                        value_344 = local_t2p_l90_7eadb0def4_15
                                                        value_345 = value_344 + 1.0
                                                        local_t2p_l90_7eadb0def4_15 = value_345
                                                    else:
                                                        value_346 = local_t2p_l104_7e36effbcb_216
                                                        value_347 = "t2p: DOM query pseudo-class needs its browser state: " + value_346
                                                        value_348 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_347, True)
                                                value_247()
                                raise _Continue()
                            else:
                                pass
                            value_349 = local_t2p_l102_cfdbf1cea5_155
                            value_350 = value_349 != 91.0
                            if value_350:
                                value_351 = local_t2p_l101_11840e347f_107
                                if value_351 is None:
                                    raise PortableFault(1, None)
                                value_352 = value_351._value if not value_351._state else value_351.get()
                                value_353 = local_t2p_l102_cfdbf1cea5_155
                                value_354 = value_353 == 46.0
                                if value_354:
                                    value_355 = "class"
                                else:
                                    value_355 = "id"
                                value_356 = local_t2p_l102_cfdbf1cea5_155
                                value_357 = value_356 == 46.0
                                if value_357:
                                    value_358 = "word"
                                else:
                                    value_358 = "equal"
                                value_359 = local_t2p_l104_7e36effbcb_216
                                value_360 = Type_t2p_rt_browser_dom_ts_SimpleFilter_13767_4f40a44673(value_355, value_358, value_359)
                                local_t2p_l111_90fcc95819_360 = _Cell(value_360)
                                value_362 = local_t2p_l111_90fcc95819_360
                                value_363 = value_362
                                value_364 = value_352.capacity
                                try:
                                    value_352.cells.append(_Cell(value_363))
                                    value_365 = len(value_352.cells)
                                    value_352.capacity = value_364 if value_365 <= value_364 else max(value_365, max(1, value_364 * 2))
                                    if value_352.capacity != value_364:
                                        value_352.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                                raise _Continue()
                            else:
                                pass
                            while True:
                                value_366 = local_t2p_l90_7eadb0def4_15
                                value_367 = local_t2p_l87_b8501ed3b0_9
                                if value_367 is None:
                                    raise PortableFault(1, None)
                                value_368 = value_367._value if not value_367._state else value_367.get()
                                value_369 = len(value_368.cells)
                                value_370 = int(value_369) & ((1 << 64) - 1)
                                value_371 = float(value_370)
                                value_372 = value_366 < value_371
                                value_373 = value_372
                                if value_372:
                                    value_374 = local_t2p_l87_b8501ed3b0_9
                                    if value_374 is None:
                                        raise PortableFault(1, None)
                                    value_375 = value_374._value if not value_374._state else value_374.get()
                                    value_376 = local_t2p_l90_7eadb0def4_15
                                    value_377 = value_376
                                    if math.isnan(value_377):
                                        value_377 = 0
                                    elif math.isinf(value_377):
                                        value_377 = ((1 << 64) - 1) if value_377 > 0 else 0
                                    else:
                                        value_377 = int(value_377)
                                    value_378 = int(value_377) & ((1 << 64) - 1)
                                    if value_378 < 0 or value_378 >= len(value_375.cells):
                                        raise PortableFault(1, None)
                                    value_379 = value_375.cells[value_378]
                                    value_379 = value_379._value if not value_379._state else value_379.get()
                                    value_380 = fn_t2p_rt_browser_dom_ts_space_13687____f3d566cf04(state, value_379, True)
                                    value_373 = value_380
                                value_381 = value_373
                                if not value_381:
                                    break
                                try:
                                    value_382 = local_t2p_l90_7eadb0def4_15
                                    value_383 = value_382 + 1.0
                                    local_t2p_l90_7eadb0def4_15 = value_383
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
                            local_t2p_l112_d2555c70f0_383 = "present"
                            local_t2p_l113_2af19f2002_384 = ""
                            value_386 = local_t2p_l90_7eadb0def4_15
                            value_387 = local_t2p_l87_b8501ed3b0_9
                            if value_387 is None:
                                raise PortableFault(1, None)
                            value_388 = value_387._value if not value_387._state else value_387.get()
                            value_389 = len(value_388.cells)
                            value_390 = int(value_389) & ((1 << 64) - 1)
                            value_391 = float(value_390)
                            value_392 = value_386 < value_391
                            value_393 = value_392
                            if value_392:
                                value_394 = local_t2p_l87_b8501ed3b0_9
                                if value_394 is None:
                                    raise PortableFault(1, None)
                                value_395 = value_394._value if not value_394._state else value_394.get()
                                value_396 = local_t2p_l90_7eadb0def4_15
                                value_397 = value_396
                                if math.isnan(value_397):
                                    value_397 = 0
                                elif math.isinf(value_397):
                                    value_397 = ((1 << 64) - 1) if value_397 > 0 else 0
                                else:
                                    value_397 = int(value_397)
                                value_398 = int(value_397) & ((1 << 64) - 1)
                                if value_398 < 0 or value_398 >= len(value_395.cells):
                                    raise PortableFault(1, None)
                                value_399 = value_395.cells[value_398]
                                value_399 = value_399._value if not value_399._state else value_399.get()
                                value_400 = value_399 == 61.0
                                value_393 = value_400
                            if value_393:
                                local_t2p_l112_d2555c70f0_383 = "equal"
                                value_401 = local_t2p_l90_7eadb0def4_15
                                value_402 = value_401 + 1.0
                                local_t2p_l90_7eadb0def4_15 = value_402
                                while True:
                                    value_403 = local_t2p_l90_7eadb0def4_15
                                    value_404 = local_t2p_l87_b8501ed3b0_9
                                    if value_404 is None:
                                        raise PortableFault(1, None)
                                    value_405 = value_404._value if not value_404._state else value_404.get()
                                    value_406 = len(value_405.cells)
                                    value_407 = int(value_406) & ((1 << 64) - 1)
                                    value_408 = float(value_407)
                                    value_409 = value_403 < value_408
                                    value_410 = value_409
                                    if value_409:
                                        value_411 = local_t2p_l87_b8501ed3b0_9
                                        if value_411 is None:
                                            raise PortableFault(1, None)
                                        value_412 = value_411._value if not value_411._state else value_411.get()
                                        value_413 = local_t2p_l90_7eadb0def4_15
                                        value_414 = value_413
                                        if math.isnan(value_414):
                                            value_414 = 0
                                        elif math.isinf(value_414):
                                            value_414 = ((1 << 64) - 1) if value_414 > 0 else 0
                                        else:
                                            value_414 = int(value_414)
                                        value_415 = int(value_414) & ((1 << 64) - 1)
                                        if value_415 < 0 or value_415 >= len(value_412.cells):
                                            raise PortableFault(1, None)
                                        value_416 = value_412.cells[value_415]
                                        value_416 = value_416._value if not value_416._state else value_416.get()
                                        value_417 = fn_t2p_rt_browser_dom_ts_space_13687____f3d566cf04(state, value_416, True)
                                        value_410 = value_417
                                    value_418 = value_410
                                    if not value_418:
                                        break
                                    try:
                                        value_419 = local_t2p_l90_7eadb0def4_15
                                        value_420 = value_419 + 1.0
                                        local_t2p_l90_7eadb0def4_15 = value_420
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
                                value_421 = local_t2p_l90_7eadb0def4_15
                                value_422 = local_t2p_l87_b8501ed3b0_9
                                if value_422 is None:
                                    raise PortableFault(1, None)
                                value_423 = value_422._value if not value_422._state else value_422.get()
                                value_424 = len(value_423.cells)
                                value_425 = int(value_424) & ((1 << 64) - 1)
                                value_426 = float(value_425)
                                value_427 = value_421 < value_426
                                value_428 = value_427
                                if value_427:
                                    value_429 = local_t2p_l87_b8501ed3b0_9
                                    if value_429 is None:
                                        raise PortableFault(1, None)
                                    value_430 = value_429._value if not value_429._state else value_429.get()
                                    value_431 = local_t2p_l90_7eadb0def4_15
                                    value_432 = value_431
                                    if math.isnan(value_432):
                                        value_432 = 0
                                    elif math.isinf(value_432):
                                        value_432 = ((1 << 64) - 1) if value_432 > 0 else 0
                                    else:
                                        value_432 = int(value_432)
                                    value_433 = int(value_432) & ((1 << 64) - 1)
                                    if value_433 < 0 or value_433 >= len(value_430.cells):
                                        raise PortableFault(1, None)
                                    value_434 = value_430.cells[value_433]
                                    value_434 = value_434._value if not value_434._state else value_434.get()
                                    value_435 = value_434 == 34.0
                                    value_436 = value_435
                                    if not value_435:
                                        value_437 = local_t2p_l87_b8501ed3b0_9
                                        if value_437 is None:
                                            raise PortableFault(1, None)
                                        value_438 = value_437._value if not value_437._state else value_437.get()
                                        value_439 = local_t2p_l90_7eadb0def4_15
                                        value_440 = value_439
                                        if math.isnan(value_440):
                                            value_440 = 0
                                        elif math.isinf(value_440):
                                            value_440 = ((1 << 64) - 1) if value_440 > 0 else 0
                                        else:
                                            value_440 = int(value_440)
                                        value_441 = int(value_440) & ((1 << 64) - 1)
                                        if value_441 < 0 or value_441 >= len(value_438.cells):
                                            raise PortableFault(1, None)
                                        value_442 = value_438.cells[value_441]
                                        value_442 = value_442._value if not value_442._state else value_442.get()
                                        value_443 = value_442 == 39.0
                                        value_436 = value_443
                                    value_428 = value_436
                                if value_428:
                                    value_445 = local_t2p_l87_b8501ed3b0_9
                                    if value_445 is None:
                                        raise PortableFault(1, None)
                                    value_446 = value_445._value if not value_445._state else value_445.get()
                                    value_447 = local_t2p_l90_7eadb0def4_15
                                    value_448 = value_447
                                    if math.isnan(value_448):
                                        value_448 = 0
                                    elif math.isinf(value_448):
                                        value_448 = ((1 << 64) - 1) if value_448 > 0 else 0
                                    else:
                                        value_448 = int(value_448)
                                    value_449 = int(value_448) & ((1 << 64) - 1)
                                    if value_449 < 0 or value_449 >= len(value_446.cells):
                                        raise PortableFault(1, None)
                                    value_450 = value_446.cells[value_449]
                                    value_450 = value_450._value if not value_450._state else value_450.get()
                                    value_444 = value_450
                                else:
                                    value_444 = 0.0
                                local_t2p_l114_c1b047f1d0_450 = value_444
                                value_452 = local_t2p_l114_c1b047f1d0_450
                                value_453 = value_452 != 0.0
                                if value_453:
                                    value_454 = local_t2p_l90_7eadb0def4_15
                                    value_455 = value_454 + 1.0
                                    local_t2p_l90_7eadb0def4_15 = value_455
                                else:
                                    pass
                                value_456 = local_t2p_l90_7eadb0def4_15
                                local_t2p_l115_7d3eede67d_456 = value_456
                                while True:
                                    value_458 = local_t2p_l90_7eadb0def4_15
                                    value_459 = local_t2p_l87_b8501ed3b0_9
                                    if value_459 is None:
                                        raise PortableFault(1, None)
                                    value_460 = value_459._value if not value_459._state else value_459.get()
                                    value_461 = len(value_460.cells)
                                    value_462 = int(value_461) & ((1 << 64) - 1)
                                    value_463 = float(value_462)
                                    value_464 = value_458 < value_463
                                    value_465 = value_464
                                    if value_464:
                                        value_466 = local_t2p_l114_c1b047f1d0_450
                                        value_467 = value_466 != 0.0
                                        if value_467:
                                            value_469 = local_t2p_l87_b8501ed3b0_9
                                            if value_469 is None:
                                                raise PortableFault(1, None)
                                            value_470 = value_469._value if not value_469._state else value_469.get()
                                            value_471 = local_t2p_l90_7eadb0def4_15
                                            value_472 = value_471
                                            if math.isnan(value_472):
                                                value_472 = 0
                                            elif math.isinf(value_472):
                                                value_472 = ((1 << 64) - 1) if value_472 > 0 else 0
                                            else:
                                                value_472 = int(value_472)
                                            value_473 = int(value_472) & ((1 << 64) - 1)
                                            if value_473 < 0 or value_473 >= len(value_470.cells):
                                                raise PortableFault(1, None)
                                            value_474 = value_470.cells[value_473]
                                            value_474 = value_474._value if not value_474._state else value_474.get()
                                            value_475 = local_t2p_l114_c1b047f1d0_450
                                            value_476 = value_474 != value_475
                                            value_468 = value_476
                                        else:
                                            value_477 = local_t2p_l87_b8501ed3b0_9
                                            if value_477 is None:
                                                raise PortableFault(1, None)
                                            value_478 = value_477._value if not value_477._state else value_477.get()
                                            value_479 = local_t2p_l90_7eadb0def4_15
                                            value_480 = value_479
                                            if math.isnan(value_480):
                                                value_480 = 0
                                            elif math.isinf(value_480):
                                                value_480 = ((1 << 64) - 1) if value_480 > 0 else 0
                                            else:
                                                value_480 = int(value_480)
                                            value_481 = int(value_480) & ((1 << 64) - 1)
                                            if value_481 < 0 or value_481 >= len(value_478.cells):
                                                raise PortableFault(1, None)
                                            value_482 = value_478.cells[value_481]
                                            value_482 = value_482._value if not value_482._state else value_482.get()
                                            value_483 = fn_t2p_rt_browser_dom_ts_identifierChar_139_0662e15448(state, value_482, True)
                                            value_468 = value_483
                                        value_465 = value_468
                                    value_484 = value_465
                                    if not value_484:
                                        break
                                    try:
                                        value_485 = local_t2p_l87_b8501ed3b0_9
                                        if value_485 is None:
                                            raise PortableFault(1, None)
                                        value_486 = value_485._value if not value_485._state else value_485.get()
                                        value_487 = local_t2p_l90_7eadb0def4_15
                                        value_488 = value_487
                                        if math.isnan(value_488):
                                            value_488 = 0
                                        elif math.isinf(value_488):
                                            value_488 = ((1 << 64) - 1) if value_488 > 0 else 0
                                        else:
                                            value_488 = int(value_488)
                                        value_489 = int(value_488) & ((1 << 64) - 1)
                                        if value_489 < 0 or value_489 >= len(value_486.cells):
                                            raise PortableFault(1, None)
                                        value_490 = value_486.cells[value_489]
                                        value_490 = value_490._value if not value_490._state else value_490.get()
                                        value_491 = value_490 == 92.0
                                        if value_491:
                                            value_492 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS selector escapes need tokenization", True)
                                        else:
                                            pass
                                        value_493 = local_t2p_l90_7eadb0def4_15
                                        value_494 = value_493 + 1.0
                                        local_t2p_l90_7eadb0def4_15 = value_494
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
                                value_495 = local_t2p_l90_7eadb0def4_15
                                value_496 = local_t2p_l87_b8501ed3b0_9
                                if value_496 is None:
                                    raise PortableFault(1, None)
                                value_497 = value_496._value if not value_496._state else value_496.get()
                                value_498 = len(value_497.cells)
                                value_499 = int(value_498) & ((1 << 64) - 1)
                                value_500 = float(value_499)
                                value_501 = value_495 == value_500
                                value_502 = value_501
                                if not value_501:
                                    value_503 = local_t2p_l114_c1b047f1d0_450
                                    value_504 = value_503 == 0.0
                                    value_505 = value_504
                                    if value_504:
                                        value_506 = local_t2p_l115_7d3eede67d_456
                                        value_507 = local_t2p_l90_7eadb0def4_15
                                        value_508 = value_506 == value_507
                                        value_505 = value_508
                                    value_502 = value_505
                                if value_502:
                                    value_509 = local_t2p_l84_b80febd6a6_0
                                    value_510 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_509, "SyntaxError", "Invalid selector", True)
                                    raise _Thrown("_exception_e18b50ad06c684", value_510, True)
                                else:
                                    pass
                                value_511 = local_t2p_l87_b8501ed3b0_9
                                if value_511 is None:
                                    raise PortableFault(1, None)
                                value_512 = value_511._value if not value_511._state else value_511.get()
                                value_513 = local_t2p_l115_7d3eede67d_456
                                value_514 = value_513
                                if math.isnan(value_514):
                                    value_514 = 0
                                elif math.isinf(value_514):
                                    value_514 = ((1 << 64) - 1) if value_514 > 0 else 0
                                else:
                                    value_514 = int(value_514)
                                value_515 = int(value_514) & ((1 << 64) - 1)
                                value_516 = local_t2p_l90_7eadb0def4_15
                                value_517 = value_516
                                if math.isnan(value_517):
                                    value_517 = 0
                                elif math.isinf(value_517):
                                    value_517 = ((1 << 64) - 1) if value_517 > 0 else 0
                                else:
                                    value_517 = int(value_517)
                                value_518 = int(value_517) & ((1 << 64) - 1)
                                if value_515 < 0 or value_518 < value_515 or value_518 > len(value_512.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_519 = bytearray()
                                for value_520 in range(value_515, value_518):
                                    value_521 = value_512.cells[value_520]
                                    value_521 = value_521._value if not value_521._state else value_521.get()
                                    if not (0 <= value_521 <= 65535) or int(value_521) != value_521:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_522 = int(value_521)
                                    value_519.append(value_522 & 255)
                                    value_519.append(value_522 >> 8)
                                try:
                                    value_523 = value_519.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                local_t2p_l113_2af19f2002_384 = value_523
                                value_524 = local_t2p_l114_c1b047f1d0_450
                                value_525 = value_524 != 0.0
                                if value_525:
                                    value_526 = local_t2p_l90_7eadb0def4_15
                                    value_527 = value_526 + 1.0
                                    local_t2p_l90_7eadb0def4_15 = value_527
                                else:
                                    pass
                                while True:
                                    value_528 = local_t2p_l90_7eadb0def4_15
                                    value_529 = local_t2p_l87_b8501ed3b0_9
                                    if value_529 is None:
                                        raise PortableFault(1, None)
                                    value_530 = value_529._value if not value_529._state else value_529.get()
                                    value_531 = len(value_530.cells)
                                    value_532 = int(value_531) & ((1 << 64) - 1)
                                    value_533 = float(value_532)
                                    value_534 = value_528 < value_533
                                    value_535 = value_534
                                    if value_534:
                                        value_536 = local_t2p_l87_b8501ed3b0_9
                                        if value_536 is None:
                                            raise PortableFault(1, None)
                                        value_537 = value_536._value if not value_536._state else value_536.get()
                                        value_538 = local_t2p_l90_7eadb0def4_15
                                        value_539 = value_538
                                        if math.isnan(value_539):
                                            value_539 = 0
                                        elif math.isinf(value_539):
                                            value_539 = ((1 << 64) - 1) if value_539 > 0 else 0
                                        else:
                                            value_539 = int(value_539)
                                        value_540 = int(value_539) & ((1 << 64) - 1)
                                        if value_540 < 0 or value_540 >= len(value_537.cells):
                                            raise PortableFault(1, None)
                                        value_541 = value_537.cells[value_540]
                                        value_541 = value_541._value if not value_541._state else value_541.get()
                                        value_542 = fn_t2p_rt_browser_dom_ts_space_13687____f3d566cf04(state, value_541, True)
                                        value_535 = value_542
                                    value_543 = value_535
                                    if not value_543:
                                        break
                                    try:
                                        value_544 = local_t2p_l90_7eadb0def4_15
                                        value_545 = value_544 + 1.0
                                        local_t2p_l90_7eadb0def4_15 = value_545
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
                            else:
                                pass
                            value_546 = local_t2p_l90_7eadb0def4_15
                            value_547 = local_t2p_l87_b8501ed3b0_9
                            if value_547 is None:
                                raise PortableFault(1, None)
                            value_548 = value_547._value if not value_547._state else value_547.get()
                            value_549 = len(value_548.cells)
                            value_550 = int(value_549) & ((1 << 64) - 1)
                            value_551 = float(value_550)
                            value_552 = value_546 == value_551
                            value_553 = value_552
                            if not value_552:
                                value_554 = local_t2p_l87_b8501ed3b0_9
                                if value_554 is None:
                                    raise PortableFault(1, None)
                                value_555 = value_554._value if not value_554._state else value_554.get()
                                value_556 = local_t2p_l90_7eadb0def4_15
                                value_557 = value_556
                                if math.isnan(value_557):
                                    value_557 = 0
                                elif math.isinf(value_557):
                                    value_557 = ((1 << 64) - 1) if value_557 > 0 else 0
                                else:
                                    value_557 = int(value_557)
                                value_558 = int(value_557) & ((1 << 64) - 1)
                                if value_558 < 0 or value_558 >= len(value_555.cells):
                                    raise PortableFault(1, None)
                                value_559 = value_555.cells[value_558]
                                value_559 = value_559._value if not value_559._state else value_559.get()
                                value_560 = value_559 != 93.0
                                value_553 = value_560
                            if value_553:
                                value_561 = local_t2p_l84_b80febd6a6_0
                                value_562 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_561, "SyntaxError", "Invalid selector", True)
                                raise _Thrown("_exception_e18b50ad06c684", value_562, True)
                            else:
                                pass
                            value_563 = local_t2p_l90_7eadb0def4_15
                            value_564 = value_563 + 1.0
                            local_t2p_l90_7eadb0def4_15 = value_564
                            value_565 = local_t2p_l101_11840e347f_107
                            if value_565 is None:
                                raise PortableFault(1, None)
                            value_566 = value_565._value if not value_565._state else value_565.get()
                            value_567 = local_t2p_l104_7e36effbcb_216
                            value_568 = local_t2p_l112_d2555c70f0_383
                            value_569 = local_t2p_l113_2af19f2002_384
                            value_570 = Type_t2p_rt_browser_dom_ts_SimpleFilter_13767_4f40a44673(value_567, value_568, value_569)
                            local_t2p_l116_1b5eaeac14_570 = _Cell(value_570)
                            value_572 = local_t2p_l116_1b5eaeac14_570
                            value_573 = value_572
                            value_574 = value_566.capacity
                            try:
                                value_566.cells.append(_Cell(value_573))
                                value_575 = len(value_566.cells)
                                value_566.capacity = value_574 if value_575 <= value_574 else max(value_575, max(1, value_574 * 2))
                                if value_566.capacity != value_574:
                                    value_566.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        value_149()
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
                value_576 = local_t2p_l98_fb80d8a83a_47
                value_577 = value_576 == ""
                value_578 = value_577
                if value_577:
                    value_579 = local_t2p_l101_11840e347f_107
                    if value_579 is None:
                        raise PortableFault(1, None)
                    value_580 = value_579._value if not value_579._state else value_579.get()
                    value_581 = len(value_580.cells)
                    value_582 = int(value_581) & ((1 << 64) - 1)
                    value_583 = float(value_582)
                    value_584 = value_583 == 0.0
                    value_578 = value_584
                value_585 = value_578
                if value_578:
                    value_586 = local_t2p_l92_887e886a3b_37
                    value_587 = not (value_586)
                    value_585 = value_587
                value_588 = value_585
                if value_585:
                    value_589 = local_t2p_l93_bae8f70828_38
                    value_590 = not (value_589)
                    value_588 = value_590
                value_591 = value_588
                if value_588:
                    value_592 = local_t2p_l94_457d2acd90_39
                    value_593 = not (value_592)
                    value_591 = value_593
                value_594 = value_591
                if value_591:
                    value_595 = local_t2p_l95_83189293b8_41
                    value_596 = value_595 < 0.0
                    value_594 = value_596
                value_597 = value_594
                if value_594:
                    value_598 = local_t2p_l97_710aa6b62f_46
                    if value_598 is None:
                        raise PortableFault(1, None)
                    value_599 = value_598._value if not value_598._state else value_598.get()
                    value_600 = len(value_599.cells)
                    value_601 = int(value_600) & ((1 << 64) - 1)
                    value_602 = float(value_601)
                    value_603 = value_602 == 0.0
                    value_597 = value_603
                if value_597:
                    def value_604():
                        nonlocal local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l90_7eadb0def4_15, local_t2p_l91_73f9084c56_16, local_t2p_l92_887e886a3b_37, local_t2p_l93_bae8f70828_38, local_t2p_l94_457d2acd90_39, local_t2p_l95_83189293b8_41, local_t2p_l98_fb80d8a83a_47
                        value_605 = local_t2p_l84_b80febd6a6_0
                        value_606 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_605, "SyntaxError", "Invalid selector", True)
                        raise _Thrown("_exception_e18b50ad06c684", value_606, True)
                    value_604()
                else:
                    pass
                value_607 = local_t2p_l89_8ab40717a2_14
                if value_607 is None:
                    raise PortableFault(1, None)
                value_608 = value_607._value if not value_607._state else value_607.get()
                value_609 = local_t2p_l98_fb80d8a83a_47
                value_610 = local_t2p_l101_11840e347f_107
                value_611 = local_t2p_l91_73f9084c56_16
                value_612 = local_t2p_l92_887e886a3b_37
                value_613 = local_t2p_l93_bae8f70828_38
                value_614 = local_t2p_l94_457d2acd90_39
                value_615 = local_t2p_l95_83189293b8_41
                value_616 = local_t2p_l97_710aa6b62f_46
                value_617 = Type_t2p_rt_browser_dom_ts_CompoundFilter_138_6d1882ffcc(value_609, value_610, value_611, value_612, value_613, value_614, value_615, value_616)
                local_t2p_l117_eddef7ff3e_617 = _Cell(value_617)
                value_619 = local_t2p_l117_eddef7ff3e_617
                value_620 = value_619
                value_621 = value_608.capacity
                try:
                    value_608.cells.append(_Cell(value_620))
                    value_622 = len(value_608.cells)
                    value_608.capacity = value_621 if value_622 <= value_621 else max(value_622, max(1, value_621 * 2))
                    if value_608.capacity != value_621:
                        value_608.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_623 = local_t2p_l90_7eadb0def4_15
                local_t2p_l118_0f6ac37989_623 = value_623
                while True:
                    value_625 = local_t2p_l90_7eadb0def4_15
                    value_626 = local_t2p_l87_b8501ed3b0_9
                    if value_626 is None:
                        raise PortableFault(1, None)
                    value_627 = value_626._value if not value_626._state else value_626.get()
                    value_628 = len(value_627.cells)
                    value_629 = int(value_628) & ((1 << 64) - 1)
                    value_630 = float(value_629)
                    value_631 = value_625 < value_630
                    value_632 = value_631
                    if value_631:
                        value_633 = local_t2p_l87_b8501ed3b0_9
                        if value_633 is None:
                            raise PortableFault(1, None)
                        value_634 = value_633._value if not value_633._state else value_633.get()
                        value_635 = local_t2p_l90_7eadb0def4_15
                        value_636 = value_635
                        if math.isnan(value_636):
                            value_636 = 0
                        elif math.isinf(value_636):
                            value_636 = ((1 << 64) - 1) if value_636 > 0 else 0
                        else:
                            value_636 = int(value_636)
                        value_637 = int(value_636) & ((1 << 64) - 1)
                        if value_637 < 0 or value_637 >= len(value_634.cells):
                            raise PortableFault(1, None)
                        value_638 = value_634.cells[value_637]
                        value_638 = value_638._value if not value_638._state else value_638.get()
                        value_639 = fn_t2p_rt_browser_dom_ts_space_13687____f3d566cf04(state, value_638, True)
                        value_632 = value_639
                    value_640 = value_632
                    if not value_640:
                        break
                    try:
                        def value_641():
                            nonlocal local_t2p_l118_0f6ac37989_623, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l90_7eadb0def4_15, local_t2p_l91_73f9084c56_16, local_t2p_l92_887e886a3b_37, local_t2p_l93_bae8f70828_38, local_t2p_l94_457d2acd90_39, local_t2p_l95_83189293b8_41, local_t2p_l98_fb80d8a83a_47
                            value_642 = local_t2p_l90_7eadb0def4_15
                            value_643 = value_642 + 1.0
                            local_t2p_l90_7eadb0def4_15 = value_643
                        value_641()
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
                value_644 = local_t2p_l90_7eadb0def4_15
                value_645 = local_t2p_l87_b8501ed3b0_9
                if value_645 is None:
                    raise PortableFault(1, None)
                value_646 = value_645._value if not value_645._state else value_645.get()
                value_647 = len(value_646.cells)
                value_648 = int(value_647) & ((1 << 64) - 1)
                value_649 = float(value_648)
                value_650 = value_644 == value_649
                if value_650:
                    def value_651():
                        nonlocal local_t2p_l118_0f6ac37989_623, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l90_7eadb0def4_15, local_t2p_l91_73f9084c56_16, local_t2p_l92_887e886a3b_37, local_t2p_l93_bae8f70828_38, local_t2p_l94_457d2acd90_39, local_t2p_l95_83189293b8_41, local_t2p_l98_fb80d8a83a_47
                        value_652 = local_t2p_l89_8ab40717a2_14
                        raise _Return(value_652)
                    value_651()
                else:
                    pass
                value_653 = local_t2p_l87_b8501ed3b0_9
                if value_653 is None:
                    raise PortableFault(1, None)
                value_654 = value_653._value if not value_653._state else value_653.get()
                value_655 = local_t2p_l90_7eadb0def4_15
                value_656 = value_655
                if math.isnan(value_656):
                    value_656 = 0
                elif math.isinf(value_656):
                    value_656 = ((1 << 64) - 1) if value_656 > 0 else 0
                else:
                    value_656 = int(value_656)
                value_657 = int(value_656) & ((1 << 64) - 1)
                if value_657 < 0 or value_657 >= len(value_654.cells):
                    raise PortableFault(1, None)
                value_658 = value_654.cells[value_657]
                value_658 = value_658._value if not value_658._state else value_658.get()
                value_659 = value_658 == 44.0
                if value_659:
                    def value_660():
                        nonlocal local_t2p_l118_0f6ac37989_623, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l90_7eadb0def4_15, local_t2p_l91_73f9084c56_16, local_t2p_l92_887e886a3b_37, local_t2p_l93_bae8f70828_38, local_t2p_l94_457d2acd90_39, local_t2p_l95_83189293b8_41, local_t2p_l98_fb80d8a83a_47
                        local_t2p_l91_73f9084c56_16 = 0.0
                        value_661 = local_t2p_l90_7eadb0def4_15
                        value_662 = value_661 + 1.0
                        local_t2p_l90_7eadb0def4_15 = value_662
                    value_660()
                else:
                    def value_663():
                        nonlocal local_t2p_l118_0f6ac37989_623, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l90_7eadb0def4_15, local_t2p_l91_73f9084c56_16, local_t2p_l92_887e886a3b_37, local_t2p_l93_bae8f70828_38, local_t2p_l94_457d2acd90_39, local_t2p_l95_83189293b8_41, local_t2p_l98_fb80d8a83a_47
                        value_664 = local_t2p_l87_b8501ed3b0_9
                        if value_664 is None:
                            raise PortableFault(1, None)
                        value_665 = value_664._value if not value_664._state else value_664.get()
                        value_666 = local_t2p_l90_7eadb0def4_15
                        value_667 = value_666
                        if math.isnan(value_667):
                            value_667 = 0
                        elif math.isinf(value_667):
                            value_667 = ((1 << 64) - 1) if value_667 > 0 else 0
                        else:
                            value_667 = int(value_667)
                        value_668 = int(value_667) & ((1 << 64) - 1)
                        if value_668 < 0 or value_668 >= len(value_665.cells):
                            raise PortableFault(1, None)
                        value_669 = value_665.cells[value_668]
                        value_669 = value_669._value if not value_669._state else value_669.get()
                        value_670 = value_669 == 62.0
                        if value_670:
                            local_t2p_l91_73f9084c56_16 = 1.0
                            value_671 = local_t2p_l90_7eadb0def4_15
                            value_672 = value_671 + 1.0
                            local_t2p_l90_7eadb0def4_15 = value_672
                        else:
                            value_673 = local_t2p_l90_7eadb0def4_15
                            value_674 = local_t2p_l118_0f6ac37989_623
                            value_675 = value_673 > value_674
                            if value_675:
                                local_t2p_l91_73f9084c56_16 = 2.0
                            else:
                                value_676 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: unsupported query selector combinator", True)
                                value_677 = local_t2p_l89_8ab40717a2_14
                                raise _Return(value_677)
                    value_663()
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
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_matchesCompound_17_997b2ce462 = False
def fn_t2p_rt_browser_dom_ts_matchesCompound_17_997b2ce462(state, local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2, local_t2p_l122_6062ad4e09_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_dom_ts_matchesCompound_17_997b2ce462"
    if not _by_value:
        local_t2p_l119_ee62bc8e3f_0 = local_t2p_l119_ee62bc8e3f_0._value if not local_t2p_l119_ee62bc8e3f_0._state else local_t2p_l119_ee62bc8e3f_0.get()
        local_t2p_l120_83e9545801_1 = local_t2p_l120_83e9545801_1._value if not local_t2p_l120_83e9545801_1._state else local_t2p_l120_83e9545801_1.get()
        local_t2p_l121_e79894b9e9_2 = local_t2p_l121_e79894b9e9_2._value if not local_t2p_l121_e79894b9e9_2._state else local_t2p_l121_e79894b9e9_2.get()
        local_t2p_l122_6062ad4e09_3 = local_t2p_l122_6062ad4e09_3._value if not local_t2p_l122_6062ad4e09_3._state else local_t2p_l122_6062ad4e09_3.get()
    global _linked_fn_t2p_rt_browser_dom_ts_matchesCompound_17_997b2ce462, unit_bc6bfd611a40, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_dom_ts_matchesCompound_17_997b2ce462:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_dom_ts_matchesCompound_17_997b2ce462 = True
    try:
        value_5 = local_t2p_l119_ee62bc8e3f_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = local_t2p_l120_83e9545801_1
        value_9 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_7, value_8, True)
        local_t2p_l123_b768544202_9 = value_9
        value_11 = local_t2p_l123_b768544202_9
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
        value_14 = value_13 == ""
        value_15 = value_14
        if not value_14:
            value_16 = local_t2p_l122_6062ad4e09_3
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
            value_19 = value_18
            if value_18:
                value_20 = local_t2p_l120_83e9545801_1
                value_21 = local_t2p_l121_e79894b9e9_2
                value_22 = value_20 != value_21
                value_19 = value_22
            value_15 = value_19
        value_23 = value_15
        if not value_15:
            value_24 = local_t2p_l122_6062ad4e09_3
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[4].get() if value_25._addressed & (1 << 4) else value_25._fields[4])
            value_27 = value_26
            if value_26:
                value_28 = local_t2p_l119_ee62bc8e3f_0
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[7].get() if value_29._addressed & (1 << 7) else value_29._fields[7])
                value_31 = local_t2p_l120_83e9545801_1
                if value_30 is None:
                    raise PortableFault(1, None)
                value_32 = value_30.invoke(value_31)
                value_33 = not (value_32)
                value_27 = value_33
            value_23 = value_27
        if value_23:
            return False
        else:
            pass
        value_34 = local_t2p_l123_b768544202_9
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
        value_37 = value_36 == "http://www.w3.org/1999/xhtml"
        local_t2p_l124_90f030d837_37 = value_37
        value_39 = local_t2p_l122_6062ad4e09_3
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
        value_42 = value_41 != ""
        value_43 = value_42
        if value_42:
            value_44 = local_t2p_l122_6062ad4e09_3
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
            value_47 = value_46 != "*"
            value_43 = value_47
        value_48 = value_43
        if value_43:
            value_49 = local_t2p_l123_b768544202_9
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
            value_52 = local_t2p_l124_90f030d837_37
            if value_52:
                value_54 = local_t2p_l122_6062ad4e09_3
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                value_57 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_56, True)
                value_53 = value_57
            else:
                value_58 = local_t2p_l122_6062ad4e09_3
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                value_53 = value_60
            value_61 = value_51 != value_53
            value_48 = value_61
        if value_48:
            return False
        else:
            pass
        local_t2p_l125_dfc203f750_61 = 0.0
        while True:
            value_63 = local_t2p_l125_dfc203f750_61
            value_64 = local_t2p_l122_6062ad4e09_3
            if value_64 is None:
                raise PortableFault(1, None)
            value_65 = value_64._value if not value_64._state else value_64.get()
            value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
            if value_66 is None:
                raise PortableFault(1, None)
            value_67 = value_66._value if not value_66._state else value_66.get()
            value_68 = len(value_67.cells)
            value_69 = int(value_68) & ((1 << 64) - 1)
            value_70 = float(value_69)
            value_71 = value_63 < value_70
            value_72 = value_71
            if not value_72:
                break
            try:
                value_73 = local_t2p_l122_6062ad4e09_3
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73._value if not value_73._state else value_73.get()
                value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = local_t2p_l125_dfc203f750_61
                value_78 = value_77
                if math.isnan(value_78):
                    value_78 = 0
                elif math.isinf(value_78):
                    value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                else:
                    value_78 = int(value_78)
                value_79 = int(value_78) & ((1 << 64) - 1)
                if value_79 < 0 or value_79 >= len(value_76.cells):
                    raise PortableFault(1, None)
                value_80 = value_76.cells[value_79]
                value_80 = value_80._value if not value_80._state else value_80.get()
                local_t2p_l126_a538c967b7_80 = value_80
                value_82 = local_t2p_l119_ee62bc8e3f_0
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82._value if not value_82._state else value_82.get()
                value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                value_85 = local_t2p_l120_83e9545801_1
                value_86 = local_t2p_l124_90f030d837_37
                if value_86:
                    value_88 = local_t2p_l126_a538c967b7_80
                    if value_88 is None:
                        raise PortableFault(1, None)
                    value_89 = value_88._value if not value_88._state else value_88.get()
                    value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
                    value_91 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_90, True)
                    value_87 = value_91
                else:
                    value_92 = local_t2p_l126_a538c967b7_80
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92._value if not value_92._state else value_92.get()
                    value_94 = (value_93._fields[0].get() if value_93._addressed & (1 << 0) else value_93._fields[0])
                    value_87 = value_94
                value_95 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_84, value_85, value_87, True)
                local_t2p_l127_ca7e0756c7_95 = value_95
                value_97 = local_t2p_l127_ca7e0756c7_95
                value_98 = value_97.tag
                value_99 = value_98 != 4
                value_100 = value_99
                if not value_99:
                    value_101 = local_t2p_l126_a538c967b7_80
                    if value_101 is None:
                        raise PortableFault(1, None)
                    value_102 = value_101._value if not value_101._state else value_101.get()
                    value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                    value_104 = value_103 == "equal"
                    value_105 = value_104
                    if value_104:
                        value_106 = local_t2p_l126_a538c967b7_80
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106._value if not value_106._state else value_106.get()
                        value_108 = (value_107._fields[2].get() if value_107._addressed & (1 << 2) else value_107._fields[2])
                        value_109 = local_t2p_l127_ca7e0756c7_95
                        if value_109.tag != 4:
                            raise PortableFault(1, None)
                        value_110 = (value_109._payload[0] if type(value_109._payload) is tuple else value_109._payload[0].get())
                        value_111 = value_108 != value_110
                        value_105 = value_111
                    value_100 = value_105
                if value_100:
                    return False
                else:
                    pass
                value_112 = local_t2p_l126_a538c967b7_80
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112._value if not value_112._state else value_112.get()
                value_114 = (value_113._fields[1].get() if value_113._addressed & (1 << 1) else value_113._fields[1])
                value_115 = value_114 == "word"
                if value_115:
                    value_116 = local_t2p_l127_ca7e0756c7_95
                    if value_116.tag != 4:
                        raise PortableFault(1, None)
                    value_117 = (value_116._payload[0] if type(value_116._payload) is tuple else value_116._payload[0].get())
                    value_118 = value_117.encode('utf-16-le')
                    def value_119(raw):
                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                    value_120 = value_119(value_118)
                    local_t2p_l128_3a025aedb1_120 = _Cell(value_120)
                    value_122 = local_t2p_l128_3a025aedb1_120
                    value_123 = value_122
                    local_t2p_l129_56603719a4_123 = value_123
                    local_t2p_l130_57da4bd172_124 = 0.0
                    local_t2p_l131_8161343142_125 = False
                    local_t2p_l132_5f21fb8a24_126 = 0.0
                    while True:
                        value_128 = local_t2p_l132_5f21fb8a24_126
                        value_129 = local_t2p_l129_56603719a4_123
                        if value_129 is None:
                            raise PortableFault(1, None)
                        value_130 = value_129._value if not value_129._state else value_129.get()
                        value_131 = len(value_130.cells)
                        value_132 = int(value_131) & ((1 << 64) - 1)
                        value_133 = float(value_132)
                        value_134 = value_128 <= value_133
                        value_135 = value_134
                        if not value_135:
                            break
                        try:
                            value_136 = local_t2p_l132_5f21fb8a24_126
                            value_137 = local_t2p_l129_56603719a4_123
                            if value_137 is None:
                                raise PortableFault(1, None)
                            value_138 = value_137._value if not value_137._state else value_137.get()
                            value_139 = len(value_138.cells)
                            value_140 = int(value_139) & ((1 << 64) - 1)
                            value_141 = float(value_140)
                            value_142 = value_136 == value_141
                            value_143 = value_142
                            if not value_142:
                                value_144 = local_t2p_l129_56603719a4_123
                                if value_144 is None:
                                    raise PortableFault(1, None)
                                value_145 = value_144._value if not value_144._state else value_144.get()
                                value_146 = local_t2p_l132_5f21fb8a24_126
                                value_147 = value_146
                                if math.isnan(value_147):
                                    value_147 = 0
                                elif math.isinf(value_147):
                                    value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                                else:
                                    value_147 = int(value_147)
                                value_148 = int(value_147) & ((1 << 64) - 1)
                                if value_148 < 0 or value_148 >= len(value_145.cells):
                                    raise PortableFault(1, None)
                                value_149 = value_145.cells[value_148]
                                value_149 = value_149._value if not value_149._state else value_149.get()
                                value_150 = fn_t2p_rt_browser_dom_ts_space_13687____f3d566cf04(state, value_149, True)
                                value_143 = value_150
                            if value_143:
                                def value_151():
                                    nonlocal local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2, local_t2p_l122_6062ad4e09_3, local_t2p_l124_90f030d837_37, local_t2p_l125_dfc203f750_61, local_t2p_l130_57da4bd172_124, local_t2p_l131_8161343142_125, local_t2p_l132_5f21fb8a24_126
                                    value_152 = local_t2p_l132_5f21fb8a24_126
                                    value_153 = local_t2p_l130_57da4bd172_124
                                    value_154 = value_152 > value_153
                                    value_155 = value_154
                                    if value_154:
                                        value_156 = local_t2p_l129_56603719a4_123
                                        if value_156 is None:
                                            raise PortableFault(1, None)
                                        value_157 = value_156._value if not value_156._state else value_156.get()
                                        value_158 = local_t2p_l130_57da4bd172_124
                                        value_159 = value_158
                                        if math.isnan(value_159):
                                            value_159 = 0
                                        elif math.isinf(value_159):
                                            value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
                                        else:
                                            value_159 = int(value_159)
                                        value_160 = int(value_159) & ((1 << 64) - 1)
                                        value_161 = local_t2p_l132_5f21fb8a24_126
                                        value_162 = value_161
                                        if math.isnan(value_162):
                                            value_162 = 0
                                        elif math.isinf(value_162):
                                            value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                                        else:
                                            value_162 = int(value_162)
                                        value_163 = int(value_162) & ((1 << 64) - 1)
                                        if value_160 < 0 or value_163 < value_160 or value_163 > len(value_157.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_164 = bytearray()
                                        for value_165 in range(value_160, value_163):
                                            value_166 = value_157.cells[value_165]
                                            value_166 = value_166._value if not value_166._state else value_166.get()
                                            if not (0 <= value_166 <= 65535) or int(value_166) != value_166:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_167 = int(value_166)
                                            value_164.append(value_167 & 255)
                                            value_164.append(value_167 >> 8)
                                        try:
                                            value_168 = value_164.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_169 = local_t2p_l126_a538c967b7_80
                                        if value_169 is None:
                                            raise PortableFault(1, None)
                                        value_170 = value_169._value if not value_169._state else value_169.get()
                                        value_171 = (value_170._fields[2].get() if value_170._addressed & (1 << 2) else value_170._fields[2])
                                        value_172 = value_168 == value_171
                                        value_155 = value_172
                                    if value_155:
                                        local_t2p_l131_8161343142_125 = True
                                        raise _Break()
                                    else:
                                        pass
                                    value_173 = local_t2p_l132_5f21fb8a24_126
                                    value_174 = value_173 + 1.0
                                    local_t2p_l130_57da4bd172_124 = value_174
                                value_151()
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_175 = local_t2p_l132_5f21fb8a24_126
                            value_176 = value_175 + 1.0
                            local_t2p_l132_5f21fb8a24_126 = value_176
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_177 = local_t2p_l131_8161343142_125
                    value_178 = not (value_177)
                    if value_178:
                        return False
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_179 = local_t2p_l125_dfc203f750_61
                value_180 = value_179 + 1.0
                local_t2p_l125_dfc203f750_61 = value_180
            except _Continue:
                continue
            except _Break:
                break
        value_181 = local_t2p_l122_6062ad4e09_3
        if value_181 is None:
            raise PortableFault(1, None)
        value_182 = value_181._value if not value_181._state else value_181.get()
        value_183 = (value_182._fields[6].get() if value_182._addressed & (1 << 6) else value_182._fields[6])
        value_184 = value_183 >= 0.0
        value_185 = value_184
        if value_184:
            value_186 = local_t2p_l122_6062ad4e09_3
            if value_186 is None:
                raise PortableFault(1, None)
            value_187 = value_186._value if not value_186._state else value_186.get()
            value_188 = (value_187._fields[6].get() if value_187._addressed & (1 << 6) else value_187._fields[6])
            value_189 = local_t2p_l119_ee62bc8e3f_0
            if value_189 is None:
                raise PortableFault(1, None)
            value_190 = value_189._value if not value_189._state else value_189.get()
            value_191 = (value_190._fields[0].get() if value_190._addressed & (1 << 0) else value_190._fields[0])
            value_192 = local_t2p_l120_83e9545801_1
            value_193 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomControlState_121dcbaa98(state, value_191, value_192, True)
            value_194 = value_188 != value_193
            value_185 = value_194
        if value_185:
            return False
        else:
            pass
        value_195 = local_t2p_l122_6062ad4e09_3
        if value_195 is None:
            raise PortableFault(1, None)
        value_196 = value_195._value if not value_195._state else value_195.get()
        value_197 = (value_196._fields[5].get() if value_196._addressed & (1 << 5) else value_196._fields[5])
        if value_197:
            local_t2p_l133_93c8fd8dd5_197 = 0.0
            while True:
                value_199 = local_t2p_l133_93c8fd8dd5_197
                value_200 = local_t2p_l123_b768544202_9
                if value_200 is None:
                    raise PortableFault(1, None)
                value_201 = value_200._value if not value_200._state else value_200.get()
                value_202 = (value_201._fields[6].get() if value_201._addressed & (1 << 6) else value_201._fields[6])
                if value_202 is None:
                    raise PortableFault(1, None)
                value_203 = value_202._value if not value_202._state else value_202.get()
                value_204 = len(value_203.cells)
                value_205 = int(value_204) & ((1 << 64) - 1)
                value_206 = float(value_205)
                value_207 = value_199 < value_206
                value_208 = value_207
                if not value_208:
                    break
                try:
                    value_209 = local_t2p_l119_ee62bc8e3f_0
                    if value_209 is None:
                        raise PortableFault(1, None)
                    value_210 = value_209._value if not value_209._state else value_209.get()
                    value_211 = (value_210._fields[0].get() if value_210._addressed & (1 << 0) else value_210._fields[0])
                    value_212 = local_t2p_l123_b768544202_9
                    if value_212 is None:
                        raise PortableFault(1, None)
                    value_213 = value_212._value if not value_212._state else value_212.get()
                    value_214 = (value_213._fields[6].get() if value_213._addressed & (1 << 6) else value_213._fields[6])
                    if value_214 is None:
                        raise PortableFault(1, None)
                    value_215 = value_214._value if not value_214._state else value_214.get()
                    value_216 = local_t2p_l133_93c8fd8dd5_197
                    value_217 = value_216
                    if math.isnan(value_217):
                        value_217 = 0
                    elif math.isinf(value_217):
                        value_217 = ((1 << 64) - 1) if value_217 > 0 else 0
                    else:
                        value_217 = int(value_217)
                    value_218 = int(value_217) & ((1 << 64) - 1)
                    if value_218 < 0 or value_218 >= len(value_215.cells):
                        raise PortableFault(1, None)
                    value_219 = value_215.cells[value_218]
                    value_219 = value_219._value if not value_219._state else value_219.get()
                    value_220 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_211, value_219, True)
                    local_t2p_l134_a802cd0be7_220 = value_220
                    value_222 = local_t2p_l134_a802cd0be7_220
                    if value_222 is None:
                        raise PortableFault(1, None)
                    value_223 = value_222._value if not value_222._state else value_222.get()
                    value_224 = (value_223._fields[2].get() if value_223._addressed & (1 << 2) else value_223._fields[2])
                    value_225 = value_224 != ""
                    value_226 = value_225
                    if not value_225:
                        value_227 = local_t2p_l134_a802cd0be7_220
                        if value_227 is None:
                            raise PortableFault(1, None)
                        value_228 = value_227._value if not value_227._state else value_227.get()
                        value_229 = (value_228._fields[1].get() if value_228._addressed & (1 << 1) else value_228._fields[1])
                        value_230 = value_229 == "#text"
                        value_231 = value_230
                        if value_230:
                            value_232 = local_t2p_l134_a802cd0be7_220
                            if value_232 is None:
                                raise PortableFault(1, None)
                            value_233 = value_232._value if not value_232._state else value_232.get()
                            value_234 = (value_233._fields[4].get() if value_233._addressed & (1 << 4) else value_233._fields[4])
                            value_235 = value_234 != ""
                            value_231 = value_235
                        value_226 = value_231
                    if value_226:
                        return False
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_236 = local_t2p_l133_93c8fd8dd5_197
                    value_237 = value_236 + 1.0
                    local_t2p_l133_93c8fd8dd5_197 = value_237
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        local_t2p_l135_096085a258_237 = 0.0
        while True:
            value_239 = local_t2p_l135_096085a258_237
            value_240 = local_t2p_l122_6062ad4e09_3
            if value_240 is None:
                raise PortableFault(1, None)
            value_241 = value_240._value if not value_240._state else value_240.get()
            value_242 = (value_241._fields[7].get() if value_241._addressed & (1 << 7) else value_241._fields[7])
            if value_242 is None:
                raise PortableFault(1, None)
            value_243 = value_242._value if not value_242._state else value_242.get()
            value_244 = len(value_243.cells)
            value_245 = int(value_244) & ((1 << 64) - 1)
            value_246 = float(value_245)
            value_247 = value_239 < value_246
            value_248 = value_247
            if not value_248:
                break
            try:
                value_249 = local_t2p_l119_ee62bc8e3f_0
                value_250 = local_t2p_l120_83e9545801_1
                value_251 = local_t2p_l121_e79894b9e9_2
                value_252 = local_t2p_l122_6062ad4e09_3
                if value_252 is None:
                    raise PortableFault(1, None)
                value_253 = value_252._value if not value_252._state else value_252.get()
                value_254 = (value_253._fields[7].get() if value_253._addressed & (1 << 7) else value_253._fields[7])
                if value_254 is None:
                    raise PortableFault(1, None)
                value_255 = value_254._value if not value_254._state else value_254.get()
                value_256 = local_t2p_l135_096085a258_237
                value_257 = value_256
                if math.isnan(value_257):
                    value_257 = 0
                elif math.isinf(value_257):
                    value_257 = ((1 << 64) - 1) if value_257 > 0 else 0
                else:
                    value_257 = int(value_257)
                value_258 = int(value_257) & ((1 << 64) - 1)
                if value_258 < 0 or value_258 >= len(value_255.cells):
                    raise PortableFault(1, None)
                value_259 = value_255.cells[value_258]
                value_259 = value_259._value if not value_259._state else value_259.get()
                value_260 = fn_t2p_rt_browser_dom_ts_accepts_19767____3ffd11c1d4(state, value_249, value_250, value_251, value_259, True)
                if value_260:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_261 = local_t2p_l135_096085a258_237
                value_262 = value_261 + 1.0
                local_t2p_l135_096085a258_237 = value_262
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_matchesChain_19018_111250c639 = False
def fn_t2p_rt_browser_dom_ts_matchesChain_19018_111250c639(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3, local_t2p_l140_e536a2cffc_4, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_dom_ts_matchesChain_19018_111250c639"
    if not _by_value:
        local_t2p_l136_ae846fa7aa_0 = local_t2p_l136_ae846fa7aa_0._value if not local_t2p_l136_ae846fa7aa_0._state else local_t2p_l136_ae846fa7aa_0.get()
        local_t2p_l137_81d478ef98_1 = local_t2p_l137_81d478ef98_1._value if not local_t2p_l137_81d478ef98_1._state else local_t2p_l137_81d478ef98_1.get()
        local_t2p_l138_ca7e7b6362_2 = local_t2p_l138_ca7e7b6362_2._value if not local_t2p_l138_ca7e7b6362_2._state else local_t2p_l138_ca7e7b6362_2.get()
        local_t2p_l139_5521bc3a57_3 = local_t2p_l139_5521bc3a57_3._value if not local_t2p_l139_5521bc3a57_3._state else local_t2p_l139_5521bc3a57_3.get()
        local_t2p_l140_e536a2cffc_4 = local_t2p_l140_e536a2cffc_4._value if not local_t2p_l140_e536a2cffc_4._state else local_t2p_l140_e536a2cffc_4.get()
    global _linked_fn_t2p_rt_browser_dom_ts_matchesChain_19018_111250c639, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_dom_ts_matchesChain_19018_111250c639:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_dom_ts_matchesChain_19018_111250c639 = True
    try:
        value_6 = local_t2p_l137_81d478ef98_1
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_7], 1)
        local_t2p_l141_870182163f_8 = _Cell(value_8)
        value_10 = local_t2p_l141_870182163f_8
        value_11 = value_10
        local_t2p_l142_7614050236_11 = _Cell(value_11)
        value_13 = local_t2p_l140_e536a2cffc_4
        local_t2p_l143_6d81c35155_13 = value_13
        while True:
            value_15 = local_t2p_l143_6d81c35155_13
            value_16 = value_15 >= 0.0
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l139_5521bc3a57_3
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l143_6d81c35155_13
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
                local_t2p_l144_afba9a0f90_23 = value_23
                value_25 = _Vector([], 0)
                local_t2p_l145_0cd52f4c23_25 = _Cell(value_25)
                value_27 = local_t2p_l145_0cd52f4c23_25
                value_28 = value_27
                local_t2p_l146_e0c98ecf34_28 = value_28
                local_t2p_l147_f90dc91665_29 = 0.0
                while True:
                    value_31 = local_t2p_l147_f90dc91665_29
                    value_32 = local_t2p_l142_7614050236_11._value if not local_t2p_l142_7614050236_11._state else local_t2p_l142_7614050236_11.get()
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = len(value_33.cells)
                    value_35 = int(value_34) & ((1 << 64) - 1)
                    value_36 = float(value_35)
                    value_37 = value_31 < value_36
                    value_38 = value_37
                    if not value_38:
                        break
                    try:
                        value_39 = local_t2p_l142_7614050236_11._value if not local_t2p_l142_7614050236_11._state else local_t2p_l142_7614050236_11.get()
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39._value if not value_39._state else value_39.get()
                        value_41 = local_t2p_l147_f90dc91665_29
                        value_42 = value_41
                        if math.isnan(value_42):
                            value_42 = 0
                        elif math.isinf(value_42):
                            value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                        else:
                            value_42 = int(value_42)
                        value_43 = int(value_42) & ((1 << 64) - 1)
                        if value_43 < 0 or value_43 >= len(value_40.cells):
                            raise PortableFault(1, None)
                        value_44 = value_40.cells[value_43]
                        value_44 = value_44._value if not value_44._state else value_44.get()
                        local_t2p_l148_6d4368a803_44 = value_44
                        value_46 = local_t2p_l136_ae846fa7aa_0
                        value_47 = local_t2p_l148_6d4368a803_44
                        value_48 = local_t2p_l138_ca7e7b6362_2
                        value_49 = local_t2p_l144_afba9a0f90_23
                        value_50 = fn_t2p_rt_browser_dom_ts_matchesCompound_17_997b2ce462(state, value_46, value_47, value_48, value_49, True)
                        value_51 = not (value_50)
                        if value_51:
                            raise _Continue()
                        else:
                            pass
                        value_52 = local_t2p_l144_afba9a0f90_23
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52._value if not value_52._state else value_52.get()
                        value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                        value_55 = value_54 == 0.0
                        if value_55:
                            return True
                        else:
                            pass
                        value_56 = local_t2p_l136_ae846fa7aa_0
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56._value if not value_56._state else value_56.get()
                        value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                        value_59 = local_t2p_l148_6d4368a803_44
                        value_60 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_58, value_59, True)
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60._value if not value_60._state else value_60.get()
                        value_62 = (value_61._fields[5].get() if value_61._addressed & (1 << 5) else value_61._fields[5])
                        local_t2p_l149_a3697c3e83_62 = value_62
                        while True:
                            value_64 = local_t2p_l149_a3697c3e83_62
                            value_65 = value_64 >= 0.0
                            value_66 = value_65
                            if not value_66:
                                break
                            try:
                                value_67 = local_t2p_l146_e0c98ecf34_28
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67._value if not value_67._state else value_67.get()
                                value_69 = local_t2p_l149_a3697c3e83_62
                                value_70 = value_68.capacity
                                try:
                                    value_68.cells.append(_Cell(value_69))
                                    value_71 = len(value_68.cells)
                                    value_68.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                                    if value_68.capacity != value_70:
                                        value_68.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                                value_72 = local_t2p_l144_afba9a0f90_23
                                if value_72 is None:
                                    raise PortableFault(1, None)
                                value_73 = value_72._value if not value_72._state else value_72.get()
                                value_74 = (value_73._fields[2].get() if value_73._addressed & (1 << 2) else value_73._fields[2])
                                value_75 = value_74 == 1.0
                                if value_75:
                                    def value_76():
                                        nonlocal local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3, local_t2p_l140_e536a2cffc_4, local_t2p_l143_6d81c35155_13, local_t2p_l147_f90dc91665_29, local_t2p_l148_6d4368a803_44, local_t2p_l149_a3697c3e83_62
                                        raise _Break()
                                    value_76()
                                else:
                                    pass
                                value_77 = local_t2p_l136_ae846fa7aa_0
                                if value_77 is None:
                                    raise PortableFault(1, None)
                                value_78 = value_77._value if not value_77._state else value_77.get()
                                value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                                value_80 = local_t2p_l149_a3697c3e83_62
                                value_81 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_79, value_80, True)
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81._value if not value_81._state else value_81.get()
                                value_83 = (value_82._fields[5].get() if value_82._addressed & (1 << 5) else value_82._fields[5])
                                local_t2p_l149_a3697c3e83_62 = value_83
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
                        value_84 = local_t2p_l144_afba9a0f90_23
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84._value if not value_84._state else value_84.get()
                        value_86 = (value_85._fields[2].get() if value_85._addressed & (1 << 2) else value_85._fields[2])
                        value_87 = value_86 == 2.0
                        if value_87:
                            raise _Break()
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_88 = local_t2p_l147_f90dc91665_29
                        value_89 = value_88 + 1.0
                        local_t2p_l147_f90dc91665_29 = value_89
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_90 = local_t2p_l144_afba9a0f90_23
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90._value if not value_90._state else value_90.get()
                value_92 = (value_91._fields[2].get() if value_91._addressed & (1 << 2) else value_91._fields[2])
                value_93 = value_92 == 0.0
                value_94 = value_93
                if not value_93:
                    value_95 = local_t2p_l146_e0c98ecf34_28
                    if value_95 is None:
                        raise PortableFault(1, None)
                    value_96 = value_95._value if not value_95._state else value_95.get()
                    value_97 = len(value_96.cells)
                    value_98 = int(value_97) & ((1 << 64) - 1)
                    value_99 = float(value_98)
                    value_100 = value_99 == 0.0
                    value_94 = value_100
                if value_94:
                    return False
                else:
                    pass
                value_101 = local_t2p_l146_e0c98ecf34_28
                local_t2p_l142_7614050236_11._value = value_101
                local_t2p_l142_7614050236_11._state = 0
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_102 = local_t2p_l143_6d81c35155_13
                value_103 = value_102 - 1.0
                local_t2p_l143_6d81c35155_13 = value_103
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_accepts_19767____3ffd11c1d4 = False
def fn_t2p_rt_browser_dom_ts_accepts_19767____3ffd11c1d4(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_dom_ts_accepts_19767____3ffd11c1d4"
    if not _by_value:
        local_t2p_l150_e87f8ce08f_0 = local_t2p_l150_e87f8ce08f_0._value if not local_t2p_l150_e87f8ce08f_0._state else local_t2p_l150_e87f8ce08f_0.get()
        local_t2p_l151_9fc4f6207a_1 = local_t2p_l151_9fc4f6207a_1._value if not local_t2p_l151_9fc4f6207a_1._state else local_t2p_l151_9fc4f6207a_1.get()
        local_t2p_l152_3241db987f_2 = local_t2p_l152_3241db987f_2._value if not local_t2p_l152_3241db987f_2._state else local_t2p_l152_3241db987f_2.get()
        local_t2p_l153_32630c5be0_3 = local_t2p_l153_32630c5be0_3._value if not local_t2p_l153_32630c5be0_3._state else local_t2p_l153_32630c5be0_3.get()
    global _linked_fn_t2p_rt_browser_dom_ts_accepts_19767____3ffd11c1d4, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_dom_ts_accepts_19767____3ffd11c1d4:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_dom_ts_accepts_19767____3ffd11c1d4 = True
    try:
        value_5 = local_t2p_l150_e87f8ce08f_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = local_t2p_l151_9fc4f6207a_1
        value_9 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_7, value_8, True)
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
        value_12 = value_11 == ""
        if value_12:
            return False
        else:
            pass
        local_t2p_l154_d6377fcd0c_12 = 0.0
        while True:
            value_14 = local_t2p_l154_d6377fcd0c_12
            value_15 = local_t2p_l153_32630c5be0_3
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = len(value_16.cells)
            value_18 = int(value_17) & ((1 << 64) - 1)
            value_19 = float(value_18)
            value_20 = value_14 < value_19
            value_21 = value_20
            if not value_21:
                break
            try:
                value_22 = local_t2p_l154_d6377fcd0c_12
                value_23 = value_22 + 1.0
                value_24 = local_t2p_l153_32630c5be0_3
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = len(value_25.cells)
                value_27 = int(value_26) & ((1 << 64) - 1)
                value_28 = float(value_27)
                value_29 = value_23 == value_28
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l153_32630c5be0_3
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = local_t2p_l154_d6377fcd0c_12
                    value_34 = value_33 + 1.0
                    value_35 = value_34
                    if math.isnan(value_35):
                        value_35 = 0
                    elif math.isinf(value_35):
                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                    else:
                        value_35 = int(value_35)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    if value_36 < 0 or value_36 >= len(value_32.cells):
                        raise PortableFault(1, None)
                    value_37 = value_32.cells[value_36]
                    value_37 = value_37._value if not value_37._state else value_37.get()
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                    value_40 = value_39 == 0.0
                    value_30 = value_40
                value_41 = value_30
                if value_30:
                    value_42 = local_t2p_l150_e87f8ce08f_0
                    value_43 = local_t2p_l151_9fc4f6207a_1
                    value_44 = local_t2p_l152_3241db987f_2
                    value_45 = local_t2p_l153_32630c5be0_3
                    value_46 = local_t2p_l154_d6377fcd0c_12
                    value_47 = fn_t2p_rt_browser_dom_ts_matchesChain_19018_111250c639(state, value_42, value_43, value_44, value_45, value_46, True)
                    value_41 = value_47
                if value_41:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_48 = local_t2p_l154_d6377fcd0c_12
                value_49 = value_48 + 1.0
                local_t2p_l154_d6377fcd0c_12 = value_49
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserQueryIndi_3fcbbedc82 = False
def fn_t2p_rt_browser_dom_ts_jsBrowserQueryIndi_3fcbbedc82(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserQueryIndi_3fcbbedc82"
    if not _by_value:
        local_t2p_l155_a896252f35_0 = local_t2p_l155_a896252f35_0._value if not local_t2p_l155_a896252f35_0._state else local_t2p_l155_a896252f35_0.get()
        local_t2p_l156_cfe87aebb9_1 = local_t2p_l156_cfe87aebb9_1._value if not local_t2p_l156_cfe87aebb9_1._state else local_t2p_l156_cfe87aebb9_1.get()
        local_t2p_l157_50fb04dc1b_2 = local_t2p_l157_50fb04dc1b_2._value if not local_t2p_l157_50fb04dc1b_2._state else local_t2p_l157_50fb04dc1b_2.get()
        local_t2p_l158_d72a5b5a82_3 = local_t2p_l158_d72a5b5a82_3._value if not local_t2p_l158_d72a5b5a82_3._state else local_t2p_l158_d72a5b5a82_3.get()
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserQueryIndi_3fcbbedc82, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserQueryIndi_3fcbbedc82:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserQueryIndi_3fcbbedc82 = True
    try:
        value_5 = local_t2p_l155_a896252f35_0
        value_6 = local_t2p_l157_50fb04dc1b_2
        value_7 = fn_t2p_rt_browser_dom_ts_selectorList_14104_4080977502(state, value_5, value_6, True)
        local_t2p_l159_6525af1b89_7 = value_7
        value_9 = _Vector([], 0)
        local_t2p_l160_dba3228c45_9 = _Cell(value_9)
        value_11 = local_t2p_l160_dba3228c45_9
        value_12 = value_11
        local_t2p_l161_56399994a4_12 = value_12
        value_14 = _Vector([], 0)
        local_t2p_l162_8080691cd2_14 = _Cell(value_14)
        value_16 = local_t2p_l162_8080691cd2_14
        value_17 = value_16
        local_t2p_l163_2b47db7f96_17 = value_17
        value_19 = local_t2p_l155_a896252f35_0
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
        value_22 = local_t2p_l156_cfe87aebb9_1
        value_23 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_21, value_22, True)
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[6].get() if value_24._addressed & (1 << 6) else value_24._fields[6])
        local_t2p_l164_eedf7b2887_25 = value_25
        value_27 = local_t2p_l156_cfe87aebb9_1
        value_28 = value_27 == 0.0
        if value_28:
            value_30 = local_t2p_l155_a896252f35_0
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
            value_33 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_32, 0.0, "html", True)
            value_29 = value_33
        else:
            value_34 = local_t2p_l156_cfe87aebb9_1
            value_29 = value_34
        local_t2p_l165_e9f40e69ab_34 = value_29
        value_36 = local_t2p_l164_eedf7b2887_25
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = len(value_37.cells)
        value_39 = int(value_38) & ((1 << 64) - 1)
        value_40 = float(value_39)
        value_41 = value_40 - 1.0
        local_t2p_l166_17780fbaaa_41 = value_41
        while True:
            value_43 = local_t2p_l166_17780fbaaa_41
            value_44 = value_43 >= 0.0
            value_45 = value_44
            if not value_45:
                break
            try:
                value_46 = local_t2p_l161_56399994a4_12
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = local_t2p_l164_eedf7b2887_25
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = local_t2p_l166_17780fbaaa_41
                value_51 = value_50
                if math.isnan(value_51):
                    value_51 = 0
                elif math.isinf(value_51):
                    value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                else:
                    value_51 = int(value_51)
                value_52 = int(value_51) & ((1 << 64) - 1)
                if value_52 < 0 or value_52 >= len(value_49.cells):
                    raise PortableFault(1, None)
                value_53 = value_49.cells[value_52]
                value_53 = value_53._value if not value_53._state else value_53.get()
                value_54 = value_47.capacity
                try:
                    value_47.cells.append(_Cell(value_53))
                    value_55 = len(value_47.cells)
                    value_47.capacity = value_54 if value_55 <= value_54 else max(value_55, max(1, value_54 * 2))
                    if value_47.capacity != value_54:
                        value_47.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_56 = local_t2p_l166_17780fbaaa_41
                value_57 = value_56 - 1.0
                local_t2p_l166_17780fbaaa_41 = value_57
            except _Continue:
                continue
            except _Break:
                break
        while True:
            value_58 = local_t2p_l161_56399994a4_12
            if value_58 is None:
                raise PortableFault(1, None)
            value_59 = value_58._value if not value_58._state else value_58.get()
            value_60 = len(value_59.cells)
            value_61 = int(value_60) & ((1 << 64) - 1)
            value_62 = float(value_61)
            value_63 = value_62 > 0.0
            value_64 = value_63
            if not value_64:
                break
            try:
                value_65 = local_t2p_l161_56399994a4_12
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65._value if not value_65._state else value_65.get()
                value_67 = local_t2p_l161_56399994a4_12
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = len(value_68.cells)
                value_70 = int(value_69) & ((1 << 64) - 1)
                value_71 = float(value_70)
                value_72 = value_71 - 1.0
                value_73 = value_72
                if math.isnan(value_73):
                    value_73 = 0
                elif math.isinf(value_73):
                    value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                else:
                    value_73 = int(value_73)
                value_74 = int(value_73) & ((1 << 64) - 1)
                if value_74 < 0 or value_74 >= len(value_66.cells):
                    raise PortableFault(1, None)
                value_75 = value_66.cells[value_74]
                value_75 = value_75._value if not value_75._state else value_75.get()
                local_t2p_l167_539316a31d_75 = value_75
                value_77 = local_t2p_l161_56399994a4_12
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77._value if not value_77._state else value_77.get()
                value_79 = len(value_78.cells)
                value_80 = int(value_79) & ((1 << 64) - 1)
                value_81 = value_80 > 0
                if value_81:
                    value_82 = local_t2p_l161_56399994a4_12
                    value_83 = local_t2p_l161_56399994a4_12
                    if value_83 is None:
                        raise PortableFault(1, None)
                    value_84 = value_83._value if not value_83._state else value_83.get()
                    value_85 = len(value_84.cells)
                    value_86 = int(value_85) & ((1 << 64) - 1)
                    value_87 = value_86 - 1
                    value_88 = int(value_87) & ((1 << 64) - 1)
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_89 = value_82._value if not value_82._state else value_82.get()
                    if value_88 < 0 or value_88 > len(value_89.cells):
                        raise PortableFault(1, None)
                    for value_90 in value_89.cells[value_88:]:
                        value_90.clear()
                    del value_89.cells[value_88:]
                else:
                    pass
                value_91 = local_t2p_l155_a896252f35_0
                value_92 = local_t2p_l167_539316a31d_75
                value_93 = local_t2p_l165_e9f40e69ab_34
                value_94 = local_t2p_l159_6525af1b89_7
                value_95 = fn_t2p_rt_browser_dom_ts_accepts_19767____3ffd11c1d4(state, value_91, value_92, value_93, value_94, True)
                if value_95:
                    value_96 = local_t2p_l163_2b47db7f96_17
                    if value_96 is None:
                        raise PortableFault(1, None)
                    value_97 = value_96._value if not value_96._state else value_96.get()
                    value_98 = local_t2p_l167_539316a31d_75
                    value_99 = value_97.capacity
                    try:
                        value_97.cells.append(_Cell(value_98))
                        value_100 = len(value_97.cells)
                        value_97.capacity = value_99 if value_100 <= value_99 else max(value_100, max(1, value_99 * 2))
                        if value_97.capacity != value_99:
                            value_97.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_101 = local_t2p_l158_d72a5b5a82_3
                    if value_101:
                        value_102 = local_t2p_l163_2b47db7f96_17
                        return value_102
                    else:
                        pass
                else:
                    pass
                value_103 = local_t2p_l155_a896252f35_0
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103._value if not value_103._state else value_103.get()
                value_105 = (value_104._fields[0].get() if value_104._addressed & (1 << 0) else value_104._fields[0])
                value_106 = local_t2p_l167_539316a31d_75
                value_107 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_105, value_106, True)
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107._value if not value_107._state else value_107.get()
                value_109 = (value_108._fields[6].get() if value_108._addressed & (1 << 6) else value_108._fields[6])
                local_t2p_l168_b0cb593167_109 = value_109
                value_111 = local_t2p_l168_b0cb593167_109
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111._value if not value_111._state else value_111.get()
                value_113 = len(value_112.cells)
                value_114 = int(value_113) & ((1 << 64) - 1)
                value_115 = float(value_114)
                value_116 = value_115 - 1.0
                local_t2p_l169_cfb1510321_116 = value_116
                while True:
                    value_118 = local_t2p_l169_cfb1510321_116
                    value_119 = value_118 >= 0.0
                    value_120 = value_119
                    if not value_120:
                        break
                    try:
                        value_121 = local_t2p_l161_56399994a4_12
                        if value_121 is None:
                            raise PortableFault(1, None)
                        value_122 = value_121._value if not value_121._state else value_121.get()
                        value_123 = local_t2p_l168_b0cb593167_109
                        if value_123 is None:
                            raise PortableFault(1, None)
                        value_124 = value_123._value if not value_123._state else value_123.get()
                        value_125 = local_t2p_l169_cfb1510321_116
                        value_126 = value_125
                        if math.isnan(value_126):
                            value_126 = 0
                        elif math.isinf(value_126):
                            value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                        else:
                            value_126 = int(value_126)
                        value_127 = int(value_126) & ((1 << 64) - 1)
                        if value_127 < 0 or value_127 >= len(value_124.cells):
                            raise PortableFault(1, None)
                        value_128 = value_124.cells[value_127]
                        value_128 = value_128._value if not value_128._state else value_128.get()
                        value_129 = value_122.capacity
                        try:
                            value_122.cells.append(_Cell(value_128))
                            value_130 = len(value_122.cells)
                            value_122.capacity = value_129 if value_130 <= value_129 else max(value_130, max(1, value_129 * 2))
                            if value_122.capacity != value_129:
                                value_122.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_131 = local_t2p_l169_cfb1510321_116
                        value_132 = value_131 - 1.0
                        local_t2p_l169_cfb1510321_116 = value_132
                    except _Continue:
                        continue
                    except _Break:
                        break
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
        value_133 = local_t2p_l163_2b47db7f96_17
        return value_133
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_methodKnown_20751__379e25d079(state, local_t2p_l170_ee05324780_0, local_t2p_l171_a234491217_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_dom_ts_methodKnown_20751__379e25d079"
    if not _by_value:
        local_t2p_l170_ee05324780_0 = local_t2p_l170_ee05324780_0._value if not local_t2p_l170_ee05324780_0._state else local_t2p_l170_ee05324780_0.get()
        local_t2p_l171_a234491217_1 = local_t2p_l171_a234491217_1._value if not local_t2p_l171_a234491217_1._state else local_t2p_l171_a234491217_1.get()
    try:
        value_3 = local_t2p_l170_ee05324780_0
        value_4 = value_3 == "Element"
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l170_ee05324780_0
            value_7 = value_6 == "Document"
            value_5 = value_7
        value_8 = value_5
        if value_5:
            value_9 = local_t2p_l171_a234491217_1
            value_10 = value_9 == "querySelector"
            value_8 = value_10
        if value_8:
            return True
        else:
            pass
        value_11 = local_t2p_l170_ee05324780_0
        value_12 = value_11 == "Element"
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l170_ee05324780_0
            value_15 = value_14 == "DocumentFragment"
            value_13 = value_15
        value_16 = value_13
        if value_13:
            value_17 = local_t2p_l171_a234491217_1
            value_18 = value_17 == "append"
            value_19 = value_18
            if not value_18:
                value_20 = local_t2p_l171_a234491217_1
                value_21 = value_20 == "prepend"
                value_19 = value_21
            value_22 = value_19
            if not value_19:
                value_23 = local_t2p_l171_a234491217_1
                value_24 = value_23 == "replaceChildren"
                value_22 = value_24
            value_16 = value_22
        if value_16:
            return True
        else:
            pass
        value_25 = local_t2p_l170_ee05324780_0
        value_26 = value_25 == "Element"
        value_27 = value_26
        if value_26:
            value_28 = local_t2p_l171_a234491217_1
            value_29 = value_28 == "remove"
            value_30 = value_29
            if not value_29:
                value_31 = local_t2p_l171_a234491217_1
                value_32 = value_31 == "replaceWith"
                value_30 = value_32
            value_33 = value_30
            if not value_30:
                value_34 = local_t2p_l171_a234491217_1
                value_35 = value_34 == "matches"
                value_33 = value_35
            value_36 = value_33
            if not value_33:
                value_37 = local_t2p_l171_a234491217_1
                value_38 = value_37 == "closest"
                value_36 = value_38
            value_27 = value_36
        if value_27:
            return True
        else:
            pass
        value_39 = local_t2p_l170_ee05324780_0
        value_40 = value_39 == "Node"
        value_41 = value_40
        if value_40:
            value_42 = local_t2p_l171_a234491217_1
            value_43 = value_42 == "contains"
            value_44 = value_43
            if not value_43:
                value_45 = local_t2p_l171_a234491217_1
                value_46 = value_45 == "getRootNode"
                value_44 = value_46
            value_41 = value_44
        if value_41:
            return True
        else:
            pass
        value_47 = local_t2p_l170_ee05324780_0
        value_48 = value_47 == "Document"
        value_49 = value_48
        if value_48:
            value_50 = local_t2p_l171_a234491217_1
            value_51 = value_50 == "getElementById"
            value_52 = value_51
            if not value_51:
                value_53 = local_t2p_l171_a234491217_1
                value_54 = value_53 == "importNode"
                value_52 = value_54
            value_55 = value_52
            if not value_52:
                value_56 = local_t2p_l171_a234491217_1
                value_57 = value_56 == "createElement"
                value_55 = value_57
            value_58 = value_55
            if not value_55:
                value_59 = local_t2p_l171_a234491217_1
                value_60 = value_59 == "createElementNS"
                value_58 = value_60
            value_61 = value_58
            if not value_58:
                value_62 = local_t2p_l171_a234491217_1
                value_63 = value_62 == "createTextNode"
                value_61 = value_63
            value_64 = value_61
            if not value_61:
                value_65 = local_t2p_l171_a234491217_1
                value_66 = value_65 == "createDocumentFragment"
                value_64 = value_66
            value_49 = value_64
        value_67 = value_49
        if not value_49:
            value_68 = local_t2p_l170_ee05324780_0
            value_69 = value_68 == "Element"
            value_70 = value_69
            if value_69:
                value_71 = local_t2p_l171_a234491217_1
                value_72 = value_71 == "getAttribute"
                value_73 = value_72
                if not value_72:
                    value_74 = local_t2p_l171_a234491217_1
                    value_75 = value_74 == "hasAttribute"
                    value_73 = value_75
                value_76 = value_73
                if not value_73:
                    value_77 = local_t2p_l171_a234491217_1
                    value_78 = value_77 == "setAttribute"
                    value_76 = value_78
                value_79 = value_76
                if not value_76:
                    value_80 = local_t2p_l171_a234491217_1
                    value_81 = value_80 == "removeAttribute"
                    value_79 = value_81
                value_82 = value_79
                if not value_79:
                    value_83 = local_t2p_l171_a234491217_1
                    value_84 = value_83 == "toggleAttribute"
                    value_82 = value_84
                value_70 = value_82
            value_67 = value_70
        value_85 = value_67
        if not value_67:
            value_86 = local_t2p_l170_ee05324780_0
            value_87 = value_86 == "Node"
            value_88 = value_87
            if value_87:
                value_89 = local_t2p_l171_a234491217_1
                value_90 = value_89 == "appendChild"
                value_91 = value_90
                if not value_90:
                    value_92 = local_t2p_l171_a234491217_1
                    value_93 = value_92 == "insertBefore"
                    value_91 = value_93
                value_94 = value_91
                if not value_91:
                    value_95 = local_t2p_l171_a234491217_1
                    value_96 = value_95 == "removeChild"
                    value_94 = value_96
                value_88 = value_94
            value_85 = value_88
        return value_85
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_nodeArgument_21587_f691f6b004 = False
def fn_t2p_rt_browser_dom_ts_nodeArgument_21587_f691f6b004(state, local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1, local_t2p_l174_40543aba3e_2, local_t2p_l175_9a4619eb6b_3, local_t2p_l176_e12fe5541c_4, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_dom_ts_nodeArgument_21587_f691f6b004"
    if not _by_value:
        local_t2p_l172_329f1406cf_0 = local_t2p_l172_329f1406cf_0._value if not local_t2p_l172_329f1406cf_0._state else local_t2p_l172_329f1406cf_0.get()
        local_t2p_l173_06567c6827_1 = local_t2p_l173_06567c6827_1._value if not local_t2p_l173_06567c6827_1._state else local_t2p_l173_06567c6827_1.get()
        local_t2p_l174_40543aba3e_2 = local_t2p_l174_40543aba3e_2._value if not local_t2p_l174_40543aba3e_2._state else local_t2p_l174_40543aba3e_2.get()
        local_t2p_l175_9a4619eb6b_3 = local_t2p_l175_9a4619eb6b_3._value if not local_t2p_l175_9a4619eb6b_3._state else local_t2p_l175_9a4619eb6b_3.get()
        local_t2p_l176_e12fe5541c_4 = local_t2p_l176_e12fe5541c_4._value if not local_t2p_l176_e12fe5541c_4._state else local_t2p_l176_e12fe5541c_4.get()
    global _linked_fn_t2p_rt_browser_dom_ts_nodeArgument_21587_f691f6b004, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_dom_ts_nodeArgument_21587_f691f6b004:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_dom_ts_nodeArgument_21587_f691f6b004 = True
    try:
        value_6 = local_t2p_l174_40543aba3e_2
        value_7 = value_6
        if value_6:
            value_8 = local_t2p_l173_06567c6827_1
            value_9 = value_8.tag
            value_10 = value_9 == 1
            value_11 = value_10
            if not value_10:
                value_12 = local_t2p_l173_06567c6827_1
                value_13 = value_12.tag
                value_14 = value_13 == 0
                value_11 = value_14
            value_7 = value_11
        if value_7:
            value_15 = -(1.0)
            return value_15
        else:
            pass
        value_16 = local_t2p_l172_329f1406cf_0
        value_17 = local_t2p_l173_06567c6827_1
        value_18 = fn_t2p_rt_browser_dom_ts_localNode_3988____a11fd13425(state, value_16, value_17, True)
        local_t2p_l177_6943ff4e80_18 = value_18
        value_20 = local_t2p_l177_6943ff4e80_18
        value_21 = value_20 >= 0.0
        if value_21:
            value_22 = local_t2p_l177_6943ff4e80_18
            return value_22
        else:
            pass
        value_23 = local_t2p_l173_06567c6827_1
        value_24 = value_23.tag
        value_25 = value_24 == 7
        value_26 = value_25
        if value_25:
            value_27 = local_t2p_l173_06567c6827_1
            if value_27.tag != 7:
                raise PortableFault(1, None)
            value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[6].get() if value_29._addressed & (1 << 6) else value_29._fields[6])
            value_31 = _storage._read_tag_f170232bf178d6(value_30, None)
            value_32 = value_31 == 37
            value_26 = value_32
        if value_26:
            value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: cross-document insertion/adoption requires its original protocol", True)
        else:
            pass
        value_34 = local_t2p_l176_e12fe5541c_4
        value_35 = value_34 + "parameter "
        value_36 = local_t2p_l175_9a4619eb6b_3
        local_t2p_l178_3fae759af4_36 = value_36
        value_38 = local_t2p_l178_3fae759af4_36
        value_39 = value_38 == 0.0
        if value_39:
            value_40 = "0"
        else:
            value_41 = local_t2p_l178_3fae759af4_36
            value_42 = _t2p_float_text(value_41, 64, "Decimal")
            value_40 = value_42
        value_43 = value_40
        value_44 = value_35 + value_43
        value_45 = value_44 + " is not of type 'Node'."
        value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_45, True)
        value_47 = -(1.0)
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_insertArguments_22_bcb325c46a = False
def fn_t2p_rt_browser_dom_ts_insertArguments_22_bcb325c46a(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_insertArguments_22_bcb325c46a"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
        local_t2p_l180_1b5db7117d_1 = local_t2p_l180_1b5db7117d_1._value if not local_t2p_l180_1b5db7117d_1._state else local_t2p_l180_1b5db7117d_1.get()
        local_t2p_l181_d33c509333_2 = local_t2p_l181_d33c509333_2._value if not local_t2p_l181_d33c509333_2._state else local_t2p_l181_d33c509333_2.get()
        local_t2p_l182_cadb927072_3 = local_t2p_l182_cadb927072_3._value if not local_t2p_l182_cadb927072_3._state else local_t2p_l182_cadb927072_3.get()
        local_t2p_l183_c8ce4b4dfb_4 = local_t2p_l183_c8ce4b4dfb_4._value if not local_t2p_l183_c8ce4b4dfb_4._state else local_t2p_l183_c8ce4b4dfb_4.get()
        local_t2p_l184_b59a86a168_5 = local_t2p_l184_b59a86a168_5._value if not local_t2p_l184_b59a86a168_5._state else local_t2p_l184_b59a86a168_5.get()
    global _linked_fn_t2p_rt_browser_dom_ts_insertArguments_22_bcb325c46a, unit_aae94d9c4648, unit_bc6bfd611a40, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_dom_ts_insertArguments_22_bcb325c46a:
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_dom_ts_insertArguments_22_bcb325c46a = True
    try:
        value_7 = local_t2p_l179_3f91bb9e57_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        local_t2p_l185_cf50a3ed13_9 = value_9
        value_11 = _Vector([], 0)
        local_t2p_l186_9ff616a9ae_11 = _Cell(value_11)
        value_13 = local_t2p_l186_9ff616a9ae_11
        value_14 = value_13
        local_t2p_l187_a8ac76b31e_14 = value_14
        local_t2p_l188_42f5e9db0d_15 = 0.0
        while True:
            value_17 = local_t2p_l188_42f5e9db0d_15
            value_18 = local_t2p_l181_d33c509333_2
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
                value_25 = local_t2p_l181_d33c509333_2
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l188_42f5e9db0d_15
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
                local_t2p_l189_8a5c294126_30 = value_30
                value_32 = local_t2p_l189_8a5c294126_30
                value_33 = value_32.tag
                value_34 = value_33 == 7
                value_35 = value_34
                if value_34:
                    value_36 = local_t2p_l189_8a5c294126_30
                    if value_36.tag != 7:
                        raise PortableFault(1, None)
                    value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[6].get() if value_38._addressed & (1 << 6) else value_38._fields[6])
                    value_40 = _storage._read_tag_f170232bf178d6(value_39, None)
                    value_41 = value_40 == 37
                    value_35 = value_41
                if value_35:
                    def value_42():
                        nonlocal local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5, local_t2p_l188_42f5e9db0d_15
                        value_43 = local_t2p_l187_a8ac76b31e_14
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43._value if not value_43._state else value_43.get()
                        value_45 = local_t2p_l179_3f91bb9e57_0
                        value_46 = local_t2p_l189_8a5c294126_30
                        value_47 = local_t2p_l188_42f5e9db0d_15
                        value_48 = value_47 + 1.0
                        value_49 = local_t2p_l184_b59a86a168_5
                        value_50 = fn_t2p_rt_browser_dom_ts_nodeArgument_21587_f691f6b004(state, value_45, value_46, False, value_48, value_49, True)
                        value_51 = value_44.capacity
                        try:
                            value_44.cells.append(_Cell(value_50))
                            value_52 = len(value_44.cells)
                            value_44.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                            if value_44.capacity != value_51:
                                value_44.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    value_42()
                else:
                    def value_53():
                        nonlocal local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5, local_t2p_l188_42f5e9db0d_15
                        value_54 = local_t2p_l187_a8ac76b31e_14
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54._value if not value_54._state else value_54.get()
                        value_56 = local_t2p_l185_cf50a3ed13_9
                        value_57 = local_t2p_l189_8a5c294126_30
                        value_58 = local_t2p_l184_b59a86a168_5
                        value_59 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_57, value_58, True)
                        value_60 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateText_1782__76331ba5d6(state, value_56, value_59, True)
                        value_61 = value_55.capacity
                        try:
                            value_55.cells.append(_Cell(value_60))
                            value_62 = len(value_55.cells)
                            value_55.capacity = value_61 if value_62 <= value_61 else max(value_62, max(1, value_61 * 2))
                            if value_55.capacity != value_61:
                                value_55.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    value_53()
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_63 = local_t2p_l188_42f5e9db0d_15
                value_64 = value_63 + 1.0
                local_t2p_l188_42f5e9db0d_15 = value_64
            except _Continue:
                continue
            except _Break:
                break
        value_65 = local_t2p_l182_cadb927072_3
        value_66 = value_65 == "replaceChildren"
        local_t2p_l190_f685e4f0ec_66 = value_66
        value_68 = local_t2p_l187_a8ac76b31e_14
        if value_68 is None:
            raise PortableFault(1, None)
        value_69 = value_68._value if not value_68._state else value_68.get()
        value_70 = len(value_69.cells)
        value_71 = int(value_70) & ((1 << 64) - 1)
        value_72 = float(value_71)
        value_73 = value_72 == 0.0
        value_74 = value_73
        if value_73:
            value_75 = local_t2p_l190_f685e4f0ec_66
            value_76 = not (value_75)
            value_74 = value_76
        value_77 = value_74
        if value_74:
            value_78 = local_t2p_l183_c8ce4b4dfb_4
            value_79 = value_78 < 0.0
            value_77 = value_79
        if value_77:
            value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_80)
        else:
            pass
        value_81 = local_t2p_l185_cf50a3ed13_9
        value_82 = local_t2p_l180_1b5db7117d_1
        value_83 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_81, value_82, True)
        if value_83 is None:
            raise PortableFault(1, None)
        value_84 = value_83._value if not value_83._state else value_83.get()
        value_85 = (value_84._fields[6].get() if value_84._addressed & (1 << 6) else value_84._fields[6])
        local_t2p_l191_cb775d94fb_85 = value_85
        value_87 = -(1.0)
        local_t2p_l192_b4c235048b_87 = value_87
        value_89 = local_t2p_l183_c8ce4b4dfb_4
        value_90 = value_89 >= 0.0
        if value_90:
            local_t2p_l193_447a231ebb_90 = False
            local_t2p_l194_cfeac37c04_91 = 0.0
            while True:
                value_93 = local_t2p_l194_cfeac37c04_91
                value_94 = local_t2p_l191_cb775d94fb_85
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94._value if not value_94._state else value_94.get()
                value_96 = len(value_95.cells)
                value_97 = int(value_96) & ((1 << 64) - 1)
                value_98 = float(value_97)
                value_99 = value_93 < value_98
                value_100 = value_99
                if not value_100:
                    break
                try:
                    value_101 = local_t2p_l191_cb775d94fb_85
                    if value_101 is None:
                        raise PortableFault(1, None)
                    value_102 = value_101._value if not value_101._state else value_101.get()
                    value_103 = local_t2p_l194_cfeac37c04_91
                    value_104 = value_103
                    if math.isnan(value_104):
                        value_104 = 0
                    elif math.isinf(value_104):
                        value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                    else:
                        value_104 = int(value_104)
                    value_105 = int(value_104) & ((1 << 64) - 1)
                    if value_105 < 0 or value_105 >= len(value_102.cells):
                        raise PortableFault(1, None)
                    value_106 = value_102.cells[value_105]
                    value_106 = value_106._value if not value_106._state else value_106.get()
                    value_107 = local_t2p_l183_c8ce4b4dfb_4
                    value_108 = value_106 == value_107
                    if value_108:
                        def value_109():
                            nonlocal local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5, local_t2p_l190_f685e4f0ec_66, local_t2p_l192_b4c235048b_87, local_t2p_l193_447a231ebb_90, local_t2p_l194_cfeac37c04_91
                            local_t2p_l193_447a231ebb_90 = True
                            raise _Continue()
                        value_109()
                    else:
                        pass
                    value_110 = local_t2p_l193_447a231ebb_90
                    value_111 = not (value_110)
                    if value_111:
                        def value_112():
                            nonlocal local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5, local_t2p_l190_f685e4f0ec_66, local_t2p_l192_b4c235048b_87, local_t2p_l193_447a231ebb_90, local_t2p_l194_cfeac37c04_91
                            raise _Continue()
                        value_112()
                    else:
                        pass
                    local_t2p_l195_c327a541d6_112 = False
                    def value_114():
                        nonlocal local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5, local_t2p_l190_f685e4f0ec_66, local_t2p_l192_b4c235048b_87, local_t2p_l193_447a231ebb_90, local_t2p_l194_cfeac37c04_91, local_t2p_l195_c327a541d6_112
                        local_t2p_l196_c7afb23433_114 = 0.0
                        while True:
                            value_116 = local_t2p_l196_c7afb23433_114
                            value_117 = local_t2p_l187_a8ac76b31e_14
                            if value_117 is None:
                                raise PortableFault(1, None)
                            value_118 = value_117._value if not value_117._state else value_117.get()
                            value_119 = len(value_118.cells)
                            value_120 = int(value_119) & ((1 << 64) - 1)
                            value_121 = float(value_120)
                            value_122 = value_116 < value_121
                            value_123 = value_122
                            if not value_123:
                                break
                            try:
                                value_124 = local_t2p_l187_a8ac76b31e_14
                                if value_124 is None:
                                    raise PortableFault(1, None)
                                value_125 = value_124._value if not value_124._state else value_124.get()
                                value_126 = local_t2p_l196_c7afb23433_114
                                value_127 = value_126
                                if math.isnan(value_127):
                                    value_127 = 0
                                elif math.isinf(value_127):
                                    value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                                else:
                                    value_127 = int(value_127)
                                value_128 = int(value_127) & ((1 << 64) - 1)
                                if value_128 < 0 or value_128 >= len(value_125.cells):
                                    raise PortableFault(1, None)
                                value_129 = value_125.cells[value_128]
                                value_129 = value_129._value if not value_129._state else value_129.get()
                                value_130 = local_t2p_l191_cb775d94fb_85
                                if value_130 is None:
                                    raise PortableFault(1, None)
                                value_131 = value_130._value if not value_130._state else value_130.get()
                                value_132 = local_t2p_l194_cfeac37c04_91
                                value_133 = value_132
                                if math.isnan(value_133):
                                    value_133 = 0
                                elif math.isinf(value_133):
                                    value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                                else:
                                    value_133 = int(value_133)
                                value_134 = int(value_133) & ((1 << 64) - 1)
                                if value_134 < 0 or value_134 >= len(value_131.cells):
                                    raise PortableFault(1, None)
                                value_135 = value_131.cells[value_134]
                                value_135 = value_135._value if not value_135._state else value_135.get()
                                value_136 = value_129 == value_135
                                if value_136:
                                    local_t2p_l195_c327a541d6_112 = True
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_137 = local_t2p_l196_c7afb23433_114
                                value_138 = value_137 + 1.0
                                local_t2p_l196_c7afb23433_114 = value_138
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_114()
                    value_139 = local_t2p_l195_c327a541d6_112
                    value_140 = not (value_139)
                    if value_140:
                        def value_141():
                            nonlocal local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5, local_t2p_l190_f685e4f0ec_66, local_t2p_l192_b4c235048b_87, local_t2p_l193_447a231ebb_90, local_t2p_l194_cfeac37c04_91, local_t2p_l195_c327a541d6_112
                            value_142 = local_t2p_l191_cb775d94fb_85
                            if value_142 is None:
                                raise PortableFault(1, None)
                            value_143 = value_142._value if not value_142._state else value_142.get()
                            value_144 = local_t2p_l194_cfeac37c04_91
                            value_145 = value_144
                            if math.isnan(value_145):
                                value_145 = 0
                            elif math.isinf(value_145):
                                value_145 = ((1 << 64) - 1) if value_145 > 0 else 0
                            else:
                                value_145 = int(value_145)
                            value_146 = int(value_145) & ((1 << 64) - 1)
                            if value_146 < 0 or value_146 >= len(value_143.cells):
                                raise PortableFault(1, None)
                            value_147 = value_143.cells[value_146]
                            value_147 = value_147._value if not value_147._state else value_147.get()
                            local_t2p_l192_b4c235048b_87 = value_147
                            raise _Break()
                        value_141()
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_148 = local_t2p_l194_cfeac37c04_91
                    value_149 = value_148 + 1.0
                    local_t2p_l194_cfeac37c04_91 = value_149
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_150 = local_t2p_l187_a8ac76b31e_14
        if value_150 is None:
            raise PortableFault(1, None)
        value_151 = value_150._value if not value_150._state else value_150.get()
        value_152 = len(value_151.cells)
        value_153 = int(value_152) & ((1 << 64) - 1)
        value_154 = float(value_153)
        value_155 = value_154 == 1.0
        if value_155:
            value_157 = local_t2p_l187_a8ac76b31e_14
            if value_157 is None:
                raise PortableFault(1, None)
            value_158 = value_157._value if not value_157._state else value_157.get()
            value_159 = 0.0
            if math.isnan(value_159):
                value_159 = 0
            elif math.isinf(value_159):
                value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
            else:
                value_159 = int(value_159)
            value_160 = int(value_159) & ((1 << 64) - 1)
            if value_160 < 0 or value_160 >= len(value_158.cells):
                raise PortableFault(1, None)
            value_161 = value_158.cells[value_160]
            value_161 = value_161._value if not value_161._state else value_161.get()
            value_156 = value_161
        else:
            value_162 = local_t2p_l185_cf50a3ed13_9
            value_163 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateFragment_1_bd3f7ed155(state, value_162, True)
            value_156 = value_163
        local_t2p_l197_205f8a75d2_163 = value_156
        value_165 = local_t2p_l187_a8ac76b31e_14
        if value_165 is None:
            raise PortableFault(1, None)
        value_166 = value_165._value if not value_165._state else value_165.get()
        value_167 = len(value_166.cells)
        value_168 = int(value_167) & ((1 << 64) - 1)
        value_169 = float(value_168)
        value_170 = value_169 > 1.0
        if value_170:
            local_t2p_l198_da5bf2b888_170 = 0.0
            while True:
                value_172 = local_t2p_l198_da5bf2b888_170
                value_173 = local_t2p_l187_a8ac76b31e_14
                if value_173 is None:
                    raise PortableFault(1, None)
                value_174 = value_173._value if not value_173._state else value_173.get()
                value_175 = len(value_174.cells)
                value_176 = int(value_175) & ((1 << 64) - 1)
                value_177 = float(value_176)
                value_178 = value_172 < value_177
                value_179 = value_178
                if not value_179:
                    break
                try:
                    value_180 = local_t2p_l185_cf50a3ed13_9
                    value_181 = local_t2p_l197_205f8a75d2_163
                    value_182 = local_t2p_l187_a8ac76b31e_14
                    if value_182 is None:
                        raise PortableFault(1, None)
                    value_183 = value_182._value if not value_182._state else value_182.get()
                    value_184 = local_t2p_l198_da5bf2b888_170
                    value_185 = value_184
                    if math.isnan(value_185):
                        value_185 = 0
                    elif math.isinf(value_185):
                        value_185 = ((1 << 64) - 1) if value_185 > 0 else 0
                    else:
                        value_185 = int(value_185)
                    value_186 = int(value_185) & ((1 << 64) - 1)
                    if value_186 < 0 or value_186 >= len(value_183.cells):
                        raise PortableFault(1, None)
                    value_187 = value_183.cells[value_186]
                    value_187 = value_187._value if not value_187._state else value_187.get()
                    value_188 = -(1.0)
                    value_189 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf(state, value_180, value_181, value_187, value_188, True)
                    local_t2p_l199_7c77063e68_189 = value_189
                    value_191 = local_t2p_l199_7c77063e68_189
                    value_192 = value_191 != ""
                    if value_192:
                        def value_193():
                            nonlocal local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5, local_t2p_l190_f685e4f0ec_66, local_t2p_l192_b4c235048b_87, local_t2p_l197_205f8a75d2_163, local_t2p_l198_da5bf2b888_170, local_t2p_l199_7c77063e68_189
                            value_194 = local_t2p_l179_3f91bb9e57_0
                            value_195 = local_t2p_l199_7c77063e68_189
                            value_196 = local_t2p_l184_b59a86a168_5
                            value_197 = value_196 + "The node cannot be inserted into a document fragment."
                            value_198 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_194, value_195, value_197, True)
                            raise _Thrown("_exception_e18b50ad06c684", value_198, True)
                        value_193()
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_199 = local_t2p_l198_da5bf2b888_170
                    value_200 = value_199 + 1.0
                    local_t2p_l198_da5bf2b888_170 = value_200
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_201 = local_t2p_l185_cf50a3ed13_9
        value_202 = local_t2p_l180_1b5db7117d_1
        value_203 = local_t2p_l197_205f8a75d2_163
        value_204 = -(1.0)
        value_205 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc(state, value_201, value_202, value_203, value_204, True)
        local_t2p_l200_41909c15b8_205 = value_205
        value_207 = local_t2p_l200_41909c15b8_205
        value_208 = value_207 != ""
        if value_208:
            value_209 = local_t2p_l179_3f91bb9e57_0
            value_210 = local_t2p_l200_41909c15b8_205
            value_211 = local_t2p_l184_b59a86a168_5
            value_212 = value_211 + "The new child element contains the parent."
            value_213 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_209, value_210, value_212, True)
            raise _Thrown("_exception_e18b50ad06c684", value_213, True)
        else:
            pass
        value_214 = local_t2p_l190_f685e4f0ec_66
        if value_214:
            value_215 = local_t2p_l185_cf50a3ed13_9
            value_216 = local_t2p_l180_1b5db7117d_1
            value_217 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2(state, value_215, value_216, "", True)
        else:
            pass
        value_218 = local_t2p_l182_cadb927072_3
        value_219 = value_218 == "prepend"
        if value_219:
            value_220 = local_t2p_l185_cf50a3ed13_9
            value_221 = local_t2p_l180_1b5db7117d_1
            value_222 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_220, value_221, True)
            if value_222 is None:
                raise PortableFault(1, None)
            value_223 = value_222._value if not value_222._state else value_222.get()
            value_224 = (value_223._fields[6].get() if value_223._addressed & (1 << 6) else value_223._fields[6])
            local_t2p_l201_6cec617665_224 = value_224
            value_226 = local_t2p_l201_6cec617665_224
            if value_226 is None:
                raise PortableFault(1, None)
            value_227 = value_226._value if not value_226._state else value_226.get()
            value_228 = len(value_227.cells)
            value_229 = int(value_228) & ((1 << 64) - 1)
            value_230 = float(value_229)
            value_231 = value_230 > 0.0
            if value_231:
                value_232 = local_t2p_l201_6cec617665_224
                if value_232 is None:
                    raise PortableFault(1, None)
                value_233 = value_232._value if not value_232._state else value_232.get()
                value_234 = 0.0
                if math.isnan(value_234):
                    value_234 = 0
                elif math.isinf(value_234):
                    value_234 = ((1 << 64) - 1) if value_234 > 0 else 0
                else:
                    value_234 = int(value_234)
                value_235 = int(value_234) & ((1 << 64) - 1)
                if value_235 < 0 or value_235 >= len(value_233.cells):
                    raise PortableFault(1, None)
                value_236 = value_233.cells[value_235]
                value_236 = value_236._value if not value_236._state else value_236.get()
                local_t2p_l192_b4c235048b_87 = value_236
            else:
                pass
        else:
            pass
        value_237 = local_t2p_l183_c8ce4b4dfb_4
        value_238 = value_237 >= 0.0
        value_239 = value_238
        if value_238:
            value_240 = local_t2p_l185_cf50a3ed13_9
            value_241 = local_t2p_l183_c8ce4b4dfb_4
            value_242 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_240, value_241, True)
            if value_242 is None:
                raise PortableFault(1, None)
            value_243 = value_242._value if not value_242._state else value_242.get()
            value_244 = (value_243._fields[5].get() if value_243._addressed & (1 << 5) else value_243._fields[5])
            value_245 = local_t2p_l180_1b5db7117d_1
            value_246 = value_244 == value_245
            value_239 = value_246
        if value_239:
            value_248 = local_t2p_l185_cf50a3ed13_9
            value_249 = local_t2p_l180_1b5db7117d_1
            value_250 = local_t2p_l197_205f8a75d2_163
            value_251 = local_t2p_l183_c8ce4b4dfb_4
            value_252 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomReplaceChild_841_3e73a165d5(state, value_248, value_249, value_250, value_251, True)
            value_247 = value_252
        else:
            value_253 = local_t2p_l185_cf50a3ed13_9
            value_254 = local_t2p_l180_1b5db7117d_1
            value_255 = local_t2p_l197_205f8a75d2_163
            value_256 = local_t2p_l192_b4c235048b_87
            value_257 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf(state, value_253, value_254, value_255, value_256, True)
            value_247 = value_257
        local_t2p_l202_29620d5fd4_257 = value_247
        value_259 = local_t2p_l202_29620d5fd4_257
        value_260 = value_259 != ""
        if value_260:
            value_261 = local_t2p_l179_3f91bb9e57_0
            value_262 = local_t2p_l202_29620d5fd4_257
            value_263 = local_t2p_l184_b59a86a168_5
            value_264 = value_263 + "The new child element contains the parent."
            value_265 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_261, value_262, value_264, True)
            raise _Thrown("_exception_e18b50ad06c684", value_265, True)
        else:
            pass
        value_266 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_266)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_method_24033____c902eead6f = False
def fn_t2p_rt_browser_dom_ts_method_24033____c902eead6f(state, local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1, local_t2p_l205_1523613f66_2, local_t2p_l206_5d7f623191_3, local_t2p_l207_f203ca8f52_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_method_24033____c902eead6f"
    if not _by_value:
        local_t2p_l203_4e0e49947a_0 = local_t2p_l203_4e0e49947a_0._value if not local_t2p_l203_4e0e49947a_0._state else local_t2p_l203_4e0e49947a_0.get()
        local_t2p_l204_5d2babe075_1 = local_t2p_l204_5d2babe075_1._value if not local_t2p_l204_5d2babe075_1._state else local_t2p_l204_5d2babe075_1.get()
        local_t2p_l205_1523613f66_2 = local_t2p_l205_1523613f66_2._value if not local_t2p_l205_1523613f66_2._state else local_t2p_l205_1523613f66_2.get()
        local_t2p_l206_5d7f623191_3 = local_t2p_l206_5d7f623191_3._value if not local_t2p_l206_5d7f623191_3._state else local_t2p_l206_5d7f623191_3.get()
        local_t2p_l207_f203ca8f52_4 = local_t2p_l207_f203ca8f52_4._value if not local_t2p_l207_f203ca8f52_4._state else local_t2p_l207_f203ca8f52_4.get()
    global _linked_fn_t2p_rt_browser_dom_ts_method_24033____c902eead6f, unit_3e8550d7330a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_aae94d9c4648, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d4a918f8e741, unit_de618a50001c, unit_e4b3e2c7752e, unit_eb89fb697373, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_dom_ts_method_24033____c902eead6f:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_namespace_379bd08760 as unit_e4b3e2c7752e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_dom_ts_method_24033____c902eead6f = True
    try:
        value_6 = local_t2p_l203_4e0e49947a_0
        value_7 = local_t2p_l204_5d2babe075_1
        value_8 = local_t2p_l206_5d7f623191_3
        value_9 = fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_6, value_7, value_8, True)
        local_t2p_l208_22c452a454_9 = value_9
        value_11 = local_t2p_l206_5d7f623191_3
        value_12 = local_t2p_l207_f203ca8f52_4
        value_13 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_11, value_12, True)
        local_t2p_l209_724b6680cc_13 = value_13
        value_15 = local_t2p_l207_f203ca8f52_4
        value_16 = value_15 == "append"
        value_17 = value_16
        if not value_16:
            value_18 = local_t2p_l207_f203ca8f52_4
            value_19 = value_18 == "prepend"
            value_17 = value_19
        value_20 = value_17
        if not value_17:
            value_21 = local_t2p_l207_f203ca8f52_4
            value_22 = value_21 == "replaceChildren"
            value_20 = value_22
        if value_20:
            value_23 = local_t2p_l203_4e0e49947a_0
            value_24 = local_t2p_l208_22c452a454_9
            value_25 = local_t2p_l205_1523613f66_2
            value_26 = local_t2p_l207_f203ca8f52_4
            value_27 = -(1.0)
            value_28 = local_t2p_l209_724b6680cc_13
            value_29 = fn_t2p_rt_browser_dom_ts_insertArguments_22_bcb325c46a(state, value_23, value_24, value_25, value_26, value_27, value_28, True)
            raise _Return(value_29)
        else:
            pass
        value_30 = local_t2p_l207_f203ca8f52_4
        value_31 = value_30 == "replaceWith"
        if value_31:
            value_32 = local_t2p_l203_4e0e49947a_0
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
            value_35 = local_t2p_l208_22c452a454_9
            value_36 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_34, value_35, True)
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
            local_t2p_l210_0f00f135c2_38 = value_38
            value_40 = local_t2p_l210_0f00f135c2_38
            value_41 = value_40 < 0.0
            if value_41:
                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_42 = value_43
            else:
                value_44 = local_t2p_l203_4e0e49947a_0
                value_45 = local_t2p_l210_0f00f135c2_38
                value_46 = local_t2p_l205_1523613f66_2
                value_47 = local_t2p_l207_f203ca8f52_4
                value_48 = local_t2p_l208_22c452a454_9
                value_49 = local_t2p_l209_724b6680cc_13
                value_50 = fn_t2p_rt_browser_dom_ts_insertArguments_22_bcb325c46a(state, value_44, value_45, value_46, value_47, value_48, value_49, True)
                value_42 = value_50
            raise _Return(value_42)
        else:
            pass
        value_51 = local_t2p_l207_f203ca8f52_4
        value_52 = value_51 == "remove"
        if value_52:
            value_53 = local_t2p_l203_4e0e49947a_0
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
            value_56 = local_t2p_l208_22c452a454_9
            value_57 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_55, value_56, True)
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_59 = (value_58._fields[5].get() if value_58._addressed & (1 << 5) else value_58._fields[5])
            local_t2p_l211_804722c2e7_59 = value_59
            value_61 = local_t2p_l211_804722c2e7_59
            value_62 = value_61 >= 0.0
            if value_62:
                value_63 = local_t2p_l203_4e0e49947a_0
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63._value if not value_63._state else value_63.get()
                value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                value_66 = local_t2p_l211_804722c2e7_59
                value_67 = local_t2p_l208_22c452a454_9
                value_68 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5(state, value_65, value_66, value_67, True)
            else:
                pass
            value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_69)
        else:
            pass
        value_70 = local_t2p_l206_5d7f623191_3
        value_71 = value_70 == "Node"
        value_72 = value_71
        if value_71:
            value_73 = local_t2p_l207_f203ca8f52_4
            value_74 = value_73 == "getRootNode"
            value_72 = value_74
        if value_72:
            value_75 = local_t2p_l205_1523613f66_2
            if value_75 is None:
                raise PortableFault(1, None)
            value_76 = value_75._value if not value_75._state else value_75.get()
            value_77 = len(value_76.cells)
            value_78 = int(value_77) & ((1 << 64) - 1)
            value_79 = float(value_78)
            value_80 = value_79 > 0.0
            value_81 = value_80
            if value_80:
                value_82 = local_t2p_l205_1523613f66_2
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82._value if not value_82._state else value_82.get()
                value_84 = 0.0
                if math.isnan(value_84):
                    value_84 = 0
                elif math.isinf(value_84):
                    value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                else:
                    value_84 = int(value_84)
                value_85 = int(value_84) & ((1 << 64) - 1)
                if value_85 < 0 or value_85 >= len(value_83.cells):
                    raise PortableFault(1, None)
                value_86 = value_83.cells[value_85]
                value_86 = value_86._value if not value_86._state else value_86.get()
                value_87 = value_86.tag
                value_88 = value_87 != 0
                value_81 = value_88
            value_89 = value_81
            if value_81:
                value_90 = local_t2p_l205_1523613f66_2
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90._value if not value_90._state else value_90.get()
                value_92 = 0.0
                if math.isnan(value_92):
                    value_92 = 0
                elif math.isinf(value_92):
                    value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                else:
                    value_92 = int(value_92)
                value_93 = int(value_92) & ((1 << 64) - 1)
                if value_93 < 0 or value_93 >= len(value_91.cells):
                    raise PortableFault(1, None)
                value_94 = value_91.cells[value_93]
                value_94 = value_94._value if not value_94._state else value_94.get()
                value_95 = value_94.tag
                value_96 = value_95 != 1
                value_89 = value_96
            if value_89:
                value_97 = local_t2p_l205_1523613f66_2
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97._value if not value_97._state else value_97.get()
                value_99 = 0.0
                if math.isnan(value_99):
                    value_99 = 0
                elif math.isinf(value_99):
                    value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                else:
                    value_99 = int(value_99)
                value_100 = int(value_99) & ((1 << 64) - 1)
                if value_100 < 0 or value_100 >= len(value_98.cells):
                    raise PortableFault(1, None)
                value_101 = value_98.cells[value_100]
                value_101 = value_101._value if not value_101._state else value_101.get()
                value_102 = value_101.tag
                value_103 = value_102 != 7
                if value_103:
                    value_104 = local_t2p_l209_724b6680cc_13
                    value_105 = value_104 + "Expected an options dictionary."
                    value_106 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_105, True)
                    raise _Return(value_106)
                else:
                    pass
                value_107 = local_t2p_l205_1523613f66_2
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107._value if not value_107._state else value_107.get()
                value_109 = 0.0
                if math.isnan(value_109):
                    value_109 = 0
                elif math.isinf(value_109):
                    value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                else:
                    value_109 = int(value_109)
                value_110 = int(value_109) & ((1 << 64) - 1)
                if value_110 < 0 or value_110 >= len(value_108.cells):
                    raise PortableFault(1, None)
                value_111 = value_108.cells[value_110]
                value_111 = value_111._value if not value_111._state else value_111.get()
                value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_111, "composed", True)
                value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_112, True)
            else:
                pass
            value_114 = local_t2p_l208_22c452a454_9
            local_t2p_l212_c44a312e45_114 = value_114
            while True:
                value_116 = local_t2p_l203_4e0e49947a_0
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116._value if not value_116._state else value_116.get()
                value_118 = (value_117._fields[0].get() if value_117._addressed & (1 << 0) else value_117._fields[0])
                value_119 = local_t2p_l212_c44a312e45_114
                value_120 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_118, value_119, True)
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120._value if not value_120._state else value_120.get()
                value_122 = (value_121._fields[5].get() if value_121._addressed & (1 << 5) else value_121._fields[5])
                value_123 = value_122 >= 0.0
                value_124 = value_123
                if not value_124:
                    break
                try:
                    value_125 = local_t2p_l203_4e0e49947a_0
                    if value_125 is None:
                        raise PortableFault(1, None)
                    value_126 = value_125._value if not value_125._state else value_125.get()
                    value_127 = (value_126._fields[0].get() if value_126._addressed & (1 << 0) else value_126._fields[0])
                    value_128 = local_t2p_l212_c44a312e45_114
                    value_129 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_127, value_128, True)
                    if value_129 is None:
                        raise PortableFault(1, None)
                    value_130 = value_129._value if not value_129._state else value_129.get()
                    value_131 = (value_130._fields[5].get() if value_130._addressed & (1 << 5) else value_130._fields[5])
                    local_t2p_l212_c44a312e45_114 = value_131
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
            value_132 = local_t2p_l203_4e0e49947a_0
            value_133 = local_t2p_l212_c44a312e45_114
            value_134 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_132, value_133, True)
            raise _Return(value_134)
        else:
            pass
        value_135 = local_t2p_l206_5d7f623191_3
        value_136 = value_135 == "Node"
        value_137 = value_136
        if value_136:
            value_138 = local_t2p_l207_f203ca8f52_4
            value_139 = value_138 == "contains"
            value_137 = value_139
        if value_137:
            value_140 = local_t2p_l205_1523613f66_2
            value_141 = local_t2p_l209_724b6680cc_13
            value_142 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_140, 1.0, value_141, True)
            value_143 = local_t2p_l203_4e0e49947a_0
            value_144 = local_t2p_l205_1523613f66_2
            if value_144 is None:
                raise PortableFault(1, None)
            value_145 = value_144._value if not value_144._state else value_144.get()
            value_146 = 0.0
            if math.isnan(value_146):
                value_146 = 0
            elif math.isinf(value_146):
                value_146 = ((1 << 64) - 1) if value_146 > 0 else 0
            else:
                value_146 = int(value_146)
            value_147 = int(value_146) & ((1 << 64) - 1)
            if value_147 < 0 or value_147 >= len(value_145.cells):
                raise PortableFault(1, None)
            value_148 = value_145.cells[value_147]
            value_148 = value_148._value if not value_148._state else value_148.get()
            value_149 = local_t2p_l209_724b6680cc_13
            value_150 = fn_t2p_rt_browser_dom_ts_nodeArgument_21587_f691f6b004(state, value_143, value_148, True, 1.0, value_149, True)
            local_t2p_l213_82c75efeee_150 = value_150
            while True:
                value_152 = local_t2p_l213_82c75efeee_150
                value_153 = value_152 >= 0.0
                value_154 = value_153
                if not value_154:
                    break
                try:
                    value_155 = local_t2p_l213_82c75efeee_150
                    value_156 = local_t2p_l208_22c452a454_9
                    value_157 = value_155 == value_156
                    if value_157:
                        def value_158():
                            nonlocal local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1, local_t2p_l205_1523613f66_2, local_t2p_l206_5d7f623191_3, local_t2p_l207_f203ca8f52_4, local_t2p_l208_22c452a454_9, local_t2p_l209_724b6680cc_13, local_t2p_l213_82c75efeee_150
                            value_159 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
                            raise _Return(value_159)
                        value_158()
                    else:
                        pass
                    value_160 = local_t2p_l203_4e0e49947a_0
                    if value_160 is None:
                        raise PortableFault(1, None)
                    value_161 = value_160._value if not value_160._state else value_160.get()
                    value_162 = (value_161._fields[0].get() if value_161._addressed & (1 << 0) else value_161._fields[0])
                    value_163 = local_t2p_l213_82c75efeee_150
                    value_164 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_162, value_163, True)
                    if value_164 is None:
                        raise PortableFault(1, None)
                    value_165 = value_164._value if not value_164._state else value_164.get()
                    value_166 = (value_165._fields[5].get() if value_165._addressed & (1 << 5) else value_165._fields[5])
                    local_t2p_l213_82c75efeee_150 = value_166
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
            value_167 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
            raise _Return(value_167)
        else:
            pass
        value_168 = local_t2p_l207_f203ca8f52_4
        value_169 = value_168 == "createDocumentFragment"
        if value_169:
            value_170 = local_t2p_l203_4e0e49947a_0
            value_171 = local_t2p_l203_4e0e49947a_0
            if value_171 is None:
                raise PortableFault(1, None)
            value_172 = value_171._value if not value_171._state else value_171.get()
            value_173 = (value_172._fields[0].get() if value_172._addressed & (1 << 0) else value_172._fields[0])
            value_174 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateFragment_1_bd3f7ed155(state, value_173, True)
            value_175 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_170, value_174, True)
            raise _Return(value_175)
        else:
            pass
        value_176 = local_t2p_l205_1523613f66_2
        value_177 = local_t2p_l207_f203ca8f52_4
        value_178 = value_177 == "setAttribute"
        value_179 = value_178
        if not value_178:
            value_180 = local_t2p_l207_f203ca8f52_4
            value_181 = value_180 == "insertBefore"
            value_179 = value_181
        value_182 = value_179
        if not value_179:
            value_183 = local_t2p_l207_f203ca8f52_4
            value_184 = value_183 == "createElementNS"
            value_182 = value_184
        if value_182:
            value_185 = 2.0
        else:
            value_185 = 1.0
        value_186 = local_t2p_l209_724b6680cc_13
        value_187 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_176, value_185, value_186, True)
        value_188 = local_t2p_l206_5d7f623191_3
        value_189 = value_188 == "Document"
        value_190 = value_189
        if value_189:
            value_191 = local_t2p_l207_f203ca8f52_4
            value_192 = value_191 == "importNode"
            value_190 = value_192
        if value_190:
            value_193 = local_t2p_l203_4e0e49947a_0
            value_194 = local_t2p_l205_1523613f66_2
            if value_194 is None:
                raise PortableFault(1, None)
            value_195 = value_194._value if not value_194._state else value_194.get()
            value_196 = 0.0
            if math.isnan(value_196):
                value_196 = 0
            elif math.isinf(value_196):
                value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
            else:
                value_196 = int(value_196)
            value_197 = int(value_196) & ((1 << 64) - 1)
            if value_197 < 0 or value_197 >= len(value_195.cells):
                raise PortableFault(1, None)
            value_198 = value_195.cells[value_197]
            value_198 = value_198._value if not value_198._state else value_198.get()
            value_199 = fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36(state, value_193, value_198, True)
            local_t2p_l214_0cab2ba1c0_199 = value_199
            value_201 = local_t2p_l214_0cab2ba1c0_199
            value_202 = local_t2p_l205_1523613f66_2
            if value_202 is None:
                raise PortableFault(1, None)
            value_203 = value_202._value if not value_202._state else value_202.get()
            value_204 = 0.0
            if math.isnan(value_204):
                value_204 = 0
            elif math.isinf(value_204):
                value_204 = ((1 << 64) - 1) if value_204 > 0 else 0
            else:
                value_204 = int(value_204)
            value_205 = int(value_204) & ((1 << 64) - 1)
            if value_205 < 0 or value_205 >= len(value_203.cells):
                raise PortableFault(1, None)
            value_206 = value_203.cells[value_205]
            value_206 = value_206._value if not value_206._state else value_206.get()
            value_207 = local_t2p_l209_724b6680cc_13
            value_208 = fn_t2p_rt_browser_dom_ts_nodeArgument_21587_f691f6b004(state, value_201, value_206, False, 1.0, value_207, True)
            local_t2p_l215_d22d0faa12_208 = value_208
            value_210 = local_t2p_l215_d22d0faa12_208
            value_211 = value_210 == 0.0
            if value_211:
                value_212 = local_t2p_l203_4e0e49947a_0
                value_213 = local_t2p_l209_724b6680cc_13
                value_214 = value_213 + "The node provided is a document, which may not be imported."
                value_215 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_212, "NotSupportedError", value_214, True)
                raise _Thrown("_exception_e18b50ad06c684", value_215, True)
            else:
                pass
            value_216 = local_t2p_l205_1523613f66_2
            if value_216 is None:
                raise PortableFault(1, None)
            value_217 = value_216._value if not value_216._state else value_216.get()
            value_218 = len(value_217.cells)
            value_219 = int(value_218) & ((1 << 64) - 1)
            value_220 = float(value_219)
            value_221 = value_220 > 1.0
            value_222 = value_221
            if value_221:
                value_223 = local_t2p_l205_1523613f66_2
                if value_223 is None:
                    raise PortableFault(1, None)
                value_224 = value_223._value if not value_223._state else value_223.get()
                value_225 = 1.0
                if math.isnan(value_225):
                    value_225 = 0
                elif math.isinf(value_225):
                    value_225 = ((1 << 64) - 1) if value_225 > 0 else 0
                else:
                    value_225 = int(value_225)
                value_226 = int(value_225) & ((1 << 64) - 1)
                if value_226 < 0 or value_226 >= len(value_224.cells):
                    raise PortableFault(1, None)
                value_227 = value_224.cells[value_226]
                value_227 = value_227._value if not value_227._state else value_227.get()
                value_228 = value_227.tag
                value_229 = value_228 == 7
                value_222 = value_229
            if value_222:
                value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: importNode options require a custom-element registry policy", True)
                raise _Return(value_230)
            else:
                pass
            value_231 = local_t2p_l203_4e0e49947a_0
            value_232 = local_t2p_l203_4e0e49947a_0
            if value_232 is None:
                raise PortableFault(1, None)
            value_233 = value_232._value if not value_232._state else value_232.get()
            value_234 = (value_233._fields[0].get() if value_233._addressed & (1 << 0) else value_233._fields[0])
            value_235 = local_t2p_l214_0cab2ba1c0_199
            if value_235 is None:
                raise PortableFault(1, None)
            value_236 = value_235._value if not value_235._state else value_235.get()
            value_237 = (value_236._fields[0].get() if value_236._addressed & (1 << 0) else value_236._fields[0])
            value_238 = local_t2p_l215_d22d0faa12_208
            value_239 = local_t2p_l205_1523613f66_2
            if value_239 is None:
                raise PortableFault(1, None)
            value_240 = value_239._value if not value_239._state else value_239.get()
            value_241 = len(value_240.cells)
            value_242 = int(value_241) & ((1 << 64) - 1)
            value_243 = float(value_242)
            value_244 = value_243 > 1.0
            value_245 = value_244
            if value_244:
                value_246 = local_t2p_l205_1523613f66_2
                if value_246 is None:
                    raise PortableFault(1, None)
                value_247 = value_246._value if not value_246._state else value_246.get()
                value_248 = 1.0
                if math.isnan(value_248):
                    value_248 = 0
                elif math.isinf(value_248):
                    value_248 = ((1 << 64) - 1) if value_248 > 0 else 0
                else:
                    value_248 = int(value_248)
                value_249 = int(value_248) & ((1 << 64) - 1)
                if value_249 < 0 or value_249 >= len(value_247.cells):
                    raise PortableFault(1, None)
                value_250 = value_247.cells[value_249]
                value_250 = value_250._value if not value_250._state else value_250.get()
                value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_250, True)
                value_245 = value_251
            value_252 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomImportNode_7308__050ba2555b(state, value_234, value_237, value_238, value_245, True)
            value_253 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_231, value_252, True)
            raise _Return(value_253)
        else:
            pass
        value_254 = local_t2p_l206_5d7f623191_3
        value_255 = value_254 == "Document"
        value_256 = value_255
        if value_255:
            value_257 = local_t2p_l207_f203ca8f52_4
            value_258 = value_257 == "createElementNS"
            value_256 = value_258
        if value_256:
            value_259 = local_t2p_l205_1523613f66_2
            if value_259 is None:
                raise PortableFault(1, None)
            value_260 = value_259._value if not value_259._state else value_259.get()
            value_261 = 0.0
            if math.isnan(value_261):
                value_261 = 0
            elif math.isinf(value_261):
                value_261 = ((1 << 64) - 1) if value_261 > 0 else 0
            else:
                value_261 = int(value_261)
            value_262 = int(value_261) & ((1 << 64) - 1)
            if value_262 < 0 or value_262 >= len(value_260.cells):
                raise PortableFault(1, None)
            value_263 = value_260.cells[value_262]
            value_263 = value_263._value if not value_263._state else value_263.get()
            value_264 = value_263.tag
            value_265 = value_264 == 1
            value_266 = value_265
            if not value_265:
                value_267 = local_t2p_l205_1523613f66_2
                if value_267 is None:
                    raise PortableFault(1, None)
                value_268 = value_267._value if not value_267._state else value_267.get()
                value_269 = 0.0
                if math.isnan(value_269):
                    value_269 = 0
                elif math.isinf(value_269):
                    value_269 = ((1 << 64) - 1) if value_269 > 0 else 0
                else:
                    value_269 = int(value_269)
                value_270 = int(value_269) & ((1 << 64) - 1)
                if value_270 < 0 or value_270 >= len(value_268.cells):
                    raise PortableFault(1, None)
                value_271 = value_268.cells[value_270]
                value_271 = value_271._value if not value_271._state else value_271.get()
                value_272 = value_271.tag
                value_273 = value_272 == 0
                value_266 = value_273
            if value_266:
                value_274 = ""
            else:
                value_275 = local_t2p_l205_1523613f66_2
                if value_275 is None:
                    raise PortableFault(1, None)
                value_276 = value_275._value if not value_275._state else value_275.get()
                value_277 = 0.0
                if math.isnan(value_277):
                    value_277 = 0
                elif math.isinf(value_277):
                    value_277 = ((1 << 64) - 1) if value_277 > 0 else 0
                else:
                    value_277 = int(value_277)
                value_278 = int(value_277) & ((1 << 64) - 1)
                if value_278 < 0 or value_278 >= len(value_276.cells):
                    raise PortableFault(1, None)
                value_279 = value_276.cells[value_278]
                value_279 = value_279._value if not value_279._state else value_279.get()
                value_280 = local_t2p_l209_724b6680cc_13
                value_281 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_279, value_280, True)
                value_274 = value_281
            local_t2p_l216_8c17a7d239_281 = value_274
            value_283 = local_t2p_l205_1523613f66_2
            if value_283 is None:
                raise PortableFault(1, None)
            value_284 = value_283._value if not value_283._state else value_283.get()
            value_285 = 1.0
            if math.isnan(value_285):
                value_285 = 0
            elif math.isinf(value_285):
                value_285 = ((1 << 64) - 1) if value_285 > 0 else 0
            else:
                value_285 = int(value_285)
            value_286 = int(value_285) & ((1 << 64) - 1)
            if value_286 < 0 or value_286 >= len(value_284.cells):
                raise PortableFault(1, None)
            value_287 = value_284.cells[value_286]
            value_287 = value_287._value if not value_287._state else value_287.get()
            value_288 = local_t2p_l209_724b6680cc_13
            value_289 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_287, value_288, True)
            local_t2p_l217_b4ca42f6f8_289 = value_289
            value_291 = local_t2p_l205_1523613f66_2
            if value_291 is None:
                raise PortableFault(1, None)
            value_292 = value_291._value if not value_291._state else value_291.get()
            value_293 = len(value_292.cells)
            value_294 = int(value_293) & ((1 << 64) - 1)
            value_295 = float(value_294)
            value_296 = value_295 > 2.0
            value_297 = value_296
            if value_296:
                value_298 = local_t2p_l205_1523613f66_2
                if value_298 is None:
                    raise PortableFault(1, None)
                value_299 = value_298._value if not value_298._state else value_298.get()
                value_300 = 2.0
                if math.isnan(value_300):
                    value_300 = 0
                elif math.isinf(value_300):
                    value_300 = ((1 << 64) - 1) if value_300 > 0 else 0
                else:
                    value_300 = int(value_300)
                value_301 = int(value_300) & ((1 << 64) - 1)
                if value_301 < 0 or value_301 >= len(value_299.cells):
                    raise PortableFault(1, None)
                value_302 = value_299.cells[value_301]
                value_302 = value_302._value if not value_302._state else value_302.get()
                value_303 = value_302.tag
                value_304 = value_303 != 0
                value_297 = value_304
            value_305 = value_297
            if value_297:
                value_306 = local_t2p_l205_1523613f66_2
                if value_306 is None:
                    raise PortableFault(1, None)
                value_307 = value_306._value if not value_306._state else value_306.get()
                value_308 = 2.0
                if math.isnan(value_308):
                    value_308 = 0
                elif math.isinf(value_308):
                    value_308 = ((1 << 64) - 1) if value_308 > 0 else 0
                else:
                    value_308 = int(value_308)
                value_309 = int(value_308) & ((1 << 64) - 1)
                if value_309 < 0 or value_309 >= len(value_307.cells):
                    raise PortableFault(1, None)
                value_310 = value_307.cells[value_309]
                value_310 = value_310._value if not value_310._state else value_310.get()
                value_311 = value_310.tag
                value_312 = value_311 != 1
                value_305 = value_312
            if value_305:
                value_313 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: namespace creation options/custom elements need original dictionary admission", True)
                raise _Return(value_313)
            else:
                pass
            value_314 = local_t2p_l217_b4ca42f6f8_289
            value_315 = unit_e4b3e2c7752e.fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91(state, value_314, True)
            local_t2p_l218_d0778f7314_315 = value_315
            value_317 = local_t2p_l218_d0778f7314_315
            if value_317 is None:
                raise PortableFault(1, None)
            value_318 = value_317._value if not value_317._state else value_317.get()
            value_319 = (value_318._fields[2].get() if value_318._addressed & (1 << 2) else value_318._fields[2])
            value_320 = value_319 != ""
            if value_320:
                value_321 = local_t2p_l203_4e0e49947a_0
                value_322 = local_t2p_l209_724b6680cc_13
                value_323 = local_t2p_l218_d0778f7314_315
                if value_323 is None:
                    raise PortableFault(1, None)
                value_324 = value_323._value if not value_323._state else value_323.get()
                value_325 = (value_324._fields[2].get() if value_324._addressed & (1 << 2) else value_324._fields[2])
                value_326 = value_322 + value_325
                value_327 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_321, "InvalidCharacterError", value_326, True)
                raise _Thrown("_exception_e18b50ad06c684", value_327, True)
            else:
                pass
            value_328 = local_t2p_l216_8c17a7d239_281
            value_329 = local_t2p_l218_d0778f7314_315
            if value_329 is None:
                raise PortableFault(1, None)
            value_330 = value_329._value if not value_329._state else value_329.get()
            value_331 = (value_330._fields[0].get() if value_330._addressed & (1 << 0) else value_330._fields[0])
            value_332 = local_t2p_l217_b4ca42f6f8_289
            value_333 = unit_e4b3e2c7752e.fn_t2p_rt_browser_namespace_ts_jsBrowserNam_0e77d5e869(state, value_328, value_331, value_332, True)
            value_334 = not (value_333)
            if value_334:
                value_335 = local_t2p_l203_4e0e49947a_0
                value_336 = local_t2p_l209_724b6680cc_13
                value_337 = value_336 + "The namespace URI provided ('"
                value_338 = local_t2p_l216_8c17a7d239_281
                value_339 = value_337 + value_338
                value_340 = value_339 + "') is not valid for the qualified name provided ('"
                value_341 = local_t2p_l217_b4ca42f6f8_289
                value_342 = value_340 + value_341
                value_343 = value_342 + "')."
                value_344 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_335, "NamespaceError", value_343, True)
                raise _Thrown("_exception_e18b50ad06c684", value_344, True)
            else:
                pass
            value_345 = local_t2p_l216_8c17a7d239_281
            value_346 = value_345 == "http://www.w3.org/2000/svg"
            value_347 = value_346
            if value_346:
                value_348 = local_t2p_l218_d0778f7314_315
                if value_348 is None:
                    raise PortableFault(1, None)
                value_349 = value_348._value if not value_348._state else value_348.get()
                value_350 = (value_349._fields[1].get() if value_349._addressed & (1 << 1) else value_349._fields[1])
                value_351 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domSvgInt_ec1cdeb3b4(state, value_350, True)
                value_352 = value_351 == ""
                value_347 = value_352
            if value_347:
                value_353 = local_t2p_l218_d0778f7314_315
                if value_353 is None:
                    raise PortableFault(1, None)
                value_354 = value_353._value if not value_353._state else value_353.get()
                value_355 = (value_354._fields[1].get() if value_354._addressed & (1 << 1) else value_354._fields[1])
                value_356 = "t2p: SVG construction needs the selected native interface: " + value_355
                value_357 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_356, True)
                raise _Return(value_357)
            else:
                pass
            value_358 = local_t2p_l216_8c17a7d239_281
            value_359 = value_358 == "http://www.w3.org/1999/xhtml"
            value_360 = value_359
            if value_359:
                value_361 = local_t2p_l218_d0778f7314_315
                if value_361 is None:
                    raise PortableFault(1, None)
                value_362 = value_361._value if not value_361._state else value_361.get()
                value_363 = (value_362._fields[1].get() if value_362._addressed & (1 << 1) else value_362._fields[1])
                value_364 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domHtmlIn_b7d8799fd6(state, value_363, True)
                value_365 = value_364 == ""
                value_360 = value_365
            value_366 = value_360
            if value_360:
                value_367 = local_t2p_l218_d0778f7314_315
                if value_367 is None:
                    raise PortableFault(1, None)
                value_368 = value_367._value if not value_367._state else value_367.get()
                value_369 = (value_368._fields[1].get() if value_368._addressed & (1 << 1) else value_368._fields[1])
                value_370 = value_369 != "DIV"
                value_366 = value_370
            if value_366:
                value_371 = local_t2p_l218_d0778f7314_315
                if value_371 is None:
                    raise PortableFault(1, None)
                value_372 = value_371._value if not value_371._state else value_371.get()
                value_373 = (value_372._fields[1].get() if value_372._addressed & (1 << 1) else value_372._fields[1])
                value_374 = "t2p: HTML namespace construction needs the selected native interface: " + value_373
                value_375 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_374, True)
                raise _Return(value_375)
            else:
                pass
            value_376 = local_t2p_l203_4e0e49947a_0
            value_377 = local_t2p_l203_4e0e49947a_0
            if value_377 is None:
                raise PortableFault(1, None)
            value_378 = value_377._value if not value_377._state else value_377.get()
            value_379 = (value_378._fields[0].get() if value_378._addressed & (1 << 0) else value_378._fields[0])
            value_380 = local_t2p_l217_b4ca42f6f8_289
            value_381 = local_t2p_l218_d0778f7314_315
            if value_381 is None:
                raise PortableFault(1, None)
            value_382 = value_381._value if not value_381._state else value_381.get()
            value_383 = (value_382._fields[1].get() if value_382._addressed & (1 << 1) else value_382._fields[1])
            value_384 = local_t2p_l216_8c17a7d239_281
            value_385 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_61982c832d(state, value_379, value_380, value_383, value_384, True)
            value_386 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_376, value_385, True)
            raise _Return(value_386)
        else:
            pass
        value_387 = local_t2p_l206_5d7f623191_3
        value_388 = value_387 == "Node"
        if value_388:
            value_389 = local_t2p_l203_4e0e49947a_0
            value_390 = local_t2p_l205_1523613f66_2
            if value_390 is None:
                raise PortableFault(1, None)
            value_391 = value_390._value if not value_390._state else value_390.get()
            value_392 = 0.0
            if math.isnan(value_392):
                value_392 = 0
            elif math.isinf(value_392):
                value_392 = ((1 << 64) - 1) if value_392 > 0 else 0
            else:
                value_392 = int(value_392)
            value_393 = int(value_392) & ((1 << 64) - 1)
            if value_393 < 0 or value_393 >= len(value_391.cells):
                raise PortableFault(1, None)
            value_394 = value_391.cells[value_393]
            value_394 = value_394._value if not value_394._state else value_394.get()
            value_395 = local_t2p_l209_724b6680cc_13
            value_396 = fn_t2p_rt_browser_dom_ts_nodeArgument_21587_f691f6b004(state, value_389, value_394, False, 1.0, value_395, True)
            local_t2p_l219_02df5149c4_396 = value_396
            value_398 = local_t2p_l207_f203ca8f52_4
            value_399 = value_398 == "insertBefore"
            if value_399:
                value_401 = local_t2p_l203_4e0e49947a_0
                value_402 = local_t2p_l205_1523613f66_2
                if value_402 is None:
                    raise PortableFault(1, None)
                value_403 = value_402._value if not value_402._state else value_402.get()
                value_404 = 1.0
                if math.isnan(value_404):
                    value_404 = 0
                elif math.isinf(value_404):
                    value_404 = ((1 << 64) - 1) if value_404 > 0 else 0
                else:
                    value_404 = int(value_404)
                value_405 = int(value_404) & ((1 << 64) - 1)
                if value_405 < 0 or value_405 >= len(value_403.cells):
                    raise PortableFault(1, None)
                value_406 = value_403.cells[value_405]
                value_406 = value_406._value if not value_406._state else value_406.get()
                value_407 = local_t2p_l209_724b6680cc_13
                value_408 = fn_t2p_rt_browser_dom_ts_nodeArgument_21587_f691f6b004(state, value_401, value_406, True, 2.0, value_407, True)
                value_400 = value_408
            else:
                value_409 = -(1.0)
                value_400 = value_409
            local_t2p_l220_e44eb8cb0e_409 = value_400
            value_411 = local_t2p_l207_f203ca8f52_4
            value_412 = value_411 == "removeChild"
            if value_412:
                value_414 = local_t2p_l203_4e0e49947a_0
                if value_414 is None:
                    raise PortableFault(1, None)
                value_415 = value_414._value if not value_414._state else value_414.get()
                value_416 = (value_415._fields[0].get() if value_415._addressed & (1 << 0) else value_415._fields[0])
                value_417 = local_t2p_l208_22c452a454_9
                value_418 = local_t2p_l219_02df5149c4_396
                value_419 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5(state, value_416, value_417, value_418, True)
                value_413 = value_419
            else:
                value_420 = local_t2p_l203_4e0e49947a_0
                if value_420 is None:
                    raise PortableFault(1, None)
                value_421 = value_420._value if not value_420._state else value_420.get()
                value_422 = (value_421._fields[0].get() if value_421._addressed & (1 << 0) else value_421._fields[0])
                value_423 = local_t2p_l208_22c452a454_9
                value_424 = local_t2p_l219_02df5149c4_396
                value_425 = local_t2p_l220_e44eb8cb0e_409
                value_426 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf(state, value_422, value_423, value_424, value_425, True)
                value_413 = value_426
            local_t2p_l221_d6c300ab65_426 = value_413
            value_428 = local_t2p_l221_d6c300ab65_426
            value_429 = value_428 != ""
            if value_429:
                value_430 = local_t2p_l221_d6c300ab65_426
                value_431 = value_430 == "HierarchyRequestError"
                value_432 = value_431
                if value_431:
                    value_433 = local_t2p_l203_4e0e49947a_0
                    if value_433 is None:
                        raise PortableFault(1, None)
                    value_434 = value_433._value if not value_433._state else value_433.get()
                    value_435 = (value_434._fields[0].get() if value_434._addressed & (1 << 0) else value_434._fields[0])
                    value_436 = local_t2p_l219_02df5149c4_396
                    value_437 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_435, value_436, True)
                    if value_437 is None:
                        raise PortableFault(1, None)
                    value_438 = value_437._value if not value_437._state else value_437.get()
                    value_439 = (value_438._fields[1].get() if value_438._addressed & (1 << 1) else value_438._fields[1])
                    value_440 = value_439 == "#documentType"
                    value_441 = value_440
                    if not value_440:
                        value_442 = local_t2p_l203_4e0e49947a_0
                        if value_442 is None:
                            raise PortableFault(1, None)
                        value_443 = value_442._value if not value_442._state else value_442.get()
                        value_444 = (value_443._fields[0].get() if value_443._addressed & (1 << 0) else value_443._fields[0])
                        value_445 = local_t2p_l219_02df5149c4_396
                        value_446 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_444, value_445, True)
                        if value_446 is None:
                            raise PortableFault(1, None)
                        value_447 = value_446._value if not value_446._state else value_446.get()
                        value_448 = (value_447._fields[1].get() if value_447._addressed & (1 << 1) else value_447._fields[1])
                        value_449 = value_448 == "#document"
                        value_441 = value_449
                    value_432 = value_441
                if value_432:
                    value_450 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Document/DocumentType insertion needs its original hierarchy diagnostic", True)
                    raise _Return(value_450)
                else:
                    pass
                value_451 = local_t2p_l221_d6c300ab65_426
                value_452 = value_451 == "HierarchyRequestError"
                if value_452:
                    value_453 = "The new child element contains the parent."
                else:
                    value_454 = local_t2p_l207_f203ca8f52_4
                    value_455 = value_454 == "removeChild"
                    if value_455:
                        value_456 = "The node to be removed is not a child of this node."
                    else:
                        value_456 = "The node before which the new node is to be inserted is not a child of this node."
                    value_453 = value_456
                local_t2p_l222_6f0d581dde_456 = value_453
                value_458 = local_t2p_l221_d6c300ab65_426
                value_459 = value_458 == "HierarchyRequestError"
                value_460 = value_459
                if value_459:
                    value_461 = local_t2p_l203_4e0e49947a_0
                    if value_461 is None:
                        raise PortableFault(1, None)
                    value_462 = value_461._value if not value_461._state else value_461.get()
                    value_463 = (value_462._fields[0].get() if value_462._addressed & (1 << 0) else value_462._fields[0])
                    value_464 = local_t2p_l208_22c452a454_9
                    value_465 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_463, value_464, True)
                    if value_465 is None:
                        raise PortableFault(1, None)
                    value_466 = value_465._value if not value_465._state else value_465.get()
                    value_467 = (value_466._fields[2].get() if value_466._addressed & (1 << 2) else value_466._fields[2])
                    value_468 = value_467 == ""
                    value_460 = value_468
                value_469 = value_460
                if value_460:
                    value_470 = local_t2p_l203_4e0e49947a_0
                    if value_470 is None:
                        raise PortableFault(1, None)
                    value_471 = value_470._value if not value_470._state else value_470.get()
                    value_472 = (value_471._fields[0].get() if value_471._addressed & (1 << 0) else value_471._fields[0])
                    value_473 = local_t2p_l208_22c452a454_9
                    value_474 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_472, value_473, True)
                    if value_474 is None:
                        raise PortableFault(1, None)
                    value_475 = value_474._value if not value_474._state else value_474.get()
                    value_476 = (value_475._fields[1].get() if value_475._addressed & (1 << 1) else value_475._fields[1])
                    value_477 = value_476 != "#document-fragment"
                    value_469 = value_477
                if value_469:
                    value_478 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: this DOM hierarchy diagnostic needs its original node-kind protocol", True)
                    raise _Return(value_478)
                else:
                    pass
                value_479 = local_t2p_l203_4e0e49947a_0
                value_480 = local_t2p_l221_d6c300ab65_426
                value_481 = local_t2p_l209_724b6680cc_13
                value_482 = local_t2p_l222_6f0d581dde_456
                value_483 = value_481 + value_482
                value_484 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_479, value_480, value_483, True)
                raise _Thrown("_exception_e18b50ad06c684", value_484, True)
            else:
                pass
            value_485 = local_t2p_l203_4e0e49947a_0
            value_486 = local_t2p_l219_02df5149c4_396
            value_487 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_485, value_486, True)
            raise _Return(value_487)
        else:
            pass
        value_488 = local_t2p_l205_1523613f66_2
        if value_488 is None:
            raise PortableFault(1, None)
        value_489 = value_488._value if not value_488._state else value_488.get()
        value_490 = 0.0
        if math.isnan(value_490):
            value_490 = 0
        elif math.isinf(value_490):
            value_490 = ((1 << 64) - 1) if value_490 > 0 else 0
        else:
            value_490 = int(value_490)
        value_491 = int(value_490) & ((1 << 64) - 1)
        if value_491 < 0 or value_491 >= len(value_489.cells):
            raise PortableFault(1, None)
        value_492 = value_489.cells[value_491]
        value_492 = value_492._value if not value_492._state else value_492.get()
        value_493 = local_t2p_l209_724b6680cc_13
        value_494 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_492, value_493, True)
        local_t2p_l223_5ab93ccfa9_494 = value_494
        value_496 = local_t2p_l207_f203ca8f52_4
        value_497 = value_496 == "querySelector"
        if value_497:
            value_498 = local_t2p_l203_4e0e49947a_0
            value_499 = local_t2p_l208_22c452a454_9
            value_500 = local_t2p_l223_5ab93ccfa9_494
            value_501 = fn_t2p_rt_browser_dom_ts_jsBrowserQueryIndi_3fcbbedc82(state, value_498, value_499, value_500, True, True)
            local_t2p_l224_cf6aece5de_501 = value_501
            value_503 = local_t2p_l224_cf6aece5de_501
            if value_503 is None:
                raise PortableFault(1, None)
            value_504 = value_503._value if not value_503._state else value_503.get()
            value_505 = len(value_504.cells)
            value_506 = int(value_505) & ((1 << 64) - 1)
            value_507 = float(value_506)
            value_508 = value_507 == 0.0
            if value_508:
                value_510 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_509 = value_510
            else:
                value_511 = local_t2p_l203_4e0e49947a_0
                value_512 = local_t2p_l224_cf6aece5de_501
                if value_512 is None:
                    raise PortableFault(1, None)
                value_513 = value_512._value if not value_512._state else value_512.get()
                value_514 = 0.0
                if math.isnan(value_514):
                    value_514 = 0
                elif math.isinf(value_514):
                    value_514 = ((1 << 64) - 1) if value_514 > 0 else 0
                else:
                    value_514 = int(value_514)
                value_515 = int(value_514) & ((1 << 64) - 1)
                if value_515 < 0 or value_515 >= len(value_513.cells):
                    raise PortableFault(1, None)
                value_516 = value_513.cells[value_515]
                value_516 = value_516._value if not value_516._state else value_516.get()
                value_517 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_511, value_516, True)
                value_509 = value_517
            raise _Return(value_509)
        else:
            pass
        value_518 = local_t2p_l206_5d7f623191_3
        value_519 = value_518 == "Element"
        value_520 = value_519
        if value_519:
            value_521 = local_t2p_l207_f203ca8f52_4
            value_522 = value_521 == "matches"
            value_523 = value_522
            if not value_522:
                value_524 = local_t2p_l207_f203ca8f52_4
                value_525 = value_524 == "closest"
                value_523 = value_525
            value_520 = value_523
        if value_520:
            value_526 = local_t2p_l203_4e0e49947a_0
            value_527 = local_t2p_l223_5ab93ccfa9_494
            value_528 = fn_t2p_rt_browser_dom_ts_selectorList_14104_4080977502(state, value_526, value_527, True)
            local_t2p_l225_a8efe57cb0_528 = value_528
            value_530 = local_t2p_l207_f203ca8f52_4
            value_531 = value_530 == "matches"
            if value_531:
                value_532 = local_t2p_l203_4e0e49947a_0
                value_533 = local_t2p_l208_22c452a454_9
                value_534 = local_t2p_l208_22c452a454_9
                value_535 = local_t2p_l225_a8efe57cb0_528
                value_536 = fn_t2p_rt_browser_dom_ts_accepts_19767____3ffd11c1d4(state, value_532, value_533, value_534, value_535, True)
                value_537 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_536, True)
                raise _Return(value_537)
            else:
                pass
            value_538 = local_t2p_l208_22c452a454_9
            local_t2p_l226_6c9e9c148d_538 = value_538
            while True:
                value_540 = local_t2p_l226_6c9e9c148d_538
                value_541 = value_540 >= 0.0
                value_542 = value_541
                if not value_542:
                    break
                try:
                    value_543 = local_t2p_l203_4e0e49947a_0
                    value_544 = local_t2p_l226_6c9e9c148d_538
                    value_545 = local_t2p_l208_22c452a454_9
                    value_546 = local_t2p_l225_a8efe57cb0_528
                    value_547 = fn_t2p_rt_browser_dom_ts_accepts_19767____3ffd11c1d4(state, value_543, value_544, value_545, value_546, True)
                    if value_547:
                        def value_548():
                            nonlocal local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1, local_t2p_l205_1523613f66_2, local_t2p_l206_5d7f623191_3, local_t2p_l207_f203ca8f52_4, local_t2p_l208_22c452a454_9, local_t2p_l209_724b6680cc_13, local_t2p_l223_5ab93ccfa9_494, local_t2p_l226_6c9e9c148d_538
                            value_549 = local_t2p_l203_4e0e49947a_0
                            value_550 = local_t2p_l226_6c9e9c148d_538
                            value_551 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_549, value_550, True)
                            raise _Return(value_551)
                        value_548()
                    else:
                        pass
                    value_552 = local_t2p_l203_4e0e49947a_0
                    if value_552 is None:
                        raise PortableFault(1, None)
                    value_553 = value_552._value if not value_552._state else value_552.get()
                    value_554 = (value_553._fields[0].get() if value_553._addressed & (1 << 0) else value_553._fields[0])
                    value_555 = local_t2p_l226_6c9e9c148d_538
                    value_556 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_554, value_555, True)
                    if value_556 is None:
                        raise PortableFault(1, None)
                    value_557 = value_556._value if not value_556._state else value_556.get()
                    value_558 = (value_557._fields[5].get() if value_557._addressed & (1 << 5) else value_557._fields[5])
                    local_t2p_l226_6c9e9c148d_538 = value_558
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
            value_559 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            raise _Return(value_559)
        else:
            pass
        value_560 = local_t2p_l206_5d7f623191_3
        value_561 = value_560 == "Document"
        value_562 = value_561
        if value_561:
            value_563 = local_t2p_l207_f203ca8f52_4
            value_564 = value_563 == "getElementById"
            value_562 = value_564
        if value_562:
            value_565 = local_t2p_l203_4e0e49947a_0
            value_566 = local_t2p_l203_4e0e49947a_0
            if value_566 is None:
                raise PortableFault(1, None)
            value_567 = value_566._value if not value_566._state else value_566.get()
            value_568 = (value_567._fields[0].get() if value_567._addressed & (1 << 0) else value_567._fields[0])
            value_569 = local_t2p_l223_5ab93ccfa9_494
            value_570 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetElementBy_89fb2b88e6(state, value_568, value_569, True)
            value_571 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_565, value_570, True)
            raise _Return(value_571)
        else:
            pass
        value_572 = local_t2p_l206_5d7f623191_3
        value_573 = value_572 == "Document"
        value_574 = value_573
        if value_573:
            value_575 = local_t2p_l207_f203ca8f52_4
            value_576 = value_575 == "createTextNode"
            value_574 = value_576
        if value_574:
            value_577 = local_t2p_l203_4e0e49947a_0
            value_578 = local_t2p_l203_4e0e49947a_0
            if value_578 is None:
                raise PortableFault(1, None)
            value_579 = value_578._value if not value_578._state else value_578.get()
            value_580 = (value_579._fields[0].get() if value_579._addressed & (1 << 0) else value_579._fields[0])
            value_581 = local_t2p_l223_5ab93ccfa9_494
            value_582 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateText_1782__76331ba5d6(state, value_580, value_581, True)
            value_583 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_577, value_582, True)
            raise _Return(value_583)
        else:
            pass
        value_584 = local_t2p_l206_5d7f623191_3
        value_585 = value_584 == "Document"
        value_586 = value_585
        if value_585:
            value_587 = local_t2p_l207_f203ca8f52_4
            value_588 = value_587 == "createElement"
            value_586 = value_588
        if value_586:
            value_589 = local_t2p_l205_1523613f66_2
            if value_589 is None:
                raise PortableFault(1, None)
            value_590 = value_589._value if not value_589._state else value_589.get()
            value_591 = len(value_590.cells)
            value_592 = int(value_591) & ((1 << 64) - 1)
            value_593 = float(value_592)
            value_594 = value_593 > 1.0
            value_595 = value_594
            if value_594:
                value_596 = local_t2p_l205_1523613f66_2
                if value_596 is None:
                    raise PortableFault(1, None)
                value_597 = value_596._value if not value_596._state else value_596.get()
                value_598 = 1.0
                if math.isnan(value_598):
                    value_598 = 0
                elif math.isinf(value_598):
                    value_598 = ((1 << 64) - 1) if value_598 > 0 else 0
                else:
                    value_598 = int(value_598)
                value_599 = int(value_598) & ((1 << 64) - 1)
                if value_599 < 0 or value_599 >= len(value_597.cells):
                    raise PortableFault(1, None)
                value_600 = value_597.cells[value_599]
                value_600 = value_600._value if not value_600._state else value_600.get()
                value_601 = value_600.tag
                value_602 = value_601 != 0
                value_595 = value_602
            if value_595:
                value_603 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: createElement options/custom elements need their original dictionary protocol", True)
                raise _Return(value_603)
            else:
                pass
            value_604 = local_t2p_l223_5ab93ccfa9_494
            value_605 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f(state, value_604, True)
            value_606 = not (value_605)
            if value_606:
                value_607 = local_t2p_l203_4e0e49947a_0
                value_608 = local_t2p_l209_724b6680cc_13
                value_609 = value_608 + "The tag name provided ('"
                value_610 = local_t2p_l223_5ab93ccfa9_494
                value_611 = value_609 + value_610
                value_612 = value_611 + "') is not a valid name."
                value_613 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_607, "InvalidCharacterError", value_612, True)
                raise _Thrown("_exception_e18b50ad06c684", value_613, True)
            else:
                pass
            value_614 = local_t2p_l223_5ab93ccfa9_494
            value_615 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_614, True)
            local_t2p_l227_2d4d13c241_615 = value_615
            value_617 = local_t2p_l227_2d4d13c241_615
            value_618 = value_617 != "script"
            value_619 = value_618
            if value_618:
                value_620 = local_t2p_l227_2d4d13c241_615
                value_621 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domHtmlIn_b7d8799fd6(state, value_620, True)
                value_622 = value_621 == ""
                value_619 = value_622
            if value_619:
                value_623 = local_t2p_l227_2d4d13c241_615
                value_624 = "t2p: createElement(" + value_623
                value_625 = value_624 + ") requires its selected native interface and construction protocol"
                value_626 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_625, True)
                raise _Return(value_626)
            else:
                pass
            value_627 = local_t2p_l203_4e0e49947a_0
            value_628 = local_t2p_l203_4e0e49947a_0
            if value_628 is None:
                raise PortableFault(1, None)
            value_629 = value_628._value if not value_628._state else value_628.get()
            value_630 = (value_629._fields[0].get() if value_629._addressed & (1 << 0) else value_629._fields[0])
            value_631 = local_t2p_l227_2d4d13c241_615
            value_632 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6(state, value_630, value_631, "http://www.w3.org/1999/xhtml", True)
            value_633 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_627, value_632, True)
            raise _Return(value_633)
        else:
            pass
        value_634 = local_t2p_l207_f203ca8f52_4
        value_635 = value_634 == "setAttribute"
        if value_635:
            value_637 = local_t2p_l205_1523613f66_2
            if value_637 is None:
                raise PortableFault(1, None)
            value_638 = value_637._value if not value_637._state else value_637.get()
            value_639 = 1.0
            if math.isnan(value_639):
                value_639 = 0
            elif math.isinf(value_639):
                value_639 = ((1 << 64) - 1) if value_639 > 0 else 0
            else:
                value_639 = int(value_639)
            value_640 = int(value_639) & ((1 << 64) - 1)
            if value_640 < 0 or value_640 >= len(value_638.cells):
                raise PortableFault(1, None)
            value_641 = value_638.cells[value_640]
            value_641 = value_641._value if not value_641._state else value_641.get()
            value_642 = local_t2p_l209_724b6680cc_13
            value_643 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_641, value_642, True)
            value_636 = value_643
        else:
            value_636 = ""
        local_t2p_l228_6a7fb1bc94_643 = value_636
        value_645 = local_t2p_l207_f203ca8f52_4
        value_646 = value_645 == "toggleAttribute"
        value_647 = value_646
        if value_646:
            value_648 = local_t2p_l205_1523613f66_2
            if value_648 is None:
                raise PortableFault(1, None)
            value_649 = value_648._value if not value_648._state else value_648.get()
            value_650 = len(value_649.cells)
            value_651 = int(value_650) & ((1 << 64) - 1)
            value_652 = float(value_651)
            value_653 = value_652 > 1.0
            value_647 = value_653
        if value_647:
            value_655 = local_t2p_l205_1523613f66_2
            if value_655 is None:
                raise PortableFault(1, None)
            value_656 = value_655._value if not value_655._state else value_655.get()
            value_657 = 1.0
            if math.isnan(value_657):
                value_657 = 0
            elif math.isinf(value_657):
                value_657 = ((1 << 64) - 1) if value_657 > 0 else 0
            else:
                value_657 = int(value_657)
            value_658 = int(value_657) & ((1 << 64) - 1)
            if value_658 < 0 or value_658 >= len(value_656.cells):
                raise PortableFault(1, None)
            value_659 = value_656.cells[value_658]
            value_659 = value_659._value if not value_659._state else value_659.get()
            value_660 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_659, True)
            if value_660:
                value_661 = 1.0
            else:
                value_661 = 0.0
            value_654 = value_661
        else:
            value_662 = -(1.0)
            value_654 = value_662
        local_t2p_l229_5aaa784563_662 = value_654
        value_664 = local_t2p_l207_f203ca8f52_4
        value_665 = value_664 == "setAttribute"
        value_666 = value_665
        if not value_665:
            value_667 = local_t2p_l207_f203ca8f52_4
            value_668 = value_667 == "toggleAttribute"
            value_666 = value_668
        value_669 = value_666
        if value_666:
            value_670 = local_t2p_l223_5ab93ccfa9_494
            value_671 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb(state, value_670, True)
            value_672 = not (value_671)
            value_669 = value_672
        if value_669:
            value_673 = local_t2p_l203_4e0e49947a_0
            value_674 = local_t2p_l209_724b6680cc_13
            value_675 = value_674 + "'"
            value_676 = local_t2p_l223_5ab93ccfa9_494
            value_677 = value_675 + value_676
            value_678 = value_677 + "' is not a valid attribute name."
            value_679 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_673, "InvalidCharacterError", value_678, True)
            raise _Thrown("_exception_e18b50ad06c684", value_679, True)
        else:
            pass
        value_680 = local_t2p_l203_4e0e49947a_0
        if value_680 is None:
            raise PortableFault(1, None)
        value_681 = value_680._value if not value_680._state else value_680.get()
        value_682 = (value_681._fields[0].get() if value_681._addressed & (1 << 0) else value_681._fields[0])
        value_683 = local_t2p_l208_22c452a454_9
        value_684 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_682, value_683, True)
        local_t2p_l230_8e22a7c75d_684 = value_684
        value_686 = local_t2p_l230_8e22a7c75d_684
        if value_686 is None:
            raise PortableFault(1, None)
        value_687 = value_686._value if not value_686._state else value_686.get()
        value_688 = (value_687._fields[3].get() if value_687._addressed & (1 << 3) else value_687._fields[3])
        value_689 = value_688 == "http://www.w3.org/1999/xhtml"
        if value_689:
            value_691 = local_t2p_l223_5ab93ccfa9_494
            value_692 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_691, True)
            value_690 = value_692
        else:
            value_693 = local_t2p_l223_5ab93ccfa9_494
            value_690 = value_693
        local_t2p_l231_a364d5672e_693 = value_690
        value_695 = local_t2p_l207_f203ca8f52_4
        value_696 = value_695 == "setAttribute"
        if value_696:
            value_697 = local_t2p_l203_4e0e49947a_0
            if value_697 is None:
                raise PortableFault(1, None)
            value_698 = value_697._value if not value_697._state else value_697.get()
            value_699 = (value_698._fields[0].get() if value_698._addressed & (1 << 0) else value_698._fields[0])
            value_700 = local_t2p_l208_22c452a454_9
            value_701 = local_t2p_l231_a364d5672e_693
            value_702 = local_t2p_l228_6a7fb1bc94_643
            value_703 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_699, value_700, value_701, value_702, True)
            value_704 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_704)
        else:
            pass
        value_705 = local_t2p_l207_f203ca8f52_4
        value_706 = value_705 == "removeAttribute"
        if value_706:
            value_707 = local_t2p_l203_4e0e49947a_0
            if value_707 is None:
                raise PortableFault(1, None)
            value_708 = value_707._value if not value_707._state else value_707.get()
            value_709 = (value_708._fields[0].get() if value_708._addressed & (1 << 0) else value_708._fields[0])
            value_710 = local_t2p_l208_22c452a454_9
            value_711 = local_t2p_l231_a364d5672e_693
            value_712 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, value_709, value_710, value_711, True)
            value_713 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_713)
        else:
            pass
        value_714 = local_t2p_l207_f203ca8f52_4
        value_715 = value_714 == "toggleAttribute"
        if value_715:
            value_716 = local_t2p_l203_4e0e49947a_0
            if value_716 is None:
                raise PortableFault(1, None)
            value_717 = value_716._value if not value_716._state else value_716.get()
            value_718 = (value_717._fields[0].get() if value_717._addressed & (1 << 0) else value_717._fields[0])
            value_719 = local_t2p_l208_22c452a454_9
            value_720 = local_t2p_l231_a364d5672e_693
            value_721 = local_t2p_l229_5aaa784563_662
            value_722 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomToggleAttrib_a5931e08cc(state, value_718, value_719, value_720, value_721, True)
            value_723 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_722, True)
            raise _Return(value_723)
        else:
            pass
        value_724 = local_t2p_l203_4e0e49947a_0
        if value_724 is None:
            raise PortableFault(1, None)
        value_725 = value_724._value if not value_724._state else value_724.get()
        value_726 = (value_725._fields[0].get() if value_725._addressed & (1 << 0) else value_725._fields[0])
        value_727 = local_t2p_l208_22c452a454_9
        value_728 = local_t2p_l231_a364d5672e_693
        value_729 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_726, value_727, value_728, True)
        local_t2p_l232_30d45adcf1_729 = value_729
        value_731 = local_t2p_l207_f203ca8f52_4
        value_732 = value_731 == "hasAttribute"
        if value_732:
            value_734 = local_t2p_l232_30d45adcf1_729
            value_735 = value_734.tag
            value_736 = value_735 != 1
            value_737 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_736, True)
            value_733 = value_737
        else:
            value_738 = local_t2p_l232_30d45adcf1_729
            value_733 = value_738
        raise _Return(value_733)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_setter_30833____d48002b4c2 = False
def fn_t2p_rt_browser_dom_ts_setter_30833____d48002b4c2(state, local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_1, local_t2p_l235_26c22d455c_2, local_t2p_l236_fe30b3e5b5_3, local_t2p_l237_c486ecb3d7_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_setter_30833____d48002b4c2"
    if not _by_value:
        local_t2p_l233_e0ea624ee3_0 = local_t2p_l233_e0ea624ee3_0._value if not local_t2p_l233_e0ea624ee3_0._state else local_t2p_l233_e0ea624ee3_0.get()
        local_t2p_l234_99f8724dff_1 = local_t2p_l234_99f8724dff_1._value if not local_t2p_l234_99f8724dff_1._state else local_t2p_l234_99f8724dff_1.get()
        local_t2p_l235_26c22d455c_2 = local_t2p_l235_26c22d455c_2._value if not local_t2p_l235_26c22d455c_2._state else local_t2p_l235_26c22d455c_2.get()
        local_t2p_l236_fe30b3e5b5_3 = local_t2p_l236_fe30b3e5b5_3._value if not local_t2p_l236_fe30b3e5b5_3._state else local_t2p_l236_fe30b3e5b5_3.get()
        local_t2p_l237_c486ecb3d7_4 = local_t2p_l237_c486ecb3d7_4._value if not local_t2p_l237_c486ecb3d7_4._state else local_t2p_l237_c486ecb3d7_4.get()
    global _linked_fn_t2p_rt_browser_dom_ts_setter_30833____d48002b4c2, unit_978244ecfe9e, unit_aae94d9c4648, unit_bc6bfd611a40, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_dom_ts_setter_30833____d48002b4c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_dom_ts_setter_30833____d48002b4c2 = True
    try:
        value_6 = local_t2p_l233_e0ea624ee3_0
        value_7 = local_t2p_l234_99f8724dff_1
        value_8 = local_t2p_l236_fe30b3e5b5_3
        value_9 = fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_6, value_7, value_8, True)
        local_t2p_l238_82cc8a8f4f_9 = value_9
        value_11 = local_t2p_l236_fe30b3e5b5_3
        value_12 = value_11 == "Node"
        value_13 = value_12
        if value_12:
            value_14 = local_t2p_l237_c486ecb3d7_4
            value_15 = value_14 == "textContent"
            value_16 = value_15
            if not value_15:
                value_17 = local_t2p_l237_c486ecb3d7_4
                value_18 = value_17 == "nodeValue"
                value_16 = value_18
            value_13 = value_16
        value_19 = value_13
        if not value_13:
            value_20 = local_t2p_l236_fe30b3e5b5_3
            value_21 = value_20 == "CharacterData"
            value_22 = value_21
            if value_21:
                value_23 = local_t2p_l237_c486ecb3d7_4
                value_24 = value_23 == "data"
                value_22 = value_24
            value_19 = value_22
        if value_19:
            value_25 = local_t2p_l235_26c22d455c_2
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = len(value_26.cells)
            value_28 = int(value_27) & ((1 << 64) - 1)
            value_29 = float(value_28)
            value_30 = value_29 == 0.0
            if value_30:
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: directly calling this DOM setter without an argument needs its original protocol", True)
                return value_31
            else:
                pass
            value_32 = local_t2p_l235_26c22d455c_2
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = 0.0
            if math.isnan(value_34):
                value_34 = 0
            elif math.isinf(value_34):
                value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
            else:
                value_34 = int(value_34)
            value_35 = int(value_34) & ((1 << 64) - 1)
            if value_35 < 0 or value_35 >= len(value_33.cells):
                raise PortableFault(1, None)
            value_36 = value_33.cells[value_35]
            value_36 = value_36._value if not value_36._state else value_36.get()
            local_t2p_l239_4a1fc9c484_36 = value_36
            value_38 = local_t2p_l236_fe30b3e5b5_3
            value_39 = value_38 == "Node"
            value_40 = value_39
            if value_39:
                value_41 = local_t2p_l239_4a1fc9c484_36
                value_42 = value_41.tag
                value_43 = value_42 == 1
                value_44 = value_43
                if not value_43:
                    value_45 = local_t2p_l239_4a1fc9c484_36
                    value_46 = value_45.tag
                    value_47 = value_46 == 0
                    value_44 = value_47
                value_40 = value_44
            if value_40:
                value_48 = ""
            else:
                value_49 = local_t2p_l239_4a1fc9c484_36
                value_50 = local_t2p_l237_c486ecb3d7_4
                value_51 = "Failed to set the '" + value_50
                value_52 = value_51 + "' property on '"
                value_53 = local_t2p_l236_fe30b3e5b5_3
                value_54 = value_52 + value_53
                value_55 = value_54 + "': "
                value_56 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_49, value_55, True)
                value_48 = value_56
            local_t2p_l240_b2de68daa3_56 = value_48
            value_58 = local_t2p_l237_c486ecb3d7_4
            value_59 = value_58 == "textContent"
            if value_59:
                value_60 = local_t2p_l233_e0ea624ee3_0
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60._value if not value_60._state else value_60.get()
                value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                value_63 = local_t2p_l238_82cc8a8f4f_9
                value_64 = local_t2p_l240_b2de68daa3_56
                value_65 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2(state, value_62, value_63, value_64, True)
            else:
                value_66 = local_t2p_l233_e0ea624ee3_0
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                value_69 = local_t2p_l238_82cc8a8f4f_9
                value_70 = local_t2p_l240_b2de68daa3_56
                value_71 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de(state, value_68, value_69, value_70, True)
            value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_72
        else:
            pass
        value_73 = local_t2p_l236_fe30b3e5b5_3
        value_74 = value_73 == "Element"
        value_75 = value_74
        if value_74:
            value_76 = local_t2p_l237_c486ecb3d7_4
            value_77 = value_76 == "id"
            value_78 = value_77
            if not value_77:
                value_79 = local_t2p_l237_c486ecb3d7_4
                value_80 = value_79 == "className"
                value_78 = value_80
            value_75 = value_78
        if value_75:
            value_81 = local_t2p_l235_26c22d455c_2
            if value_81 is None:
                raise PortableFault(1, None)
            value_82 = value_81._value if not value_81._state else value_81.get()
            value_83 = len(value_82.cells)
            value_84 = int(value_83) & ((1 << 64) - 1)
            value_85 = float(value_84)
            value_86 = value_85 == 0.0
            if value_86:
                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: directly calling this DOM setter without an argument needs its original protocol", True)
                return value_87
            else:
                pass
            value_88 = local_t2p_l235_26c22d455c_2
            if value_88 is None:
                raise PortableFault(1, None)
            value_89 = value_88._value if not value_88._state else value_88.get()
            value_90 = 0.0
            if math.isnan(value_90):
                value_90 = 0
            elif math.isinf(value_90):
                value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
            else:
                value_90 = int(value_90)
            value_91 = int(value_90) & ((1 << 64) - 1)
            if value_91 < 0 or value_91 >= len(value_89.cells):
                raise PortableFault(1, None)
            value_92 = value_89.cells[value_91]
            value_92 = value_92._value if not value_92._state else value_92.get()
            value_93 = local_t2p_l237_c486ecb3d7_4
            value_94 = "Failed to set the '" + value_93
            value_95 = value_94 + "' property on 'Element': "
            value_96 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_92, value_95, True)
            local_t2p_l241_ea025e53d8_96 = value_96
            value_98 = local_t2p_l233_e0ea624ee3_0
            if value_98 is None:
                raise PortableFault(1, None)
            value_99 = value_98._value if not value_98._state else value_98.get()
            value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
            value_101 = local_t2p_l238_82cc8a8f4f_9
            value_102 = local_t2p_l237_c486ecb3d7_4
            value_103 = value_102 == "id"
            if value_103:
                value_104 = "id"
            else:
                value_104 = "class"
            value_105 = local_t2p_l241_ea025e53d8_96
            value_106 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_100, value_101, value_104, value_105, True)
            value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_107
        else:
            pass
        value_108 = local_t2p_l236_fe30b3e5b5_3
        value_109 = "t2p: original DOM setter is not admitted: " + value_108
        value_110 = value_109 + "."
        value_111 = local_t2p_l237_c486ecb3d7_4
        value_112 = value_110 + value_111
        value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_112, True)
        return value_113
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_callable_31976____690eed0d1e = False
def fn_t2p_rt_browser_dom_ts_callable_31976____690eed0d1e(state, local_t2p_l242_b6edf2537f_0, local_t2p_l243_ca8ea9adc4_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_callable_31976____690eed0d1e"
    if not _by_value:
        local_t2p_l242_b6edf2537f_0 = local_t2p_l242_b6edf2537f_0._value if not local_t2p_l242_b6edf2537f_0._state else local_t2p_l242_b6edf2537f_0.get()
        local_t2p_l243_ca8ea9adc4_1 = local_t2p_l243_ca8ea9adc4_1._value if not local_t2p_l243_ca8ea9adc4_1._state else local_t2p_l243_ca8ea9adc4_1.get()
    global _linked_fn_t2p_rt_browser_dom_ts_callable_31976____690eed0d1e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_dom_ts_callable_31976____690eed0d1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_dom_ts_callable_31976____690eed0d1e = True
    try:
        value_3 = local_t2p_l242_b6edf2537f_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l242_b6edf2537f_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = local_t2p_l242_b6edf2537f_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
        value_12 = local_t2p_l243_ca8ea9adc4_1
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_t2p_rt_browser_dom_ts_t2p_static_fn_3214_3b168fd643(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = value_15.clone() if value_15 is not None else None
                value_17 = _Cell(value_16)
                return value_14(value_17)
            return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3214_3b168fd643, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3214_3b168fd643), (state, capture0,))
        value_18 = value_14(value_13)
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_5, value_8, value_11, False, True, value_18, True)
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_install_32244____9e2d879432 = False
def fn_t2p_rt_browser_dom_ts_install_32244____9e2d879432(state, local_t2p_l244_a1c0e986e2_0, local_t2p_l245_2dbae27358_1, local_t2p_l246_0cb76d6b74_2, local_t2p_l247_8ba40fafca_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_dom_ts_install_32244____9e2d879432"
    if not _by_value:
        local_t2p_l244_a1c0e986e2_0 = local_t2p_l244_a1c0e986e2_0._value if not local_t2p_l244_a1c0e986e2_0._state else local_t2p_l244_a1c0e986e2_0.get()
        local_t2p_l245_2dbae27358_1 = local_t2p_l245_2dbae27358_1._value if not local_t2p_l245_2dbae27358_1._state else local_t2p_l245_2dbae27358_1.get()
        local_t2p_l246_0cb76d6b74_2 = local_t2p_l246_0cb76d6b74_2._value if not local_t2p_l246_0cb76d6b74_2._state else local_t2p_l246_0cb76d6b74_2.get()
        local_t2p_l247_8ba40fafca_3 = local_t2p_l247_8ba40fafca_3._value if not local_t2p_l247_8ba40fafca_3._state else local_t2p_l247_8ba40fafca_3.get()
    global _linked_fn_t2p_rt_browser_dom_ts_install_32244____9e2d879432, unit_3e8550d7330a, unit_4d89f1d7a209, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_dom_ts_install_32244____9e2d879432:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_dom_ts_install_32244____9e2d879432 = True
    try:
        value_5 = local_t2p_l246_0cb76d6b74_2
        value_6 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domProper_6fffc10900(state, value_5, True)
        local_t2p_l248_babe08786a_6 = value_6
        value_8 = _Vector([], 0)
        local_t2p_l249_fdaedc4341_8 = _Cell(value_8)
        value_10 = local_t2p_l249_fdaedc4341_8
        value_11 = value_10
        local_t2p_l250_56655f14ae_11 = value_11
        local_t2p_l251_ee109d0e5e_12 = 0.0
        while True:
            value_14 = local_t2p_l251_ee109d0e5e_12
            value_15 = local_t2p_l248_babe08786a_6
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = len(value_16.cells)
            value_18 = int(value_17) & ((1 << 64) - 1)
            value_19 = float(value_18)
            value_20 = value_14 < value_19
            value_21 = value_20
            if not value_21:
                break
            try:
                value_22 = local_t2p_l248_babe08786a_6
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l251_ee109d0e5e_12
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_27 = value_23.cells[value_26]
                value_27 = value_27._value if not value_27._state else value_27.get()
                local_t2p_l252_8ef0626be3_27 = value_27
                value_29 = local_t2p_l252_8ef0626be3_27
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                if value_31:
                    value_33 = local_t2p_l252_8ef0626be3_27
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                    value_36 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_35, True)
                    value_32 = value_36
                else:
                    value_37 = local_t2p_l252_8ef0626be3_27
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                    value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_39, True)
                    value_32 = value_40
                value_41 = local_t2p_l252_8ef0626be3_27
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = (value_42._fields[7].get() if value_42._addressed & (1 << 7) else value_42._fields[7])
                value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_46 = local_t2p_l252_8ef0626be3_27
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = (value_47._fields[5].get() if value_47._addressed & (1 << 5) else value_47._fields[5])
                value_49 = local_t2p_l252_8ef0626be3_27
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
                value_52 = local_t2p_l252_8ef0626be3_27
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
                value_55 = local_t2p_l252_8ef0626be3_27
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = (value_56._fields[4].get() if value_56._addressed & (1 << 4) else value_56._fields[4])
                value_58 = local_t2p_l252_8ef0626be3_27
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = (value_59._fields[6].get() if value_59._addressed & (1 << 6) else value_59._fields[6])
                if value_60:
                    value_61 = ""
                else:
                    value_62 = local_t2p_l246_0cb76d6b74_2
                    value_63 = value_62 + "."
                    value_64 = local_t2p_l252_8ef0626be3_27
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64._value if not value_64._state else value_64.get()
                    value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                    value_67 = value_63 + value_66
                    value_61 = value_67
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_32, value_43, value_44, value_45, value_48, value_51, value_54, value_57, value_61)
                local_t2p_l253_976a7ba71d_68 = _Cell(value_68)
                value_70 = local_t2p_l253_976a7ba71d_68
                value_71 = value_70
                local_t2p_l254_9eb1c5a67d_71 = value_71
                value_73 = local_t2p_l252_8ef0626be3_27
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73._value if not value_73._state else value_73.get()
                value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                value_76 = value_75 == "constructor"
                value_77 = value_76
                if value_76:
                    value_78 = local_t2p_l252_8ef0626be3_27
                    if value_78 is None:
                        raise PortableFault(1, None)
                    value_79 = value_78._value if not value_78._state else value_78.get()
                    value_80 = (value_79._fields[5].get() if value_79._addressed & (1 << 5) else value_79._fields[5])
                    value_81 = not (value_80)
                    value_77 = value_81
                if value_77:
                    value_82 = None
                    try:
                        value_84 = local_t2p_l254_9eb1c5a67d_71
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84._value if not value_84._state else value_84.get()
                        value_83 = value_85
                    except PortableFault as value_86:
                        value_82 = value_86
                        value_83 = None
                    value_87 = local_t2p_l244_a1c0e986e2_0
                    value_88 = local_t2p_l247_8ba40fafca_3
                    value_89 = fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_87, value_88, False, True)
                    if value_82 is not None:
                        raise value_82
                    value_83._cell(1).value = value_89
                    value_90 = None
                    try:
                        value_92 = local_t2p_l254_9eb1c5a67d_71
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92._value if not value_92._state else value_92.get()
                        value_91 = value_93
                    except PortableFault as value_94:
                        value_90 = value_94
                        value_91 = None
                    if value_90 is not None:
                        raise value_90
                    value_91._cell(8).value = ""
                else:
                    pass
                value_95 = local_t2p_l252_8ef0626be3_27
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95._value if not value_95._state else value_95.get()
                value_97 = (value_96._fields[0].get() if value_96._addressed & (1 << 0) else value_96._fields[0])
                value_98 = value_97 == "prototype"
                value_99 = value_98
                if value_98:
                    value_100 = local_t2p_l252_8ef0626be3_27
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100._value if not value_100._state else value_100.get()
                    value_102 = (value_101._fields[5].get() if value_101._addressed & (1 << 5) else value_101._fields[5])
                    value_103 = not (value_102)
                    value_99 = value_103
                if value_99:
                    value_104 = None
                    try:
                        value_106 = local_t2p_l254_9eb1c5a67d_71
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106._value if not value_106._state else value_106.get()
                        value_105 = value_107
                    except PortableFault as value_108:
                        value_104 = value_108
                        value_105 = None
                    value_109 = local_t2p_l244_a1c0e986e2_0
                    value_110 = local_t2p_l247_8ba40fafca_3
                    value_111 = fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_109, value_110, True, True)
                    if value_104 is not None:
                        raise value_104
                    value_105._cell(1).value = value_111
                    value_112 = None
                    try:
                        value_114 = local_t2p_l254_9eb1c5a67d_71
                        if value_114 is None:
                            raise PortableFault(1, None)
                        value_115 = value_114._value if not value_114._state else value_114.get()
                        value_113 = value_115
                    except PortableFault as value_116:
                        value_112 = value_116
                        value_113 = None
                    if value_112 is not None:
                        raise value_112
                    value_113._cell(8).value = ""
                else:
                    pass
                value_117 = local_t2p_l252_8ef0626be3_27
                if value_117 is None:
                    raise PortableFault(1, None)
                value_118 = value_117._value if not value_117._state else value_117.get()
                value_119 = (value_118._fields[5].get() if value_118._addressed & (1 << 5) else value_118._fields[5])
                value_120 = value_119
                if value_119:
                    value_121 = local_t2p_l247_8ba40fafca_3
                    value_122 = local_t2p_l252_8ef0626be3_27
                    if value_122 is None:
                        raise PortableFault(1, None)
                    value_123 = value_122._value if not value_122._state else value_122.get()
                    value_124 = (value_123._fields[0].get() if value_123._addressed & (1 << 0) else value_123._fields[0])
                    value_125 = fn_t2p_rt_browser_dom_ts_gettable_12681____86fc883d27(state, value_121, value_124, True)
                    value_120 = value_125
                if value_120:
                    value_126 = local_t2p_l252_8ef0626be3_27
                    if value_126 is None:
                        raise PortableFault(1, None)
                    value_127 = value_126._value if not value_126._state else value_126.get()
                    value_128 = (value_127._fields[0].get() if value_127._addressed & (1 << 0) else value_127._fields[0])
                    local_t2p_l255_f3b5395029_128 = value_128
                    value_130 = None
                    try:
                        value_132 = local_t2p_l254_9eb1c5a67d_71
                        if value_132 is None:
                            raise PortableFault(1, None)
                        value_133 = value_132._value if not value_132._state else value_132.get()
                        value_131 = value_133
                    except PortableFault as value_134:
                        value_130 = value_134
                        value_131 = None
                    value_135 = local_t2p_l252_8ef0626be3_27
                    if value_135 is None:
                        raise PortableFault(1, None)
                    value_136 = value_135._value if not value_135._state else value_135.get()
                    value_137 = (value_136._fields[9].get() if value_136._addressed & (1 << 9) else value_136._fields[9])
                    value_138 = local_t2p_l244_a1c0e986e2_0
                    value_139 = _Cell(value_138)
                    value_140 = local_t2p_l247_8ba40fafca_3
                    value_141 = _Cell(value_140)
                    value_142 = local_t2p_l255_f3b5395029_128
                    value_143 = _Cell(value_142)
                    def value_144(capture0, capture1, capture2):
                        def invoke(argument3, argument4):
                            return fn_t2p_rt_browser_dom_ts_t2p_static_fn_3303_206ba594e3(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                        def clone():
                            value_145 = capture0._value if not capture0._state else capture0.get()
                            value_146 = _Cell(value_145)
                            value_147 = capture1._value if not capture1._state else capture1.get()
                            value_148 = _Cell(value_147)
                            value_149 = capture2._value if not capture2._state else capture2.get()
                            value_150 = _Cell(value_149)
                            return value_144(value_146, value_148, value_150)
                        return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3303_206ba594e3, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3303_206ba594e3), (state, capture0, capture1, capture2,))
                    value_151 = value_144(value_139, value_141, value_143)
                    value_152 = fn_t2p_rt_browser_dom_ts_callable_31976____690eed0d1e(state, value_137, value_151, True)
                    if value_130 is not None:
                        raise value_130
                    value_131._cell(2).value = value_152
                    value_153 = local_t2p_l252_8ef0626be3_27
                    if value_153 is None:
                        raise PortableFault(1, None)
                    value_154 = value_153._value if not value_153._state else value_153.get()
                    value_155 = (value_154._fields[10].get() if value_154._addressed & (1 << 10) else value_154._fields[10])
                    if value_155 is None:
                        raise PortableFault(1, None)
                    value_156 = value_155._value if not value_155._state else value_155.get()
                    value_157 = (value_156._fields[4].get() if value_156._addressed & (1 << 4) else value_156._fields[4])
                    value_158 = value_157 >= 0.0
                    if value_158:
                        value_159 = None
                        try:
                            value_161 = local_t2p_l254_9eb1c5a67d_71
                            if value_161 is None:
                                raise PortableFault(1, None)
                            value_162 = value_161._value if not value_161._state else value_161.get()
                            value_160 = value_162
                        except PortableFault as value_163:
                            value_159 = value_163
                            value_160 = None
                        value_164 = local_t2p_l252_8ef0626be3_27
                        if value_164 is None:
                            raise PortableFault(1, None)
                        value_165 = value_164._value if not value_164._state else value_164.get()
                        value_166 = (value_165._fields[10].get() if value_165._addressed & (1 << 10) else value_165._fields[10])
                        value_167 = local_t2p_l244_a1c0e986e2_0
                        value_168 = _Cell(value_167)
                        value_169 = local_t2p_l247_8ba40fafca_3
                        value_170 = _Cell(value_169)
                        value_171 = local_t2p_l255_f3b5395029_128
                        value_172 = _Cell(value_171)
                        def value_173(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return fn_t2p_rt_browser_dom_ts_t2p_static_fn_3318_305bb872d0(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_174 = capture0._value if not capture0._state else capture0.get()
                                value_175 = _Cell(value_174)
                                value_176 = capture1._value if not capture1._state else capture1.get()
                                value_177 = _Cell(value_176)
                                value_178 = capture2._value if not capture2._state else capture2.get()
                                value_179 = _Cell(value_178)
                                return value_173(value_175, value_177, value_179)
                            return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3318_305bb872d0, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3318_305bb872d0), (state, capture0, capture1, capture2,))
                        value_180 = value_173(value_168, value_170, value_172)
                        value_181 = fn_t2p_rt_browser_dom_ts_callable_31976____690eed0d1e(state, value_166, value_180, True)
                        if value_159 is not None:
                            raise value_159
                        value_160._cell(3).value = value_181
                    else:
                        pass
                    value_182 = None
                    try:
                        value_184 = local_t2p_l254_9eb1c5a67d_71
                        if value_184 is None:
                            raise PortableFault(1, None)
                        value_185 = value_184._value if not value_184._state else value_184.get()
                        value_183 = value_185
                    except PortableFault as value_186:
                        value_182 = value_186
                        value_183 = None
                    if value_182 is not None:
                        raise value_182
                    value_183._cell(8).value = ""
                else:
                    pass
                value_187 = local_t2p_l252_8ef0626be3_27
                if value_187 is None:
                    raise PortableFault(1, None)
                value_188 = value_187._value if not value_187._state else value_187.get()
                value_189 = (value_188._fields[5].get() if value_188._addressed & (1 << 5) else value_188._fields[5])
                value_190 = not (value_189)
                value_191 = value_190
                if value_190:
                    value_192 = local_t2p_l252_8ef0626be3_27
                    if value_192 is None:
                        raise PortableFault(1, None)
                    value_193 = value_192._value if not value_192._state else value_192.get()
                    value_194 = (value_193._fields[8].get() if value_193._addressed & (1 << 8) else value_193._fields[8])
                    if value_194 is None:
                        raise PortableFault(1, None)
                    value_195 = value_194._value if not value_194._state else value_194.get()
                    value_196 = (value_195._fields[4].get() if value_195._addressed & (1 << 4) else value_195._fields[4])
                    value_197 = value_196 >= 0.0
                    value_191 = value_197
                value_198 = value_191
                if value_191:
                    value_199 = local_t2p_l247_8ba40fafca_3
                    value_200 = local_t2p_l252_8ef0626be3_27
                    if value_200 is None:
                        raise PortableFault(1, None)
                    value_201 = value_200._value if not value_200._state else value_200.get()
                    value_202 = (value_201._fields[0].get() if value_201._addressed & (1 << 0) else value_201._fields[0])
                    value_203 = fn_t2p_rt_browser_dom_ts_methodKnown_20751__379e25d079(state, value_199, value_202, True)
                    value_198 = value_203
                if value_198:
                    value_204 = local_t2p_l252_8ef0626be3_27
                    if value_204 is None:
                        raise PortableFault(1, None)
                    value_205 = value_204._value if not value_204._state else value_204.get()
                    value_206 = (value_205._fields[0].get() if value_205._addressed & (1 << 0) else value_205._fields[0])
                    local_t2p_l256_f6bd75e590_206 = value_206
                    value_208 = None
                    try:
                        value_210 = local_t2p_l254_9eb1c5a67d_71
                        if value_210 is None:
                            raise PortableFault(1, None)
                        value_211 = value_210._value if not value_210._state else value_210.get()
                        value_209 = value_211
                    except PortableFault as value_212:
                        value_208 = value_212
                        value_209 = None
                    value_213 = local_t2p_l252_8ef0626be3_27
                    if value_213 is None:
                        raise PortableFault(1, None)
                    value_214 = value_213._value if not value_213._state else value_213.get()
                    value_215 = (value_214._fields[8].get() if value_214._addressed & (1 << 8) else value_214._fields[8])
                    value_216 = local_t2p_l244_a1c0e986e2_0
                    value_217 = _Cell(value_216)
                    value_218 = local_t2p_l247_8ba40fafca_3
                    value_219 = _Cell(value_218)
                    value_220 = local_t2p_l256_f6bd75e590_206
                    value_221 = _Cell(value_220)
                    def value_222(capture0, capture1, capture2):
                        def invoke(argument3, argument4):
                            return fn_t2p_rt_browser_dom_ts_t2p_static_fn_3343_46b25f00a9(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                        def clone():
                            value_223 = capture0._value if not capture0._state else capture0.get()
                            value_224 = _Cell(value_223)
                            value_225 = capture1._value if not capture1._state else capture1.get()
                            value_226 = _Cell(value_225)
                            value_227 = capture2._value if not capture2._state else capture2.get()
                            value_228 = _Cell(value_227)
                            return value_222(value_224, value_226, value_228)
                        return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3343_46b25f00a9, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3343_46b25f00a9), (state, capture0, capture1, capture2,))
                    value_229 = value_222(value_217, value_219, value_221)
                    value_230 = fn_t2p_rt_browser_dom_ts_callable_31976____690eed0d1e(state, value_215, value_229, True)
                    if value_208 is not None:
                        raise value_208
                    value_209._cell(1).value = value_230
                    value_231 = None
                    try:
                        value_233 = local_t2p_l254_9eb1c5a67d_71
                        if value_233 is None:
                            raise PortableFault(1, None)
                        value_234 = value_233._value if not value_233._state else value_233.get()
                        value_232 = value_234
                    except PortableFault as value_235:
                        value_231 = value_235
                        value_232 = None
                    if value_231 is not None:
                        raise value_231
                    value_232._cell(8).value = ""
                else:
                    pass
                value_236 = local_t2p_l250_56655f14ae_11
                if value_236 is None:
                    raise PortableFault(1, None)
                value_237 = value_236._value if not value_236._state else value_236.get()
                value_238 = local_t2p_l254_9eb1c5a67d_71
                value_239 = value_237.capacity
                try:
                    value_237.cells.append(_Cell(value_238))
                    value_240 = len(value_237.cells)
                    value_237.capacity = value_239 if value_240 <= value_239 else max(value_240, max(1, value_239 * 2))
                    if value_237.capacity != value_239:
                        value_237.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_241 = local_t2p_l251_ee109d0e5e_12
                value_242 = value_241 + 1.0
                local_t2p_l251_ee109d0e5e_12 = value_242
            except _Continue:
                continue
            except _Break:
                break
        value_243 = local_t2p_l245_2dbae27358_1
        value_244 = fn_t2p_rt_browser_dom_ts_object_1812____57b2ce28fa(state, value_243, True)
        value_245 = local_t2p_l250_56655f14ae_11
        value_246 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_244, value_245, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDom_33638_d8d6539f86 = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDom_33638_d8d6539f86(state, local_t2p_l257_5f50f1db47_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDom_33638_d8d6539f86"
    if not _by_value:
        local_t2p_l257_5f50f1db47_0 = local_t2p_l257_5f50f1db47_0._value if not local_t2p_l257_5f50f1db47_0._state else local_t2p_l257_5f50f1db47_0.get()
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDom_33638_d8d6539f86, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDom_33638_d8d6539f86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDom_33638_d8d6539f86 = True
    try:
        value_2 = local_t2p_l257_5f50f1db47_0
        value_3 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_4 = fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_1638d5d83b(state, value_2, value_3, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_1638d5d83b = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_1638d5d83b(state, local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_1638d5d83b"
    if not _by_value:
        local_t2p_l258_e93f55970c_0 = local_t2p_l258_e93f55970c_0._value if not local_t2p_l258_e93f55970c_0._state else local_t2p_l258_e93f55970c_0.get()
        local_t2p_l259_a965fa378c_1 = local_t2p_l259_a965fa378c_1._value if not local_t2p_l259_a965fa378c_1._state else local_t2p_l259_a965fa378c_1.get()
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_1638d5d83b, unit_3e8550d7330a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_1638d5d83b:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_1638d5d83b = True
    try:
        value_3 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domClassN_9fb53dd410(state)
        local_t2p_l260_14554628c3_3 = value_3
        value_5 = _Vector([], 0)
        local_t2p_l261_2cf8e99793_5 = _Cell(value_5)
        value_7 = local_t2p_l261_2cf8e99793_5
        value_8 = value_7
        local_t2p_l262_1a84a42345_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l263_8a9df07565_10 = _Cell(value_10)
        value_12 = local_t2p_l263_8a9df07565_10
        value_13 = value_12
        local_t2p_l264_f5e4a8caf5_13 = value_13
        value_15 = _Vector([], 0)
        local_t2p_l265_b22032509d_15 = _Cell(value_15)
        value_17 = local_t2p_l265_b22032509d_15
        value_18 = value_17
        local_t2p_l266_fee92970db_18 = value_18
        value_20 = _Vector([], 0)
        local_t2p_l267_652bd99482_20 = _Cell(value_20)
        value_22 = local_t2p_l267_652bd99482_20
        value_23 = value_22
        local_t2p_l268_7121389634_23 = value_23
        value_25 = local_t2p_l258_e93f55970c_0
        value_26 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomDocument_163_d9706ff498(state, value_25, True)
        value_27 = local_t2p_l260_14554628c3_3
        value_28 = local_t2p_l262_1a84a42345_8
        value_29 = local_t2p_l264_f5e4a8caf5_13
        value_30 = local_t2p_l266_fee92970db_18
        value_31 = local_t2p_l268_7121389634_23
        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        def value_33():
            def invoke(argument0):
                return fn_t2p_rt_browser_dom_ts_t2p_static_fn_3425_4ea295545d(state, _Cell(argument0))
            def clone():
                return value_33()
            return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3425_4ea295545d, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3425_4ea295545d), (state, ))
        value_34 = value_33()
        value_35 = Type_t2p_rt_browser_dom_ts_JsBrowserDom_1377__60ce6a7f1b(value_26, value_27, value_28, value_29, value_30, value_31, value_32, value_34)
        local_t2p_l269_2fffba3d24_35 = _Cell(value_35)
        value_37 = local_t2p_l269_2fffba3d24_35
        value_38 = value_37
        local_t2p_l270_e75ef8568a_38 = value_38
        local_t2p_l271_bf8de92c10_39 = 0.0
        while True:
            value_41 = local_t2p_l271_bf8de92c10_39
            value_42 = local_t2p_l260_14554628c3_3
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
                value_49 = local_t2p_l260_14554628c3_3
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = local_t2p_l271_bf8de92c10_39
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
                local_t2p_l272_de3e04135b_54 = value_54
                value_56 = local_t2p_l272_de3e04135b_54
                value_57 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, value_56, True)
                local_t2p_l273_599ca134c8_57 = value_57
                value_59 = local_t2p_l272_de3e04135b_54
                value_60 = value_59 == "EventTarget"
                value_61 = value_60
                if value_60:
                    value_62 = local_t2p_l259_a965fa378c_1
                    value_63 = value_62.tag
                    value_64 = value_63 != 0
                    value_61 = value_64
                if value_61:
                    value_65 = local_t2p_l259_a965fa378c_1
                    value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "prototype", True)
                    local_t2p_l274_814c01004e_66 = value_66
                    value_68 = local_t2p_l259_a965fa378c_1
                    value_69 = value_68.tag
                    value_70 = value_69 != 7
                    value_71 = value_70
                    if not value_70:
                        value_72 = local_t2p_l274_814c01004e_66
                        value_73 = value_72.tag
                        value_74 = value_73 != 7
                        value_71 = value_74
                    if value_71:
                        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser EventTarget root requires its original object identity", True)
                    else:
                        pass
                    value_76 = local_t2p_l262_1a84a42345_8
                    if value_76 is None:
                        raise PortableFault(1, None)
                    value_77 = value_76._value if not value_76._state else value_76.get()
                    value_78 = local_t2p_l274_814c01004e_66
                    value_79 = value_77.capacity
                    try:
                        value_77.cells.append(_Cell(value_78))
                        value_80 = len(value_77.cells)
                        value_77.capacity = value_79 if value_80 <= value_79 else max(value_80, max(1, value_79 * 2))
                        if value_77.capacity != value_79:
                            value_77.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_81 = local_t2p_l264_f5e4a8caf5_13
                    if value_81 is None:
                        raise PortableFault(1, None)
                    value_82 = value_81._value if not value_81._state else value_81.get()
                    value_83 = local_t2p_l259_a965fa378c_1
                    value_84 = value_82.capacity
                    try:
                        value_82.cells.append(_Cell(value_83))
                        value_85 = len(value_82.cells)
                        value_82.capacity = value_84 if value_85 <= value_84 else max(value_85, max(1, value_84 * 2))
                        if value_82.capacity != value_84:
                            value_82.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    raise _Continue()
                else:
                    pass
                value_86 = local_t2p_l262_1a84a42345_8
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_88, value_89, True)
                value_91 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_90, True)
                value_92 = value_87.capacity
                try:
                    value_87.cells.append(_Cell(value_91))
                    value_93 = len(value_87.cells)
                    value_87.capacity = value_92 if value_93 <= value_92 else max(value_93, max(1, value_92 * 2))
                    if value_87.capacity != value_92:
                        value_87.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_94 = local_t2p_l264_f5e4a8caf5_13
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94._value if not value_94._state else value_94.get()
                value_96 = local_t2p_l273_599ca134c8_57
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96._value if not value_96._state else value_96.get()
                value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
                value_99 = local_t2p_l273_599ca134c8_57
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99._value if not value_99._state else value_99.get()
                value_101 = (value_100._fields[1].get() if value_100._addressed & (1 << 1) else value_100._fields[1])
                value_102 = local_t2p_l272_de3e04135b_54
                value_103 = _Cell(value_102)
                def value_104(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_dom_ts_t2p_static_fn_3483_087a7072eb(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_105 = capture0._value if not capture0._state else capture0.get()
                        value_106 = _Cell(value_105)
                        return value_104(value_106)
                    return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3483_087a7072eb, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3483_087a7072eb), (state, capture0,))
                value_107 = value_104(value_103)
                value_108 = local_t2p_l272_de3e04135b_54
                value_109 = _Cell(value_108)
                def value_110(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_dom_ts_t2p_static_fn_3494_200671fe0a(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_111 = capture0._value if not capture0._state else capture0.get()
                        value_112 = _Cell(value_111)
                        return value_110(value_112)
                    return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3494_200671fe0a, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_3494_200671fe0a), (state, capture0,))
                value_113 = value_110(value_109)
                value_114 = local_t2p_l273_599ca134c8_57
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_116 = (value_115._fields[2].get() if value_115._addressed & (1 << 2) else value_115._fields[2])
                value_117 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_98, value_101, value_107, value_113, value_116, True)
                value_118 = value_95.capacity
                try:
                    value_95.cells.append(_Cell(value_117))
                    value_119 = len(value_95.cells)
                    value_95.capacity = value_118 if value_119 <= value_118 else max(value_119, max(1, value_118 * 2))
                    if value_95.capacity != value_118:
                        value_95.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_120 = local_t2p_l271_bf8de92c10_39
                value_121 = value_120 + 1.0
                local_t2p_l271_bf8de92c10_39 = value_121
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l275_13f950b6f8_121 = 0.0
        while True:
            value_123 = local_t2p_l275_13f950b6f8_121
            value_124 = local_t2p_l260_14554628c3_3
            if value_124 is None:
                raise PortableFault(1, None)
            value_125 = value_124._value if not value_124._state else value_124.get()
            value_126 = len(value_125.cells)
            value_127 = int(value_126) & ((1 << 64) - 1)
            value_128 = float(value_127)
            value_129 = value_123 < value_128
            value_130 = value_129
            if not value_130:
                break
            try:
                value_131 = local_t2p_l260_14554628c3_3
                if value_131 is None:
                    raise PortableFault(1, None)
                value_132 = value_131._value if not value_131._state else value_131.get()
                value_133 = local_t2p_l275_13f950b6f8_121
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
                value_137 = value_136 == "EventTarget"
                value_138 = value_137
                if value_137:
                    value_139 = local_t2p_l259_a965fa378c_1
                    value_140 = value_139.tag
                    value_141 = value_140 != 0
                    value_138 = value_141
                if value_138:
                    raise _Continue()
                else:
                    pass
                value_142 = None
                try:
                    value_144 = local_t2p_l262_1a84a42345_8
                    if value_144 is None:
                        raise PortableFault(1, None)
                    value_145 = value_144._value if not value_144._state else value_144.get()
                    value_146 = local_t2p_l275_13f950b6f8_121
                    value_147 = value_146
                    if math.isnan(value_147):
                        value_147 = 0
                    elif math.isinf(value_147):
                        value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                    else:
                        value_147 = int(value_147)
                    value_148 = int(value_147) & ((1 << 64) - 1)
                    if value_148 < 0 or value_148 >= len(value_145.cells):
                        raise PortableFault(1, None)
                    value_149 = value_145.cells[value_148]
                    value_149 = value_149._value if not value_149._state else value_149.get()
                    value_150 = fn_t2p_rt_browser_dom_ts_object_1812____57b2ce28fa(state, value_149, True)
                    if value_150 is None:
                        raise PortableFault(1, None)
                    value_151 = value_150._value if not value_150._state else value_150.get()
                    value_143 = value_151
                except PortableFault as value_152:
                    value_142 = value_152
                    value_143 = None
                value_153 = local_t2p_l270_e75ef8568a_38
                value_154 = local_t2p_l260_14554628c3_3
                if value_154 is None:
                    raise PortableFault(1, None)
                value_155 = value_154._value if not value_154._state else value_154.get()
                value_156 = local_t2p_l275_13f950b6f8_121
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
                value_160 = value_159 + ".prototype"
                value_161 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domParent_48ff681594(state, value_160, True)
                value_162 = fn_t2p_rt_browser_dom_ts_parent_2267____4bfd038a18(state, value_153, value_161, True)
                if value_142 is not None:
                    raise value_142
                value_143._cell(0).value = value_162
                value_163 = None
                try:
                    value_165 = local_t2p_l264_f5e4a8caf5_13
                    if value_165 is None:
                        raise PortableFault(1, None)
                    value_166 = value_165._value if not value_165._state else value_165.get()
                    value_167 = local_t2p_l275_13f950b6f8_121
                    value_168 = value_167
                    if math.isnan(value_168):
                        value_168 = 0
                    elif math.isinf(value_168):
                        value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
                    else:
                        value_168 = int(value_168)
                    value_169 = int(value_168) & ((1 << 64) - 1)
                    if value_169 < 0 or value_169 >= len(value_166.cells):
                        raise PortableFault(1, None)
                    value_170 = value_166.cells[value_169]
                    value_170 = value_170._value if not value_170._state else value_170.get()
                    value_171 = fn_t2p_rt_browser_dom_ts_object_1812____57b2ce28fa(state, value_170, True)
                    if value_171 is None:
                        raise PortableFault(1, None)
                    value_172 = value_171._value if not value_171._state else value_171.get()
                    value_164 = value_172
                except PortableFault as value_173:
                    value_163 = value_173
                    value_164 = None
                value_174 = local_t2p_l270_e75ef8568a_38
                value_175 = local_t2p_l260_14554628c3_3
                if value_175 is None:
                    raise PortableFault(1, None)
                value_176 = value_175._value if not value_175._state else value_175.get()
                value_177 = local_t2p_l275_13f950b6f8_121
                value_178 = value_177
                if math.isnan(value_178):
                    value_178 = 0
                elif math.isinf(value_178):
                    value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
                else:
                    value_178 = int(value_178)
                value_179 = int(value_178) & ((1 << 64) - 1)
                if value_179 < 0 or value_179 >= len(value_176.cells):
                    raise PortableFault(1, None)
                value_180 = value_176.cells[value_179]
                value_180 = value_180._value if not value_180._state else value_180.get()
                value_181 = value_180 + ".constructor"
                value_182 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domParent_48ff681594(state, value_181, True)
                value_183 = fn_t2p_rt_browser_dom_ts_parent_2267____4bfd038a18(state, value_174, value_182, True)
                if value_163 is not None:
                    raise value_163
                value_164._cell(0).value = value_183
                value_184 = local_t2p_l270_e75ef8568a_38
                value_185 = local_t2p_l262_1a84a42345_8
                if value_185 is None:
                    raise PortableFault(1, None)
                value_186 = value_185._value if not value_185._state else value_185.get()
                value_187 = local_t2p_l275_13f950b6f8_121
                value_188 = value_187
                if math.isnan(value_188):
                    value_188 = 0
                elif math.isinf(value_188):
                    value_188 = ((1 << 64) - 1) if value_188 > 0 else 0
                else:
                    value_188 = int(value_188)
                value_189 = int(value_188) & ((1 << 64) - 1)
                if value_189 < 0 or value_189 >= len(value_186.cells):
                    raise PortableFault(1, None)
                value_190 = value_186.cells[value_189]
                value_190 = value_190._value if not value_190._state else value_190.get()
                value_191 = local_t2p_l260_14554628c3_3
                if value_191 is None:
                    raise PortableFault(1, None)
                value_192 = value_191._value if not value_191._state else value_191.get()
                value_193 = local_t2p_l275_13f950b6f8_121
                value_194 = value_193
                if math.isnan(value_194):
                    value_194 = 0
                elif math.isinf(value_194):
                    value_194 = ((1 << 64) - 1) if value_194 > 0 else 0
                else:
                    value_194 = int(value_194)
                value_195 = int(value_194) & ((1 << 64) - 1)
                if value_195 < 0 or value_195 >= len(value_192.cells):
                    raise PortableFault(1, None)
                value_196 = value_192.cells[value_195]
                value_196 = value_196._value if not value_196._state else value_196.get()
                value_197 = value_196 + ".prototype"
                value_198 = local_t2p_l260_14554628c3_3
                if value_198 is None:
                    raise PortableFault(1, None)
                value_199 = value_198._value if not value_198._state else value_198.get()
                value_200 = local_t2p_l275_13f950b6f8_121
                value_201 = value_200
                if math.isnan(value_201):
                    value_201 = 0
                elif math.isinf(value_201):
                    value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                else:
                    value_201 = int(value_201)
                value_202 = int(value_201) & ((1 << 64) - 1)
                if value_202 < 0 or value_202 >= len(value_199.cells):
                    raise PortableFault(1, None)
                value_203 = value_199.cells[value_202]
                value_203 = value_203._value if not value_203._state else value_203.get()
                value_204 = fn_t2p_rt_browser_dom_ts_install_32244____9e2d879432(state, value_184, value_190, value_197, value_203, True)
                value_205 = local_t2p_l270_e75ef8568a_38
                value_206 = local_t2p_l264_f5e4a8caf5_13
                if value_206 is None:
                    raise PortableFault(1, None)
                value_207 = value_206._value if not value_206._state else value_206.get()
                value_208 = local_t2p_l275_13f950b6f8_121
                value_209 = value_208
                if math.isnan(value_209):
                    value_209 = 0
                elif math.isinf(value_209):
                    value_209 = ((1 << 64) - 1) if value_209 > 0 else 0
                else:
                    value_209 = int(value_209)
                value_210 = int(value_209) & ((1 << 64) - 1)
                if value_210 < 0 or value_210 >= len(value_207.cells):
                    raise PortableFault(1, None)
                value_211 = value_207.cells[value_210]
                value_211 = value_211._value if not value_211._state else value_211.get()
                value_212 = local_t2p_l260_14554628c3_3
                if value_212 is None:
                    raise PortableFault(1, None)
                value_213 = value_212._value if not value_212._state else value_212.get()
                value_214 = local_t2p_l275_13f950b6f8_121
                value_215 = value_214
                if math.isnan(value_215):
                    value_215 = 0
                elif math.isinf(value_215):
                    value_215 = ((1 << 64) - 1) if value_215 > 0 else 0
                else:
                    value_215 = int(value_215)
                value_216 = int(value_215) & ((1 << 64) - 1)
                if value_216 < 0 or value_216 >= len(value_213.cells):
                    raise PortableFault(1, None)
                value_217 = value_213.cells[value_216]
                value_217 = value_217._value if not value_217._state else value_217.get()
                value_218 = value_217 + ".constructor"
                value_219 = local_t2p_l260_14554628c3_3
                if value_219 is None:
                    raise PortableFault(1, None)
                value_220 = value_219._value if not value_219._state else value_219.get()
                value_221 = local_t2p_l275_13f950b6f8_121
                value_222 = value_221
                if math.isnan(value_222):
                    value_222 = 0
                elif math.isinf(value_222):
                    value_222 = ((1 << 64) - 1) if value_222 > 0 else 0
                else:
                    value_222 = int(value_222)
                value_223 = int(value_222) & ((1 << 64) - 1)
                if value_223 < 0 or value_223 >= len(value_220.cells):
                    raise PortableFault(1, None)
                value_224 = value_220.cells[value_223]
                value_224 = value_224._value if not value_224._state else value_224.get()
                value_225 = fn_t2p_rt_browser_dom_ts_install_32244____9e2d879432(state, value_205, value_211, value_218, value_224, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_226 = local_t2p_l275_13f950b6f8_121
                value_227 = value_226 + 1.0
                local_t2p_l275_13f950b6f8_121 = value_227
            except _Continue:
                continue
            except _Break:
                break
        value_228 = local_t2p_l270_e75ef8568a_38
        return value_228
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_ea85e496d1 = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_ea85e496d1(state, local_t2p_l276_55f02fefb6_0, local_t2p_l277_0aa4415d08_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_ea85e496d1"
    if not _by_value:
        local_t2p_l276_55f02fefb6_0 = local_t2p_l276_55f02fefb6_0._value if not local_t2p_l276_55f02fefb6_0._state else local_t2p_l276_55f02fefb6_0.get()
        local_t2p_l277_0aa4415d08_1 = local_t2p_l277_0aa4415d08_1._value if not local_t2p_l277_0aa4415d08_1._state else local_t2p_l277_0aa4415d08_1.get()
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_ea85e496d1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_ea85e496d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_ea85e496d1 = True
    try:
        value_3 = local_t2p_l277_0aa4415d08_1
        value_4 = value_3.tag
        value_5 = value_4 != 7
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l277_0aa4415d08_1
            if value_7.tag != 7:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
            value_11 = _storage._read_tag_f170232bf178d6(value_10, None)
            value_12 = value_11 != 35
            value_6 = value_12
        value_13 = value_6
        if not value_6:
            value_14 = local_t2p_l276_55f02fefb6_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
            value_17 = value_16.tag
            value_18 = value_17 != 1
            value_13 = value_18
        if value_13:
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document view requires one original Window owner", True)
            return None
        else:
            pass
        value_20 = None
        try:
            value_22 = local_t2p_l276_55f02fefb6_0
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_21 = value_23
        except PortableFault as value_24:
            value_20 = value_24
            value_21 = None
        value_25 = local_t2p_l277_0aa4415d08_1
        if value_20 is not None:
            raise value_20
        value_21._cell(6).value = value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51 = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51"
    if not _by_value:
        local_t2p_l278_ed361bf816_0 = local_t2p_l278_ed361bf816_0._value if not local_t2p_l278_ed361bf816_0._state else local_t2p_l278_ed361bf816_0.get()
        local_t2p_l279_6d31a1df08_1 = local_t2p_l279_6d31a1df08_1._value if not local_t2p_l279_6d31a1df08_1._state else local_t2p_l279_6d31a1df08_1.get()
        local_t2p_l280_ccb2842d97_2 = local_t2p_l280_ccb2842d97_2._value if not local_t2p_l280_ccb2842d97_2._state else local_t2p_l280_ccb2842d97_2.get()
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51 = True
    try:
        value_4 = local_t2p_l279_6d31a1df08_1
        value_5 = value_4 != "IndexSizeError"
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l279_6d31a1df08_1
            value_8 = value_7 != "Error"
            value_6 = value_8
        value_9 = value_6
        if value_6:
            value_10 = local_t2p_l279_6d31a1df08_1
            value_11 = value_10 != "SyntaxError"
            value_9 = value_11
        value_12 = value_9
        if value_9:
            value_13 = local_t2p_l279_6d31a1df08_1
            value_14 = value_13 != "InvalidCharacterError"
            value_12 = value_14
        value_15 = value_12
        if value_12:
            value_16 = local_t2p_l279_6d31a1df08_1
            value_17 = value_16 != "NamespaceError"
            value_15 = value_17
        value_18 = value_15
        if value_15:
            value_19 = local_t2p_l279_6d31a1df08_1
            value_20 = value_19 != "HierarchyRequestError"
            value_18 = value_20
        value_21 = value_18
        if value_18:
            value_22 = local_t2p_l279_6d31a1df08_1
            value_23 = value_22 != "NotFoundError"
            value_21 = value_23
        value_24 = value_21
        if value_21:
            value_25 = local_t2p_l279_6d31a1df08_1
            value_26 = value_25 != "NotSupportedError"
            value_24 = value_26
        value_27 = value_24
        if value_24:
            value_28 = local_t2p_l279_6d31a1df08_1
            value_29 = value_28 != "InvalidStateError"
            value_27 = value_29
        value_30 = value_27
        if value_27:
            value_31 = local_t2p_l279_6d31a1df08_1
            value_32 = value_31 != "AbortError"
            value_30 = value_32
        value_33 = value_30
        if value_30:
            value_34 = local_t2p_l279_6d31a1df08_1
            value_35 = value_34 != "DataCloneError"
            value_33 = value_35
        value_36 = value_33
        if value_33:
            value_37 = local_t2p_l279_6d31a1df08_1
            value_38 = value_37 != "EncodingError"
            value_36 = value_38
        value_39 = value_36
        if value_36:
            value_40 = local_t2p_l279_6d31a1df08_1
            value_41 = value_40 != "TypeMismatchError"
            value_39 = value_41
        value_42 = value_39
        if value_39:
            value_43 = local_t2p_l279_6d31a1df08_1
            value_44 = value_43 != "QuotaExceededError"
            value_42 = value_44
        if value_42:
            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: DOMException code selection is not admitted", True)
            return value_45
        else:
            pass
        value_46 = local_t2p_l279_6d31a1df08_1
        value_47 = value_46 == "IndexSizeError"
        if value_47:
            value_48 = 1.0
        else:
            value_49 = local_t2p_l279_6d31a1df08_1
            value_50 = value_49 == "SyntaxError"
            if value_50:
                value_51 = 12.0
            else:
                value_52 = local_t2p_l279_6d31a1df08_1
                value_53 = value_52 == "NamespaceError"
                if value_53:
                    value_54 = 14.0
                else:
                    value_55 = local_t2p_l279_6d31a1df08_1
                    value_56 = value_55 == "InvalidCharacterError"
                    if value_56:
                        value_57 = 5.0
                    else:
                        value_58 = local_t2p_l279_6d31a1df08_1
                        value_59 = value_58 == "HierarchyRequestError"
                        if value_59:
                            value_60 = 3.0
                        else:
                            value_61 = local_t2p_l279_6d31a1df08_1
                            value_62 = value_61 == "NotFoundError"
                            if value_62:
                                value_63 = 8.0
                            else:
                                value_64 = local_t2p_l279_6d31a1df08_1
                                value_65 = value_64 == "NotSupportedError"
                                if value_65:
                                    value_66 = 9.0
                                else:
                                    value_67 = local_t2p_l279_6d31a1df08_1
                                    value_68 = value_67 == "InvalidStateError"
                                    if value_68:
                                        value_69 = 11.0
                                    else:
                                        value_70 = local_t2p_l279_6d31a1df08_1
                                        value_71 = value_70 == "AbortError"
                                        if value_71:
                                            value_72 = 20.0
                                        else:
                                            value_73 = local_t2p_l279_6d31a1df08_1
                                            value_74 = value_73 == "DataCloneError"
                                            if value_74:
                                                value_75 = 25.0
                                            else:
                                                value_76 = local_t2p_l279_6d31a1df08_1
                                                value_77 = value_76 == "TypeMismatchError"
                                                if value_77:
                                                    value_78 = 17.0
                                                else:
                                                    value_79 = local_t2p_l279_6d31a1df08_1
                                                    value_80 = value_79 == "QuotaExceededError"
                                                    if value_80:
                                                        value_81 = 22.0
                                                    else:
                                                        value_81 = 0.0
                                                    value_78 = value_81
                                                value_75 = value_78
                                            value_72 = value_75
                                        value_69 = value_72
                                    value_66 = value_69
                                value_63 = value_66
                            value_60 = value_63
                        value_57 = value_60
                    value_54 = value_57
                value_51 = value_54
            value_48 = value_51
        local_t2p_l281_864fd093f5_81 = value_48
        value_83 = local_t2p_l278_ed361bf816_0
        value_84 = fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_83, "DOMException", True, True)
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(12, ())
        value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_84, value_85, True)
        value_87 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_86, True)
        local_t2p_l282_eccd916f33_87 = value_87
        value_89 = local_t2p_l278_ed361bf816_0
        value_90 = local_t2p_l282_eccd916f33_87
        value_91 = fn_t2p_rt_browser_dom_ts_install_32244____9e2d879432(state, value_89, value_90, "DOMException.instance", "DOMException", True)
        value_92 = local_t2p_l278_ed361bf816_0
        if value_92 is None:
            raise PortableFault(1, None)
        value_93 = value_92._value if not value_92._state else value_92.get()
        value_94 = (value_93._fields[5].get() if value_93._addressed & (1 << 5) else value_93._fields[5])
        if value_94 is None:
            raise PortableFault(1, None)
        value_95 = value_94._value if not value_94._state else value_94.get()
        value_96 = local_t2p_l282_eccd916f33_87
        value_97 = local_t2p_l279_6d31a1df08_1
        value_98 = local_t2p_l280_ccb2842d97_2
        value_99 = local_t2p_l281_864fd093f5_81
        value_100 = Type_t2p_rt_browser_dom_ts_JsBrowserDomError__a12cff0ad6(value_96, value_97, value_98, value_99)
        local_t2p_l283_a60f7df81f_100 = _Cell(value_100)
        value_102 = local_t2p_l283_a60f7df81f_100
        value_103 = value_102
        value_104 = value_95.capacity
        try:
            value_95.cells.append(_Cell(value_103))
            value_105 = len(value_95.cells)
            value_95.capacity = value_104 if value_105 <= value_104 else max(value_105, max(1, value_104 * 2))
            if value_95.capacity != value_104:
                value_95.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_106 = local_t2p_l282_eccd916f33_87
        return value_106
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_nodeClass_36951____080cd4e910 = False
def fn_t2p_rt_browser_dom_ts_nodeClass_36951____080cd4e910(state, local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_dom_ts_nodeClass_36951____080cd4e910"
    if not _by_value:
        local_t2p_l284_dfa7d30a39_0 = local_t2p_l284_dfa7d30a39_0._value if not local_t2p_l284_dfa7d30a39_0._state else local_t2p_l284_dfa7d30a39_0.get()
        local_t2p_l285_2425caa580_1 = local_t2p_l285_2425caa580_1._value if not local_t2p_l285_2425caa580_1._state else local_t2p_l285_2425caa580_1.get()
    global _linked_fn_t2p_rt_browser_dom_ts_nodeClass_36951____080cd4e910, unit_3e8550d7330a, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_dom_ts_nodeClass_36951____080cd4e910:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_dom_ts_nodeClass_36951____080cd4e910 = True
    try:
        value_3 = local_t2p_l284_dfa7d30a39_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l285_2425caa580_1
        value_7 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_6, True)
        local_t2p_l286_8dc26dbca8_7 = value_7
        value_9 = local_t2p_l286_8dc26dbca8_7
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        value_12 = value_11 == "#document"
        if value_12:
            value_13 = local_t2p_l284_dfa7d30a39_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
            value_18 = value_17.tag
            value_19 = value_18 == 1
            if value_19:
                value_20 = "XMLDocument"
            else:
                value_20 = "HTMLDocument"
            return value_20
        else:
            pass
        value_21 = local_t2p_l286_8dc26dbca8_7
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
        value_24 = value_23 == "#documentType"
        if value_24:
            return "DocumentType"
        else:
            pass
        value_25 = local_t2p_l286_8dc26dbca8_7
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
        value_28 = value_27 == "#document-fragment"
        if value_28:
            return "DocumentFragment"
        else:
            pass
        value_29 = local_t2p_l286_8dc26dbca8_7
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
        value_32 = value_31 == "#text"
        if value_32:
            return "Text"
        else:
            pass
        value_33 = local_t2p_l286_8dc26dbca8_7
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
        value_36 = value_35 == "#comment"
        if value_36:
            return "Comment"
        else:
            pass
        value_37 = local_t2p_l286_8dc26dbca8_7
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
        value_40 = value_39 == "http://www.w3.org/1999/xhtml"
        if value_40:
            value_41 = local_t2p_l286_8dc26dbca8_7
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
            value_44 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domHtmlIn_b7d8799fd6(state, value_43, True)
            local_t2p_l287_01dde00aec_44 = value_44
            value_46 = local_t2p_l287_01dde00aec_44
            value_47 = value_46 != ""
            if value_47:
                value_48 = local_t2p_l287_01dde00aec_44
                return value_48
            else:
                pass
            value_49 = local_t2p_l286_8dc26dbca8_7
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
            value_52 = value_51 == "html"
            if value_52:
                return "HTMLHtmlElement"
            else:
                pass
            value_53 = local_t2p_l286_8dc26dbca8_7
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
            value_56 = value_55 == "head"
            if value_56:
                return "HTMLHeadElement"
            else:
                pass
            value_57 = local_t2p_l286_8dc26dbca8_7
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_59 = (value_58._fields[2].get() if value_58._addressed & (1 << 2) else value_58._fields[2])
            value_60 = value_59 == "body"
            if value_60:
                return "HTMLBodyElement"
            else:
                pass
            value_61 = local_t2p_l286_8dc26dbca8_7
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
            value_64 = value_63 == "div"
            if value_64:
                return "HTMLDivElement"
            else:
                pass
            value_65 = local_t2p_l286_8dc26dbca8_7
            if value_65 is None:
                raise PortableFault(1, None)
            value_66 = value_65._value if not value_65._state else value_65.get()
            value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
            value_68 = value_67 == "span"
            if value_68:
                return "HTMLSpanElement"
            else:
                pass
            value_69 = local_t2p_l286_8dc26dbca8_7
            if value_69 is None:
                raise PortableFault(1, None)
            value_70 = value_69._value if not value_69._state else value_69.get()
            value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
            value_72 = value_71 == "title"
            if value_72:
                return "HTMLTitleElement"
            else:
                pass
            value_73 = local_t2p_l286_8dc26dbca8_7
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = (value_74._fields[2].get() if value_74._addressed & (1 << 2) else value_74._fields[2])
            value_76 = value_75 == "meta"
            if value_76:
                return "HTMLMetaElement"
            else:
                pass
            value_77 = local_t2p_l286_8dc26dbca8_7
            if value_77 is None:
                raise PortableFault(1, None)
            value_78 = value_77._value if not value_77._state else value_77.get()
            value_79 = (value_78._fields[2].get() if value_78._addressed & (1 << 2) else value_78._fields[2])
            value_80 = value_79 == "link"
            if value_80:
                return "HTMLLinkElement"
            else:
                pass
            value_81 = local_t2p_l286_8dc26dbca8_7
            if value_81 is None:
                raise PortableFault(1, None)
            value_82 = value_81._value if not value_81._state else value_81.get()
            value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
            value_84 = value_83 == "script"
            if value_84:
                return "HTMLScriptElement"
            else:
                pass
            value_85 = local_t2p_l286_8dc26dbca8_7
            if value_85 is None:
                raise PortableFault(1, None)
            value_86 = value_85._value if not value_85._state else value_85.get()
            value_87 = (value_86._fields[2].get() if value_86._addressed & (1 << 2) else value_86._fields[2])
            value_88 = value_87 == "section"
            if value_88:
                return "HTMLElement"
            else:
                pass
            value_89 = local_t2p_l286_8dc26dbca8_7
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_91 = (value_90._fields[2].get() if value_90._addressed & (1 << 2) else value_90._fields[2])
            value_92 = value_91 == "DIV"
            if value_92:
                return "HTMLUnknownElement"
            else:
                pass
        else:
            pass
        value_93 = local_t2p_l286_8dc26dbca8_7
        if value_93 is None:
            raise PortableFault(1, None)
        value_94 = value_93._value if not value_93._state else value_93.get()
        value_95 = (value_94._fields[3].get() if value_94._addressed & (1 << 3) else value_94._fields[3])
        value_96 = value_95 == "http://www.w3.org/2000/svg"
        if value_96:
            value_97 = local_t2p_l286_8dc26dbca8_7
            if value_97 is None:
                raise PortableFault(1, None)
            value_98 = value_97._value if not value_97._state else value_97.get()
            value_99 = (value_98._fields[2].get() if value_98._addressed & (1 << 2) else value_98._fields[2])
            value_100 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domSvgInt_ec1cdeb3b4(state, value_99, True)
            local_t2p_l288_8122bdc4d3_100 = value_100
            value_102 = local_t2p_l288_8122bdc4d3_100
            value_103 = value_102 != ""
            if value_103:
                value_104 = local_t2p_l288_8122bdc4d3_100
                return value_104
            else:
                pass
        else:
            pass
        value_105 = local_t2p_l286_8dc26dbca8_7
        if value_105 is None:
            raise PortableFault(1, None)
        value_106 = value_105._value if not value_105._state else value_105.get()
        value_107 = (value_106._fields[3].get() if value_106._addressed & (1 << 3) else value_106._fields[3])
        value_108 = value_107 != "http://www.w3.org/1999/xhtml"
        value_109 = value_108
        if value_108:
            value_110 = local_t2p_l286_8dc26dbca8_7
            if value_110 is None:
                raise PortableFault(1, None)
            value_111 = value_110._value if not value_110._state else value_110.get()
            value_112 = (value_111._fields[3].get() if value_111._addressed & (1 << 3) else value_111._fields[3])
            value_113 = value_112 != "http://www.w3.org/2000/svg"
            value_109 = value_113
        if value_109:
            return "Element"
        else:
            pass
        value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: this DOM element requires its original interface mapping", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, local_t2p_l289_4cb4af9464_0, local_t2p_l290_3751000242_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a"
    if not _by_value:
        local_t2p_l289_4cb4af9464_0 = local_t2p_l289_4cb4af9464_0._value if not local_t2p_l289_4cb4af9464_0._state else local_t2p_l289_4cb4af9464_0.get()
        local_t2p_l290_3751000242_1 = local_t2p_l290_3751000242_1._value if not local_t2p_l290_3751000242_1._state else local_t2p_l290_3751000242_1.get()
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a = True
    try:
        value_3 = local_t2p_l290_3751000242_1
        value_4 = value_3 < 0.0
        if value_4:
            value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            return value_5
        else:
            pass
        value_6 = local_t2p_l289_4cb4af9464_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = local_t2p_l290_3751000242_1
        value_10 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_8, value_9, True)
        while True:
            value_11 = local_t2p_l289_4cb4af9464_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[4].get() if value_12._addressed & (1 << 4) else value_12._fields[4])
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = len(value_14.cells)
            value_16 = int(value_15) & ((1 << 64) - 1)
            value_17 = float(value_16)
            value_18 = local_t2p_l290_3751000242_1
            value_19 = value_17 <= value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l289_4cb4af9464_0
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[4].get() if value_22._addressed & (1 << 4) else value_22._fields[4])
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_26 = value_24.capacity
                try:
                    value_24.cells.append(_Cell(value_25))
                    value_27 = len(value_24.cells)
                    value_24.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                    if value_24.capacity != value_26:
                        value_24.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
        value_28 = local_t2p_l289_4cb4af9464_0
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = (value_29._fields[4].get() if value_29._addressed & (1 << 4) else value_29._fields[4])
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = local_t2p_l290_3751000242_1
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
        local_t2p_l291_5809a249c8_35 = value_35
        value_37 = local_t2p_l291_5809a249c8_35
        value_38 = value_37.tag
        value_39 = value_38 == 7
        if value_39:
            value_40 = local_t2p_l291_5809a249c8_35
            return value_40
        else:
            pass
        value_41 = local_t2p_l289_4cb4af9464_0
        value_42 = local_t2p_l289_4cb4af9464_0
        value_43 = local_t2p_l290_3751000242_1
        value_44 = fn_t2p_rt_browser_dom_ts_nodeClass_36951____080cd4e910(state, value_42, value_43, True)
        value_45 = fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_41, value_44, True, True)
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(37, ())
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_45, value_46, True)
        value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_47, True)
        local_t2p_l292_88a9b18506_48 = value_48
        value_50 = None
        try:
            value_52 = local_t2p_l292_88a9b18506_48
            value_53 = fn_t2p_rt_browser_dom_ts_object_1812____57b2ce28fa(state, value_52, True)
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_51 = value_54
        except PortableFault as value_55:
            value_50 = value_55
            value_51 = None
        if value_50 is not None:
            raise value_50
        value_51._cell(10).value = True
        value_56 = local_t2p_l290_3751000242_1
        value_57 = value_56 == 0.0
        if value_57:
            value_58 = local_t2p_l289_4cb4af9464_0
            value_59 = local_t2p_l292_88a9b18506_48
            value_60 = fn_t2p_rt_browser_dom_ts_install_32244____9e2d879432(state, value_58, value_59, "Document.instance", "Document", True)
        else:
            pass
        value_61 = local_t2p_l289_4cb4af9464_0
        value_62 = local_t2p_l290_3751000242_1
        value_63 = Type_t2p_rt_browser_dom_ts_NodeOwner_3058____2d20d68ca8(value_61, value_62)
        local_t2p_l293_f687b2b006_63 = _Cell(value_63)
        value_65 = local_t2p_l293_f687b2b006_63
        value_66 = value_65
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_67], 1)
        local_t2p_l294_45012bf809_68 = _Cell(value_68)
        value_70 = local_t2p_l294_45012bf809_68
        value_71 = value_70
        local_t2p_l295_2000fa4f39_71 = value_71
        value_73 = state.global_t2p_rt_browser_dom_ts_nodeOwners_3384____f48a2340df
        value_73 = value_73._value if not value_73._state else value_73.get()
        value_74 = local_t2p_l292_88a9b18506_48
        value_75 = fn_t2p_rt_browser_dom_ts_object_1812____57b2ce28fa(state, value_74, True)
        value_76 = local_t2p_l295_2000fa4f39_71
        if not isinstance(value_73, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_73.check(state._heap, value_75, 1, "t2p: invalid weak-table handle")
        value_73.set_entry(value_75, value_76)
        value_77 = None
        try:
            value_79 = local_t2p_l289_4cb4af9464_0
            if value_79 is None:
                raise PortableFault(1, None)
            value_80 = value_79._value if not value_79._state else value_79.get()
            value_81 = (value_80._fields[4].get() if value_80._addressed & (1 << 4) else value_80._fields[4])
            if value_81 is None:
                raise PortableFault(1, None)
            value_82 = value_81._value if not value_81._state else value_81.get()
            value_78 = value_82
        except PortableFault as value_83:
            value_77 = value_83
            value_78 = None
        value_84 = local_t2p_l290_3751000242_1
        value_85 = value_84
        if math.isnan(value_85):
            value_85 = 0
        elif math.isinf(value_85):
            value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
        else:
            value_85 = int(value_85)
        value_86 = int(value_85) & ((1 << 64) - 1)
        value_87 = local_t2p_l292_88a9b18506_48
        if value_77 is not None:
            raise value_77
        if value_86 < 0 or value_86 >= len(value_78.cells):
            raise PortableFault(1, None)
        value_78.cells[value_86].value = value_87
        value_88 = local_t2p_l292_88a9b18506_48
        return value_88
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_t2p_static_fn_4391_5e072db5ca(state, local_t2p_l296_e9b6d1fa5b_0, local_t2p_l297_2848b409cc_1) -> None:
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_4391_5e072db5ca"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_t2p_static_fn_4440_51455fc80b(state, local_t2p_l298_485020c907_0) -> None:
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_4440_51455fc80b"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_t2p_static_fn_4471_e00068acfe(state, local_t2p_l299_75376850f1_0) -> None:
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_4471_e00068acfe"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_t2p_static_fn_4802_3d946209ae(state, local_t2p_l300_5837fcac6d_0) -> bool:
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_4802_3d946209ae"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result

def fn_t2p_rt_browser_dom_ts_t2p_static_fn_3214_3b168fd643(state, local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1, local_t2p_l303_3e82642130_2, local_t2p_l304_f7bf752b09_3, local_t2p_l305_b60955803d_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_3214_3b168fd643"
    if not _by_value:
        local_t2p_l301_ffbfeb1fe0_0 = local_t2p_l301_ffbfeb1fe0_0._value if not local_t2p_l301_ffbfeb1fe0_0._state else local_t2p_l301_ffbfeb1fe0_0.get()
        local_t2p_l304_f7bf752b09_3 = local_t2p_l304_f7bf752b09_3._value if not local_t2p_l304_f7bf752b09_3._state else local_t2p_l304_f7bf752b09_3.get()
        local_t2p_l305_b60955803d_4 = local_t2p_l305_b60955803d_4._value if not local_t2p_l305_b60955803d_4._state else local_t2p_l305_b60955803d_4.get()
    try:
        value_6 = local_t2p_l301_ffbfeb1fe0_0
        value_7 = local_t2p_l304_f7bf752b09_3
        value_8 = local_t2p_l305_b60955803d_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_9 = value_6.invoke(value_7, value_8)
        return value_9
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_t2p_static_fn_3303_206ba594e3(state, local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1, local_t2p_l308_3e54626ab3_2, local_t2p_l309_1a90556cb8_3, local_t2p_l310_3975a271aa_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_3303_206ba594e3"
    if not _by_value:
        local_t2p_l306_e215249c92_0 = local_t2p_l306_e215249c92_0._value if not local_t2p_l306_e215249c92_0._state else local_t2p_l306_e215249c92_0.get()
        local_t2p_l307_165bfd6498_1 = local_t2p_l307_165bfd6498_1._value if not local_t2p_l307_165bfd6498_1._state else local_t2p_l307_165bfd6498_1.get()
        local_t2p_l308_3e54626ab3_2 = local_t2p_l308_3e54626ab3_2._value if not local_t2p_l308_3e54626ab3_2._state else local_t2p_l308_3e54626ab3_2.get()
        local_t2p_l309_1a90556cb8_3 = local_t2p_l309_1a90556cb8_3._value if not local_t2p_l309_1a90556cb8_3._state else local_t2p_l309_1a90556cb8_3.get()
    try:
        value_6 = local_t2p_l306_e215249c92_0
        value_7 = local_t2p_l309_1a90556cb8_3
        value_8 = fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36(state, value_6, value_7, True)
        value_9 = local_t2p_l309_1a90556cb8_3
        value_10 = local_t2p_l307_165bfd6498_1
        value_11 = local_t2p_l308_3e54626ab3_2
        value_12 = fn_t2p_rt_browser_dom_ts_getter_5539____ac5491bfc8(state, value_8, value_9, value_10, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_t2p_static_fn_3318_305bb872d0(state, local_t2p_l311_53ad2dc0e0_0, local_t2p_l312_ab6f8b126c_1, local_t2p_l313_f74b5ddcdd_2, local_t2p_l314_1c638b37ab_3, local_t2p_l315_124c45f2b1_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_3318_305bb872d0"
    if not _by_value:
        local_t2p_l311_53ad2dc0e0_0 = local_t2p_l311_53ad2dc0e0_0._value if not local_t2p_l311_53ad2dc0e0_0._state else local_t2p_l311_53ad2dc0e0_0.get()
        local_t2p_l312_ab6f8b126c_1 = local_t2p_l312_ab6f8b126c_1._value if not local_t2p_l312_ab6f8b126c_1._state else local_t2p_l312_ab6f8b126c_1.get()
        local_t2p_l313_f74b5ddcdd_2 = local_t2p_l313_f74b5ddcdd_2._value if not local_t2p_l313_f74b5ddcdd_2._state else local_t2p_l313_f74b5ddcdd_2.get()
        local_t2p_l314_1c638b37ab_3 = local_t2p_l314_1c638b37ab_3._value if not local_t2p_l314_1c638b37ab_3._state else local_t2p_l314_1c638b37ab_3.get()
        local_t2p_l315_124c45f2b1_4 = local_t2p_l315_124c45f2b1_4._value if not local_t2p_l315_124c45f2b1_4._state else local_t2p_l315_124c45f2b1_4.get()
    try:
        value_6 = local_t2p_l311_53ad2dc0e0_0
        value_7 = local_t2p_l314_1c638b37ab_3
        value_8 = fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36(state, value_6, value_7, True)
        value_9 = local_t2p_l314_1c638b37ab_3
        value_10 = local_t2p_l315_124c45f2b1_4
        value_11 = local_t2p_l312_ab6f8b126c_1
        value_12 = local_t2p_l313_f74b5ddcdd_2
        value_13 = fn_t2p_rt_browser_dom_ts_setter_30833____d48002b4c2(state, value_8, value_9, value_10, value_11, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_t2p_static_fn_3343_46b25f00a9(state, local_t2p_l316_152145f1e3_0, local_t2p_l317_421895d534_1, local_t2p_l318_9016ab678c_2, local_t2p_l319_55f9447d0a_3, local_t2p_l320_011cf9de93_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_3343_46b25f00a9"
    if not _by_value:
        local_t2p_l316_152145f1e3_0 = local_t2p_l316_152145f1e3_0._value if not local_t2p_l316_152145f1e3_0._state else local_t2p_l316_152145f1e3_0.get()
        local_t2p_l317_421895d534_1 = local_t2p_l317_421895d534_1._value if not local_t2p_l317_421895d534_1._state else local_t2p_l317_421895d534_1.get()
        local_t2p_l318_9016ab678c_2 = local_t2p_l318_9016ab678c_2._value if not local_t2p_l318_9016ab678c_2._state else local_t2p_l318_9016ab678c_2.get()
        local_t2p_l319_55f9447d0a_3 = local_t2p_l319_55f9447d0a_3._value if not local_t2p_l319_55f9447d0a_3._state else local_t2p_l319_55f9447d0a_3.get()
        local_t2p_l320_011cf9de93_4 = local_t2p_l320_011cf9de93_4._value if not local_t2p_l320_011cf9de93_4._state else local_t2p_l320_011cf9de93_4.get()
    try:
        value_6 = local_t2p_l316_152145f1e3_0
        value_7 = local_t2p_l319_55f9447d0a_3
        value_8 = fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36(state, value_6, value_7, True)
        value_9 = local_t2p_l319_55f9447d0a_3
        value_10 = local_t2p_l320_011cf9de93_4
        value_11 = local_t2p_l317_421895d534_1
        value_12 = local_t2p_l318_9016ab678c_2
        value_13 = fn_t2p_rt_browser_dom_ts_method_24033____c902eead6f(state, value_8, value_9, value_10, value_11, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_t2p_static_fn_3425_4ea295545d(state, local_t2p_l321_fbd27d887b_0) -> bool:
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_3425_4ea295545d"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result

_linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_3483_087a7072eb = False
def fn_t2p_rt_browser_dom_ts_t2p_static_fn_3483_087a7072eb(state, local_t2p_l322_de35ee4485_0, local_t2p_l323_ed570822ba_1, local_t2p_l324_b4cf9a5979_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_3483_087a7072eb"
    if not _by_value:
        local_t2p_l322_de35ee4485_0 = local_t2p_l322_de35ee4485_0._value if not local_t2p_l322_de35ee4485_0._state else local_t2p_l322_de35ee4485_0.get()
    global _linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_3483_087a7072eb, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_3483_087a7072eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_3483_087a7072eb = True
    try:
        value_4 = local_t2p_l322_de35ee4485_0
        value_5 = "t2p: original DOM constructor call needs its own protocol: " + value_4
        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_3494_200671fe0a = False
def fn_t2p_rt_browser_dom_ts_t2p_static_fn_3494_200671fe0a(state, local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_3494_200671fe0a"
    if not _by_value:
        local_t2p_l325_70cef00322_0 = local_t2p_l325_70cef00322_0._value if not local_t2p_l325_70cef00322_0._state else local_t2p_l325_70cef00322_0.get()
    global _linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_3494_200671fe0a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_3494_200671fe0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_3494_200671fe0a = True
    try:
        value_4 = local_t2p_l325_70cef00322_0
        value_5 = "t2p: original DOM construction needs its own protocol: " + value_4
        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_dom_ts_nodeOwners_3384____e154489627(state):
    "Generated function: fn_t2p_rt_browser_dom_ts_nodeOwners_3384____e154489627"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value
