# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_abort_ts_AbortBinding_706_73b3de16dc(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f61626f72745f7473_s41626f727442696e64696e675f373036"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(0)

    @property
    def _slot_type_1303c06b0b(self):
        return self._cell(1)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(2)

    @property
    def _slot_capture_460ee6aa3a(self):
        return self._cell(3)

class Type_t2p_rt_browser_abort_ts_Signal_835____251e088370(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f61626f72745f7473_s5369676e616c5f383335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_index_1bc04b5291(self):
        return self._cell(0)

    @property
    def _slot_sources_878a52fc5f(self):
        return self._cell(1)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(2)

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(3)

    @property
    def _slot_aborted_a2d1c681df(self):
        return self._cell(4)

    @property
    def _slot_reason_8fcfccf675(self):
        return self._cell(5)

    @property
    def _slot_bindings_1f7378b5c1(self):
        return self._cell(6)

    @property
    def _slot_handler_3128389bb1(self):
        return self._cell(7)

    @property
    def _slot_wrapper_a622b10ddc(self):
        return self._cell(8)

class Type_t2p_rt_browser_abort_ts_Controller_1035__99c0f36544(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f61626f72745f7473_s436f6e74726f6c6c65725f31303335"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_signal_d041924c15(self):
        return self._cell(1)

class Type_t2p_rt_browser_abort_ts_JsBrowserAbort_1_d1c6604184(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f61626f72745f7473_s4a7342726f7773657241626f72745f31313131"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_controllers_9813899269(self):
        return self._cell(1)

    @property
    def _slot_signals_c1d2c1df9e(self):
        return self._cell(2)

_linked_fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033 = False
def fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033 = True
    try:
        local_t2p_l2_2f5406a576_2 = 0.0
        while True:
            value_4 = local_t2p_l2_2f5406a576_2
            value_5 = local_t2p_l0_f2d30b3280_0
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
                value_14 = local_t2p_l1_135d58562b_1
                value_15 = local_t2p_l0_f2d30b3280_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l2_2f5406a576_2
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
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_14, value_24, True)
                if value_25:
                    value_26 = local_t2p_l0_f2d30b3280_0
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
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
        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        value_37 = local_t2p_l0_f2d30b3280_0
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = 0.0
        if math.isnan(value_41):
            value_41 = 0
        elif math.isinf(value_41):
            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
        else:
            value_41 = int(value_41)
        value_42 = int(value_41) & ((1 << 64) - 1)
        if value_42 < 0 or value_42 >= len(value_40.cells):
            raise PortableFault(1, None)
        value_43 = value_40.cells[value_42]
        value_43 = value_43._value if not value_43._state else value_43.get()
        return value_43
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7 = False
def fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
        local_t2p_l4_683efe3e44_1 = local_t2p_l4_683efe3e44_1._value if not local_t2p_l4_683efe3e44_1._state else local_t2p_l4_683efe3e44_1.get()
    global _linked_fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7 = True
    try:
        local_t2p_l5_b0cb50bf84_2 = 0.0
        while True:
            value_4 = local_t2p_l5_b0cb50bf84_2
            value_5 = local_t2p_l3_4724bf89c3_0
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
                value_14 = local_t2p_l4_683efe3e44_1
                value_15 = local_t2p_l3_4724bf89c3_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l5_b0cb50bf84_2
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
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_14, value_24, True)
                if value_25:
                    value_26 = local_t2p_l3_4724bf89c3_0
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l5_b0cb50bf84_2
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
                value_34 = local_t2p_l5_b0cb50bf84_2
                value_35 = value_34 + 1.0
                local_t2p_l5_b0cb50bf84_2 = value_35
            except _Continue:
                continue
            except _Break:
                break
        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        value_37 = local_t2p_l3_4724bf89c3_0
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = 0.0
        if math.isnan(value_41):
            value_41 = 0
        elif math.isinf(value_41):
            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
        else:
            value_41 = int(value_41)
        value_42 = int(value_41) & ((1 << 64) - 1)
        if value_42 < 0 or value_42 >= len(value_40.cells):
            raise PortableFault(1, None)
        value_43 = value_40.cells[value_42]
        value_43 = value_43._value if not value_43._state else value_43.get()
        return value_43
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa = False
def fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa(state, local_t2p_l6_67104717c4_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
    global _linked_fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa = True
    try:
        value_2 = local_t2p_l6_67104717c4_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_6, "AbortSignal", True, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_8, True)
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_9, True)
        local_t2p_l7_cf2c831fd4_10 = value_10
        value_12 = local_t2p_l6_67104717c4_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
        value_15 = local_t2p_l7_cf2c831fd4_10
        value_16 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_14, value_15, True)
        local_t2p_l8_73d7c64049_16 = value_16
        value_18 = local_t2p_l6_67104717c4_0
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = len(value_21.cells)
        value_23 = int(value_22) & ((1 << 64) - 1)
        value_24 = float(value_23)
        value_25 = local_t2p_l6_67104717c4_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = len(value_28.cells)
        value_30 = int(value_29) & ((1 << 64) - 1)
        value_31 = float(value_30)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l9_48b1474cb7_33 = _Cell(value_33)
        value_35 = local_t2p_l9_48b1474cb7_33
        value_36 = value_35
        value_37 = local_t2p_l7_cf2c831fd4_10
        value_38 = local_t2p_l8_73d7c64049_16
        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_40 = _Vector([], 0)
        local_t2p_l10_bfb1783f2d_40 = _Cell(value_40)
        value_42 = local_t2p_l10_bfb1783f2d_40
        value_43 = value_42
        value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_46 = Type_t2p_rt_browser_abort_ts_Signal_835____251e088370(value_24, value_36, value_37, value_38, False, value_39, value_43, value_44, value_45)
        local_t2p_l11_3de17e38ad_46 = _Cell(value_46)
        value_48 = local_t2p_l11_3de17e38ad_46
        value_49 = value_48
        local_t2p_l12_ce5cecb714_49 = value_49
        value_51 = local_t2p_l7_cf2c831fd4_10
        value_52 = value_51.tag
        value_53 = value_52 == 7
        if value_53:
            value_54 = None
            try:
                value_56 = local_t2p_l7_cf2c831fd4_10
                if value_56.tag != 7:
                    raise PortableFault(1, None)
                value_57 = (value_56._payload[0] if type(value_56._payload) is tuple else value_56._payload[0].get())
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_55 = value_58
            except PortableFault as value_59:
                value_54 = value_59
                value_55 = None
            if value_54 is not None:
                raise value_54
            value_55._cell(10).value = True
        else:
            pass
        value_60 = local_t2p_l6_67104717c4_0
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = local_t2p_l12_ce5cecb714_49
        value_65 = value_63.capacity
        try:
            value_63.cells.append(_Cell(value_64))
            value_66 = len(value_63.cells)
            value_63.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
            if value_63.capacity != value_65:
                value_63.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_67 = local_t2p_l12_ce5cecb714_49
        return value_67
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e = False
def fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
    global _linked_fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e = True
    try:
        value_3 = local_t2p_l14_1e0578a88a_1
        value_4 = value_3.tag
        value_5 = value_4 == 0
        if value_5:
            value_7 = local_t2p_l13_7c5e0b83ce_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
            value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_11, "AbortError", "signal is aborted without reason", True)
            value_6 = value_12
        else:
            value_13 = local_t2p_l14_1e0578a88a_1
            value_6 = value_13
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319 = False
def fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
    global _linked_fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319 = True
    try:
        local_t2p_l17_abcbcd630c_2 = "Failed to execute 'any' on 'AbortSignal': "
        value_4 = local_t2p_l16_0ee134e0ea_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_8 == 0.0
        if value_9:
            value_10 = local_t2p_l17_abcbcd630c_2
            value_11 = value_10 + "1 argument required, but only 0 present."
            value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11, True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l16_0ee134e0ea_1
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
        value_18 = value_17.tag
        value_19 = value_18 != 7
        if value_19:
            value_20 = local_t2p_l17_abcbcd630c_2
            value_21 = value_20 + "The provided value cannot be converted to a sequence."
            value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_21, True)
            return value_22
        else:
            pass
        value_23 = local_t2p_l16_0ee134e0ea_1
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
        value_28 = local_t2p_l17_abcbcd630c_2
        value_29 = value_28 + "The object must have a callable @@iterator property."
        value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02(state, value_27, value_29, True)
        local_t2p_l18_8601e4b9fd_30 = value_30
        value_32 = _Vector([], 0)
        local_t2p_l19_4c1a73dcb3_32 = _Cell(value_32)
        value_34 = local_t2p_l19_4c1a73dcb3_32
        value_35 = value_34
        local_t2p_l20_414de710bd_35 = value_35
        value_37 = local_t2p_l18_8601e4b9fd_30
        value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_37, 0.0, True)
        local_t2p_l21_5df930dc86_38 = value_38
        while True:
            value_40 = local_t2p_l21_5df930dc86_38
            value_41 = value_40 >= 0.0
            value_42 = value_41
            if not value_42:
                break
            try:
                value_43 = local_t2p_l18_8601e4b9fd_30
                value_44 = local_t2p_l21_5df930dc86_38
                value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_43, value_44, True)
                local_t2p_l22_ac72df1520_45 = value_45
                local_t2p_l23_70c7383ef8_46 = False
                local_t2p_l24_80c640f929_47 = 0.0
                while True:
                    value_49 = local_t2p_l24_80c640f929_47
                    value_50 = local_t2p_l15_c11a0aeb31_0
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50._value if not value_50._state else value_50.get()
                    value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = len(value_53.cells)
                    value_55 = int(value_54) & ((1 << 64) - 1)
                    value_56 = float(value_55)
                    value_57 = value_49 < value_56
                    value_58 = value_57
                    if not value_58:
                        break
                    try:
                        value_59 = local_t2p_l22_ac72df1520_45
                        value_60 = local_t2p_l15_c11a0aeb31_0
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60._value if not value_60._state else value_60.get()
                        value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62._value if not value_62._state else value_62.get()
                        value_64 = local_t2p_l24_80c640f929_47
                        value_65 = value_64
                        if math.isnan(value_65):
                            value_65 = 0
                        elif math.isinf(value_65):
                            value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                        else:
                            value_65 = int(value_65)
                        value_66 = int(value_65) & ((1 << 64) - 1)
                        if value_66 < 0 or value_66 >= len(value_63.cells):
                            raise PortableFault(1, None)
                        value_67 = value_63.cells[value_66]
                        value_67 = value_67._value if not value_67._state else value_67.get()
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67._value if not value_67._state else value_67.get()
                        value_69 = (value_68._fields[2].get() if value_68._addressed & (1 << 2) else value_68._fields[2])
                        value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_59, value_69, True)
                        if value_70:
                            value_71 = local_t2p_l20_414de710bd_35
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71._value if not value_71._state else value_71.get()
                            value_73 = local_t2p_l15_c11a0aeb31_0
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73._value if not value_73._state else value_73.get()
                            value_75 = (value_74._fields[2].get() if value_74._addressed & (1 << 2) else value_74._fields[2])
                            if value_75 is None:
                                raise PortableFault(1, None)
                            value_76 = value_75._value if not value_75._state else value_75.get()
                            value_77 = local_t2p_l24_80c640f929_47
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
                            value_81 = value_72.capacity
                            try:
                                value_72.cells.append(_Cell(value_80))
                                value_82 = len(value_72.cells)
                                value_72.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                                if value_72.capacity != value_81:
                                    value_72.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                            local_t2p_l23_70c7383ef8_46 = True
                            raise _Break()
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_83 = local_t2p_l24_80c640f929_47
                        value_84 = value_83 + 1.0
                        local_t2p_l24_80c640f929_47 = value_84
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_85 = local_t2p_l23_70c7383ef8_46
                value_86 = not (value_85)
                if value_86:
                    value_87 = local_t2p_l18_8601e4b9fd_30
                    value_88 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_87, True)
                    value_89 = local_t2p_l17_abcbcd630c_2
                    value_90 = value_89 + "Failed to convert value to 'AbortSignal'."
                    value_91 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_90, True)
                    return value_91
                else:
                    pass
                value_92 = local_t2p_l18_8601e4b9fd_30
                value_93 = local_t2p_l21_5df930dc86_38
                value_94 = value_93 + 1.0
                value_95 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_92, value_94, True)
                local_t2p_l21_5df930dc86_38 = value_95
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
        value_96 = local_t2p_l15_c11a0aeb31_0
        value_97 = fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa(state, value_96, True)
        local_t2p_l25_e68f9c066f_97 = value_97
        value_99 = None
        try:
            value_101 = local_t2p_l25_e68f9c066f_97
            if value_101 is None:
                raise PortableFault(1, None)
            value_102 = value_101._value if not value_101._state else value_101.get()
            value_100 = value_102
        except PortableFault as value_103:
            value_99 = value_103
            value_100 = None
        value_104 = _Vector([], 0)
        local_t2p_l26_3953cfda15_104 = _Cell(value_104)
        value_106 = local_t2p_l26_3953cfda15_104
        value_107 = value_106
        if value_99 is not None:
            raise value_99
        value_100._cell(1).value = value_107
        local_t2p_l27_bbe1d21ecf_107 = 0.0
        while True:
            value_109 = local_t2p_l27_bbe1d21ecf_107
            value_110 = local_t2p_l20_414de710bd_35
            if value_110 is None:
                raise PortableFault(1, None)
            value_111 = value_110._value if not value_110._state else value_110.get()
            value_112 = len(value_111.cells)
            value_113 = int(value_112) & ((1 << 64) - 1)
            value_114 = float(value_113)
            value_115 = value_109 < value_114
            value_116 = value_115
            if not value_116:
                break
            try:
                value_117 = local_t2p_l20_414de710bd_35
                if value_117 is None:
                    raise PortableFault(1, None)
                value_118 = value_117._value if not value_117._state else value_117.get()
                value_119 = local_t2p_l27_bbe1d21ecf_107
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
                local_t2p_l28_fa5f01525c_122 = value_122
                value_124 = local_t2p_l28_fa5f01525c_122
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124._value if not value_124._state else value_124.get()
                value_126 = (value_125._fields[4].get() if value_125._addressed & (1 << 4) else value_125._fields[4])
                if value_126:
                    value_127 = None
                    try:
                        value_129 = local_t2p_l25_e68f9c066f_97
                        if value_129 is None:
                            raise PortableFault(1, None)
                        value_130 = value_129._value if not value_129._state else value_129.get()
                        value_128 = value_130
                    except PortableFault as value_131:
                        value_127 = value_131
                        value_128 = None
                    if value_127 is not None:
                        raise value_127
                    value_128._cell(4).value = True
                    value_132 = None
                    try:
                        value_134 = local_t2p_l25_e68f9c066f_97
                        if value_134 is None:
                            raise PortableFault(1, None)
                        value_135 = value_134._value if not value_134._state else value_134.get()
                        value_133 = value_135
                    except PortableFault as value_136:
                        value_132 = value_136
                        value_133 = None
                    value_137 = local_t2p_l28_fa5f01525c_122
                    if value_137 is None:
                        raise PortableFault(1, None)
                    value_138 = value_137._value if not value_137._state else value_137.get()
                    value_139 = (value_138._fields[5].get() if value_138._addressed & (1 << 5) else value_138._fields[5])
                    if value_132 is not None:
                        raise value_132
                    value_133._cell(5).value = value_139
                    value_140 = None
                    try:
                        value_142 = local_t2p_l25_e68f9c066f_97
                        if value_142 is None:
                            raise PortableFault(1, None)
                        value_143 = value_142._value if not value_142._state else value_142.get()
                        value_141 = value_143
                    except PortableFault as value_144:
                        value_140 = value_144
                        value_141 = None
                    value_145 = _Vector([], 0)
                    local_t2p_l29_4c5d1997b2_145 = _Cell(value_145)
                    value_147 = local_t2p_l29_4c5d1997b2_145
                    value_148 = value_147
                    if value_140 is not None:
                        raise value_140
                    value_141._cell(1).value = value_148
                    value_149 = local_t2p_l25_e68f9c066f_97
                    if value_149 is None:
                        raise PortableFault(1, None)
                    value_150 = value_149._value if not value_149._state else value_149.get()
                    value_151 = (value_150._fields[2].get() if value_150._addressed & (1 << 2) else value_150._fields[2])
                    return value_151
                else:
                    pass
                local_t2p_l30_f4b3324412_151 = 0.0
                while True:
                    value_153 = local_t2p_l30_f4b3324412_151
                    value_154 = local_t2p_l28_fa5f01525c_122
                    if value_154 is None:
                        raise PortableFault(1, None)
                    value_155 = value_154._value if not value_154._state else value_154.get()
                    value_156 = (value_155._fields[1].get() if value_155._addressed & (1 << 1) else value_155._fields[1])
                    if value_156 is None:
                        raise PortableFault(1, None)
                    value_157 = value_156._value if not value_156._state else value_156.get()
                    value_158 = len(value_157.cells)
                    value_159 = int(value_158) & ((1 << 64) - 1)
                    value_160 = float(value_159)
                    value_161 = value_153 < value_160
                    value_162 = value_161
                    if not value_162:
                        break
                    try:
                        value_163 = local_t2p_l28_fa5f01525c_122
                        if value_163 is None:
                            raise PortableFault(1, None)
                        value_164 = value_163._value if not value_163._state else value_163.get()
                        value_165 = (value_164._fields[1].get() if value_164._addressed & (1 << 1) else value_164._fields[1])
                        if value_165 is None:
                            raise PortableFault(1, None)
                        value_166 = value_165._value if not value_165._state else value_165.get()
                        value_167 = local_t2p_l30_f4b3324412_151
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
                        local_t2p_l31_c45a39a612_170 = value_170
                        local_t2p_l32_adacdc6612_171 = False
                        local_t2p_l33_2273933e52_172 = 0.0
                        while True:
                            value_174 = local_t2p_l33_2273933e52_172
                            value_175 = local_t2p_l25_e68f9c066f_97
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
                            value_182 = value_174 < value_181
                            value_183 = value_182
                            if not value_183:
                                break
                            try:
                                def value_184():
                                    nonlocal local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l21_5df930dc86_38, local_t2p_l27_bbe1d21ecf_107, local_t2p_l30_f4b3324412_151, local_t2p_l31_c45a39a612_170, local_t2p_l32_adacdc6612_171, local_t2p_l33_2273933e52_172
                                    value_185 = local_t2p_l25_e68f9c066f_97
                                    if value_185 is None:
                                        raise PortableFault(1, None)
                                    value_186 = value_185._value if not value_185._state else value_185.get()
                                    value_187 = (value_186._fields[1].get() if value_186._addressed & (1 << 1) else value_186._fields[1])
                                    if value_187 is None:
                                        raise PortableFault(1, None)
                                    value_188 = value_187._value if not value_187._state else value_187.get()
                                    value_189 = local_t2p_l33_2273933e52_172
                                    value_190 = value_189
                                    if math.isnan(value_190):
                                        value_190 = 0
                                    elif math.isinf(value_190):
                                        value_190 = ((1 << 64) - 1) if value_190 > 0 else 0
                                    else:
                                        value_190 = int(value_190)
                                    value_191 = int(value_190) & ((1 << 64) - 1)
                                    if value_191 < 0 or value_191 >= len(value_188.cells):
                                        raise PortableFault(1, None)
                                    value_192 = value_188.cells[value_191]
                                    value_192 = value_192._value if not value_192._state else value_192.get()
                                    value_193 = local_t2p_l31_c45a39a612_170
                                    value_194 = value_192 == value_193
                                    if value_194:
                                        local_t2p_l32_adacdc6612_171 = True
                                    else:
                                        pass
                                value_184()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_195():
                                    nonlocal local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l21_5df930dc86_38, local_t2p_l27_bbe1d21ecf_107, local_t2p_l30_f4b3324412_151, local_t2p_l31_c45a39a612_170, local_t2p_l32_adacdc6612_171, local_t2p_l33_2273933e52_172
                                    value_196 = local_t2p_l33_2273933e52_172
                                    value_197 = value_196 + 1.0
                                    local_t2p_l33_2273933e52_172 = value_197
                                value_195()
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_198 = local_t2p_l32_adacdc6612_171
                        value_199 = not (value_198)
                        if value_199:
                            value_200 = local_t2p_l25_e68f9c066f_97
                            if value_200 is None:
                                raise PortableFault(1, None)
                            value_201 = value_200._value if not value_200._state else value_200.get()
                            value_202 = (value_201._fields[1].get() if value_201._addressed & (1 << 1) else value_201._fields[1])
                            if value_202 is None:
                                raise PortableFault(1, None)
                            value_203 = value_202._value if not value_202._state else value_202.get()
                            value_204 = local_t2p_l31_c45a39a612_170
                            value_205 = value_203.capacity
                            try:
                                value_203.cells.append(_Cell(value_204))
                                value_206 = len(value_203.cells)
                                value_203.capacity = value_205 if value_206 <= value_205 else max(value_206, max(1, value_205 * 2))
                                if value_203.capacity != value_205:
                                    value_203.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_207 = local_t2p_l30_f4b3324412_151
                        value_208 = value_207 + 1.0
                        local_t2p_l30_f4b3324412_151 = value_208
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_209 = local_t2p_l27_bbe1d21ecf_107
                value_210 = value_209 + 1.0
                local_t2p_l27_bbe1d21ecf_107 = value_210
            except _Continue:
                continue
            except _Break:
                break
        value_211 = local_t2p_l25_e68f9c066f_97
        if value_211 is None:
            raise PortableFault(1, None)
        value_212 = value_211._value if not value_211._state else value_211.get()
        value_213 = (value_212._fields[2].get() if value_212._addressed & (1 << 2) else value_212._fields[2])
        return value_213
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9 = False
def fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
        local_t2p_l36_817f2a98e4_2 = local_t2p_l36_817f2a98e4_2._value if not local_t2p_l36_817f2a98e4_2._state else local_t2p_l36_817f2a98e4_2.get()
    global _linked_fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9, unit_6ae9d39a37b1, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9 = True
    try:
        value_4 = _Vector([], 0)
        local_t2p_l37_91a9f6584d_4 = _Cell(value_4)
        value_6 = local_t2p_l37_91a9f6584d_4
        value_7 = value_6
        local_t2p_l38_1ba6fabe56_7 = value_7
        value_9 = local_t2p_l35_b2aa569bbd_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
        local_t2p_l39_f5e4bdac94_11 = value_11
        while True:
            value_13 = local_t2p_l39_f5e4bdac94_11
            value_14 = local_t2p_l34_ff37ecc8ca_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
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
                value_23 = local_t2p_l34_ff37ecc8ca_0
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l39_f5e4bdac94_11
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
                local_t2p_l40_8779ef86a9_30 = value_30
                value_32 = local_t2p_l40_8779ef86a9_30
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                if value_34:
                    raise _Continue()
                else:
                    pass
                local_t2p_l41_2e65edf862_34 = 0.0
                while True:
                    value_36 = local_t2p_l41_2e65edf862_34
                    value_37 = local_t2p_l40_8779ef86a9_30
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = len(value_40.cells)
                    value_42 = int(value_41) & ((1 << 64) - 1)
                    value_43 = float(value_42)
                    value_44 = value_36 < value_43
                    value_45 = value_44
                    if not value_45:
                        break
                    try:
                        value_46 = local_t2p_l40_8779ef86a9_30
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46._value if not value_46._state else value_46.get()
                        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48._value if not value_48._state else value_48.get()
                        value_50 = local_t2p_l41_2e65edf862_34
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
                        value_54 = local_t2p_l35_b2aa569bbd_1
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54._value if not value_54._state else value_54.get()
                        value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                        value_57 = value_53 == value_56
                        if value_57:
                            value_58 = None
                            try:
                                value_60 = local_t2p_l40_8779ef86a9_30
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60._value if not value_60._state else value_60.get()
                                value_59 = value_61
                            except PortableFault as value_62:
                                value_58 = value_62
                                value_59 = None
                            if value_58 is not None:
                                raise value_58
                            value_59._cell(4).value = True
                            value_63 = None
                            try:
                                value_65 = local_t2p_l40_8779ef86a9_30
                                if value_65 is None:
                                    raise PortableFault(1, None)
                                value_66 = value_65._value if not value_65._state else value_65.get()
                                value_64 = value_66
                            except PortableFault as value_67:
                                value_63 = value_67
                                value_64 = None
                            value_68 = local_t2p_l36_817f2a98e4_2
                            if value_63 is not None:
                                raise value_63
                            value_64._cell(5).value = value_68
                            value_69 = None
                            try:
                                value_71 = local_t2p_l40_8779ef86a9_30
                                if value_71 is None:
                                    raise PortableFault(1, None)
                                value_72 = value_71._value if not value_71._state else value_71.get()
                                value_70 = value_72
                            except PortableFault as value_73:
                                value_69 = value_73
                                value_70 = None
                            value_74 = _Vector([], 0)
                            local_t2p_l42_cf6373f4d7_74 = _Cell(value_74)
                            value_76 = local_t2p_l42_cf6373f4d7_74
                            value_77 = value_76
                            if value_69 is not None:
                                raise value_69
                            value_70._cell(1).value = value_77
                            value_78 = local_t2p_l38_1ba6fabe56_7
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78._value if not value_78._state else value_78.get()
                            value_80 = local_t2p_l40_8779ef86a9_30
                            value_81 = value_79.capacity
                            try:
                                value_79.cells.append(_Cell(value_80))
                                value_82 = len(value_79.cells)
                                value_79.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                                if value_79.capacity != value_81:
                                    value_79.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                            raise _Break()
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_83 = local_t2p_l41_2e65edf862_34
                        value_84 = value_83 + 1.0
                        local_t2p_l41_2e65edf862_34 = value_84
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_85 = local_t2p_l39_f5e4bdac94_11
                value_86 = value_85 + 1.0
                local_t2p_l39_f5e4bdac94_11 = value_86
            except _Continue:
                continue
            except _Break:
                break
        value_87 = local_t2p_l34_ff37ecc8ca_0
        if value_87 is None:
            raise PortableFault(1, None)
        value_88 = value_87._value if not value_87._state else value_87.get()
        value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
        local_t2p_l43_afdf41e8b9_89 = value_89
        local_t2p_l44_98e87f3811_90 = 0.0
        while True:
            value_92 = local_t2p_l44_98e87f3811_90
            value_93 = local_t2p_l38_1ba6fabe56_7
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
                value_100 = local_t2p_l38_1ba6fabe56_7
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100._value if not value_100._state else value_100.get()
                value_102 = local_t2p_l44_98e87f3811_90
                value_103 = value_102
                if math.isnan(value_103):
                    value_103 = 0
                elif math.isinf(value_103):
                    value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                else:
                    value_103 = int(value_103)
                value_104 = int(value_103) & ((1 << 64) - 1)
                if value_104 < 0 or value_104 >= len(value_101.cells):
                    raise PortableFault(1, None)
                value_105 = value_101.cells[value_104]
                value_105 = value_105._value if not value_105._state else value_105.get()
                local_t2p_l45_43479e4ff3_105 = value_105
                local_t2p_l46_1d7e83e9bb_106 = 0.0
                while True:
                    value_108 = local_t2p_l46_1d7e83e9bb_106
                    value_109 = local_t2p_l45_43479e4ff3_105
                    if value_109 is None:
                        raise PortableFault(1, None)
                    value_110 = value_109._value if not value_109._state else value_109.get()
                    value_111 = (value_110._fields[6].get() if value_110._addressed & (1 << 6) else value_110._fields[6])
                    if value_111 is None:
                        raise PortableFault(1, None)
                    value_112 = value_111._value if not value_111._state else value_111.get()
                    value_113 = len(value_112.cells)
                    value_114 = int(value_113) & ((1 << 64) - 1)
                    value_115 = float(value_114)
                    value_116 = value_108 < value_115
                    value_117 = value_116
                    if not value_117:
                        break
                    try:
                        value_118 = local_t2p_l45_43479e4ff3_105
                        if value_118 is None:
                            raise PortableFault(1, None)
                        value_119 = value_118._value if not value_118._state else value_118.get()
                        value_120 = (value_119._fields[6].get() if value_119._addressed & (1 << 6) else value_119._fields[6])
                        if value_120 is None:
                            raise PortableFault(1, None)
                        value_121 = value_120._value if not value_120._state else value_120.get()
                        value_122 = local_t2p_l46_1d7e83e9bb_106
                        value_123 = value_122
                        if math.isnan(value_123):
                            value_123 = 0
                        elif math.isinf(value_123):
                            value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                        else:
                            value_123 = int(value_123)
                        value_124 = int(value_123) & ((1 << 64) - 1)
                        if value_124 < 0 or value_124 >= len(value_121.cells):
                            raise PortableFault(1, None)
                        value_125 = value_121.cells[value_124]
                        value_125 = value_125._value if not value_125._state else value_125.get()
                        local_t2p_l47_e24738c294_125 = value_125
                        value_127 = local_t2p_l47_e24738c294_125
                        if value_127 is None:
                            raise PortableFault(1, None)
                        value_128 = value_127._value if not value_127._state else value_127.get()
                        value_129 = (value_128._fields[0].get() if value_128._addressed & (1 << 0) else value_128._fields[0])
                        value_130 = local_t2p_l47_e24738c294_125
                        if value_130 is None:
                            raise PortableFault(1, None)
                        value_131 = value_130._value if not value_130._state else value_130.get()
                        value_132 = (value_131._fields[1].get() if value_131._addressed & (1 << 1) else value_131._fields[1])
                        value_133 = local_t2p_l47_e24738c294_125
                        if value_133 is None:
                            raise PortableFault(1, None)
                        value_134 = value_133._value if not value_133._state else value_133.get()
                        value_135 = (value_134._fields[2].get() if value_134._addressed & (1 << 2) else value_134._fields[2])
                        value_136 = local_t2p_l47_e24738c294_125
                        if value_136 is None:
                            raise PortableFault(1, None)
                        value_137 = value_136._value if not value_136._state else value_136.get()
                        value_138 = (value_137._fields[3].get() if value_137._addressed & (1 << 3) else value_137._fields[3])
                        value_139 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_129, value_132, value_135, value_138, True)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_140 = local_t2p_l46_1d7e83e9bb_106
                        value_141 = value_140 + 1.0
                        local_t2p_l46_1d7e83e9bb_106 = value_141
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_142 = None
                try:
                    value_144 = local_t2p_l45_43479e4ff3_105
                    if value_144 is None:
                        raise PortableFault(1, None)
                    value_145 = value_144._value if not value_144._state else value_144.get()
                    value_143 = value_145
                except PortableFault as value_146:
                    value_142 = value_146
                    value_143 = None
                value_147 = _Vector([], 0)
                local_t2p_l48_6e13c3f6c3_147 = _Cell(value_147)
                value_149 = local_t2p_l48_6e13c3f6c3_147
                value_150 = value_149
                if value_142 is not None:
                    raise value_142
                value_143._cell(6).value = value_150
                value_151 = local_t2p_l43_afdf41e8b9_89
                value_152 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_151, "Event", "abort", False, False, False, True, True)
                local_t2p_l49_dfa465f779_152 = value_152
                value_154 = local_t2p_l43_afdf41e8b9_89
                if value_154 is None:
                    raise PortableFault(1, None)
                value_155 = value_154._value if not value_154._state else value_154.get()
                value_156 = (value_155._fields[6].get() if value_155._addressed & (1 << 6) else value_155._fields[6])
                value_157 = local_t2p_l45_43479e4ff3_105
                value_158 = _Cell(value_157)
                value_159 = local_t2p_l49_dfa465f779_152
                value_160 = _Cell(value_159)
                def value_161(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a(state, capture0, capture1)
                    def clone():
                        value_162 = capture0._value if not capture0._state else capture0.get()
                        value_163 = _Cell(value_162)
                        value_164 = capture1._value if not capture1._state else capture1.get()
                        value_165 = _Cell(value_164)
                        return value_161(value_163, value_165)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a), (state, capture0, capture1,))
                value_166 = value_161(value_158, value_160)
                if value_156 is None:
                    raise PortableFault(1, None)
                value_167 = value_156.invoke(value_166)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_168 = local_t2p_l44_98e87f3811_90
                value_169 = value_168 + 1.0
                local_t2p_l44_98e87f3811_90 = value_169
            except _Continue:
                continue
            except _Break:
                break
        value_170 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_170
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4 = False
def fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4(state, local_t2p_l50_a93244f920_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4"
    if not _by_value:
        local_t2p_l50_a93244f920_0 = local_t2p_l50_a93244f920_0._value if not local_t2p_l50_a93244f920_0._state else local_t2p_l50_a93244f920_0.get()
    global _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4 = True
    try:
        value_2 = local_t2p_l50_a93244f920_0
        value_3 = _Vector([], 0)
        local_t2p_l51_495981ac44_3 = _Cell(value_3)
        value_5 = local_t2p_l51_495981ac44_3
        value_6 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l52_4223434bf1_7 = _Cell(value_7)
        value_9 = local_t2p_l52_4223434bf1_7
        value_10 = value_9
        value_11 = Type_t2p_rt_browser_abort_ts_JsBrowserAbort_1_d1c6604184(value_2, value_6, value_10)
        local_t2p_l53_5fc9cb59f5_11 = _Cell(value_11)
        value_13 = local_t2p_l53_5fc9cb59f5_11
        value_14 = value_13
        local_t2p_l54_0591951947_14 = value_14
        value_16 = local_t2p_l50_a93244f920_0
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
        local_t2p_l55_88de113ff7_18 = value_18
        value_20 = local_t2p_l55_88de113ff7_18
        value_21 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_20, "AbortController", False, True)
        local_t2p_l56_3eec12e389_21 = value_21
        value_23 = local_t2p_l55_88de113ff7_18
        value_24 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_23, "AbortController", True, True)
        local_t2p_l57_b6d032597d_24 = value_24
        value_26 = local_t2p_l55_88de113ff7_18
        value_27 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_26, "AbortSignal", True, True)
        local_t2p_l58_6c79e4146d_27 = value_27
        value_29 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, "AbortController", True)
        local_t2p_l59_1390630493_29 = value_29
        value_31 = local_t2p_l56_3eec12e389_21
        value_32 = value_31.tag
        value_33 = value_32 == 7
        if value_33:
            value_34 = None
            try:
                value_36 = local_t2p_l56_3eec12e389_21
                if value_36.tag != 7:
                    raise PortableFault(1, None)
                value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_35 = value_38
            except PortableFault as value_39:
                value_34 = value_39
                value_35 = None
            value_40 = "AbortController"
            def value_41():
                def invoke(argument0, argument1):
                    return fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_41()
                return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150), (state, ))
            value_42 = value_41()
            value_43 = value_42
            value_44 = local_t2p_l54_0591951947_14
            value_45 = _Cell(value_44)
            def value_46(capture0):
                def invoke(argument1, argument2):
                    return fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_c252ecac17(state, capture0, _Cell(argument1), _Cell(argument2))
                def clone():
                    value_47 = capture0._value if not capture0._state else capture0.get()
                    value_48 = _Cell(value_47)
                    return value_46(value_48)
                return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_c252ecac17, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_c252ecac17), (state, capture0,))
            value_49 = value_46(value_45)
            value_50 = value_49
            value_51 = local_t2p_l59_1390630493_29
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
            value_54 = value_53
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_40, value_43, value_50, value_54,))
            if value_34 is not None:
                raise value_34
            value_35._cell(6).value = _storage._store_f170232bf178d6(value_35._cell(6).value, value_55)
        else:
            pass
        value_56 = local_t2p_l57_b6d032597d_24
        value_57 = local_t2p_l54_0591951947_14
        value_58 = _Cell(value_57)
        def value_59(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_60 = capture0._value if not capture0._state else capture0.get()
                value_61 = _Cell(value_60)
                return value_59(value_61)
            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04), (state, capture0,))
        value_62 = value_59(value_58)
        value_63 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_56, "AbortController.prototype", "signal", "get", value_62, True)
        value_64 = local_t2p_l57_b6d032597d_24
        value_65 = local_t2p_l54_0591951947_14
        value_66 = _Cell(value_65)
        def value_67(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_68 = capture0._value if not capture0._state else capture0.get()
                value_69 = _Cell(value_68)
                return value_67(value_69)
            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320), (state, capture0,))
        value_70 = value_67(value_66)
        value_71 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_64, "AbortController.prototype", "abort", "value", value_70, True)
        value_72 = local_t2p_l55_88de113ff7_18
        value_73 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_72, "AbortSignal", False, True)
        value_74 = local_t2p_l54_0591951947_14
        value_75 = _Cell(value_74)
        def value_76(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_77 = capture0._value if not capture0._state else capture0.get()
                value_78 = _Cell(value_77)
                return value_76(value_78)
            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c), (state, capture0,))
        value_79 = value_76(value_75)
        value_80 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_73, "AbortSignal.constructor", "any", "value", value_79, True)
        value_81 = local_t2p_l55_88de113ff7_18
        value_82 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_81, "AbortSignal", False, True)
        value_83 = local_t2p_l54_0591951947_14
        value_84 = _Cell(value_83)
        def value_85(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_86 = capture0._value if not capture0._state else capture0.get()
                value_87 = _Cell(value_86)
                return value_85(value_87)
            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865), (state, capture0,))
        value_88 = value_85(value_84)
        value_89 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_82, "AbortSignal.constructor", "abort", "value", value_88, True)
        value_90 = local_t2p_l58_6c79e4146d_27
        value_91 = local_t2p_l54_0591951947_14
        value_92 = _Cell(value_91)
        def value_93(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_94 = capture0._value if not capture0._state else capture0.get()
                value_95 = _Cell(value_94)
                return value_93(value_95)
            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6), (state, capture0,))
        value_96 = value_93(value_92)
        value_97 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_90, "AbortSignal.prototype", "aborted", "get", value_96, True)
        value_98 = local_t2p_l58_6c79e4146d_27
        value_99 = local_t2p_l54_0591951947_14
        value_100 = _Cell(value_99)
        def value_101(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_102 = capture0._value if not capture0._state else capture0.get()
                value_103 = _Cell(value_102)
                return value_101(value_103)
            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf), (state, capture0,))
        value_104 = value_101(value_100)
        value_105 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_98, "AbortSignal.prototype", "reason", "get", value_104, True)
        value_106 = local_t2p_l58_6c79e4146d_27
        value_107 = local_t2p_l54_0591951947_14
        value_108 = _Cell(value_107)
        def value_109(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_110 = capture0._value if not capture0._state else capture0.get()
                value_111 = _Cell(value_110)
                return value_109(value_111)
            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab), (state, capture0,))
        value_112 = value_109(value_108)
        value_113 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_106, "AbortSignal.prototype", "throwIfAborted", "value", value_112, True)
        value_114 = local_t2p_l58_6c79e4146d_27
        value_115 = local_t2p_l54_0591951947_14
        value_116 = _Cell(value_115)
        def value_117(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_118 = capture0._value if not capture0._state else capture0.get()
                value_119 = _Cell(value_118)
                return value_117(value_119)
            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916), (state, capture0,))
        value_120 = value_117(value_116)
        value_121 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_114, "AbortSignal.prototype", "onabort", "get", value_120, True)
        value_122 = local_t2p_l58_6c79e4146d_27
        value_123 = local_t2p_l50_a93244f920_0
        value_124 = _Cell(value_123)
        value_125 = local_t2p_l54_0591951947_14
        value_126 = _Cell(value_125)
        def value_127(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_128 = capture0._value if not capture0._state else capture0.get()
                value_129 = _Cell(value_128)
                value_130 = capture1._value if not capture1._state else capture1.get()
                value_131 = _Cell(value_130)
                return value_127(value_129, value_131)
            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61), (state, capture0, capture1,))
        value_132 = value_127(value_124, value_126)
        value_133 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_122, "AbortSignal.prototype", "onabort", "set", value_132, True)
        value_134 = None
        try:
            value_136 = local_t2p_l50_a93244f920_0
            if value_136 is None:
                raise PortableFault(1, None)
            value_137 = value_136._value if not value_136._state else value_136.get()
            value_135 = value_137
        except PortableFault as value_138:
            value_134 = value_138
            value_135 = None
        value_139 = local_t2p_l54_0591951947_14
        value_140 = _Cell(value_139)
        def value_141(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_142 = capture0._value if not capture0._state else capture0.get()
                value_143 = _Cell(value_142)
                return value_141(value_143)
            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d), (state, capture0,))
        value_144 = value_141(value_140)
        if value_134 is not None:
            raise value_134
        value_135._cell(7).value = value_144
        value_145 = None
        try:
            value_147 = local_t2p_l50_a93244f920_0
            if value_147 is None:
                raise PortableFault(1, None)
            value_148 = value_147._value if not value_147._state else value_147.get()
            value_146 = value_148
        except PortableFault as value_149:
            value_145 = value_149
            value_146 = None
        value_150 = local_t2p_l54_0591951947_14
        value_151 = _Cell(value_150)
        def value_152(capture0):
            def invoke(argument1, argument2, argument3, argument4, argument5, argument6, argument7):
                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_153 = capture0._value if not capture0._state else capture0.get()
                value_154 = _Cell(value_153)
                return value_152(value_154)
            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7), (state, capture0,))
        value_155 = value_152(value_151)
        if value_145 is not None:
            raise value_145
        value_146._cell(8).value = value_155
        value_156 = local_t2p_l54_0591951947_14
        return value_156
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b = False
def fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b(state, local_t2p_l60_9f8a8b22eb_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b"
    if not _by_value:
        local_t2p_l60_9f8a8b22eb_0 = local_t2p_l60_9f8a8b22eb_0._value if not local_t2p_l60_9f8a8b22eb_0._state else local_t2p_l60_9f8a8b22eb_0.get()
    global _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b = True
    try:
        local_t2p_l61_2f58a2b6a6_1 = 0.0
        while True:
            value_3 = local_t2p_l61_2f58a2b6a6_1
            value_4 = local_t2p_l60_9f8a8b22eb_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = len(value_7.cells)
            value_9 = int(value_8) & ((1 << 64) - 1)
            value_10 = float(value_9)
            value_11 = value_3 < value_10
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l60_9f8a8b22eb_0
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15._value if not value_15._state else value_15.get()
                    value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17._value if not value_17._state else value_17.get()
                    value_19 = local_t2p_l61_2f58a2b6a6_1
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
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_14 = value_23
                except PortableFault as value_24:
                    value_13 = value_24
                    value_14 = None
                value_25 = _Vector([], 0)
                local_t2p_l62_b3013a9588_25 = _Cell(value_25)
                value_27 = local_t2p_l62_b3013a9588_25
                value_28 = value_27
                if value_13 is not None:
                    raise value_13
                value_14._cell(6).value = value_28
                value_29 = None
                try:
                    value_31 = local_t2p_l60_9f8a8b22eb_0
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = local_t2p_l61_2f58a2b6a6_1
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
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_30 = value_39
                except PortableFault as value_40:
                    value_29 = value_40
                    value_30 = None
                value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                if value_29 is not None:
                    raise value_29
                value_30._cell(7).value = value_41
                value_42 = None
                try:
                    value_44 = local_t2p_l60_9f8a8b22eb_0
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = local_t2p_l61_2f58a2b6a6_1
                    value_49 = value_48
                    if math.isnan(value_49):
                        value_49 = 0
                    elif math.isinf(value_49):
                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                    else:
                        value_49 = int(value_49)
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    if value_50 < 0 or value_50 >= len(value_47.cells):
                        raise PortableFault(1, None)
                    value_51 = value_47.cells[value_50]
                    value_51 = value_51._value if not value_51._state else value_51.get()
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_43 = value_52
                except PortableFault as value_53:
                    value_42 = value_53
                    value_43 = None
                value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                if value_42 is not None:
                    raise value_42
                value_43._cell(8).value = value_54
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_55 = local_t2p_l61_2f58a2b6a6_1
                value_56 = value_55 + 1.0
                local_t2p_l61_2f58a2b6a6_1 = value_56
            except _Continue:
                continue
            except _Break:
                break
        value_57 = None
        try:
            value_59 = local_t2p_l60_9f8a8b22eb_0
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_58 = value_60
        except PortableFault as value_61:
            value_57 = value_61
            value_58 = None
        value_62 = _Vector([], 0)
        local_t2p_l63_db453540ac_62 = _Cell(value_62)
        value_64 = local_t2p_l63_db453540ac_62
        value_65 = value_64
        if value_57 is not None:
            raise value_57
        value_58._cell(1).value = value_65
        value_66 = None
        try:
            value_68 = local_t2p_l60_9f8a8b22eb_0
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_67 = value_69
        except PortableFault as value_70:
            value_66 = value_70
            value_67 = None
        value_71 = _Vector([], 0)
        local_t2p_l64_adcd6ff785_71 = _Cell(value_71)
        value_73 = local_t2p_l64_adcd6ff785_71
        value_74 = value_73
        if value_66 is not None:
            raise value_66
        value_67._cell(2).value = value_74
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a = True
    try:
        value_3 = local_t2p_l65_f9c133897b_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
        value_6 = local_t2p_l66_5e235f308e_1
        value_7 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_5, value_6, True)
        value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'AbortController': Please use the 'new' operator, this DOM object constructor cannot be called as a function.", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_c252ecac17(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_c252ecac17"
    if not _by_value:
        local_t2p_l69_b7c6e616fa_0 = local_t2p_l69_b7c6e616fa_0._value if not local_t2p_l69_b7c6e616fa_0._state else local_t2p_l69_b7c6e616fa_0.get()
        local_t2p_l70_df915044d4_1 = local_t2p_l70_df915044d4_1._value if not local_t2p_l70_df915044d4_1._state else local_t2p_l70_df915044d4_1.get()
    try:
        value_4 = local_t2p_l69_b7c6e616fa_0
        value_5 = fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa(state, value_4, True)
        local_t2p_l72_8a8b358134_5 = value_5
        value_7 = local_t2p_l69_b7c6e616fa_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = local_t2p_l70_df915044d4_1
        value_12 = local_t2p_l72_8a8b358134_5
        value_13 = Type_t2p_rt_browser_abort_ts_Controller_1035__99c0f36544(value_11, value_12)
        local_t2p_l73_0c46b7f83c_13 = _Cell(value_13)
        value_15 = local_t2p_l73_0c46b7f83c_13
        value_16 = value_15
        value_17 = value_10.capacity
        try:
            value_10.cells.append(_Cell(value_16))
            value_18 = len(value_10.cells)
            value_10.capacity = value_17 if value_18 <= value_17 else max(value_18, max(1, value_17 * 2))
            if value_10.capacity != value_17:
                value_10.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_19 = local_t2p_l70_df915044d4_1
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
        local_t2p_l75_8904cfc5f1_1 = local_t2p_l75_8904cfc5f1_1._value if not local_t2p_l75_8904cfc5f1_1._state else local_t2p_l75_8904cfc5f1_1.get()
    try:
        value_4 = local_t2p_l74_dfd2936577_0
        value_5 = local_t2p_l75_8904cfc5f1_1
        value_6 = fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7(state, value_4, value_5, True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320"
    if not _by_value:
        local_t2p_l77_93acd82ba8_0 = local_t2p_l77_93acd82ba8_0._value if not local_t2p_l77_93acd82ba8_0._state else local_t2p_l77_93acd82ba8_0.get()
        local_t2p_l78_74f2c69a00_1 = local_t2p_l78_74f2c69a00_1._value if not local_t2p_l78_74f2c69a00_1._state else local_t2p_l78_74f2c69a00_1.get()
        local_t2p_l79_e582939d8a_2 = local_t2p_l79_e582939d8a_2._value if not local_t2p_l79_e582939d8a_2._state else local_t2p_l79_e582939d8a_2.get()
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320 = True
    try:
        value_4 = local_t2p_l77_93acd82ba8_0
        value_5 = local_t2p_l78_74f2c69a00_1
        value_6 = fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7(state, value_4, value_5, True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        local_t2p_l80_57d75c6e32_8 = value_8
        value_10 = local_t2p_l80_57d75c6e32_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
        if value_12:
            value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_13
        else:
            pass
        value_14 = local_t2p_l77_93acd82ba8_0
        value_15 = local_t2p_l80_57d75c6e32_8
        value_16 = local_t2p_l77_93acd82ba8_0
        value_17 = local_t2p_l79_e582939d8a_2
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e(state, value_16, value_18, True)
        value_20 = fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9(state, value_14, value_15, value_19, True)
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1, local_t2p_l83_8862fa430a_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c"
    if not _by_value:
        local_t2p_l81_ac80d6242e_0 = local_t2p_l81_ac80d6242e_0._value if not local_t2p_l81_ac80d6242e_0._state else local_t2p_l81_ac80d6242e_0.get()
        local_t2p_l83_8862fa430a_2 = local_t2p_l83_8862fa430a_2._value if not local_t2p_l83_8862fa430a_2._state else local_t2p_l83_8862fa430a_2.get()
    try:
        value_4 = local_t2p_l81_ac80d6242e_0
        value_5 = local_t2p_l83_8862fa430a_2
        value_6 = fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319(state, value_4, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865"
    if not _by_value:
        local_t2p_l84_b80febd6a6_0 = local_t2p_l84_b80febd6a6_0._value if not local_t2p_l84_b80febd6a6_0._state else local_t2p_l84_b80febd6a6_0.get()
        local_t2p_l86_e42fdd540d_2 = local_t2p_l86_e42fdd540d_2._value if not local_t2p_l86_e42fdd540d_2._state else local_t2p_l86_e42fdd540d_2.get()
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865 = True
    try:
        value_4 = local_t2p_l84_b80febd6a6_0
        value_5 = fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa(state, value_4, True)
        local_t2p_l87_b8501ed3b0_5 = value_5
        value_7 = None
        try:
            value_9 = local_t2p_l87_b8501ed3b0_5
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        if value_7 is not None:
            raise value_7
        value_8._cell(4).value = True
        value_12 = None
        try:
            value_14 = local_t2p_l87_b8501ed3b0_5
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_13 = value_15
        except PortableFault as value_16:
            value_12 = value_16
            value_13 = None
        value_17 = local_t2p_l84_b80febd6a6_0
        value_18 = local_t2p_l86_e42fdd540d_2
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e(state, value_17, value_19, True)
        if value_12 is not None:
            raise value_12
        value_13._cell(5).value = value_20
        value_21 = local_t2p_l87_b8501ed3b0_5
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6"
    if not _by_value:
        local_t2p_l88_53a4f681e3_0 = local_t2p_l88_53a4f681e3_0._value if not local_t2p_l88_53a4f681e3_0._state else local_t2p_l88_53a4f681e3_0.get()
        local_t2p_l89_8ab40717a2_1 = local_t2p_l89_8ab40717a2_1._value if not local_t2p_l89_8ab40717a2_1._state else local_t2p_l89_8ab40717a2_1.get()
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6 = True
    try:
        value_4 = local_t2p_l88_53a4f681e3_0
        value_5 = local_t2p_l89_8ab40717a2_1
        value_6 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_4, value_5, True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf(state, local_t2p_l91_73f9084c56_0, local_t2p_l92_887e886a3b_1, local_t2p_l93_bae8f70828_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf"
    if not _by_value:
        local_t2p_l91_73f9084c56_0 = local_t2p_l91_73f9084c56_0._value if not local_t2p_l91_73f9084c56_0._state else local_t2p_l91_73f9084c56_0.get()
        local_t2p_l92_887e886a3b_1 = local_t2p_l92_887e886a3b_1._value if not local_t2p_l92_887e886a3b_1._state else local_t2p_l92_887e886a3b_1.get()
    try:
        value_4 = local_t2p_l91_73f9084c56_0
        value_5 = local_t2p_l92_887e886a3b_1
        value_6 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_4, value_5, True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab"
    if not _by_value:
        local_t2p_l94_457d2acd90_0 = local_t2p_l94_457d2acd90_0._value if not local_t2p_l94_457d2acd90_0._state else local_t2p_l94_457d2acd90_0.get()
        local_t2p_l95_83189293b8_1 = local_t2p_l95_83189293b8_1._value if not local_t2p_l95_83189293b8_1._state else local_t2p_l95_83189293b8_1.get()
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab = True
    try:
        value_4 = local_t2p_l94_457d2acd90_0
        value_5 = local_t2p_l95_83189293b8_1
        value_6 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_4, value_5, True)
        local_t2p_l97_710aa6b62f_6 = value_6
        value_8 = local_t2p_l97_710aa6b62f_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
        if value_10:
            value_11 = local_t2p_l97_710aa6b62f_6
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
            raise _Thrown("_exception_e18b50ad06c684", value_13, True)
        else:
            pass
        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_14)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916"
    if not _by_value:
        local_t2p_l98_fb80d8a83a_0 = local_t2p_l98_fb80d8a83a_0._value if not local_t2p_l98_fb80d8a83a_0._state else local_t2p_l98_fb80d8a83a_0.get()
        local_t2p_l99_92f082e013_1 = local_t2p_l99_92f082e013_1._value if not local_t2p_l99_92f082e013_1._state else local_t2p_l99_92f082e013_1.get()
    try:
        value_4 = local_t2p_l98_fb80d8a83a_0
        value_5 = local_t2p_l99_92f082e013_1
        value_6 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_4, value_5, True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[7].get() if value_7._addressed & (1 << 7) else value_7._fields[7])
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, local_t2p_l105_94afa48e74_4, local_t2p_l106_ce297db04e_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
        local_t2p_l102_cfdbf1cea5_1 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
        local_t2p_l106_ce297db04e_5 = local_t2p_l106_ce297db04e_5._value if not local_t2p_l106_ce297db04e_5._state else local_t2p_l106_ce297db04e_5.get()
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38, unit_6ae9d39a37b1, unit_b33da46ed721, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38 = True
    try:
        value_7 = local_t2p_l102_cfdbf1cea5_1
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[7].get() if value_8._addressed & (1 << 7) else value_8._fields[7])
        value_10 = local_t2p_l102_cfdbf1cea5_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
        value_13 = local_t2p_l106_ce297db04e_5
        value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_9, value_12, value_13, True)
        local_t2p_l107_4e12ac27c8_14 = value_14
        value_16 = local_t2p_l107_4e12ac27c8_14
        value_17 = value_16.tag
        value_18 = value_17 == 2
        value_19 = value_18
        if value_18:
            value_20 = local_t2p_l107_4e12ac27c8_14
            if value_20.tag != 2:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            value_22 = not (value_21)
            value_19 = value_22
        if value_19:
            value_23 = local_t2p_l101_11840e347f_0
            value_24 = local_t2p_l106_ce297db04e_5
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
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
            value_28 = value_25.cells[value_27]
            value_28 = value_28._value if not value_28._state else value_28.get()
            value_29 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_23, value_28, True)
            value_30 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_29, True)
        else:
            pass
        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, local_t2p_l111_90fcc95819_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61"
    if not _by_value:
        local_t2p_l108_d9cd7b3475_0 = local_t2p_l108_d9cd7b3475_0._value if not local_t2p_l108_d9cd7b3475_0._state else local_t2p_l108_d9cd7b3475_0.get()
        local_t2p_l109_9cb708f1bd_1 = local_t2p_l109_9cb708f1bd_1._value if not local_t2p_l109_9cb708f1bd_1._state else local_t2p_l109_9cb708f1bd_1.get()
        local_t2p_l110_ea352cdc7a_2 = local_t2p_l110_ea352cdc7a_2._value if not local_t2p_l110_ea352cdc7a_2._state else local_t2p_l110_ea352cdc7a_2.get()
        local_t2p_l111_90fcc95819_3 = local_t2p_l111_90fcc95819_3._value if not local_t2p_l111_90fcc95819_3._state else local_t2p_l111_90fcc95819_3.get()
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a, unit_b33da46ed721, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61 = True
    try:
        value_5 = local_t2p_l109_9cb708f1bd_1
        value_6 = local_t2p_l110_ea352cdc7a_2
        value_7 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_5, value_6, True)
        local_t2p_l112_d2555c70f0_7 = value_7
        value_9 = local_t2p_l111_90fcc95819_3
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 0.0, True)
        local_t2p_l113_2af19f2002_10 = value_10
        value_12 = local_t2p_l113_2af19f2002_10
        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_12, True)
        value_14 = not (value_13)
        if value_14:
            value_15 = None
            try:
                value_17 = local_t2p_l112_d2555c70f0_7
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_16 = value_18
            except PortableFault as value_19:
                value_15 = value_19
                value_16 = None
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            if value_15 is not None:
                raise value_15
            value_16._cell(7).value = value_20
            value_21 = local_t2p_l112_d2555c70f0_7
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[8].get() if value_22._addressed & (1 << 8) else value_22._fields[8])
            value_24 = value_23.tag
            value_25 = value_24 != 0
            if value_25:
                value_26 = local_t2p_l112_d2555c70f0_7
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
                value_29 = local_t2p_l112_d2555c70f0_7
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[8].get() if value_30._addressed & (1 << 8) else value_30._fields[8])
                value_32 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_28, "abort", value_31, False, True)
            else:
                pass
            value_33 = None
            try:
                value_35 = local_t2p_l112_d2555c70f0_7
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_34 = value_36
            except PortableFault as value_37:
                value_33 = value_37
                value_34 = None
            value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            if value_33 is not None:
                raise value_33
            value_34._cell(8).value = value_38
            value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_39
        else:
            pass
        value_40 = None
        try:
            value_42 = local_t2p_l112_d2555c70f0_7
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_41 = value_43
        except PortableFault as value_44:
            value_40 = value_44
            value_41 = None
        value_45 = local_t2p_l113_2af19f2002_10
        if value_40 is not None:
            raise value_40
        value_41._cell(7).value = value_45
        value_46 = local_t2p_l112_d2555c70f0_7
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[8].get() if value_47._addressed & (1 << 8) else value_47._fields[8])
        value_49 = value_48.tag
        value_50 = value_49 == 0
        if value_50:
            value_51 = None
            try:
                value_53 = local_t2p_l112_d2555c70f0_7
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_52 = value_54
            except PortableFault as value_55:
                value_51 = value_55
                value_52 = None
            value_56 = local_t2p_l108_d9cd7b3475_0
            value_57 = _Cell(value_56)
            value_58 = local_t2p_l112_d2555c70f0_7
            value_59 = _Cell(value_58)
            def value_60(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_61 = capture0._value if not capture0._state else capture0.get()
                    value_62 = _Cell(value_61)
                    value_63 = capture1._value if not capture1._state else capture1.get()
                    value_64 = _Cell(value_63)
                    return value_60(value_62, value_64)
                return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38), (state, capture0, capture1,))
            value_65 = value_60(value_57, value_59)
            value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "function () { [native code] }", False, True, value_65, True)
            if value_51 is not None:
                raise value_51
            value_52._cell(8).value = value_66
            value_67 = local_t2p_l112_d2555c70f0_7
            if value_67 is None:
                raise PortableFault(1, None)
            value_68 = value_67._value if not value_67._state else value_67.get()
            value_69 = (value_68._fields[3].get() if value_68._addressed & (1 << 3) else value_68._fields[3])
            value_70 = local_t2p_l112_d2555c70f0_7
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = (value_71._fields[8].get() if value_71._addressed & (1 << 8) else value_71._fields[8])
            value_73 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_69, "abort", value_72, False, False, False, True)
        else:
            pass
        value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_74
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d(state, local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d"
    if not _by_value:
        local_t2p_l114_c1b047f1d0_0 = local_t2p_l114_c1b047f1d0_0._value if not local_t2p_l114_c1b047f1d0_0._state else local_t2p_l114_c1b047f1d0_0.get()
        local_t2p_l115_7d3eede67d_1 = local_t2p_l115_7d3eede67d_1._value if not local_t2p_l115_7d3eede67d_1._state else local_t2p_l115_7d3eede67d_1.get()
        local_t2p_l116_1b5eaeac14_2 = local_t2p_l116_1b5eaeac14_2._value if not local_t2p_l116_1b5eaeac14_2._state else local_t2p_l116_1b5eaeac14_2.get()
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d = True
    try:
        local_t2p_l117_eddef7ff3e_3 = 0.0
        while True:
            value_5 = local_t2p_l117_eddef7ff3e_3
            value_6 = local_t2p_l114_c1b047f1d0_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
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
                value_15 = local_t2p_l115_7d3eede67d_1
                value_16 = local_t2p_l114_c1b047f1d0_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l117_eddef7ff3e_3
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
                value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_15, value_25, True)
                if value_26:
                    value_27 = local_t2p_l114_c1b047f1d0_0
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = local_t2p_l117_eddef7ff3e_3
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
                    value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                    return value_36
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_37 = local_t2p_l117_eddef7ff3e_3
                value_38 = value_37 + 1.0
                local_t2p_l117_eddef7ff3e_3 = value_38
            except _Continue:
                continue
            except _Break:
                break
        value_39 = local_t2p_l116_1b5eaeac14_2
        value_40 = value_39 + "Failed to read the 'signal' property from 'AddEventListenerOptions': Failed to convert value to 'AbortSignal'."
        value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_40, True)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6, local_t2p_l125_dfc203f750_7, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7"
    if not _by_value:
        local_t2p_l118_0f6ac37989_0 = local_t2p_l118_0f6ac37989_0._value if not local_t2p_l118_0f6ac37989_0._state else local_t2p_l118_0f6ac37989_0.get()
        local_t2p_l119_ee62bc8e3f_1 = local_t2p_l119_ee62bc8e3f_1._value if not local_t2p_l119_ee62bc8e3f_1._state else local_t2p_l119_ee62bc8e3f_1.get()
        local_t2p_l120_83e9545801_2 = local_t2p_l120_83e9545801_2._value if not local_t2p_l120_83e9545801_2._state else local_t2p_l120_83e9545801_2.get()
        local_t2p_l121_e79894b9e9_3 = local_t2p_l121_e79894b9e9_3._value if not local_t2p_l121_e79894b9e9_3._state else local_t2p_l121_e79894b9e9_3.get()
        local_t2p_l122_6062ad4e09_4 = local_t2p_l122_6062ad4e09_4._value if not local_t2p_l122_6062ad4e09_4._state else local_t2p_l122_6062ad4e09_4.get()
        local_t2p_l123_b768544202_5 = local_t2p_l123_b768544202_5._value if not local_t2p_l123_b768544202_5._state else local_t2p_l123_b768544202_5.get()
        local_t2p_l124_90f030d837_6 = local_t2p_l124_90f030d837_6._value if not local_t2p_l124_90f030d837_6._state else local_t2p_l124_90f030d837_6.get()
        local_t2p_l125_dfc203f750_7 = local_t2p_l125_dfc203f750_7._value if not local_t2p_l125_dfc203f750_7._state else local_t2p_l125_dfc203f750_7.get()
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7 = True
    try:
        value_9 = local_t2p_l118_0f6ac37989_0
        value_10 = local_t2p_l119_ee62bc8e3f_1
        value_11 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_9, value_10, True)
        local_t2p_l126_a538c967b7_11 = value_11
        value_13 = local_t2p_l126_a538c967b7_11
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[4].get() if value_14._addressed & (1 << 4) else value_14._fields[4])
        value_16 = not (value_15)
        value_17 = value_16
        if value_16:
            value_18 = local_t2p_l120_83e9545801_2
            value_19 = local_t2p_l121_e79894b9e9_3
            value_20 = local_t2p_l122_6062ad4e09_4
            value_21 = local_t2p_l123_b768544202_5
            value_22 = local_t2p_l124_90f030d837_6
            value_23 = local_t2p_l125_dfc203f750_7
            value_24 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2(state, value_18, value_19, value_20, value_21, value_22, value_23, True)
            value_17 = value_24
        if value_17:
            value_25 = local_t2p_l126_a538c967b7_11
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[6].get() if value_26._addressed & (1 << 6) else value_26._fields[6])
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = local_t2p_l120_83e9545801_2
            value_30 = local_t2p_l121_e79894b9e9_3
            value_31 = local_t2p_l122_6062ad4e09_4
            value_32 = local_t2p_l123_b768544202_5
            value_33 = Type_t2p_rt_browser_abort_ts_AbortBinding_706_73b3de16dc(value_29, value_30, value_31, value_32)
            local_t2p_l127_ca7e0756c7_33 = _Cell(value_33)
            value_35 = local_t2p_l127_ca7e0756c7_33
            value_36 = value_35
            value_37 = value_28.capacity
            try:
                value_28.cells.append(_Cell(value_36))
                value_38 = len(value_28.cells)
                value_28.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                if value_28.capacity != value_37:
                    value_28.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value
