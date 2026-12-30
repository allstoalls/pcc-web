# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_ports_ts_Port_1072____0c5be5118c(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f706f7274735f7473_s506f72745f31303732"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(1)

    @property
    def _slot_index_1bc04b5291(self):
        return self._cell(2)

    @property
    def _slot_peer_2ffc1d0638(self):
        return self._cell(3)

    @property
    def _slot_closed_c3eefb58d7(self):
        return self._cell(4)

    @property
    def _slot_enabled_fb9cf75606(self):
        return self._cell(5)

    @property
    def _slot_handlers_f885d41a92(self):
        return self._cell(6)

    @property
    def _slot_wrappers_d42192f34f(self):
        return self._cell(7)

class Type_t2p_rt_browser_ports_ts_Channel_1247____0d49b55fb7(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f706f7274735f7473_s4368616e6e656c5f31323437"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_first_a7937b64b8(self):
        return self._cell(1)

    @property
    def _slot_second_16367aacb6(self):
        return self._cell(2)

class Type_t2p_rt_browser_ports_ts_Packet_1331____cdca034404(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f706f7274735f7473_s5061636b65745f31333331"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_port_f8d397a33f(self):
        return self._cell(0)

    @property
    def _slot_snapshot_16a0eeb079(self):
        return self._cell(1)

class Type_t2p_rt_browser_ports_ts_Message_1407____a9dd176f53(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f706f7274735f7473_s4d6573736167655f31343037"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_origin_181fdd46fc(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(2)

    @property
    def _slot_ports_87afb3f7f3(self):
        return self._cell(3)

class Type_t2p_rt_browser_ports_ts_JsBrowserPorts_1_0500b0cd48(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f706f7274735f7473_s4a7342726f77736572506f7274735f31383135"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_ports_87afb3f7f3(self):
        return self._cell(1)

    @property
    def _slot_channels_61ffa9c8c7(self):
        return self._cell(2)

    @property
    def _slot_messages_f5cccfb737(self):
        return self._cell(3)

    @property
    def _slot_queue_00b109cf11(self):
        return self._cell(4)

    @property
    def _slot_retired_5b720147b6(self):
        return self._cell(5)

    @property
    def _slot_running_c071cf5f5e(self):
        return self._cell(6)

_linked_fn_t2p_rt_browser_ports_ts_port_1989____50b907789e = False
def fn_t2p_rt_browser_ports_ts_port_1989____50b907789e(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_port_1989____50b907789e"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
    global _linked_fn_t2p_rt_browser_ports_ts_port_1989____50b907789e, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_ports_ts_port_1989____50b907789e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_ports_ts_port_1989____50b907789e = True
    try:
        local_t2p_l3_4724bf89c3_2 = 0.0
        while True:
            value_4 = local_t2p_l3_4724bf89c3_2
            value_5 = local_t2p_l1_135d58562b_0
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
                value_14 = local_t2p_l1_135d58562b_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l3_4724bf89c3_2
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
                value_24 = local_t2p_l2_2f5406a576_1
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_23, value_24, True)
                if value_25:
                    value_26 = local_t2p_l1_135d58562b_0
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l3_4724bf89c3_2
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
                value_34 = local_t2p_l3_4724bf89c3_2
                value_35 = value_34 + 1.0
                local_t2p_l3_4724bf89c3_2 = value_35
            except _Continue:
                continue
            except _Break:
                break
        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        value_37 = local_t2p_l1_135d58562b_0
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

_linked_fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661 = False
def fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    global _linked_fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661 = True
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
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_23, value_24, True)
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
        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        value_37 = local_t2p_l4_683efe3e44_0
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

_linked_fn_t2p_rt_browser_ports_ts_message_2451____99495fea09 = False
def fn_t2p_rt_browser_ports_ts_message_2451____99495fea09(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_message_2451____99495fea09"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
    global _linked_fn_t2p_rt_browser_ports_ts_message_2451____99495fea09, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_ports_ts_message_2451____99495fea09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_ports_ts_message_2451____99495fea09 = True
    try:
        value_3 = local_t2p_l8_73d7c64049_1
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_6 = local_t2p_l7_cf2c831fd4_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
            value_9 = local_t2p_l8_73d7c64049_1
            if value_9.tag != 7:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            value_11 = state.global_t2p_rt_browser_ports_ts_noMessages_1774__ce859e40cd
            value_11 = value_11._value if not value_11._state else value_11.get()
            if not isinstance(value_8, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_8.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
            value_12 = value_8.entries.get(id(value_10))
            if value_12 is None:
                value_13 = value_11
            else:
                value_13 = value_12[1]
            value_14 = value_13
            local_t2p_l9_48b1474cb7_14 = value_14
            value_16 = local_t2p_l9_48b1474cb7_14
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_20 != 0.0
            if value_21:
                value_22 = local_t2p_l9_48b1474cb7_14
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
                return value_26
            else:
                pass
        else:
            pass
        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        value_28 = state.global_t2p_rt_browser_ports_ts_noMessages_1774__ce859e40cd
        value_28 = value_28._value if not value_28._state else value_28.get()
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
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_open_2716____07880016e8 = False
def fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, local_t2p_l10_bfb1783f2d_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_open_2716____07880016e8"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
    global _linked_fn_t2p_rt_browser_ports_ts_open_2716____07880016e8, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_ports_ts_open_2716____07880016e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_ports_ts_open_2716____07880016e8 = True
    try:
        value_2 = local_t2p_l10_bfb1783f2d_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
        if value_4:
            value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser port owner is retired", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b = False
def fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b(state, local_t2p_l11_3de17e38ad_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
    global _linked_fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b = True
    try:
        value_2 = local_t2p_l11_3de17e38ad_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_6, "MessagePort", True, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(13, ())
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_8, True)
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_9, True)
        local_t2p_l12_ce5cecb714_10 = value_10
        value_12 = local_t2p_l12_ce5cecb714_10
        value_13 = value_12.tag
        value_14 = value_13 == 7
        if value_14:
            value_15 = None
            try:
                value_17 = local_t2p_l12_ce5cecb714_10
                if value_17.tag != 7:
                    raise PortableFault(1, None)
                value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_16 = value_19
            except PortableFault as value_20:
                value_15 = value_20
                value_16 = None
            if value_15 is not None:
                raise value_15
            value_16._cell(10).value = True
        else:
            pass
        value_21 = local_t2p_l12_ce5cecb714_10
        value_22 = local_t2p_l11_3de17e38ad_0
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
        value_25 = local_t2p_l12_ce5cecb714_10
        value_26 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_24, value_25, True)
        value_27 = local_t2p_l11_3de17e38ad_0
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = len(value_30.cells)
        value_32 = int(value_31) & ((1 << 64) - 1)
        value_33 = float(value_32)
        value_34 = -(1.0)
        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_36 = _Cell(value_35)
        value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_36, value_38], 2)
        local_t2p_l13_7c5e0b83ce_39 = _Cell(value_39)
        value_41 = local_t2p_l13_7c5e0b83ce_39
        value_42 = value_41
        value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_44 = _Cell(value_43)
        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_44, value_46], 2)
        local_t2p_l14_1e0578a88a_47 = _Cell(value_47)
        value_49 = local_t2p_l14_1e0578a88a_47
        value_50 = value_49
        value_51 = Type_t2p_rt_browser_ports_ts_Port_1072____0c5be5118c(value_21, value_26, value_33, value_34, False, False, value_42, value_50)
        local_t2p_l15_c11a0aeb31_51 = _Cell(value_51)
        value_53 = local_t2p_l15_c11a0aeb31_51
        value_54 = value_53
        local_t2p_l16_0ee134e0ea_54 = value_54
        value_56 = local_t2p_l11_3de17e38ad_0
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
        if value_58 is None:
            raise PortableFault(1, None)
        value_59 = value_58._value if not value_58._state else value_58.get()
        value_60 = local_t2p_l16_0ee134e0ea_54
        value_61 = value_59.capacity
        try:
            value_59.cells.append(_Cell(value_60))
            value_62 = len(value_59.cells)
            value_59.capacity = value_61 if value_62 <= value_61 else max(value_62, max(1, value_61 * 2))
            if value_59.capacity != value_61:
                value_59.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_63 = local_t2p_l16_0ee134e0ea_54
        return value_63
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965 = False
def fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965(state, local_t2p_l17_abcbcd630c_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
    global _linked_fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965, unit_8e554d95005e
    if not _linked_fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        _linked_fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965 = True
    try:
        value_2 = local_t2p_l17_abcbcd630c_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
        value_5 = not (value_4)
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l17_abcbcd630c_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
            value_10 = not (value_9)
            value_6 = value_10
        if value_6:
            value_11 = None
            try:
                value_13 = local_t2p_l17_abcbcd630c_0
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_12 = value_14
            except PortableFault as value_15:
                value_11 = value_15
                value_12 = None
            if value_11 is not None:
                raise value_11
            value_12._cell(5).value = True
            value_16 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeSignal_685___1f41927476(state)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_ports_ts_close_3373____08d11ea9a6(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_close_3373____08d11ea9a6"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
        local_t2p_l19_4c1a73dcb3_1 = local_t2p_l19_4c1a73dcb3_1._value if not local_t2p_l19_4c1a73dcb3_1._state else local_t2p_l19_4c1a73dcb3_1.get()
    try:
        value_3 = local_t2p_l19_4c1a73dcb3_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
        if value_5:
            return None
        else:
            pass
        value_6 = None
        try:
            value_8 = local_t2p_l19_4c1a73dcb3_1
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_7 = value_9
        except PortableFault as value_10:
            value_6 = value_10
            value_7 = None
        if value_6 is not None:
            raise value_6
        value_7._cell(4).value = True
        value_11 = None
        try:
            value_13 = local_t2p_l19_4c1a73dcb3_1
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_12 = value_14
        except PortableFault as value_15:
            value_11 = value_15
            value_12 = None
        if value_11 is not None:
            raise value_11
        value_12._cell(5).value = False
        value_16 = local_t2p_l19_4c1a73dcb3_1
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
        value_19 = value_18 >= 0.0
        if value_19:
            value_20 = None
            try:
                value_22 = local_t2p_l18_8601e4b9fd_0
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l19_4c1a73dcb3_1
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
                value_29 = value_28
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                if value_30 < 0 or value_30 >= len(value_25.cells):
                    raise PortableFault(1, None)
                value_31 = value_25.cells[value_30]
                value_31 = value_31._value if not value_31._state else value_31.get()
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_21 = value_32
            except PortableFault as value_33:
                value_20 = value_33
                value_21 = None
            value_34 = -(1.0)
            if value_20 is not None:
                raise value_20
            value_21._cell(3).value = value_34
        else:
            pass
        value_35 = None
        try:
            value_37 = local_t2p_l19_4c1a73dcb3_1
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_36 = value_38
        except PortableFault as value_39:
            value_35 = value_39
            value_36 = None
        value_40 = -(1.0)
        if value_35 is not None:
            raise value_35
        value_36._cell(3).value = value_40
        value_41 = _Vector([], 0)
        local_t2p_l20_414de710bd_41 = _Cell(value_41)
        value_43 = local_t2p_l20_414de710bd_41
        value_44 = value_43
        local_t2p_l21_5df930dc86_44 = value_44
        local_t2p_l22_ac72df1520_45 = 0.0
        while True:
            value_47 = local_t2p_l22_ac72df1520_45
            value_48 = local_t2p_l18_8601e4b9fd_0
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[4].get() if value_49._addressed & (1 << 4) else value_49._fields[4])
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = len(value_51.cells)
            value_53 = int(value_52) & ((1 << 64) - 1)
            value_54 = float(value_53)
            value_55 = value_47 < value_54
            value_56 = value_55
            if not value_56:
                break
            try:
                value_57 = local_t2p_l18_8601e4b9fd_0
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = (value_58._fields[4].get() if value_58._addressed & (1 << 4) else value_58._fields[4])
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = local_t2p_l22_ac72df1520_45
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
                value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                value_67 = local_t2p_l19_4c1a73dcb3_1
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = (value_68._fields[2].get() if value_68._addressed & (1 << 2) else value_68._fields[2])
                value_70 = value_66 != value_69
                if value_70:
                    value_71 = local_t2p_l21_5df930dc86_44
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71._value if not value_71._state else value_71.get()
                    value_73 = local_t2p_l18_8601e4b9fd_0
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73._value if not value_73._state else value_73.get()
                    value_75 = (value_74._fields[4].get() if value_74._addressed & (1 << 4) else value_74._fields[4])
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75._value if not value_75._state else value_75.get()
                    value_77 = local_t2p_l22_ac72df1520_45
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
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_83 = local_t2p_l22_ac72df1520_45
                value_84 = value_83 + 1.0
                local_t2p_l22_ac72df1520_45 = value_84
            except _Continue:
                continue
            except _Break:
                break
        value_85 = None
        try:
            value_87 = local_t2p_l18_8601e4b9fd_0
            if value_87 is None:
                raise PortableFault(1, None)
            value_88 = value_87._value if not value_87._state else value_87.get()
            value_86 = value_88
        except PortableFault as value_89:
            value_85 = value_89
            value_86 = None
        value_90 = local_t2p_l21_5df930dc86_44
        if value_85 is not None:
            raise value_85
        value_86._cell(4).value = value_90
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb = False
def fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
        local_t2p_l25_e68f9c066f_2 = local_t2p_l25_e68f9c066f_2._value if not local_t2p_l25_e68f9c066f_2._state else local_t2p_l25_e68f9c066f_2.get()
        local_t2p_l26_3953cfda15_3 = local_t2p_l26_3953cfda15_3._value if not local_t2p_l26_3953cfda15_3._state else local_t2p_l26_3953cfda15_3.get()
    global _linked_fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb, unit_b33da46ed721, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb = True
    try:
        value_5 = local_t2p_l25_e68f9c066f_2
        value_6 = value_5 == 0.0
        if value_6:
            value_7 = "message"
        else:
            value_7 = "messageerror"
        local_t2p_l27_bbe1d21ecf_7 = value_7
        value_9 = local_t2p_l26_3953cfda15_3
        value_10 = value_9.tag
        value_11 = value_10 != 7
        if value_11:
            value_12 = None
            try:
                value_14 = local_t2p_l24_80c640f929_1
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_13 = value_17
            except PortableFault as value_18:
                value_12 = value_18
                value_13 = None
            value_19 = local_t2p_l25_e68f9c066f_2
            value_20 = value_19
            if math.isnan(value_20):
                value_20 = 0
            elif math.isinf(value_20):
                value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
            else:
                value_20 = int(value_20)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            if value_12 is not None:
                raise value_12
            if value_21 < 0 or value_21 >= len(value_13.cells):
                raise PortableFault(1, None)
            value_13.cells[value_21].value = value_22
            value_23 = local_t2p_l24_80c640f929_1
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[7].get() if value_24._addressed & (1 << 7) else value_24._fields[7])
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = local_t2p_l25_e68f9c066f_2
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
            value_31 = value_30.tag
            value_32 = value_31 != 0
            if value_32:
                value_33 = local_t2p_l24_80c640f929_1
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                value_36 = local_t2p_l27_bbe1d21ecf_7
                value_37 = local_t2p_l24_80c640f929_1
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[7].get() if value_38._addressed & (1 << 7) else value_38._fields[7])
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = local_t2p_l25_e68f9c066f_2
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
                value_45 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_35, value_36, value_44, False, True)
            else:
                pass
            value_46 = None
            try:
                value_48 = local_t2p_l24_80c640f929_1
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = (value_49._fields[7].get() if value_49._addressed & (1 << 7) else value_49._fields[7])
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_47 = value_51
            except PortableFault as value_52:
                value_46 = value_52
                value_47 = None
            value_53 = local_t2p_l25_e68f9c066f_2
            value_54 = value_53
            if math.isnan(value_54):
                value_54 = 0
            elif math.isinf(value_54):
                value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
            else:
                value_54 = int(value_54)
            value_55 = int(value_54) & ((1 << 64) - 1)
            value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            if value_46 is not None:
                raise value_46
            if value_55 < 0 or value_55 >= len(value_47.cells):
                raise PortableFault(1, None)
            value_47.cells[value_55].value = value_56
            return None
        else:
            pass
        value_57 = None
        try:
            value_59 = local_t2p_l24_80c640f929_1
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_61 = (value_60._fields[6].get() if value_60._addressed & (1 << 6) else value_60._fields[6])
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_58 = value_62
        except PortableFault as value_63:
            value_57 = value_63
            value_58 = None
        value_64 = local_t2p_l25_e68f9c066f_2
        value_65 = value_64
        if math.isnan(value_65):
            value_65 = 0
        elif math.isinf(value_65):
            value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
        else:
            value_65 = int(value_65)
        value_66 = int(value_65) & ((1 << 64) - 1)
        value_67 = local_t2p_l26_3953cfda15_3
        if value_57 is not None:
            raise value_57
        if value_66 < 0 or value_66 >= len(value_58.cells):
            raise PortableFault(1, None)
        value_58.cells[value_66].value = value_67
        value_68 = local_t2p_l24_80c640f929_1
        if value_68 is None:
            raise PortableFault(1, None)
        value_69 = value_68._value if not value_68._state else value_68.get()
        value_70 = (value_69._fields[7].get() if value_69._addressed & (1 << 7) else value_69._fields[7])
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70._value if not value_70._state else value_70.get()
        value_72 = local_t2p_l25_e68f9c066f_2
        value_73 = value_72
        if math.isnan(value_73):
            value_73 = 0
        elif math.isinf(value_73):
            value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
        else:
            value_73 = int(value_73)
        value_74 = int(value_73) & ((1 << 64) - 1)
        if value_74 < 0 or value_74 >= len(value_71.cells):
            raise PortableFault(1, None)
        value_75 = value_71.cells[value_74]
        value_75 = value_75._value if not value_75._state else value_75.get()
        value_76 = value_75.tag
        value_77 = value_76 == 0
        if value_77:
            value_78 = local_t2p_l23_70c7383ef8_0
            value_79 = local_t2p_l24_80c640f929_1
            value_80 = local_t2p_l25_e68f9c066f_2
            value_81 = fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625(state, value_78, value_79, value_80, True)
            local_t2p_l28_fa5f01525c_81 = value_81
            value_83 = None
            try:
                value_85 = local_t2p_l24_80c640f929_1
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85._value if not value_85._state else value_85.get()
                value_87 = (value_86._fields[7].get() if value_86._addressed & (1 << 7) else value_86._fields[7])
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87._value if not value_87._state else value_87.get()
                value_84 = value_88
            except PortableFault as value_89:
                value_83 = value_89
                value_84 = None
            value_90 = local_t2p_l25_e68f9c066f_2
            value_91 = value_90
            if math.isnan(value_91):
                value_91 = 0
            elif math.isinf(value_91):
                value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
            else:
                value_91 = int(value_91)
            value_92 = int(value_91) & ((1 << 64) - 1)
            value_93 = local_t2p_l28_fa5f01525c_81
            if value_83 is not None:
                raise value_83
            if value_92 < 0 or value_92 >= len(value_84.cells):
                raise PortableFault(1, None)
            value_84.cells[value_92].value = value_93
            value_94 = local_t2p_l24_80c640f929_1
            if value_94 is None:
                raise PortableFault(1, None)
            value_95 = value_94._value if not value_94._state else value_94.get()
            value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
            value_97 = local_t2p_l27_bbe1d21ecf_7
            value_98 = local_t2p_l28_fa5f01525c_81
            value_99 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_96, value_97, value_98, False, False, False, True)
        else:
            pass
        value_100 = local_t2p_l25_e68f9c066f_2
        value_101 = value_100 == 0.0
        if value_101:
            value_102 = local_t2p_l24_80c640f929_1
            value_103 = fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965(state, value_102, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625 = False
def fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
        local_t2p_l30_f4b3324412_1 = local_t2p_l30_f4b3324412_1._value if not local_t2p_l30_f4b3324412_1._state else local_t2p_l30_f4b3324412_1.get()
        local_t2p_l31_c45a39a612_2 = local_t2p_l31_c45a39a612_2._value if not local_t2p_l31_c45a39a612_2._state else local_t2p_l31_c45a39a612_2.get()
    global _linked_fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625 = True
    try:
        value_4 = local_t2p_l29_4c5d1997b2_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l30_f4b3324412_1
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l31_c45a39a612_2
        value_9 = _Cell(value_8)
        def value_10(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _Cell(value_13)
                value_15 = capture2._value if not capture2._state else capture2.get()
                value_16 = _Cell(value_15)
                return value_10(value_12, value_14, value_16)
            return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d), (state, capture0, capture1, capture2,))
        value_17 = value_10(value_5, value_7, value_9)
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "function () { [native code] }", False, True, value_17, True)
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641 = False
def fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641(state, local_t2p_l32_adacdc6612_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
    global _linked_fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641 = True
    try:
        value_2 = local_t2p_l32_adacdc6612_0
        value_3 = _Vector([], 0)
        local_t2p_l33_2273933e52_3 = _Cell(value_3)
        value_5 = local_t2p_l33_2273933e52_3
        value_6 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l34_ff37ecc8ca_7 = _Cell(value_7)
        value_9 = local_t2p_l34_ff37ecc8ca_7
        value_10 = value_9
        value_11 = _WeakMap(state._heap)
        value_12 = _Vector([], 0)
        local_t2p_l35_b2aa569bbd_12 = _Cell(value_12)
        value_14 = local_t2p_l35_b2aa569bbd_12
        value_15 = value_14
        value_16 = Type_t2p_rt_browser_ports_ts_JsBrowserPorts_1_0500b0cd48(value_2, value_6, value_10, value_11, value_15, False, False)
        local_t2p_l36_817f2a98e4_16 = _Cell(value_16)
        value_18 = local_t2p_l36_817f2a98e4_16
        value_19 = value_18
        local_t2p_l37_91a9f6584d_19 = value_19
        value_21 = local_t2p_l32_adacdc6612_0
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
        local_t2p_l38_1ba6fabe56_23 = value_23
        value_25 = local_t2p_l38_1ba6fabe56_23
        value_26 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_25, "MessageChannel", False, True)
        local_t2p_l39_f5e4bdac94_26 = value_26
        value_28 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, "MessageChannel", True)
        local_t2p_l40_8779ef86a9_28 = value_28
        value_30 = local_t2p_l39_f5e4bdac94_26
        value_31 = value_30.tag
        value_32 = value_31 == 7
        if value_32:
            value_33 = None
            try:
                value_35 = local_t2p_l39_f5e4bdac94_26
                if value_35.tag != 7:
                    raise PortableFault(1, None)
                value_36 = (value_35._payload[0] if type(value_35._payload) is tuple else value_35._payload[0].get())
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_34 = value_37
            except PortableFault as value_38:
                value_33 = value_38
                value_34 = None
            value_39 = "MessageChannel"
            def value_40():
                def invoke(argument0, argument1):
                    return fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_40()
                return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285), (state, ))
            value_41 = value_40()
            value_42 = value_41
            value_43 = local_t2p_l37_91a9f6584d_19
            value_44 = _Cell(value_43)
            def value_45(capture0):
                def invoke(argument1, argument2):
                    return fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_44061823ff(state, capture0, _Cell(argument1), _Cell(argument2))
                def clone():
                    value_46 = capture0._value if not capture0._state else capture0.get()
                    value_47 = _Cell(value_46)
                    return value_45(value_47)
                return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_44061823ff, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_44061823ff), (state, capture0,))
            value_48 = value_45(value_44)
            value_49 = value_48
            value_50 = local_t2p_l40_8779ef86a9_28
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
            value_53 = value_52
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_39, value_42, value_49, value_53,))
            if value_33 is not None:
                raise value_33
            value_34._cell(6).value = _storage._store_f170232bf178d6(value_34._cell(6).value, value_54)
        else:
            pass
        value_55 = local_t2p_l38_1ba6fabe56_23
        value_56 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_55, "MessageChannel", True, True)
        local_t2p_l41_2e65edf862_56 = value_56
        value_58 = local_t2p_l38_1ba6fabe56_23
        value_59 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_58, "MessagePort", True, True)
        local_t2p_l42_cf6373f4d7_59 = value_59
        value_61 = local_t2p_l38_1ba6fabe56_23
        value_62 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_61, "MessagePort", False, True)
        local_t2p_l43_afdf41e8b9_62 = value_62
        value_64 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, "MessagePort", True)
        local_t2p_l44_98e87f3811_64 = value_64
        value_66 = local_t2p_l43_afdf41e8b9_62
        value_67 = value_66.tag
        value_68 = value_67 == 7
        if value_68:
            value_69 = None
            try:
                value_71 = local_t2p_l43_afdf41e8b9_62
                if value_71.tag != 7:
                    raise PortableFault(1, None)
                value_72 = (value_71._payload[0] if type(value_71._payload) is tuple else value_71._payload[0].get())
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_70 = value_73
            except PortableFault as value_74:
                value_69 = value_74
                value_70 = None
            value_75 = "MessagePort"
            def value_76():
                def invoke(argument0, argument1):
                    return fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_76()
                return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca), (state, ))
            value_77 = value_76()
            value_78 = value_77
            def value_79():
                def invoke(argument0, argument1):
                    return fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_79()
                return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d), (state, ))
            value_80 = value_79()
            value_81 = value_80
            value_82 = local_t2p_l44_98e87f3811_64
            if value_82 is None:
                raise PortableFault(1, None)
            value_83 = value_82._value if not value_82._state else value_82.get()
            value_84 = (value_83._fields[2].get() if value_83._addressed & (1 << 2) else value_83._fields[2])
            value_85 = value_84
            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_75, value_78, value_81, value_85,))
            if value_69 is not None:
                raise value_69
            value_70._cell(6).value = _storage._store_f170232bf178d6(value_70._cell(6).value, value_86)
        else:
            pass
        local_t2p_l45_43479e4ff3_86 = 0.0
        while True:
            value_88 = local_t2p_l45_43479e4ff3_86
            value_89 = value_88 < 2.0
            value_90 = value_89
            if not value_90:
                break
            try:
                value_91 = local_t2p_l45_43479e4ff3_86
                value_92 = value_91 == 0.0
                if value_92:
                    value_93 = "port1"
                else:
                    value_93 = "port2"
                local_t2p_l46_1d7e83e9bb_93 = value_93
                value_95 = local_t2p_l41_2e65edf862_56
                value_96 = local_t2p_l46_1d7e83e9bb_93
                value_97 = local_t2p_l37_91a9f6584d_19
                value_98 = _Cell(value_97)
                value_99 = local_t2p_l46_1d7e83e9bb_93
                value_100 = _Cell(value_99)
                def value_101(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_9cdce16a6c(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_102 = capture0._value if not capture0._state else capture0.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture1._value if not capture1._state else capture1.get()
                        value_105 = _Cell(value_104)
                        return value_101(value_103, value_105)
                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_9cdce16a6c, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_9cdce16a6c), (state, capture0, capture1,))
                value_106 = value_101(value_98, value_100)
                value_107 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_95, "MessageChannel.prototype", value_96, "get", value_106, True)
                value_108 = local_t2p_l45_43479e4ff3_86
                local_t2p_l47_e24738c294_108 = value_108
                value_110 = local_t2p_l45_43479e4ff3_86
                value_111 = value_110 == 0.0
                if value_111:
                    value_112 = "onmessage"
                else:
                    value_112 = "onmessageerror"
                local_t2p_l48_6e13c3f6c3_112 = value_112
                value_114 = local_t2p_l42_cf6373f4d7_59
                value_115 = local_t2p_l48_6e13c3f6c3_112
                value_116 = local_t2p_l37_91a9f6584d_19
                value_117 = _Cell(value_116)
                value_118 = local_t2p_l47_e24738c294_108
                value_119 = _Cell(value_118)
                def value_120(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_10655e392f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_121 = capture0._value if not capture0._state else capture0.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture1._value if not capture1._state else capture1.get()
                        value_124 = _Cell(value_123)
                        return value_120(value_122, value_124)
                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_10655e392f, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_10655e392f), (state, capture0, capture1,))
                value_125 = value_120(value_117, value_119)
                value_126 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_114, "MessagePort.prototype", value_115, "get", value_125, True)
                value_127 = local_t2p_l42_cf6373f4d7_59
                value_128 = local_t2p_l48_6e13c3f6c3_112
                value_129 = local_t2p_l37_91a9f6584d_19
                value_130 = _Cell(value_129)
                value_131 = local_t2p_l47_e24738c294_108
                value_132 = _Cell(value_131)
                def value_133(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_134 = capture0._value if not capture0._state else capture0.get()
                        value_135 = _Cell(value_134)
                        value_136 = capture1._value if not capture1._state else capture1.get()
                        value_137 = _Cell(value_136)
                        return value_133(value_135, value_137)
                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a), (state, capture0, capture1,))
                value_138 = value_133(value_130, value_132)
                value_139 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_127, "MessagePort.prototype", value_128, "set", value_138, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_140 = local_t2p_l45_43479e4ff3_86
                value_141 = value_140 + 1.0
                local_t2p_l45_43479e4ff3_86 = value_141
            except _Continue:
                continue
            except _Break:
                break
        value_142 = local_t2p_l42_cf6373f4d7_59
        value_143 = local_t2p_l37_91a9f6584d_19
        value_144 = _Cell(value_143)
        def value_145(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_146 = capture0._value if not capture0._state else capture0.get()
                value_147 = _Cell(value_146)
                return value_145(value_147)
            return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c), (state, capture0,))
        value_148 = value_145(value_144)
        value_149 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_142, "MessagePort.prototype", "start", "value", value_148, True)
        value_150 = local_t2p_l42_cf6373f4d7_59
        value_151 = local_t2p_l37_91a9f6584d_19
        value_152 = _Cell(value_151)
        def value_153(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_154 = capture0._value if not capture0._state else capture0.get()
                value_155 = _Cell(value_154)
                return value_153(value_155)
            return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8), (state, capture0,))
        value_156 = value_153(value_152)
        value_157 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_150, "MessagePort.prototype", "close", "value", value_156, True)
        value_158 = local_t2p_l42_cf6373f4d7_59
        value_159 = local_t2p_l37_91a9f6584d_19
        value_160 = _Cell(value_159)
        value_161 = local_t2p_l38_1ba6fabe56_23
        value_162 = _Cell(value_161)
        def value_163(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_164 = capture0._value if not capture0._state else capture0.get()
                value_165 = _Cell(value_164)
                value_166 = capture1._value if not capture1._state else capture1.get()
                value_167 = _Cell(value_166)
                return value_163(value_165, value_167)
            return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc), (state, capture0, capture1,))
        value_168 = value_163(value_160, value_162)
        value_169 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_158, "MessagePort.prototype", "postMessage", "value", value_168, True)
        value_170 = local_t2p_l38_1ba6fabe56_23
        value_171 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_170, "MessageEvent", True, True)
        local_t2p_l49_dfa465f779_171 = value_171
        value_173 = [_Cell(item) for item in ("data", "origin", "lastEventId", "source", "ports",)]
        value_174 = _Vector(value_173, 5)
        local_t2p_l50_a93244f920_174 = _Cell(value_174)
        value_176 = local_t2p_l50_a93244f920_174
        value_177 = value_176
        local_t2p_l51_495981ac44_177 = value_177
        local_t2p_l52_4223434bf1_178 = 0.0
        while True:
            value_180 = local_t2p_l52_4223434bf1_178
            value_181 = local_t2p_l51_495981ac44_177
            if value_181 is None:
                raise PortableFault(1, None)
            value_182 = value_181._value if not value_181._state else value_181.get()
            value_183 = len(value_182.cells)
            value_184 = int(value_183) & ((1 << 64) - 1)
            value_185 = float(value_184)
            value_186 = value_180 < value_185
            value_187 = value_186
            if not value_187:
                break
            try:
                value_188 = local_t2p_l51_495981ac44_177
                if value_188 is None:
                    raise PortableFault(1, None)
                value_189 = value_188._value if not value_188._state else value_188.get()
                value_190 = local_t2p_l52_4223434bf1_178
                value_191 = value_190
                if math.isnan(value_191):
                    value_191 = 0
                elif math.isinf(value_191):
                    value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                else:
                    value_191 = int(value_191)
                value_192 = int(value_191) & ((1 << 64) - 1)
                if value_192 < 0 or value_192 >= len(value_189.cells):
                    raise PortableFault(1, None)
                value_193 = value_189.cells[value_192]
                value_193 = value_193._value if not value_193._state else value_193.get()
                local_t2p_l53_5fc9cb59f5_193 = value_193
                value_195 = local_t2p_l49_dfa465f779_171
                value_196 = local_t2p_l53_5fc9cb59f5_193
                value_197 = local_t2p_l37_91a9f6584d_19
                value_198 = _Cell(value_197)
                value_199 = local_t2p_l53_5fc9cb59f5_193
                value_200 = _Cell(value_199)
                def value_201(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_202 = capture0._value if not capture0._state else capture0.get()
                        value_203 = _Cell(value_202)
                        value_204 = capture1._value if not capture1._state else capture1.get()
                        value_205 = _Cell(value_204)
                        return value_201(value_203, value_205)
                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423), (state, capture0, capture1,))
                value_206 = value_201(value_198, value_200)
                value_207 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_195, "MessageEvent.prototype", value_196, "get", value_206, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_208 = local_t2p_l52_4223434bf1_178
                value_209 = value_208 + 1.0
                local_t2p_l52_4223434bf1_178 = value_209
            except _Continue:
                continue
            except _Break:
                break
        value_210 = local_t2p_l37_91a9f6584d_19
        return value_210
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55 = False
def fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55"
    if not _by_value:
        local_t2p_l54_0591951947_0 = local_t2p_l54_0591951947_0._value if not local_t2p_l54_0591951947_0._state else local_t2p_l54_0591951947_0.get()
        local_t2p_l55_88de113ff7_1 = local_t2p_l55_88de113ff7_1._value if not local_t2p_l55_88de113ff7_1._state else local_t2p_l55_88de113ff7_1.get()
        local_t2p_l56_3eec12e389_2 = local_t2p_l56_3eec12e389_2._value if not local_t2p_l56_3eec12e389_2._state else local_t2p_l56_3eec12e389_2.get()
    global _linked_fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55, unit_51fda80c043a, unit_6ae9d39a37b1, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55 = True
    try:
        value_4 = local_t2p_l54_0591951947_0
        value_5 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_4, True)
        value_6 = local_t2p_l54_0591951947_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_8, "MessageEvent", "message", False, False, False, True, True)
        local_t2p_l57_b6d032597d_9 = value_9
        value_11 = _Vector([], 0)
        local_t2p_l58_6c79e4146d_11 = _Cell(value_11)
        value_13 = local_t2p_l58_6c79e4146d_11
        value_14 = value_13
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_14, True)
        local_t2p_l59_1390630493_15 = value_15
        value_17 = local_t2p_l59_1390630493_15
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca(state, value_17, True)
        value_19 = local_t2p_l57_b6d032597d_9
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
        value_22 = value_21.tag
        value_23 = value_22 == 7
        if value_23:
            value_24 = local_t2p_l54_0591951947_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
            value_27 = local_t2p_l57_b6d032597d_9
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[3].get() if value_28._addressed & (1 << 3) else value_28._fields[3])
            if value_29.tag != 7:
                raise PortableFault(1, None)
            value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
            value_31 = local_t2p_l57_b6d032597d_9
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
            value_34 = local_t2p_l55_88de113ff7_1
            value_35 = local_t2p_l59_1390630493_15
            value_36 = local_t2p_l56_3eec12e389_2
            value_37 = Type_t2p_rt_browser_ports_ts_Message_1407____a9dd176f53(value_36, value_33, value_34, value_35)
            local_t2p_l60_9f8a8b22eb_37 = _Cell(value_37)
            value_39 = local_t2p_l60_9f8a8b22eb_37
            value_40 = value_39
            value_41 = _Cell(value_40)
            value_42 = _Vector([value_41], 1)
            local_t2p_l61_2f58a2b6a6_42 = _Cell(value_42)
            value_44 = local_t2p_l61_2f58a2b6a6_42
            value_45 = value_44
            if not isinstance(value_26, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_26.check(state._heap, value_30, 1, "t2p: invalid weak-table handle")
            value_26.set_entry(value_30, value_45)
        else:
            pass
        value_46 = local_t2p_l57_b6d032597d_9
        return value_46
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_ports_ts_jsBrowserPortsRu_aeef11498f(state, local_t2p_l62_b3013a9588_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserPortsRu_aeef11498f"
    if not _by_value:
        local_t2p_l62_b3013a9588_0 = local_t2p_l62_b3013a9588_0._value if not local_t2p_l62_b3013a9588_0._state else local_t2p_l62_b3013a9588_0.get()
    try:
        value_2 = local_t2p_l62_b3013a9588_0
        value_3 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_2, True)
        value_4 = local_t2p_l62_b3013a9588_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
        if value_6:
            raise _Return(False)
        else:
            pass
        value_7 = None
        try:
            value_9 = local_t2p_l62_b3013a9588_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        if value_7 is not None:
            raise value_7
        value_8._cell(6).value = True
        local_t2p_l63_db453540ac_11 = _Cell(False)
        value_13 = None
        try:
            try:
                value_15 = local_t2p_l62_b3013a9588_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
                value_20 = local_t2p_l62_b3013a9588_0
                value_21 = _Cell(value_20)
                value_22 = local_t2p_l63_db453540ac_11
                value_23 = _Cell(value_22)
                def value_24(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17(state, capture0, capture1)
                    def clone():
                        value_25 = capture0._value if not capture0._state else capture0.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture1._value if not capture1._state else capture1.get()
                        value_28 = _Cell(value_27)
                        return value_24(value_26, value_28)
                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17), (state, capture0, capture1,))
                value_29 = value_24(value_21, value_23)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_30 = value_19.invoke(value_29)
            except _Thrown as value_14:
                raise
        except BaseException as value_14:
            value_13 = value_14
        if not isinstance(value_13, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_13):
                    value_31 = None
                    try:
                        value_33 = local_t2p_l62_b3013a9588_0
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33._value if not value_33._state else value_33.get()
                        value_32 = value_34
                    except PortableFault as value_35:
                        value_31 = value_35
                        value_32 = None
                    if value_31 is not None:
                        raise value_31
                    value_32._cell(6).value = False
            except BaseException as value_14:
                value_13 = value_14
        if value_13 is not None:
            raise value_13
        value_36 = local_t2p_l63_db453540ac_11._value if not local_t2p_l63_db453540ac_11._state else local_t2p_l63_db453540ac_11.get()
        raise _Return(value_36)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_ports_ts_jsBrowserPortsRe_13253882a4(state, local_t2p_l64_adcd6ff785_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserPortsRe_13253882a4"
    if not _by_value:
        local_t2p_l64_adcd6ff785_0 = local_t2p_l64_adcd6ff785_0._value if not local_t2p_l64_adcd6ff785_0._state else local_t2p_l64_adcd6ff785_0.get()
    try:
        value_2 = local_t2p_l64_adcd6ff785_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
        if value_4:
            return None
        else:
            pass
        local_t2p_l65_f9c133897b_4 = 0.0
        while True:
            value_6 = local_t2p_l65_f9c133897b_4
            value_7 = local_t2p_l64_adcd6ff785_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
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
                value_16 = local_t2p_l64_adcd6ff785_0
                value_17 = local_t2p_l64_adcd6ff785_0
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l65_f9c133897b_4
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
                value_25 = fn_t2p_rt_browser_ports_ts_close_3373____08d11ea9a6(state, value_16, value_24, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_26 = local_t2p_l65_f9c133897b_4
                value_27 = value_26 + 1.0
                local_t2p_l65_f9c133897b_4 = value_27
            except _Continue:
                continue
            except _Break:
                break
        value_28 = None
        try:
            value_30 = local_t2p_l64_adcd6ff785_0
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_29 = value_31
        except PortableFault as value_32:
            value_28 = value_32
            value_29 = None
        if value_28 is not None:
            raise value_28
        value_29._cell(5).value = True
        value_33 = None
        try:
            value_35 = local_t2p_l64_adcd6ff785_0
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_34 = value_36
        except PortableFault as value_37:
            value_33 = value_37
            value_34 = None
        value_38 = _Vector([], 0)
        local_t2p_l66_5e235f308e_38 = _Cell(value_38)
        value_40 = local_t2p_l66_5e235f308e_38
        value_41 = value_40
        if value_33 is not None:
            raise value_33
        value_34._cell(4).value = value_41
        value_42 = None
        try:
            value_44 = local_t2p_l64_adcd6ff785_0
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_43 = value_45
        except PortableFault as value_46:
            value_42 = value_46
            value_43 = None
        value_47 = _Vector([], 0)
        local_t2p_l67_c324e1f797_47 = _Cell(value_47)
        value_49 = local_t2p_l67_c324e1f797_47
        value_50 = value_49
        if value_42 is not None:
            raise value_42
        value_43._cell(2).value = value_50
        value_51 = None
        try:
            value_53 = local_t2p_l64_adcd6ff785_0
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_52 = value_54
        except PortableFault as value_55:
            value_51 = value_55
            value_52 = None
        value_56 = _WeakMap(state._heap)
        if value_51 is not None:
            raise value_51
        value_52._cell(3).value = value_56
        value_57 = None
        try:
            value_59 = local_t2p_l64_adcd6ff785_0
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_58 = value_60
        except PortableFault as value_61:
            value_57 = value_61
            value_58 = None
        value_62 = _Vector([], 0)
        local_t2p_l68_7c1e8a52bd_62 = _Cell(value_62)
        value_64 = local_t2p_l68_7c1e8a52bd_62
        value_65 = value_64
        if value_57 is not None:
            raise value_57
        value_58._cell(1).value = value_65
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4, local_t2p_l74_dfd2936577_5, local_t2p_l75_8904cfc5f1_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d"
    if not _by_value:
        local_t2p_l69_b7c6e616fa_0 = local_t2p_l69_b7c6e616fa_0._value if not local_t2p_l69_b7c6e616fa_0._state else local_t2p_l69_b7c6e616fa_0.get()
        local_t2p_l70_df915044d4_1 = local_t2p_l70_df915044d4_1._value if not local_t2p_l70_df915044d4_1._state else local_t2p_l70_df915044d4_1.get()
        local_t2p_l71_410ee583b3_2 = local_t2p_l71_410ee583b3_2._value if not local_t2p_l71_410ee583b3_2._state else local_t2p_l71_410ee583b3_2.get()
        local_t2p_l75_8904cfc5f1_6 = local_t2p_l75_8904cfc5f1_6._value if not local_t2p_l75_8904cfc5f1_6._state else local_t2p_l75_8904cfc5f1_6.get()
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d, unit_6ae9d39a37b1, unit_8bbb157562b1, unit_978244ecfe9e, unit_b33da46ed721, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d = True
    try:
        value_8 = local_t2p_l70_df915044d4_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = local_t2p_l71_410ee583b3_2
        value_13 = value_12
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        if value_14 < 0 or value_14 >= len(value_11.cells):
            raise PortableFault(1, None)
        value_15 = value_11.cells[value_14]
        value_15 = value_15._value if not value_15._state else value_15.get()
        local_t2p_l76_7abea40ec6_15 = value_15
        value_17 = local_t2p_l76_7abea40ec6_15
        value_18 = value_17.tag
        value_19 = value_18 == 1
        if value_19:
            value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_20
        else:
            pass
        value_21 = local_t2p_l76_7abea40ec6_15
        value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_21, True)
        value_23 = not (value_22)
        if value_23:
            value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser noncallable EventHandler reporting needs its native callback diagnostic", True)
            return value_24
        else:
            pass
        value_25 = local_t2p_l76_7abea40ec6_15
        value_26 = local_t2p_l70_df915044d4_1
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
        value_29 = local_t2p_l75_8904cfc5f1_6
        value_30 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_25, value_28, value_29, True)
        local_t2p_l77_93acd82ba8_30 = value_30
        value_32 = local_t2p_l77_93acd82ba8_30
        value_33 = value_32.tag
        value_34 = value_33 == 2
        value_35 = value_34
        if value_34:
            value_36 = local_t2p_l77_93acd82ba8_30
            if value_36.tag != 2:
                raise PortableFault(1, None)
            value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
            value_38 = not (value_37)
            value_35 = value_38
        if value_35:
            value_39 = local_t2p_l69_b7c6e616fa_0
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
            value_42 = local_t2p_l75_8904cfc5f1_6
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
            value_47 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_41, value_46, True)
            value_48 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_47, True)
        else:
            pass
        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_49
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285 = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'MessageChannel': Please use the 'new' operator, this DOM object constructor cannot be called as a function.", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_44061823ff(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_44061823ff"
    if not _by_value:
        local_t2p_l80_57d75c6e32_0 = local_t2p_l80_57d75c6e32_0._value if not local_t2p_l80_57d75c6e32_0._state else local_t2p_l80_57d75c6e32_0.get()
        local_t2p_l81_ac80d6242e_1 = local_t2p_l81_ac80d6242e_1._value if not local_t2p_l81_ac80d6242e_1._state else local_t2p_l81_ac80d6242e_1.get()
    try:
        value_4 = local_t2p_l80_57d75c6e32_0
        value_5 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_4, True)
        value_6 = local_t2p_l80_57d75c6e32_0
        value_7 = fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b(state, value_6, True)
        local_t2p_l83_8862fa430a_7 = value_7
        value_9 = local_t2p_l80_57d75c6e32_0
        value_10 = fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b(state, value_9, True)
        local_t2p_l84_b80febd6a6_10 = value_10
        value_12 = None
        try:
            value_14 = local_t2p_l83_8862fa430a_7
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_13 = value_15
        except PortableFault as value_16:
            value_12 = value_16
            value_13 = None
        value_17 = local_t2p_l84_b80febd6a6_10
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
        if value_12 is not None:
            raise value_12
        value_13._cell(3).value = value_19
        value_20 = None
        try:
            value_22 = local_t2p_l84_b80febd6a6_10
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_21 = value_23
        except PortableFault as value_24:
            value_20 = value_24
            value_21 = None
        value_25 = local_t2p_l83_8862fa430a_7
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
        if value_20 is not None:
            raise value_20
        value_21._cell(3).value = value_27
        value_28 = local_t2p_l81_ac80d6242e_1
        value_29 = value_28.tag
        value_30 = value_29 == 7
        if value_30:
            value_31 = None
            try:
                value_33 = local_t2p_l81_ac80d6242e_1
                if value_33.tag != 7:
                    raise PortableFault(1, None)
                value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_32 = value_35
            except PortableFault as value_36:
                value_31 = value_36
                value_32 = None
            if value_31 is not None:
                raise value_31
            value_32._cell(10).value = True
        else:
            pass
        value_37 = local_t2p_l80_57d75c6e32_0
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = local_t2p_l81_ac80d6242e_1
        value_42 = local_t2p_l83_8862fa430a_7
        value_43 = local_t2p_l84_b80febd6a6_10
        value_44 = Type_t2p_rt_browser_ports_ts_Channel_1247____0d49b55fb7(value_41, value_42, value_43)
        local_t2p_l85_d19e62c43f_44 = _Cell(value_44)
        value_46 = local_t2p_l85_d19e62c43f_44
        value_47 = value_46
        value_48 = value_40.capacity
        try:
            value_40.cells.append(_Cell(value_47))
            value_49 = len(value_40.cells)
            value_40.capacity = value_48 if value_49 <= value_48 else max(value_49, max(1, value_48 * 2))
            if value_40.capacity != value_48:
                value_40.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_50 = local_t2p_l81_ac80d6242e_1
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal constructor", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'MessagePort': Illegal constructor", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_9cdce16a6c(state, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, local_t2p_l92_887e886a3b_2, local_t2p_l93_bae8f70828_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_9cdce16a6c"
    if not _by_value:
        local_t2p_l90_7eadb0def4_0 = local_t2p_l90_7eadb0def4_0._value if not local_t2p_l90_7eadb0def4_0._state else local_t2p_l90_7eadb0def4_0.get()
        local_t2p_l91_73f9084c56_1 = local_t2p_l91_73f9084c56_1._value if not local_t2p_l91_73f9084c56_1._state else local_t2p_l91_73f9084c56_1.get()
        local_t2p_l92_887e886a3b_2 = local_t2p_l92_887e886a3b_2._value if not local_t2p_l92_887e886a3b_2._state else local_t2p_l92_887e886a3b_2.get()
    try:
        value_5 = local_t2p_l90_7eadb0def4_0
        value_6 = local_t2p_l92_887e886a3b_2
        value_7 = fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661(state, value_5, value_6, True)
        local_t2p_l94_457d2acd90_7 = value_7
        value_9 = local_t2p_l91_73f9084c56_1
        value_10 = value_9 == "port1"
        if value_10:
            value_12 = local_t2p_l94_457d2acd90_7
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
            value_11 = value_16
        else:
            value_17 = local_t2p_l94_457d2acd90_7
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
            value_11 = value_21
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_10655e392f(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1, local_t2p_l97_710aa6b62f_2, local_t2p_l98_fb80d8a83a_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_10655e392f"
    if not _by_value:
        local_t2p_l95_83189293b8_0 = local_t2p_l95_83189293b8_0._value if not local_t2p_l95_83189293b8_0._state else local_t2p_l95_83189293b8_0.get()
        local_t2p_l96_15cb31a92e_1 = local_t2p_l96_15cb31a92e_1._value if not local_t2p_l96_15cb31a92e_1._state else local_t2p_l96_15cb31a92e_1.get()
        local_t2p_l97_710aa6b62f_2 = local_t2p_l97_710aa6b62f_2._value if not local_t2p_l97_710aa6b62f_2._state else local_t2p_l97_710aa6b62f_2.get()
    try:
        value_5 = local_t2p_l95_83189293b8_0
        value_6 = local_t2p_l97_710aa6b62f_2
        value_7 = fn_t2p_rt_browser_ports_ts_port_1989____50b907789e(state, value_5, value_6, True)
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = local_t2p_l96_15cb31a92e_1
        value_12 = value_11
        if math.isnan(value_12):
            value_12 = 0
        elif math.isinf(value_12):
            value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
        else:
            value_12 = int(value_12)
        value_13 = int(value_12) & ((1 << 64) - 1)
        if value_13 < 0 or value_13 >= len(value_10.cells):
            raise PortableFault(1, None)
        value_14 = value_10.cells[value_13]
        value_14 = value_14._value if not value_14._state else value_14.get()
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, local_t2p_l102_cfdbf1cea5_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a"
    if not _by_value:
        local_t2p_l99_92f082e013_0 = local_t2p_l99_92f082e013_0._value if not local_t2p_l99_92f082e013_0._state else local_t2p_l99_92f082e013_0.get()
        local_t2p_l100_b145b592de_1 = local_t2p_l100_b145b592de_1._value if not local_t2p_l100_b145b592de_1._state else local_t2p_l100_b145b592de_1.get()
        local_t2p_l101_11840e347f_2 = local_t2p_l101_11840e347f_2._value if not local_t2p_l101_11840e347f_2._state else local_t2p_l101_11840e347f_2.get()
        local_t2p_l102_cfdbf1cea5_3 = local_t2p_l102_cfdbf1cea5_3._value if not local_t2p_l102_cfdbf1cea5_3._state else local_t2p_l102_cfdbf1cea5_3.get()
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a = True
    try:
        value_5 = local_t2p_l99_92f082e013_0
        value_6 = local_t2p_l101_11840e347f_2
        value_7 = fn_t2p_rt_browser_ports_ts_port_1989____50b907789e(state, value_5, value_6, True)
        local_t2p_l103_c6600a5705_7 = value_7
        value_9 = local_t2p_l99_92f082e013_0
        value_10 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_9, True)
        value_11 = local_t2p_l99_92f082e013_0
        value_12 = local_t2p_l103_c6600a5705_7
        value_13 = local_t2p_l100_b145b592de_1
        value_14 = local_t2p_l102_cfdbf1cea5_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb(state, value_11, value_12, value_13, value_15, True)
        value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c(state, local_t2p_l104_7e36effbcb_0, local_t2p_l105_94afa48e74_1, local_t2p_l106_ce297db04e_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c"
    if not _by_value:
        local_t2p_l104_7e36effbcb_0 = local_t2p_l104_7e36effbcb_0._value if not local_t2p_l104_7e36effbcb_0._state else local_t2p_l104_7e36effbcb_0.get()
        local_t2p_l105_94afa48e74_1 = local_t2p_l105_94afa48e74_1._value if not local_t2p_l105_94afa48e74_1._state else local_t2p_l105_94afa48e74_1.get()
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c = True
    try:
        value_4 = local_t2p_l104_7e36effbcb_0
        value_5 = local_t2p_l105_94afa48e74_1
        value_6 = fn_t2p_rt_browser_ports_ts_port_1989____50b907789e(state, value_4, value_5, True)
        local_t2p_l107_4e12ac27c8_6 = value_6
        value_8 = local_t2p_l104_7e36effbcb_0
        value_9 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_8, True)
        value_10 = local_t2p_l107_4e12ac27c8_6
        value_11 = fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965(state, value_10, True)
        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8 = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8"
    if not _by_value:
        local_t2p_l108_d9cd7b3475_0 = local_t2p_l108_d9cd7b3475_0._value if not local_t2p_l108_d9cd7b3475_0._state else local_t2p_l108_d9cd7b3475_0.get()
        local_t2p_l109_9cb708f1bd_1 = local_t2p_l109_9cb708f1bd_1._value if not local_t2p_l109_9cb708f1bd_1._state else local_t2p_l109_9cb708f1bd_1.get()
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8 = True
    try:
        value_4 = local_t2p_l108_d9cd7b3475_0
        value_5 = local_t2p_l109_9cb708f1bd_1
        value_6 = fn_t2p_rt_browser_ports_ts_port_1989____50b907789e(state, value_4, value_5, True)
        local_t2p_l111_90fcc95819_6 = value_6
        value_8 = local_t2p_l108_d9cd7b3475_0
        value_9 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_8, True)
        value_10 = local_t2p_l108_d9cd7b3475_0
        value_11 = local_t2p_l111_90fcc95819_6
        value_12 = fn_t2p_rt_browser_ports_ts_close_3373____08d11ea9a6(state, value_10, value_11, True)
        value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc"
    if not _by_value:
        local_t2p_l112_d2555c70f0_0 = local_t2p_l112_d2555c70f0_0._value if not local_t2p_l112_d2555c70f0_0._state else local_t2p_l112_d2555c70f0_0.get()
        local_t2p_l113_2af19f2002_1 = local_t2p_l113_2af19f2002_1._value if not local_t2p_l113_2af19f2002_1._state else local_t2p_l113_2af19f2002_1.get()
        local_t2p_l114_c1b047f1d0_2 = local_t2p_l114_c1b047f1d0_2._value if not local_t2p_l114_c1b047f1d0_2._state else local_t2p_l114_c1b047f1d0_2.get()
        local_t2p_l115_7d3eede67d_3 = local_t2p_l115_7d3eede67d_3._value if not local_t2p_l115_7d3eede67d_3._state else local_t2p_l115_7d3eede67d_3.get()
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc, unit_15889def3e77, unit_557cc4ea44b0, unit_8e554d95005e, unit_978244ecfe9e, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc = True
    try:
        value_5 = local_t2p_l112_d2555c70f0_0
        value_6 = local_t2p_l114_c1b047f1d0_2
        value_7 = fn_t2p_rt_browser_ports_ts_port_1989____50b907789e(state, value_5, value_6, True)
        local_t2p_l116_1b5eaeac14_7 = value_7
        value_9 = local_t2p_l112_d2555c70f0_0
        value_10 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_9, True)
        local_t2p_l117_eddef7ff3e_10 = "Failed to execute 'postMessage' on 'MessagePort': "
        value_12 = local_t2p_l115_7d3eede67d_3
        value_13 = local_t2p_l117_eddef7ff3e_10
        value_14 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_12, 1.0, value_13, True)
        value_15 = local_t2p_l115_7d3eede67d_3
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        value_20 = value_19 > 1.0
        value_21 = value_20
        if value_20:
            value_22 = local_t2p_l115_7d3eede67d_3
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = 1.0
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
            value_27 = value_26.tag
            value_28 = value_27 != 0
            value_21 = value_28
        if value_21:
            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser port transfer/options need their original WebIDL protocol", True)
            raise _Return(value_29)
        else:
            pass
        value_30 = local_t2p_l116_1b5eaeac14_7
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
        value_33 = value_32
        if not value_32:
            value_34 = local_t2p_l116_1b5eaeac14_7
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
            value_37 = value_36 < 0.0
            value_33 = value_37
        if value_33:
            value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_38)
        else:
            pass
        value_39 = local_t2p_l116_1b5eaeac14_7
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
        local_t2p_l118_0f6ac37989_41 = value_41
        value_43 = local_t2p_l115_7d3eede67d_3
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
        value_48 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_ef7bdcafe0(state, value_47, True)
        local_t2p_l119_ee62bc8e3f_48 = value_48
        value_50 = local_t2p_l119_ee62bc8e3f_48
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
        value_53 = not (value_52)
        if value_53:
            value_54 = local_t2p_l119_ee62bc8e3f_48
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = (value_55._fields[2].get() if value_55._addressed & (1 << 2) else value_55._fields[2])
            value_57 = value_56 == "Cannot clone object of unsupported type."
            if value_57:
                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser host-object clone diagnostics need their original interface", True)
                raise _Return(value_58)
            else:
                pass
            value_59 = local_t2p_l113_2af19f2002_1
            value_60 = local_t2p_l117_eddef7ff3e_10
            value_61 = local_t2p_l119_ee62bc8e3f_48
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
            value_64 = value_60 + value_63
            value_65 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_59, "DataCloneError", value_64, True)
            raise _Thrown("_exception_e18b50ad06c684", value_65, True)
        else:
            pass
        value_66 = local_t2p_l116_1b5eaeac14_7
        if value_66 is None:
            raise PortableFault(1, None)
        value_67 = value_66._value if not value_66._state else value_66.get()
        value_68 = (value_67._fields[4].get() if value_67._addressed & (1 << 4) else value_67._fields[4])
        value_69 = value_68
        if not value_68:
            value_70 = local_t2p_l116_1b5eaeac14_7
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = (value_71._fields[3].get() if value_71._addressed & (1 << 3) else value_71._fields[3])
            value_73 = local_t2p_l118_0f6ac37989_41
            value_74 = value_72 != value_73
            value_69 = value_74
        if value_69:
            value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_75)
        else:
            pass
        value_76 = local_t2p_l112_d2555c70f0_0
        if value_76 is None:
            raise PortableFault(1, None)
        value_77 = value_76._value if not value_76._state else value_76.get()
        value_78 = (value_77._fields[4].get() if value_77._addressed & (1 << 4) else value_77._fields[4])
        if value_78 is None:
            raise PortableFault(1, None)
        value_79 = value_78._value if not value_78._state else value_78.get()
        value_80 = local_t2p_l118_0f6ac37989_41
        value_81 = local_t2p_l119_ee62bc8e3f_48
        if value_81 is None:
            raise PortableFault(1, None)
        value_82 = value_81._value if not value_81._state else value_81.get()
        value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
        value_84 = Type_t2p_rt_browser_ports_ts_Packet_1331____cdca034404(value_80, value_83)
        local_t2p_l120_83e9545801_84 = _Cell(value_84)
        value_86 = local_t2p_l120_83e9545801_84
        value_87 = value_86
        value_88 = value_79.capacity
        try:
            value_79.cells.append(_Cell(value_87))
            value_89 = len(value_79.cells)
            value_79.capacity = value_88 if value_89 <= value_88 else max(value_89, max(1, value_88 * 2))
            if value_79.capacity != value_88:
                value_79.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_90 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeSignal_685___1f41927476(state)
        value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_91)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423 = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2, local_t2p_l124_90f030d837_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423"
    if not _by_value:
        local_t2p_l121_e79894b9e9_0 = local_t2p_l121_e79894b9e9_0._value if not local_t2p_l121_e79894b9e9_0._state else local_t2p_l121_e79894b9e9_0.get()
        local_t2p_l122_6062ad4e09_1 = local_t2p_l122_6062ad4e09_1._value if not local_t2p_l122_6062ad4e09_1._state else local_t2p_l122_6062ad4e09_1.get()
        local_t2p_l123_b768544202_2 = local_t2p_l123_b768544202_2._value if not local_t2p_l123_b768544202_2._state else local_t2p_l123_b768544202_2.get()
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423 = True
    try:
        value_5 = local_t2p_l121_e79894b9e9_0
        value_6 = local_t2p_l123_b768544202_2
        value_7 = fn_t2p_rt_browser_ports_ts_message_2451____99495fea09(state, value_5, value_6, True)
        local_t2p_l125_dfc203f750_7 = value_7
        value_9 = local_t2p_l122_6062ad4e09_1
        value_10 = value_9 == "data"
        if value_10:
            value_12 = local_t2p_l125_dfc203f750_7
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
            value_11 = value_14
        else:
            value_15 = local_t2p_l122_6062ad4e09_1
            value_16 = value_15 == "ports"
            if value_16:
                value_18 = local_t2p_l125_dfc203f750_7
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                value_17 = value_20
            else:
                value_21 = local_t2p_l122_6062ad4e09_1
                value_22 = value_21 == "source"
                if value_22:
                    value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                    value_23 = value_24
                else:
                    value_25 = local_t2p_l122_6062ad4e09_1
                    value_26 = value_25 == "origin"
                    if value_26:
                        value_28 = local_t2p_l125_dfc203f750_7
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28._value if not value_28._state else value_28.get()
                        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                        value_27 = value_30
                    else:
                        value_27 = ""
                    value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_27, True)
                    value_23 = value_31
                value_17 = value_23
            value_11 = value_17
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17 = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17"
    if not _by_value:
        local_t2p_l126_a538c967b7_0 = local_t2p_l126_a538c967b7_0._value if not local_t2p_l126_a538c967b7_0._state else local_t2p_l126_a538c967b7_0.get()
        local_t2p_l127_ca7e0756c7_1 = local_t2p_l127_ca7e0756c7_1._value if not local_t2p_l127_ca7e0756c7_1._state else local_t2p_l127_ca7e0756c7_1.get()
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17, unit_15889def3e77, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17 = True
    try:
        value_3 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state)
        value_4 = -(1.0)
        local_t2p_l128_3a025aedb1_4 = value_4
        local_t2p_l129_56603719a4_5 = 0.0
        while True:
            value_7 = local_t2p_l129_56603719a4_5
            value_8 = local_t2p_l126_a538c967b7_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = value_7 < value_14
            value_16 = value_15
            if value_15:
                value_17 = local_t2p_l128_3a025aedb1_4
                value_18 = value_17 < 0.0
                value_16 = value_18
            value_19 = value_16
            if not value_19:
                break
            try:
                value_20 = local_t2p_l126_a538c967b7_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l126_a538c967b7_0
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[4].get() if value_25._addressed & (1 << 4) else value_25._fields[4])
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = local_t2p_l129_56603719a4_5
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
                value_31 = value_27.cells[value_30]
                value_31 = value_31._value if not value_31._state else value_31.get()
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                value_34 = value_33
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_36 = value_23.cells[value_35]
                value_36 = value_36._value if not value_36._state else value_36.get()
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                if value_38:
                    value_39 = local_t2p_l129_56603719a4_5
                    local_t2p_l128_3a025aedb1_4 = value_39
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_40 = local_t2p_l129_56603719a4_5
                value_41 = value_40 + 1.0
                local_t2p_l129_56603719a4_5 = value_41
            except _Continue:
                continue
            except _Break:
                break
        value_42 = local_t2p_l128_3a025aedb1_4
        value_43 = value_42 < 0.0
        if value_43:
            value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_44)
        else:
            pass
        value_45 = local_t2p_l126_a538c967b7_0
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = (value_46._fields[4].get() if value_46._addressed & (1 << 4) else value_46._fields[4])
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = local_t2p_l128_3a025aedb1_4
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
        local_t2p_l130_57da4bd172_52 = value_52
        value_54 = _Vector([], 0)
        local_t2p_l131_8161343142_54 = _Cell(value_54)
        value_56 = local_t2p_l131_8161343142_54
        value_57 = value_56
        local_t2p_l132_5f21fb8a24_57 = value_57
        local_t2p_l133_93c8fd8dd5_58 = 0.0
        while True:
            value_60 = local_t2p_l133_93c8fd8dd5_58
            value_61 = local_t2p_l126_a538c967b7_0
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = (value_62._fields[4].get() if value_62._addressed & (1 << 4) else value_62._fields[4])
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = len(value_64.cells)
            value_66 = int(value_65) & ((1 << 64) - 1)
            value_67 = float(value_66)
            value_68 = value_60 < value_67
            value_69 = value_68
            if not value_69:
                break
            try:
                value_70 = local_t2p_l133_93c8fd8dd5_58
                value_71 = local_t2p_l128_3a025aedb1_4
                value_72 = value_70 != value_71
                if value_72:
                    value_73 = local_t2p_l132_5f21fb8a24_57
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73._value if not value_73._state else value_73.get()
                    value_75 = local_t2p_l126_a538c967b7_0
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75._value if not value_75._state else value_75.get()
                    value_77 = (value_76._fields[4].get() if value_76._addressed & (1 << 4) else value_76._fields[4])
                    if value_77 is None:
                        raise PortableFault(1, None)
                    value_78 = value_77._value if not value_77._state else value_77.get()
                    value_79 = local_t2p_l133_93c8fd8dd5_58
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
                    value_83 = value_74.capacity
                    try:
                        value_74.cells.append(_Cell(value_82))
                        value_84 = len(value_74.cells)
                        value_74.capacity = value_83 if value_84 <= value_83 else max(value_84, max(1, value_83 * 2))
                        if value_74.capacity != value_83:
                            value_74.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_85 = local_t2p_l133_93c8fd8dd5_58
                value_86 = value_85 + 1.0
                local_t2p_l133_93c8fd8dd5_58 = value_86
            except _Continue:
                continue
            except _Break:
                break
        value_87 = None
        try:
            value_89 = local_t2p_l126_a538c967b7_0
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_88 = value_90
        except PortableFault as value_91:
            value_87 = value_91
            value_88 = None
        value_92 = local_t2p_l132_5f21fb8a24_57
        if value_87 is not None:
            raise value_87
        value_88._cell(4).value = value_92
        value_93 = local_t2p_l126_a538c967b7_0
        if value_93 is None:
            raise PortableFault(1, None)
        value_94 = value_93._value if not value_93._state else value_93.get()
        value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
        if value_95 is None:
            raise PortableFault(1, None)
        value_96 = value_95._value if not value_95._state else value_95.get()
        value_97 = local_t2p_l130_57da4bd172_52
        if value_97 is None:
            raise PortableFault(1, None)
        value_98 = value_97._value if not value_97._state else value_97.get()
        value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
        value_100 = value_99
        if math.isnan(value_100):
            value_100 = 0
        elif math.isinf(value_100):
            value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
        else:
            value_100 = int(value_100)
        value_101 = int(value_100) & ((1 << 64) - 1)
        if value_101 < 0 or value_101 >= len(value_96.cells):
            raise PortableFault(1, None)
        value_102 = value_96.cells[value_101]
        value_102 = value_102._value if not value_102._state else value_102.get()
        local_t2p_l134_a802cd0be7_102 = value_102
        value_104 = local_t2p_l126_a538c967b7_0
        value_105 = local_t2p_l130_57da4bd172_52
        if value_105 is None:
            raise PortableFault(1, None)
        value_106 = value_105._value if not value_105._state else value_105.get()
        value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
        value_108 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6(state, value_107, True)
        value_109 = fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55(state, value_104, value_108, "", True)
        local_t2p_l135_096085a258_109 = value_109
        value_111 = local_t2p_l127_ca7e0756c7_1
        if value_111 is None:
            raise PortableFault(1, None)
        value_111._value = True
        value_111._state = 0
        value_112 = None
        try:
            try:
                value_114 = local_t2p_l134_a802cd0be7_102
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_116 = (value_115._fields[1].get() if value_115._addressed & (1 << 1) else value_115._fields[1])
                value_117 = local_t2p_l135_096085a258_109
                def value_118():
                    def invoke():
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state)
                    def clone():
                        return value_118()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a), (state, ))
                value_119 = value_118()
                value_120 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_df473f9670(state, value_116, value_117, value_119, True)
            except _Thrown as value_113:
                raise
        except BaseException as value_113:
            value_112 = value_113
        if not isinstance(value_112, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_112):
                    value_121 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state)
            except BaseException as value_113:
                value_112 = value_113
        if value_112 is not None:
            raise value_112
        value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_122)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_ports_ts_noMessages_1774__4fd08fc8ac(state):
    "Generated function: fn_t2p_rt_browser_ports_ts_noMessages_1774__4fd08fc8ac"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
