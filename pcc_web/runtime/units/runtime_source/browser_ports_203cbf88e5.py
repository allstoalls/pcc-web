# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_ports_ts_Port_1047____2b8b576afd(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566373036663732373437333566373437335f73353036663732373435663331333033343337"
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

class Type_t2p_rt_browser_ports_ts_Channel_1222____9cdd8689de(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566373036663732373437333566373437335f73343336383631366536653635366335663331333233323332"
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

class Type_t2p_rt_browser_ports_ts_Packet_1306____0f56027842(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566373036663732373437333566373437335f7335303631363336623635373435663331333333303336"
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

class Type_t2p_rt_browser_ports_ts_Message_1382____3bcefc0324(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566373036663732373437333566373437335f73346436353733373336313637363535663331333333383332"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(1)

    @property
    def _slot_ports_87afb3f7f3(self):
        return self._cell(2)

class Type_t2p_rt_browser_ports_ts_JsBrowserPorts_1_35134a9196(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566373036663732373437333566373437335f733461373334323732366637373733363537323530366637323734373335663331333733363337"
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

_linked_fn_t2p_rt_browser_ports_ts_port_1941____f8dc890c0a = False
def fn_t2p_rt_browser_ports_ts_port_1941____f8dc890c0a(state, local_t2p_l6140_9034f1c8bf_0, local_t2p_l6141_8294ea3e96_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_port_1941____f8dc890c0a"
    global _linked_fn_t2p_rt_browser_ports_ts_port_1941____f8dc890c0a, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_ports_ts_port_1941____f8dc890c0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_ports_ts_port_1941____f8dc890c0a = True
    with state._heap.frame(state, (local_t2p_l6140_9034f1c8bf_0, local_t2p_l6141_8294ea3e96_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6142_740035605e_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l6142_740035605e_2
                            value_5 = local_t2p_l6140_9034f1c8bf_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l6140_9034f1c8bf_0.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l6142_740035605e_2
                                value_19 = _roots.keep(value_18)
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
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                _roots.operands[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = local_t2p_l6141_8294ea3e96_1.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_25, value_28)
                                if value_29:
                                    try:
                                        value_30 = local_t2p_l6140_9034f1c8bf_0.get()
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_34 = local_t2p_l6142_740035605e_2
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
                                        value_37 = value_33.cells[value_36].get()
                                        _roots.operands[0].append(value_37)
                                        return value_37
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_38 = local_t2p_l6142_740035605e_2
                                value_39 = value_38 + 1.0
                                local_t2p_l6142_740035605e_2 = value_39
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_40 = _Cell("Illegal invocation")
                _roots.operands[-1].append(value_40)
                value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_40)
                _roots.operands[-1].append(value_41)
            try:
                value_42 = local_t2p_l6140_9034f1c8bf_0.get()
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                value_46 = 0.0
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                if value_47 < 0 or value_47 >= len(value_45.cells):
                    raise PortableFault(1, None)
                value_48 = value_45.cells[value_47].get()
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_channel_2163____06bcca2554 = False
def fn_t2p_rt_browser_ports_ts_channel_2163____06bcca2554(state, local_t2p_l6143_c49a7a2b54_0, local_t2p_l6144_9758b0dc8d_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_channel_2163____06bcca2554"
    global _linked_fn_t2p_rt_browser_ports_ts_channel_2163____06bcca2554, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_ports_ts_channel_2163____06bcca2554:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_ports_ts_channel_2163____06bcca2554 = True
    with state._heap.frame(state, (local_t2p_l6143_c49a7a2b54_0, local_t2p_l6144_9758b0dc8d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6145_405c2e9d8b_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l6145_405c2e9d8b_2
                            value_5 = local_t2p_l6143_c49a7a2b54_0.get()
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
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l6143_c49a7a2b54_0.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l6145_405c2e9d8b_2
                                value_19 = _roots.keep(value_18)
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
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                _roots.operands[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = local_t2p_l6144_9758b0dc8d_1.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_25, value_28)
                                if value_29:
                                    try:
                                        value_30 = local_t2p_l6143_c49a7a2b54_0.get()
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_34 = local_t2p_l6145_405c2e9d8b_2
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
                                        value_37 = value_33.cells[value_36].get()
                                        _roots.operands[0].append(value_37)
                                        return value_37
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_38 = local_t2p_l6145_405c2e9d8b_2
                                value_39 = value_38 + 1.0
                                local_t2p_l6145_405c2e9d8b_2 = value_39
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_40 = _Cell("Illegal invocation")
                _roots.operands[-1].append(value_40)
                value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_40)
                _roots.operands[-1].append(value_41)
            try:
                value_42 = local_t2p_l6143_c49a7a2b54_0.get()
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                value_46 = 0.0
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                if value_47 < 0 or value_47 >= len(value_45.cells):
                    raise PortableFault(1, None)
                value_48 = value_45.cells[value_47].get()
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_message_2403____5a0b4b746b = False
def fn_t2p_rt_browser_ports_ts_message_2403____5a0b4b746b(state, local_t2p_l6146_6df6ed4476_0, local_t2p_l6147_f02439ded9_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_message_2403____5a0b4b746b"
    global _linked_fn_t2p_rt_browser_ports_ts_message_2403____5a0b4b746b, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_ports_ts_message_2403____5a0b4b746b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_ports_ts_message_2403____5a0b4b746b = True
    with state._heap.frame(state, (local_t2p_l6146_6df6ed4476_0, local_t2p_l6147_f02439ded9_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6147_f02439ded9_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_6 = local_t2p_l6146_6df6ed4476_0.get()
                            _roots.operands[-1].append(value_6)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            _roots.operands[-1].append(value_7)
                            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                            _roots.operands[-1].append(value_8)
                            value_9 = local_t2p_l6147_f02439ded9_1.get()
                            _roots.operands[-1].append(value_9)
                            if value_9.tag != 6:
                                raise PortableFault(1, None)
                            value_10 = value_9._read(0)
                            _roots.operands[-1].append(value_10)
                            value_11 = state.global_t2p_rt_browser_ports_ts_noMessages_1726__0a60f9ddb7.get()
                            _roots.operands[-1].append(value_11)
                            if not isinstance(value_8, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_8.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
                            value_12 = _roots.keep(value_8.entries.get(id(value_10)))
                            if value_12 is None:
                                value_13 = value_11
                            else:
                                value_13 = value_12[1]
                            value_14 = _roots.keep(value_13)
                            local_t2p_l6148_1e22ae0579_14 = _roots.bind(_Cell(value_14))
                        with _roots.heap.statement_context:
                            value_16 = local_t2p_l6148_1e22ae0579_14.get()
                            _roots.operands[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _roots.operands[-1].append(value_17)
                            value_18 = _roots.keep(len(value_17.cells))
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_20 != 0.0
                            if value_21:
                                try:
                                    value_22 = local_t2p_l6148_1e22ae0579_14.get()
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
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
                                    value_26 = value_23.cells[value_25].get()
                                    _roots.operands[0].append(value_26)
                                    return value_26
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_27 = _Cell("Illegal invocation")
                _roots.operands[-1].append(value_27)
                value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_27)
                _roots.operands[-1].append(value_28)
            try:
                value_29 = state.global_t2p_rt_browser_ports_ts_noMessages_1726__0a60f9ddb7.get()
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                value_31 = 0.0
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_30.cells):
                    raise PortableFault(1, None)
                value_33 = value_30.cells[value_32].get()
                _roots.operands[0].append(value_33)
                return value_33
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_open_2668____b03ffaa10e = False
def fn_t2p_rt_browser_ports_ts_open_2668____b03ffaa10e(state, local_t2p_l6149_ff32776877_0) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_open_2668____b03ffaa10e"
    global _linked_fn_t2p_rt_browser_ports_ts_open_2668____b03ffaa10e, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_ports_ts_open_2668____b03ffaa10e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_ports_ts_open_2668____b03ffaa10e = True
    with state._heap.frame(state, (local_t2p_l6149_ff32776877_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l6149_ff32776877_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("t2p: browser port owner is retired")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_5)
                        _roots.operands[-1].append(value_6)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_fresh_2774____a5b3df9615 = False
def fn_t2p_rt_browser_ports_ts_fresh_2774____a5b3df9615(state, local_t2p_l6150_0d596886d7_0):
    "Generated function: fn_t2p_rt_browser_ports_ts_fresh_2774____a5b3df9615"
    global _linked_fn_t2p_rt_browser_ports_ts_fresh_2774____a5b3df9615, unit_232313f05355, unit_51fda80c043a, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_ports_ts_fresh_2774____a5b3df9615:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_ports_ts_fresh_2774____a5b3df9615 = True
    with state._heap.frame(state, (local_t2p_l6150_0d596886d7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l6150_0d596886d7_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("MessagePort")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_7, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(13, [])
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_11, value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l6151_4806f7bfc0_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l6151_4806f7bfc0_16.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 == 6
                if value_20:
                    try:
                        value_21 = None
                        try:
                            value_23 = local_t2p_l6151_4806f7bfc0_16.get()
                            if value_23.tag != 6:
                                raise PortableFault(1, None)
                            value_24 = value_23._read(0)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_22 = value_25
                        except PortableFault as value_26:
                            value_21 = value_26
                            value_22 = None
                        if value_21 is not None:
                            raise value_21
                        value_22._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_27 = local_t2p_l6151_4806f7bfc0_16.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l6150_0d596886d7_0.get()
                        _roots.operands[-1].append(value_29)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = local_t2p_l6151_4806f7bfc0_16.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_32, value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = local_t2p_l6150_0d596886d7_0.get()
                        _roots.operands[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                        _roots.operands[-1].append(value_39)
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _roots.keep(len(value_40.cells))
                        value_42 = int(value_41) & ((1 << 64) - 1)
                        value_43 = float(value_42)
                        value_44 = _roots.keep(-(1.0))
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                value_49 = _roots.keep(_Vector([value_46, value_48], 2))
                                local_t2p_l6152_3316fbe0cf_49 = _roots.bind(_Cell(value_49))
                            value_51 = _roots.keep(local_t2p_l6152_3316fbe0cf_49)
                            value_52 = _roots.keep(value_51)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _roots.operands[-1].append(value_54)
                                value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = _roots.keep(_Vector([value_54, value_56], 2))
                                local_t2p_l6153_b6a48bd946_57 = _roots.bind(_Cell(value_57))
                            value_59 = _roots.keep(local_t2p_l6153_b6a48bd946_57)
                            value_60 = _roots.keep(value_59)
                        value_61 = _roots.keep(Type_t2p_rt_browser_ports_ts_Port_1047____2b8b576afd(value_28, value_36, value_43, value_44, False, False, value_52, value_60))
                        local_t2p_l6154_5f0abb6298_61 = _roots.bind(_Cell(value_61))
                    value_63 = _roots.keep(local_t2p_l6154_5f0abb6298_61)
                    value_64 = _roots.keep(value_63)
                local_t2p_l6155_e420e972f6_64 = _roots.bind(_Cell(value_64))
            with _roots.heap.statement_context:
                value_66 = local_t2p_l6150_0d596886d7_0.get()
                _roots.operands[-1].append(value_66)
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _roots.operands[-1].append(value_67)
                value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                _roots.operands[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _roots.operands[-1].append(value_69)
                value_70 = local_t2p_l6155_e420e972f6_64.get()
                _roots.operands[-1].append(value_70)
                value_71 = _roots.keep(value_69.capacity)
                try:
                    value_69.cells.append(_Cell(value_70))
                    value_72 = _roots.keep(len(value_69.cells))
                    value_69.capacity = value_71 if value_72 <= value_71 else max(value_72, max(1, value_71 * 2))
                    if value_69.capacity != value_71:
                        value_69.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_73 = local_t2p_l6155_e420e972f6_64.get()
                _roots.operands[0].append(value_73)
                return value_73
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_start_3228____b7ef828c22 = False
def fn_t2p_rt_browser_ports_ts_start_3228____b7ef828c22(state, local_t2p_l6156_68183f923e_0) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_start_3228____b7ef828c22"
    global _linked_fn_t2p_rt_browser_ports_ts_start_3228____b7ef828c22, unit_8e554d95005e
    if not _linked_fn_t2p_rt_browser_ports_ts_start_3228____b7ef828c22:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        _linked_fn_t2p_rt_browser_ports_ts_start_3228____b7ef828c22 = True
    with state._heap.frame(state, (local_t2p_l6156_68183f923e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l6156_68183f923e_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                value_5 = _roots.keep(not (value_4))
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l6156_68183f923e_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    value_10 = _roots.keep(not (value_9))
                    value_6 = value_10
                if value_6:
                    try:
                        value_11 = None
                        try:
                            value_13 = local_t2p_l6156_68183f923e_0.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_12 = value_14
                        except PortableFault as value_15:
                            value_11 = value_15
                            value_12 = None
                        if value_11 is not None:
                            raise value_11
                        value_12._cell(5).value = True
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_16 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeSignal_685___1f41927476(state)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_ports_ts_close_3325____e04d776a86(state, local_t2p_l6157_8fbd56e0ae_0, local_t2p_l6158_d473dc1cbc_1) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_close_3325____e04d776a86"
    with state._heap.frame(state, (local_t2p_l6157_8fbd56e0ae_0, local_t2p_l6158_d473dc1cbc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6158_d473dc1cbc_1.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
                if value_5:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l6158_d473dc1cbc_1.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                if value_6 is not None:
                    raise value_6
                value_7._cell(4).value = True
            finally:
                _roots.heap.poll()
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l6158_d473dc1cbc_1.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                if value_11 is not None:
                    raise value_11
                value_12._cell(5).value = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_16 = local_t2p_l6158_d473dc1cbc_1.get()
                _roots.operands[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _roots.operands[-1].append(value_17)
                value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                value_19 = value_18 >= 0.0
                if value_19:
                    try:
                        value_20 = None
                        try:
                            value_22 = local_t2p_l6157_8fbd56e0ae_0.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = local_t2p_l6158_d473dc1cbc_1.get()
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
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
                            value_31 = value_25.cells[value_30].get()
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_21 = value_32
                        except PortableFault as value_33:
                            value_20 = value_33
                            value_21 = None
                        value_34 = -(1.0)
                        if value_20 is not None:
                            raise value_20
                        value_21._cell(3).value = value_34
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_35 = None
                try:
                    value_37 = local_t2p_l6158_d473dc1cbc_1.get()
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    value_36 = value_38
                except PortableFault as value_39:
                    value_35 = value_39
                    value_36 = None
                value_40 = -(1.0)
                if value_35 is not None:
                    raise value_35
                value_36._cell(3).value = value_40
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_41 = _Vector([], 0)
                        local_t2p_l6159_8880325b87_41 = _roots.bind(_Cell(value_41))
                    finally:
                        _roots.heap.poll()
                    value_43 = _roots.keep(local_t2p_l6159_8880325b87_41)
                    value_44 = _roots.keep(value_43)
                local_t2p_l6160_de78fdd05b_44 = _roots.bind(_Cell(value_44))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6161_3c46e9e0bd_45 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_47 = local_t2p_l6161_3c46e9e0bd_45
                            value_48 = local_t2p_l6157_8fbd56e0ae_0.get()
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            value_50 = (value_49._fields[4].get() if value_49._addressed & (1 << 4) else value_49._fields[4])
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_52 = len(value_51.cells)
                            value_53 = int(value_52) & ((1 << 64) - 1)
                            value_54 = float(value_53)
                            value_55 = value_47 < value_54
                            value_56 = value_55
                        finally:
                            _roots.heap.poll()
                        if not value_56:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_57 = local_t2p_l6157_8fbd56e0ae_0.get()
                                _roots.operands[-1].append(value_57)
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _roots.operands[-1].append(value_58)
                                value_59 = (value_58._fields[4].get() if value_58._addressed & (1 << 4) else value_58._fields[4])
                                _roots.operands[-1].append(value_59)
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _roots.operands[-1].append(value_60)
                                value_61 = local_t2p_l6161_3c46e9e0bd_45
                                value_62 = _roots.keep(value_61)
                                if math.isnan(value_62):
                                    value_62 = 0
                                elif math.isinf(value_62):
                                    value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                else:
                                    value_62 = int(value_62)
                                value_63 = int(value_62) & ((1 << 64) - 1)
                                if value_63 < 0 or value_63 >= len(value_60.cells):
                                    raise PortableFault(1, None)
                                value_64 = value_60.cells[value_63].get()
                                _roots.operands[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _roots.operands[-1].append(value_65)
                                value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                                value_67 = local_t2p_l6158_d473dc1cbc_1.get()
                                _roots.operands[-1].append(value_67)
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67.get()
                                _roots.operands[-1].append(value_68)
                                value_69 = (value_68._fields[2].get() if value_68._addressed & (1 << 2) else value_68._fields[2])
                                value_70 = value_66 != value_69
                                if value_70:
                                    with _roots.heap.statement_context:
                                        value_71 = local_t2p_l6160_de78fdd05b_44.get()
                                        _roots.operands[-1].append(value_71)
                                        if value_71 is None:
                                            raise PortableFault(1, None)
                                        value_72 = value_71.get()
                                        _roots.operands[-1].append(value_72)
                                        value_73 = local_t2p_l6157_8fbd56e0ae_0.get()
                                        _roots.operands[-1].append(value_73)
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _roots.operands[-1].append(value_74)
                                        value_75 = (value_74._fields[4].get() if value_74._addressed & (1 << 4) else value_74._fields[4])
                                        _roots.operands[-1].append(value_75)
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_76 = value_75.get()
                                        _roots.operands[-1].append(value_76)
                                        value_77 = local_t2p_l6161_3c46e9e0bd_45
                                        value_78 = _roots.keep(value_77)
                                        if math.isnan(value_78):
                                            value_78 = 0
                                        elif math.isinf(value_78):
                                            value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                        else:
                                            value_78 = int(value_78)
                                        value_79 = int(value_78) & ((1 << 64) - 1)
                                        if value_79 < 0 or value_79 >= len(value_76.cells):
                                            raise PortableFault(1, None)
                                        value_80 = value_76.cells[value_79].get()
                                        _roots.operands[-1].append(value_80)
                                        value_81 = _roots.keep(value_72.capacity)
                                        try:
                                            value_72.cells.append(_Cell(value_80))
                                            value_82 = _roots.keep(len(value_72.cells))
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
                            try:
                                value_83 = local_t2p_l6161_3c46e9e0bd_45
                                value_84 = value_83 + 1.0
                                local_t2p_l6161_3c46e9e0bd_45 = value_84
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_85 = None
                try:
                    value_87 = local_t2p_l6157_8fbd56e0ae_0.get()
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87.get()
                    value_86 = value_88
                except PortableFault as value_89:
                    value_85 = value_89
                    value_86 = None
                value_90 = local_t2p_l6160_de78fdd05b_44.get()
                if value_85 is not None:
                    raise value_85
                value_86._cell(4).value = value_90
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_handler_3637____8316d9480a = False
def fn_t2p_rt_browser_ports_ts_handler_3637____8316d9480a(state, local_t2p_l6162_6ce971f5af_0, local_t2p_l6163_e1f99dd4f8_1, local_t2p_l6164_8ee3013b0f_2, local_t2p_l6165_a45539af59_3) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_handler_3637____8316d9480a"
    global _linked_fn_t2p_rt_browser_ports_ts_handler_3637____8316d9480a, unit_51fda80c043a, unit_8bbb157562b1, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_ports_ts_handler_3637____8316d9480a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_ports_ts_handler_3637____8316d9480a = True
    with state._heap.frame(state, (local_t2p_l6162_6ce971f5af_0, local_t2p_l6163_e1f99dd4f8_1, local_t2p_l6164_8ee3013b0f_2, local_t2p_l6165_a45539af59_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6164_8ee3013b0f_2.get()
                value_6 = value_5 == 0.0
                if value_6:
                    value_7 = "message"
                else:
                    value_7 = "messageerror"
                local_t2p_l6166_8c8b711345_7 = value_7
            with _roots.heap.statement_context:
                value_9 = local_t2p_l6165_a45539af59_3.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 != 6
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _roots.keep(None)
                        try:
                            value_14 = local_t2p_l6163_e1f99dd4f8_1.get()
                            _roots.operands[-1].append(value_14)
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                            _roots.operands[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _roots.operands[-1].append(value_17)
                            value_13 = value_17
                        except PortableFault as value_18:
                            value_12 = value_18
                            value_13 = None
                        value_19 = local_t2p_l6164_8ee3013b0f_2.get()
                        value_20 = _roots.keep(value_19)
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_22)
                        if value_12 is not None:
                            raise value_12
                        if value_21 < 0 or value_21 >= len(value_13.cells):
                            raise PortableFault(1, None)
                        value_13.cells[value_21].value = _storage._store_37f69ecb266d05(value_13.cells[value_21].value, value_22)
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l6163_e1f99dd4f8_1.get()
                        _roots.operands[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = (value_24._fields[7].get() if value_24._addressed & (1 << 7) else value_24._fields[7])
                        _roots.operands[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l6164_8ee3013b0f_2.get()
                        value_28 = _roots.keep(value_27)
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
                        _roots.operands[-1].append(value_30)
                        value_31 = _storage._read_tag_37f69ecb266d05(value_30, _roots.operands[-1])
                        value_32 = value_31 != 0
                        if value_32:
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l6163_e1f99dd4f8_1.get()
                                _roots.operands[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = local_t2p_l6166_8c8b711345_7
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = local_t2p_l6163_e1f99dd4f8_1.get()
                                _roots.operands[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _roots.operands[-1].append(value_40)
                                value_41 = (value_40._fields[7].get() if value_40._addressed & (1 << 7) else value_40._fields[7])
                                _roots.operands[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _roots.operands[-1].append(value_42)
                                value_43 = local_t2p_l6164_8ee3013b0f_2.get()
                                value_44 = _roots.keep(value_43)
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
                                _roots.operands[-1].append(value_46)
                                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                value_49 = _Cell(False)
                                _roots.operands[-1].append(value_49)
                                value_50 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_36, value_38, value_48, value_49)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_51 = _roots.keep(None)
                        try:
                            value_53 = local_t2p_l6163_e1f99dd4f8_1.get()
                            _roots.operands[-1].append(value_53)
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53.get()
                            _roots.operands[-1].append(value_54)
                            value_55 = (value_54._fields[7].get() if value_54._addressed & (1 << 7) else value_54._fields[7])
                            _roots.operands[-1].append(value_55)
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55.get()
                            _roots.operands[-1].append(value_56)
                            value_52 = value_56
                        except PortableFault as value_57:
                            value_51 = value_57
                            value_52 = None
                        value_58 = local_t2p_l6164_8ee3013b0f_2.get()
                        value_59 = _roots.keep(value_58)
                        if math.isnan(value_59):
                            value_59 = 0
                        elif math.isinf(value_59):
                            value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                        else:
                            value_59 = int(value_59)
                        value_60 = int(value_59) & ((1 << 64) - 1)
                        value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_61)
                        if value_51 is not None:
                            raise value_51
                        if value_60 < 0 or value_60 >= len(value_52.cells):
                            raise PortableFault(1, None)
                        value_52.cells[value_60].value = _storage._store_37f69ecb266d05(value_52.cells[value_60].value, value_61)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_62 = None
                try:
                    value_64 = local_t2p_l6163_e1f99dd4f8_1.get()
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64.get()
                    value_66 = (value_65._fields[6].get() if value_65._addressed & (1 << 6) else value_65._fields[6])
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66.get()
                    value_63 = value_67
                except PortableFault as value_68:
                    value_62 = value_68
                    value_63 = None
                value_69 = local_t2p_l6164_8ee3013b0f_2.get()
                value_70 = value_69
                if math.isnan(value_70):
                    value_70 = 0
                elif math.isinf(value_70):
                    value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                else:
                    value_70 = int(value_70)
                value_71 = int(value_70) & ((1 << 64) - 1)
                value_72 = local_t2p_l6165_a45539af59_3.get()
                value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                if value_62 is not None:
                    raise value_62
                if value_71 < 0 or value_71 >= len(value_63.cells):
                    raise PortableFault(1, None)
                value_63.cells[value_71].value = _storage._store_37f69ecb266d05(value_63.cells[value_71].value, value_73)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_74 = local_t2p_l6163_e1f99dd4f8_1.get()
                _roots.operands[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _roots.operands[-1].append(value_75)
                value_76 = (value_75._fields[7].get() if value_75._addressed & (1 << 7) else value_75._fields[7])
                _roots.operands[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _roots.operands[-1].append(value_77)
                value_78 = local_t2p_l6164_8ee3013b0f_2.get()
                value_79 = _roots.keep(value_78)
                if math.isnan(value_79):
                    value_79 = 0
                elif math.isinf(value_79):
                    value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                else:
                    value_79 = int(value_79)
                value_80 = int(value_79) & ((1 << 64) - 1)
                if value_80 < 0 or value_80 >= len(value_77.cells):
                    raise PortableFault(1, None)
                value_81 = value_77.cells[value_80].get()
                _roots.operands[-1].append(value_81)
                value_82 = _storage._read_tag_37f69ecb266d05(value_81, _roots.operands[-1])
                value_83 = value_82 == 0
                if value_83:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_84 = local_t2p_l6162_6ce971f5af_0.get()
                            _roots.operands[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _roots.operands[-1].append(value_85)
                            value_86 = local_t2p_l6163_e1f99dd4f8_1.get()
                            _roots.operands[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _roots.operands[-1].append(value_87)
                            value_88 = local_t2p_l6164_8ee3013b0f_2.get()
                            value_89 = _Cell(value_88)
                            _roots.operands[-1].append(value_89)
                            value_90 = fn_t2p_rt_browser_ports_ts_jsBrowserHandler_fa62cc63c3(state, value_85, value_87, value_89)
                            _roots.operands[-1].append(value_90)
                            local_t2p_l6167_05c79c3579_90 = _roots.bind(_Cell(value_90))
                        try:
                            value_92 = None
                            try:
                                value_94 = local_t2p_l6163_e1f99dd4f8_1.get()
                                if value_94 is None:
                                    raise PortableFault(1, None)
                                value_95 = value_94.get()
                                value_96 = (value_95._fields[7].get() if value_95._addressed & (1 << 7) else value_95._fields[7])
                                if value_96 is None:
                                    raise PortableFault(1, None)
                                value_97 = value_96.get()
                                value_93 = value_97
                            except PortableFault as value_98:
                                value_92 = value_98
                                value_93 = None
                            value_99 = local_t2p_l6164_8ee3013b0f_2.get()
                            value_100 = value_99
                            if math.isnan(value_100):
                                value_100 = 0
                            elif math.isinf(value_100):
                                value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                            else:
                                value_100 = int(value_100)
                            value_101 = int(value_100) & ((1 << 64) - 1)
                            value_102 = local_t2p_l6167_05c79c3579_90.get()
                            value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                            if value_92 is not None:
                                raise value_92
                            if value_101 < 0 or value_101 >= len(value_93.cells):
                                raise PortableFault(1, None)
                            value_93.cells[value_101].value = _storage._store_37f69ecb266d05(value_93.cells[value_101].value, value_103)
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_104 = local_t2p_l6163_e1f99dd4f8_1.get()
                            _roots.operands[-1].append(value_104)
                            if value_104 is None:
                                raise PortableFault(1, None)
                            value_105 = value_104.get()
                            _roots.operands[-1].append(value_105)
                            value_106 = (value_105._fields[1].get() if value_105._addressed & (1 << 1) else value_105._fields[1])
                            _roots.operands[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _roots.operands[-1].append(value_107)
                            value_108 = local_t2p_l6166_8c8b711345_7
                            value_109 = _Cell(value_108)
                            _roots.operands[-1].append(value_109)
                            value_110 = local_t2p_l6167_05c79c3579_90.get()
                            _roots.operands[-1].append(value_110)
                            value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                            _roots.operands[-1].append(value_111)
                            value_112 = _Cell(value_111)
                            _roots.operands[-1].append(value_112)
                            value_113 = _Cell(False)
                            _roots.operands[-1].append(value_113)
                            value_114 = _Cell(False)
                            _roots.operands[-1].append(value_114)
                            value_115 = _Cell(False)
                            _roots.operands[-1].append(value_115)
                            value_116 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_107, value_109, value_112, value_113, value_114, value_115)
                else:
                    pass
            with _roots.heap.statement_context:
                value_117 = local_t2p_l6164_8ee3013b0f_2.get()
                value_118 = value_117 == 0.0
                if value_118:
                    with _roots.heap.statement_context:
                        value_119 = local_t2p_l6163_e1f99dd4f8_1.get()
                        _roots.operands[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        value_121 = fn_t2p_rt_browser_ports_ts_start_3228____b7ef828c22(state, value_120)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_jsBrowserHandler_fa62cc63c3 = False
def fn_t2p_rt_browser_ports_ts_jsBrowserHandler_fa62cc63c3(state, local_t2p_l6168_48b7055b23_0, local_t2p_l6169_fe4f8a6a46_1, local_t2p_l6170_feaf94125f_2):
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserHandler_fa62cc63c3"
    global _linked_fn_t2p_rt_browser_ports_ts_jsBrowserHandler_fa62cc63c3, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_ports_ts_jsBrowserHandler_fa62cc63c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_ports_ts_jsBrowserHandler_fa62cc63c3 = True
    with state._heap.frame(state, (local_t2p_l6168_48b7055b23_0, local_t2p_l6169_fe4f8a6a46_1, local_t2p_l6170_feaf94125f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = _Cell("")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(1.0)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("function () { [native code] }")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l6168_48b7055b23_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l6169_fe4f8a6a46_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l6170_feaf94125f_2.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_2978ff89f7(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture2.get()
                        value_21 = _Cell(value_20)
                        return value_15(value_17, value_19, value_21)
                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_2978ff89f7, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_2978ff89f7), (state, capture0, capture1, capture2,))
                value_22 = _roots.keep(value_15(value_10, value_12, value_14))
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_4, value_5, value_6, value_7, value_8, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_1aab58d365 = False
def fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_1aab58d365(state, local_t2p_l6171_fb1e164b42_0):
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_1aab58d365"
    global _linked_fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_1aab58d365, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_1aab58d365:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_1aab58d365 = True
    with state._heap.frame(state, (local_t2p_l6171_fb1e164b42_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l6171_fb1e164b42_0.get()
                        _roots.operands[-1].append(value_2)
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l6172_db3d04898b_3 = _roots.bind(_Cell(value_3))
                            finally:
                                _roots.heap.poll()
                            value_5 = _roots.keep(local_t2p_l6172_db3d04898b_3)
                            value_6 = _roots.keep(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_7 = _Vector([], 0)
                                local_t2p_l6173_d6c3a72da5_7 = _roots.bind(_Cell(value_7))
                            finally:
                                _roots.heap.poll()
                            value_9 = _roots.keep(local_t2p_l6173_d6c3a72da5_7)
                            value_10 = _roots.keep(value_9)
                        value_11 = _roots.keep(_WeakMap(state._heap))
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l6174_67ea602436_12 = _roots.bind(_Cell(value_12))
                            finally:
                                _roots.heap.poll()
                            value_14 = _roots.keep(local_t2p_l6174_67ea602436_12)
                            value_15 = _roots.keep(value_14)
                        value_16 = _roots.keep(Type_t2p_rt_browser_ports_ts_JsBrowserPorts_1_35134a9196(value_2, value_6, value_10, value_11, value_15, False, False))
                        local_t2p_l6175_dbdda8ecfe_16 = _roots.bind(_Cell(value_16))
                    value_18 = _roots.keep(local_t2p_l6175_dbdda8ecfe_16)
                    value_19 = _roots.keep(value_18)
                local_t2p_l6176_b12b6980a5_19 = _roots.bind(_Cell(value_19))
            try:
                value_21 = local_t2p_l6171_fb1e164b42_0.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                local_t2p_l6177_6cb3d8d440_23 = _roots.bind(_Cell(value_23))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_25 = local_t2p_l6177_6cb3d8d440_23.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell("MessageChannel")
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(False)
                _roots.operands[-1].append(value_28)
                value_29 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_26, value_27, value_28)
                _roots.operands[-1].append(value_29)
                local_t2p_l6178_ae8a41a5e0_29 = _roots.bind(_Cell(value_29))
            with _roots.heap.statement_context:
                value_31 = _Cell("MessageChannel")
                _roots.operands[-1].append(value_31)
                value_32 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_fcdef3aaaa(state, value_31)
                _roots.operands[-1].append(value_32)
                local_t2p_l6179_b0d0bb147e_32 = _roots.bind(_Cell(value_32))
            with _roots.heap.statement_context:
                value_34 = local_t2p_l6178_ae8a41a5e0_29.get()
                _roots.operands[-1].append(value_34)
                value_35 = _storage._read_tag_37f69ecb266d05(value_34, _roots.operands[-1])
                value_36 = value_35 == 6
                if value_36:
                    with _roots.heap.statement_context:
                        value_37 = _roots.keep(None)
                        try:
                            value_39 = local_t2p_l6178_ae8a41a5e0_29.get()
                            _roots.operands[-1].append(value_39)
                            if value_39.tag != 6:
                                raise PortableFault(1, None)
                            value_40 = value_39._read(0)
                            _roots.operands[-1].append(value_40)
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            _roots.operands[-1].append(value_41)
                            value_38 = value_41
                        except PortableFault as value_42:
                            value_37 = value_42
                            value_38 = None
                        value_43 = _Cell("MessageChannel")
                        _roots.operands[-1].append(value_43)
                        def value_44():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_d75ef18391(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_44()
                            return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_d75ef18391, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_d75ef18391), (state, ))
                        value_45 = _roots.keep(value_44())
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = local_t2p_l6176_b12b6980a5_19.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        def value_49(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_1f98a38237(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_50 = capture0.get()
                                value_51 = _Cell(value_50)
                                return value_49(value_51)
                            return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_1f98a38237, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_1f98a38237), (state, capture0,))
                        value_52 = _roots.keep(value_49(value_48))
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = local_t2p_l6179_b0d0bb147e_32.get()
                        _roots.operands[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = (value_55._fields[2].get() if value_55._addressed & (1 << 2) else value_55._fields[2])
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, [value_43, value_46, value_53, value_57])
                        _roots.operands[-1].append(value_58)
                        if value_37 is not None:
                            raise value_37
                        value_38._cell(5).value = _storage._store_798546d244897c(value_38._cell(5).value, value_58)
                else:
                    pass
            with _roots.heap.statement_context:
                value_59 = local_t2p_l6177_6cb3d8d440_23.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell("MessageChannel")
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(True)
                _roots.operands[-1].append(value_62)
                value_63 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_60, value_61, value_62)
                _roots.operands[-1].append(value_63)
                local_t2p_l6180_cb631eba25_63 = _roots.bind(_Cell(value_63))
            with _roots.heap.statement_context:
                value_65 = local_t2p_l6177_6cb3d8d440_23.get()
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell("MessagePort")
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(True)
                _roots.operands[-1].append(value_68)
                value_69 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_66, value_67, value_68)
                _roots.operands[-1].append(value_69)
                local_t2p_l6181_e96810e1a3_69 = _roots.bind(_Cell(value_69))
            with _roots.heap.statement_context:
                value_71 = local_t2p_l6177_6cb3d8d440_23.get()
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell("MessagePort")
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(False)
                _roots.operands[-1].append(value_74)
                value_75 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_72, value_73, value_74)
                _roots.operands[-1].append(value_75)
                local_t2p_l6182_df633ba02f_75 = _roots.bind(_Cell(value_75))
            with _roots.heap.statement_context:
                value_77 = _Cell("MessagePort")
                _roots.operands[-1].append(value_77)
                value_78 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_fcdef3aaaa(state, value_77)
                _roots.operands[-1].append(value_78)
                local_t2p_l6183_db2c3f7764_78 = _roots.bind(_Cell(value_78))
            with _roots.heap.statement_context:
                value_80 = local_t2p_l6182_df633ba02f_75.get()
                _roots.operands[-1].append(value_80)
                value_81 = _storage._read_tag_37f69ecb266d05(value_80, _roots.operands[-1])
                value_82 = value_81 == 6
                if value_82:
                    with _roots.heap.statement_context:
                        value_83 = _roots.keep(None)
                        try:
                            value_85 = local_t2p_l6182_df633ba02f_75.get()
                            _roots.operands[-1].append(value_85)
                            if value_85.tag != 6:
                                raise PortableFault(1, None)
                            value_86 = value_85._read(0)
                            _roots.operands[-1].append(value_86)
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86.get()
                            _roots.operands[-1].append(value_87)
                            value_84 = value_87
                        except PortableFault as value_88:
                            value_83 = value_88
                            value_84 = None
                        value_89 = _Cell("MessagePort")
                        _roots.operands[-1].append(value_89)
                        def value_90():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_61ac40be9c(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_90()
                            return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_61ac40be9c, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_61ac40be9c), (state, ))
                        value_91 = _roots.keep(value_90())
                        value_92 = _Cell(value_91)
                        _roots.operands[-1].append(value_92)
                        def value_93():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_8e478a4f05(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_93()
                            return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_8e478a4f05, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_8e478a4f05), (state, ))
                        value_94 = _roots.keep(value_93())
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        value_96 = local_t2p_l6183_db2c3f7764_78.get()
                        _roots.operands[-1].append(value_96)
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        _roots.operands[-1].append(value_97)
                        value_98 = (value_97._fields[2].get() if value_97._addressed & (1 << 2) else value_97._fields[2])
                        value_99 = _Cell(value_98)
                        _roots.operands[-1].append(value_99)
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, [value_89, value_92, value_95, value_99])
                        _roots.operands[-1].append(value_100)
                        if value_83 is not None:
                            raise value_83
                        value_84._cell(5).value = _storage._store_798546d244897c(value_84._cell(5).value, value_100)
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6184_51e5d57680_100 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_102 = local_t2p_l6184_51e5d57680_100
                            value_103 = value_102 < 2.0
                            value_104 = value_103
                        finally:
                            _roots.heap.poll()
                        if not value_104:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_105 = local_t2p_l6184_51e5d57680_100
                                value_106 = value_105 == 0.0
                                if value_106:
                                    value_107 = "port1"
                                else:
                                    value_107 = "port2"
                                local_t2p_l6185_430745ea10_107 = value_107
                            with _roots.heap.statement_context:
                                value_109 = local_t2p_l6180_cb631eba25_63.get()
                                _roots.operands[-1].append(value_109)
                                value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                                _roots.operands[-1].append(value_110)
                                value_111 = _Cell(value_110)
                                _roots.operands[-1].append(value_111)
                                value_112 = _Cell("MessageChannel.prototype")
                                _roots.operands[-1].append(value_112)
                                value_113 = local_t2p_l6185_430745ea10_107
                                value_114 = _Cell(value_113)
                                _roots.operands[-1].append(value_114)
                                value_115 = _Cell("get")
                                _roots.operands[-1].append(value_115)
                                value_116 = local_t2p_l6176_b12b6980a5_19.get()
                                _roots.operands[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _roots.operands[-1].append(value_117)
                                value_118 = local_t2p_l6185_430745ea10_107
                                value_119 = _Cell(value_118)
                                _roots.operands[-1].append(value_119)
                                def value_120(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_e0a83201d1(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_121 = capture0.get()
                                        value_122 = _Cell(value_121)
                                        value_123 = capture1.get()
                                        value_124 = _Cell(value_123)
                                        return value_120(value_122, value_124)
                                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_e0a83201d1, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_e0a83201d1), (state, capture0, capture1,))
                                value_125 = _roots.keep(value_120(value_117, value_119))
                                value_126 = _Cell(value_125)
                                _roots.operands[-1].append(value_126)
                                value_127 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_111, value_112, value_114, value_115, value_126)
                                _roots.operands[-1].append(value_127)
                            try:
                                value_128 = local_t2p_l6184_51e5d57680_100
                                local_t2p_l6186_35fd7a17ea_128 = value_128
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_130 = local_t2p_l6184_51e5d57680_100
                                value_131 = value_130 == 0.0
                                if value_131:
                                    value_132 = "onmessage"
                                else:
                                    value_132 = "onmessageerror"
                                local_t2p_l6187_14be9e56e7_132 = value_132
                            with _roots.heap.statement_context:
                                value_134 = local_t2p_l6181_e96810e1a3_69.get()
                                _roots.operands[-1].append(value_134)
                                value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                                _roots.operands[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _roots.operands[-1].append(value_136)
                                value_137 = _Cell("MessagePort.prototype")
                                _roots.operands[-1].append(value_137)
                                value_138 = local_t2p_l6187_14be9e56e7_132
                                value_139 = _Cell(value_138)
                                _roots.operands[-1].append(value_139)
                                value_140 = _Cell("get")
                                _roots.operands[-1].append(value_140)
                                value_141 = local_t2p_l6176_b12b6980a5_19.get()
                                _roots.operands[-1].append(value_141)
                                value_142 = _Cell(value_141)
                                _roots.operands[-1].append(value_142)
                                value_143 = local_t2p_l6186_35fd7a17ea_128
                                value_144 = _Cell(value_143)
                                _roots.operands[-1].append(value_144)
                                def value_145(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_676c1b7634(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_146 = capture0.get()
                                        value_147 = _Cell(value_146)
                                        value_148 = capture1.get()
                                        value_149 = _Cell(value_148)
                                        return value_145(value_147, value_149)
                                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_676c1b7634, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_676c1b7634), (state, capture0, capture1,))
                                value_150 = _roots.keep(value_145(value_142, value_144))
                                value_151 = _Cell(value_150)
                                _roots.operands[-1].append(value_151)
                                value_152 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_136, value_137, value_139, value_140, value_151)
                                _roots.operands[-1].append(value_152)
                            with _roots.heap.statement_context:
                                value_153 = local_t2p_l6181_e96810e1a3_69.get()
                                _roots.operands[-1].append(value_153)
                                value_154 = _storage._copy_37f69ecb266d05(value_153, False)
                                _roots.operands[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _roots.operands[-1].append(value_155)
                                value_156 = _Cell("MessagePort.prototype")
                                _roots.operands[-1].append(value_156)
                                value_157 = local_t2p_l6187_14be9e56e7_132
                                value_158 = _Cell(value_157)
                                _roots.operands[-1].append(value_158)
                                value_159 = _Cell("set")
                                _roots.operands[-1].append(value_159)
                                value_160 = local_t2p_l6176_b12b6980a5_19.get()
                                _roots.operands[-1].append(value_160)
                                value_161 = _Cell(value_160)
                                _roots.operands[-1].append(value_161)
                                value_162 = local_t2p_l6186_35fd7a17ea_128
                                value_163 = _Cell(value_162)
                                _roots.operands[-1].append(value_163)
                                def value_164(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_68_35d4f37749(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_165 = capture0.get()
                                        value_166 = _Cell(value_165)
                                        value_167 = capture1.get()
                                        value_168 = _Cell(value_167)
                                        return value_164(value_166, value_168)
                                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_68_35d4f37749, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_68_35d4f37749), (state, capture0, capture1,))
                                value_169 = _roots.keep(value_164(value_161, value_163))
                                value_170 = _Cell(value_169)
                                _roots.operands[-1].append(value_170)
                                value_171 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_155, value_156, value_158, value_159, value_170)
                                _roots.operands[-1].append(value_171)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_172 = local_t2p_l6184_51e5d57680_100
                                value_173 = value_172 + 1.0
                                local_t2p_l6184_51e5d57680_100 = value_173
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_174 = local_t2p_l6181_e96810e1a3_69.get()
                _roots.operands[-1].append(value_174)
                value_175 = _storage._copy_37f69ecb266d05(value_174, False)
                _roots.operands[-1].append(value_175)
                value_176 = _Cell(value_175)
                _roots.operands[-1].append(value_176)
                value_177 = _Cell("MessagePort.prototype")
                _roots.operands[-1].append(value_177)
                value_178 = _Cell("start")
                _roots.operands[-1].append(value_178)
                value_179 = _Cell("value")
                _roots.operands[-1].append(value_179)
                value_180 = local_t2p_l6176_b12b6980a5_19.get()
                _roots.operands[-1].append(value_180)
                value_181 = _Cell(value_180)
                _roots.operands[-1].append(value_181)
                def value_182(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_388daedadd(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_183 = capture0.get()
                        value_184 = _Cell(value_183)
                        return value_182(value_184)
                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_388daedadd, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_388daedadd), (state, capture0,))
                value_185 = _roots.keep(value_182(value_181))
                value_186 = _Cell(value_185)
                _roots.operands[-1].append(value_186)
                value_187 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_176, value_177, value_178, value_179, value_186)
                _roots.operands[-1].append(value_187)
            with _roots.heap.statement_context:
                value_188 = local_t2p_l6181_e96810e1a3_69.get()
                _roots.operands[-1].append(value_188)
                value_189 = _storage._copy_37f69ecb266d05(value_188, False)
                _roots.operands[-1].append(value_189)
                value_190 = _Cell(value_189)
                _roots.operands[-1].append(value_190)
                value_191 = _Cell("MessagePort.prototype")
                _roots.operands[-1].append(value_191)
                value_192 = _Cell("close")
                _roots.operands[-1].append(value_192)
                value_193 = _Cell("value")
                _roots.operands[-1].append(value_193)
                value_194 = local_t2p_l6176_b12b6980a5_19.get()
                _roots.operands[-1].append(value_194)
                value_195 = _Cell(value_194)
                _roots.operands[-1].append(value_195)
                def value_196(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_72_293cd8906d(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_197 = capture0.get()
                        value_198 = _Cell(value_197)
                        return value_196(value_198)
                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_72_293cd8906d, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_72_293cd8906d), (state, capture0,))
                value_199 = _roots.keep(value_196(value_195))
                value_200 = _Cell(value_199)
                _roots.operands[-1].append(value_200)
                value_201 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_190, value_191, value_192, value_193, value_200)
                _roots.operands[-1].append(value_201)
            with _roots.heap.statement_context:
                value_202 = local_t2p_l6181_e96810e1a3_69.get()
                _roots.operands[-1].append(value_202)
                value_203 = _storage._copy_37f69ecb266d05(value_202, False)
                _roots.operands[-1].append(value_203)
                value_204 = _Cell(value_203)
                _roots.operands[-1].append(value_204)
                value_205 = _Cell("MessagePort.prototype")
                _roots.operands[-1].append(value_205)
                value_206 = _Cell("postMessage")
                _roots.operands[-1].append(value_206)
                value_207 = _Cell("value")
                _roots.operands[-1].append(value_207)
                value_208 = local_t2p_l6176_b12b6980a5_19.get()
                _roots.operands[-1].append(value_208)
                value_209 = _Cell(value_208)
                _roots.operands[-1].append(value_209)
                value_210 = local_t2p_l6177_6cb3d8d440_23.get()
                _roots.operands[-1].append(value_210)
                value_211 = _Cell(value_210)
                _roots.operands[-1].append(value_211)
                def value_212(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_74_c3833e0dff(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_213 = capture0.get()
                        value_214 = _Cell(value_213)
                        value_215 = capture1.get()
                        value_216 = _Cell(value_215)
                        return value_212(value_214, value_216)
                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_74_c3833e0dff, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_74_c3833e0dff), (state, capture0, capture1,))
                value_217 = _roots.keep(value_212(value_209, value_211))
                value_218 = _Cell(value_217)
                _roots.operands[-1].append(value_218)
                value_219 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_204, value_205, value_206, value_207, value_218)
                _roots.operands[-1].append(value_219)
            with _roots.heap.statement_context:
                value_220 = local_t2p_l6177_6cb3d8d440_23.get()
                _roots.operands[-1].append(value_220)
                value_221 = _Cell(value_220)
                _roots.operands[-1].append(value_221)
                value_222 = _Cell("MessageEvent")
                _roots.operands[-1].append(value_222)
                value_223 = _Cell(True)
                _roots.operands[-1].append(value_223)
                value_224 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_221, value_222, value_223)
                _roots.operands[-1].append(value_224)
                local_t2p_l6188_1a15824d17_224 = _roots.bind(_Cell(value_224))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_226 = [_Cell(item) for item in ("data", "origin", "lastEventId", "source", "ports",)]
                        value_227 = _Vector(value_226, 5)
                        local_t2p_l6189_eaa13f655f_227 = _roots.bind(_Cell(value_227))
                    finally:
                        _roots.heap.poll()
                    value_229 = _roots.keep(local_t2p_l6189_eaa13f655f_227)
                    value_230 = _roots.keep(value_229)
                local_t2p_l6190_675f53c946_230 = _roots.bind(_Cell(value_230))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6191_89dbb684fc_231 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_233 = local_t2p_l6191_89dbb684fc_231
                            value_234 = local_t2p_l6190_675f53c946_230.get()
                            if value_234 is None:
                                raise PortableFault(1, None)
                            value_235 = value_234.get()
                            value_236 = len(value_235.cells)
                            value_237 = int(value_236) & ((1 << 64) - 1)
                            value_238 = float(value_237)
                            value_239 = value_233 < value_238
                            value_240 = value_239
                        finally:
                            _roots.heap.poll()
                        if not value_240:
                            break
                        try:
                            try:
                                value_241 = local_t2p_l6190_675f53c946_230.get()
                                if value_241 is None:
                                    raise PortableFault(1, None)
                                value_242 = value_241.get()
                                value_243 = local_t2p_l6191_89dbb684fc_231
                                value_244 = value_243
                                if math.isnan(value_244):
                                    value_244 = 0
                                elif math.isinf(value_244):
                                    value_244 = ((1 << 64) - 1) if value_244 > 0 else 0
                                else:
                                    value_244 = int(value_244)
                                value_245 = int(value_244) & ((1 << 64) - 1)
                                if value_245 < 0 or value_245 >= len(value_242.cells):
                                    raise PortableFault(1, None)
                                value_246 = value_242.cells[value_245].get()
                                local_t2p_l6192_b66ef28345_246 = value_246
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_248 = local_t2p_l6188_1a15824d17_224.get()
                                _roots.operands[-1].append(value_248)
                                value_249 = _storage._copy_37f69ecb266d05(value_248, False)
                                _roots.operands[-1].append(value_249)
                                value_250 = _Cell(value_249)
                                _roots.operands[-1].append(value_250)
                                value_251 = _Cell("MessageEvent.prototype")
                                _roots.operands[-1].append(value_251)
                                value_252 = local_t2p_l6192_b66ef28345_246
                                value_253 = _Cell(value_252)
                                _roots.operands[-1].append(value_253)
                                value_254 = _Cell("get")
                                _roots.operands[-1].append(value_254)
                                value_255 = local_t2p_l6176_b12b6980a5_19.get()
                                _roots.operands[-1].append(value_255)
                                value_256 = _Cell(value_255)
                                _roots.operands[-1].append(value_256)
                                value_257 = local_t2p_l6192_b66ef28345_246
                                value_258 = _Cell(value_257)
                                _roots.operands[-1].append(value_258)
                                def value_259(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_86_0a0d32b00b(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_260 = capture0.get()
                                        value_261 = _Cell(value_260)
                                        value_262 = capture1.get()
                                        value_263 = _Cell(value_262)
                                        return value_259(value_261, value_263)
                                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_86_0a0d32b00b, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_86_0a0d32b00b), (state, capture0, capture1,))
                                value_264 = _roots.keep(value_259(value_256, value_258))
                                value_265 = _Cell(value_264)
                                _roots.operands[-1].append(value_265)
                                value_266 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_250, value_251, value_253, value_254, value_265)
                                _roots.operands[-1].append(value_266)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_267 = local_t2p_l6191_89dbb684fc_231
                                value_268 = value_267 + 1.0
                                local_t2p_l6191_89dbb684fc_231 = value_268
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_269 = local_t2p_l6176_b12b6980a5_19.get()
                _roots.operands[0].append(value_269)
                return value_269
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_ports_ts_jsBrowserPortsRu_da26f52ca9(state, local_t2p_l6193_5989a5b625_0) -> bool:
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserPortsRu_da26f52ca9"
    with state._heap.frame(state, (local_t2p_l6193_5989a5b625_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l6193_5989a5b625_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_ports_ts_open_2668____b03ffaa10e(state, value_3)
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6193_5989a5b625_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
                if value_7:
                    with _roots.heap.statement_context:
                        raise _Return(False)
                else:
                    pass
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l6193_5989a5b625_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(6).value = True
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l6194_e4ec62d29b_12 = _roots.bind(_Cell(False))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_14 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_16 = local_t2p_l6193_5989a5b625_0.get()
                            _roots.operands[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _roots.operands[-1].append(value_17)
                            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                            _roots.operands[-1].append(value_18)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = (value_19._fields[6].get() if value_19._addressed & (1 << 6) else value_19._fields[6])
                            _roots.operands[-1].append(value_20)
                            value_21 = local_t2p_l6193_5989a5b625_0.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = _roots.keep(local_t2p_l6194_e4ec62d29b_12)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            def value_25(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_browser_ports_ts_t2p_static_fn_91_77a9f540e9(state, capture0, capture1)
                                def clone():
                                    value_26 = capture0.get()
                                    value_27 = _Cell(value_26)
                                    value_28 = capture1.get()
                                    value_29 = _Cell(value_28)
                                    return value_25(value_27, value_29)
                                return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_91_77a9f540e9, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_91_77a9f540e9), (state, capture0, capture1,))
                            value_30 = _roots.keep(value_25(value_22, value_24))
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_31 = value_20.invoke(value_30)
                            _roots.operands[-1].append(value_31)
                    except _Thrown as value_15:
                        raise
                except BaseException as value_15:
                    value_14 = value_15
                if not isinstance(value_14, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_14):
                            try:
                                value_32 = None
                                try:
                                    value_34 = local_t2p_l6193_5989a5b625_0.get()
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    value_33 = value_35
                                except PortableFault as value_36:
                                    value_32 = value_36
                                    value_33 = None
                                if value_32 is not None:
                                    raise value_32
                                value_33._cell(6).value = False
                            finally:
                                _roots.heap.poll()
                    except BaseException as value_15:
                        value_14 = value_15
                if value_14 is not None:
                    raise value_14
            with _roots.heap.statement_context:
                value_37 = local_t2p_l6194_e4ec62d29b_12.get()
                raise _Return(value_37)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_ports_ts_jsBrowserPortsRe_95f13c6373(state, local_t2p_l6195_6790356366_0) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserPortsRe_95f13c6373"
    with state._heap.frame(state, (local_t2p_l6195_6790356366_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l6195_6790356366_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                if value_4:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6196_0681273044_4 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_6 = local_t2p_l6196_0681273044_4
                            value_7 = local_t2p_l6195_6790356366_0.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_6 < value_13
                            value_15 = value_14
                        finally:
                            _roots.heap.poll()
                        if not value_15:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_16 = local_t2p_l6195_6790356366_0.get()
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l6195_6790356366_0.get()
                                _roots.operands[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _roots.operands[-1].append(value_19)
                                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                                _roots.operands[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = local_t2p_l6196_0681273044_4
                                value_23 = _roots.keep(value_22)
                                if math.isnan(value_23):
                                    value_23 = 0
                                elif math.isinf(value_23):
                                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                                else:
                                    value_23 = int(value_23)
                                value_24 = int(value_23) & ((1 << 64) - 1)
                                if value_24 < 0 or value_24 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_25 = value_21.cells[value_24].get()
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _roots.operands[-1].append(value_26)
                                value_27 = fn_t2p_rt_browser_ports_ts_close_3325____e04d776a86(state, value_17, value_26)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_28 = local_t2p_l6196_0681273044_4
                                value_29 = value_28 + 1.0
                                local_t2p_l6196_0681273044_4 = value_29
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_30 = None
                try:
                    value_32 = local_t2p_l6195_6790356366_0.get()
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    value_31 = value_33
                except PortableFault as value_34:
                    value_30 = value_34
                    value_31 = None
                if value_30 is not None:
                    raise value_30
                value_31._cell(5).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_35 = _roots.keep(None)
                try:
                    value_37 = local_t2p_l6195_6790356366_0.get()
                    _roots.operands[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _roots.operands[-1].append(value_38)
                    value_36 = value_38
                except PortableFault as value_39:
                    value_35 = value_39
                    value_36 = None
                with _roots.heap.scope_context:
                    try:
                        value_40 = _Vector([], 0)
                        local_t2p_l6197_c1412a0da9_40 = _roots.bind(_Cell(value_40))
                    finally:
                        _roots.heap.poll()
                    value_42 = _roots.keep(local_t2p_l6197_c1412a0da9_40)
                    value_43 = _roots.keep(value_42)
                if value_35 is not None:
                    raise value_35
                value_36._cell(4).value = value_43
            with _roots.heap.statement_context:
                value_44 = _roots.keep(None)
                try:
                    value_46 = local_t2p_l6195_6790356366_0.get()
                    _roots.operands[-1].append(value_46)
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    _roots.operands[-1].append(value_47)
                    value_45 = value_47
                except PortableFault as value_48:
                    value_44 = value_48
                    value_45 = None
                with _roots.heap.scope_context:
                    try:
                        value_49 = _Vector([], 0)
                        local_t2p_l6198_17311edfc3_49 = _roots.bind(_Cell(value_49))
                    finally:
                        _roots.heap.poll()
                    value_51 = _roots.keep(local_t2p_l6198_17311edfc3_49)
                    value_52 = _roots.keep(value_51)
                if value_44 is not None:
                    raise value_44
                value_45._cell(2).value = value_52
            with _roots.heap.statement_context:
                value_53 = _roots.keep(None)
                try:
                    value_55 = local_t2p_l6195_6790356366_0.get()
                    _roots.operands[-1].append(value_55)
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    _roots.operands[-1].append(value_56)
                    value_54 = value_56
                except PortableFault as value_57:
                    value_53 = value_57
                    value_54 = None
                value_58 = _roots.keep(_WeakMap(state._heap))
                if value_53 is not None:
                    raise value_53
                value_54._cell(3).value = value_58
            with _roots.heap.statement_context:
                value_59 = _roots.keep(None)
                try:
                    value_61 = local_t2p_l6195_6790356366_0.get()
                    _roots.operands[-1].append(value_61)
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    _roots.operands[-1].append(value_62)
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                with _roots.heap.scope_context:
                    try:
                        value_64 = _Vector([], 0)
                        local_t2p_l6199_e23fdbe53c_64 = _roots.bind(_Cell(value_64))
                    finally:
                        _roots.heap.poll()
                    value_66 = _roots.keep(local_t2p_l6199_e23fdbe53c_64)
                    value_67 = _roots.keep(value_66)
                if value_59 is not None:
                    raise value_59
                value_60._cell(1).value = value_67
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_2978ff89f7 = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_2978ff89f7(state, local_t2p_l6200_3728d71615_0, local_t2p_l6201_9e9ad5638a_1, local_t2p_l6202_37afa10676_2, local_t2p_l6203_413ec9eed4_3, local_t2p_l6204_98ec5b9c5f_4, local_t2p_l6205_7804cefe6d_5, local_t2p_l6206_81fd9314b8_6):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_2978ff89f7"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_2978ff89f7, unit_6ae9d39a37b1, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_2978ff89f7:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_2978ff89f7 = True
    with state._heap.frame(state, (local_t2p_l6200_3728d71615_0, local_t2p_l6201_9e9ad5638a_1, local_t2p_l6202_37afa10676_2, local_t2p_l6203_413ec9eed4_3, local_t2p_l6204_98ec5b9c5f_4, local_t2p_l6205_7804cefe6d_5, local_t2p_l6206_81fd9314b8_6,)) as _roots:
        try:
            try:
                value_8 = local_t2p_l6201_9e9ad5638a_1.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = local_t2p_l6202_37afa10676_2.get()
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
                value_15 = value_11.cells[value_14].get()
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                local_t2p_l6207_f8b2ecca90_16 = _roots.bind(_Cell(value_16))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_18 = local_t2p_l6207_f8b2ecca90_16.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 == 1
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_21)
                        _roots.operands[0].append(value_21)
                        return value_21
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l6207_f8b2ecca90_16.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_24)
                value_26 = _roots.keep(not (value_25))
                if value_26:
                    with _roots.heap.statement_context:
                        value_27 = _Cell("t2p: browser noncallable EventHandler reporting needs its native callback diagnostic")
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_27)
                        _roots.operands[-1].append(value_28)
                        _roots.operands[0].append(value_28)
                        return value_28
                else:
                    pass
            with _roots.heap.statement_context:
                value_29 = local_t2p_l6207_f8b2ecca90_16.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l6201_9e9ad5638a_1.get()
                _roots.operands[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _roots.operands[-1].append(value_33)
                value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                _roots.operands[-1].append(value_34)
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l6206_81fd9314b8_6.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_31, value_36, value_38)
                _roots.operands[-1].append(value_39)
                local_t2p_l6208_86c09f50de_39 = _roots.bind(_Cell(value_39))
            with _roots.heap.statement_context:
                value_41 = local_t2p_l6208_86c09f50de_39.get()
                _roots.operands[-1].append(value_41)
                value_42 = _storage._read_tag_37f69ecb266d05(value_41, _roots.operands[-1])
                value_43 = value_42 == 2
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l6208_86c09f50de_39.get()
                    _roots.operands[-1].append(value_45)
                    if value_45.tag != 2:
                        raise PortableFault(1, None)
                    value_46 = value_45._read(0)
                    value_47 = _roots.keep(not (value_46))
                    value_44 = value_47
                if value_44:
                    with _roots.heap.statement_context:
                        value_48 = local_t2p_l6200_3728d71615_0.get()
                        _roots.operands[-1].append(value_48)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = local_t2p_l6206_81fd9314b8_6.get()
                        _roots.operands[-1].append(value_52)
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        _roots.operands[-1].append(value_53)
                        value_54 = _roots.keep(0.0)
                        if math.isnan(value_54):
                            value_54 = 0
                        elif math.isinf(value_54):
                            value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                        else:
                            value_54 = int(value_54)
                        value_55 = int(value_54) & ((1 << 64) - 1)
                        if value_55 < 0 or value_55 >= len(value_53.cells):
                            raise PortableFault(1, None)
                        value_56 = value_53.cells[value_55].get()
                        _roots.operands[-1].append(value_56)
                        value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_51, value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_60)
                else:
                    pass
            with _roots.heap.statement_context:
                value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_d75ef18391 = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_d75ef18391(state, local_t2p_l6209_35c971d0eb_0, local_t2p_l6210_03ff6ea5c9_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_d75ef18391"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_d75ef18391, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_d75ef18391:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_d75ef18391 = True
    with state._heap.frame(state, (local_t2p_l6209_35c971d0eb_0, local_t2p_l6210_03ff6ea5c9_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("Failed to construct 'MessageChannel': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _roots.operands[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_1f98a38237(state, local_t2p_l6211_e9c476ead8_0, local_t2p_l6212_4b5d2f00ab_1, local_t2p_l6213_dc96cee669_2):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_1f98a38237"
    with state._heap.frame(state, (local_t2p_l6211_e9c476ead8_0, local_t2p_l6212_4b5d2f00ab_1, local_t2p_l6213_dc96cee669_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6211_e9c476ead8_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_browser_ports_ts_open_2668____b03ffaa10e(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l6211_e9c476ead8_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_ports_ts_fresh_2774____a5b3df9615(state, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l6214_0b9959b441_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l6211_e9c476ead8_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_ports_ts_fresh_2774____a5b3df9615(state, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l6215_f7f59dc81c_13 = _roots.bind(_Cell(value_13))
            try:
                value_15 = None
                try:
                    value_17 = local_t2p_l6214_0b9959b441_9.get()
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                value_20 = local_t2p_l6215_f7f59dc81c_13.get()
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = (value_21._fields[2].get() if value_21._addressed & (1 << 2) else value_21._fields[2])
                if value_15 is not None:
                    raise value_15
                value_16._cell(3).value = value_22
            finally:
                _roots.heap.poll()
            try:
                value_23 = None
                try:
                    value_25 = local_t2p_l6215_f7f59dc81c_13.get()
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                value_28 = local_t2p_l6214_0b9959b441_9.get()
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                if value_23 is not None:
                    raise value_23
                value_24._cell(3).value = value_30
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_31 = local_t2p_l6212_4b5d2f00ab_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._read_tag_37f69ecb266d05(value_31, _roots.operands[-1])
                value_33 = value_32 == 6
                if value_33:
                    try:
                        value_34 = None
                        try:
                            value_36 = local_t2p_l6212_4b5d2f00ab_1.get()
                            if value_36.tag != 6:
                                raise PortableFault(1, None)
                            value_37 = value_36._read(0)
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            value_35 = value_38
                        except PortableFault as value_39:
                            value_34 = value_39
                            value_35 = None
                        if value_34 is not None:
                            raise value_34
                        value_35._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = local_t2p_l6211_e9c476ead8_0.get()
                _roots.operands[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _roots.operands[-1].append(value_41)
                value_42 = (value_41._fields[2].get() if value_41._addressed & (1 << 2) else value_41._fields[2])
                _roots.operands[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _roots.operands[-1].append(value_43)
                with _roots.heap.scope_context:
                    try:
                        value_44 = local_t2p_l6212_4b5d2f00ab_1.get()
                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                        value_46 = local_t2p_l6214_0b9959b441_9.get()
                        value_47 = local_t2p_l6215_f7f59dc81c_13.get()
                        value_48 = Type_t2p_rt_browser_ports_ts_Channel_1222____9cdd8689de(value_45, value_46, value_47)
                        local_t2p_l6216_e3f5550d7e_48 = _roots.bind(_Cell(value_48))
                    finally:
                        _roots.heap.poll()
                    value_50 = _roots.keep(local_t2p_l6216_e3f5550d7e_48)
                    value_51 = _roots.keep(value_50)
                value_52 = _roots.keep(value_43.capacity)
                try:
                    value_43.cells.append(_Cell(value_51))
                    value_53 = _roots.keep(len(value_43.cells))
                    value_43.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                    if value_43.capacity != value_52:
                        value_43.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_54 = local_t2p_l6212_4b5d2f00ab_1.get()
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[0].append(value_55)
                return value_55
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_61ac40be9c = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_61ac40be9c(state, local_t2p_l6217_a38fa8112f_0, local_t2p_l6218_e0c20059d9_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_61ac40be9c"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_61ac40be9c, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_61ac40be9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_61ac40be9c = True
    with state._heap.frame(state, (local_t2p_l6217_a38fa8112f_0, local_t2p_l6218_e0c20059d9_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("Illegal constructor")
                _roots.operands[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_8e478a4f05 = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_8e478a4f05(state, local_t2p_l6219_5f016e8350_0, local_t2p_l6220_c3407b22d3_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_8e478a4f05"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_8e478a4f05, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_8e478a4f05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_8e478a4f05 = True
    with state._heap.frame(state, (local_t2p_l6219_5f016e8350_0, local_t2p_l6220_c3407b22d3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("Failed to construct 'MessagePort': Illegal constructor")
                _roots.operands[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_e0a83201d1(state, local_t2p_l6221_c61fbb334e_0, local_t2p_l6222_26858ad79b_1, local_t2p_l6223_94d16c3d1c_2, local_t2p_l6224_2da8b65d40_3):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_e0a83201d1"
    with state._heap.frame(state, (local_t2p_l6221_c61fbb334e_0, local_t2p_l6222_26858ad79b_1, local_t2p_l6223_94d16c3d1c_2, local_t2p_l6224_2da8b65d40_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6221_c61fbb334e_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6223_94d16c3d1c_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_ports_ts_channel_2163____06bcca2554(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l6225_839fc4116e_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6222_26858ad79b_1.get()
                value_13 = value_12 == "port1"
                if value_13:
                    value_15 = local_t2p_l6225_839fc4116e_10.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                    _roots.operands[-1].append(value_19)
                    value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                    _roots.operands[-1].append(value_20)
                    value_14 = value_20
                else:
                    value_21 = local_t2p_l6225_839fc4116e_10.get()
                    _roots.operands[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                    _roots.operands[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_14 = value_26
                _roots.operands[0].append(value_14)
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_676c1b7634(state, local_t2p_l6226_de3416b131_0, local_t2p_l6227_a261e05bee_1, local_t2p_l6228_2b96927eaa_2, local_t2p_l6229_c54c80e097_3):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_676c1b7634"
    with state._heap.frame(state, (local_t2p_l6226_de3416b131_0, local_t2p_l6227_a261e05bee_1, local_t2p_l6228_2b96927eaa_2, local_t2p_l6229_c54c80e097_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6226_de3416b131_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6228_2b96927eaa_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_ports_ts_port_1941____f8dc890c0a(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _roots.operands[-1].append(value_11)
                value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l6227_a261e05bee_1.get()
                value_15 = _roots.keep(value_14)
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_13.cells):
                    raise PortableFault(1, None)
                value_17 = value_13.cells[value_16].get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_68_35d4f37749 = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_68_35d4f37749(state, local_t2p_l6230_fd67e717fd_0, local_t2p_l6231_b27167efae_1, local_t2p_l6232_634a09f3a9_2, local_t2p_l6233_7ba1ab34af_3):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_68_35d4f37749"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_68_35d4f37749, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_68_35d4f37749:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_68_35d4f37749 = True
    with state._heap.frame(state, (local_t2p_l6230_fd67e717fd_0, local_t2p_l6231_b27167efae_1, local_t2p_l6232_634a09f3a9_2, local_t2p_l6233_7ba1ab34af_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6230_fd67e717fd_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6232_634a09f3a9_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_ports_ts_port_1941____f8dc890c0a(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l6234_4d36006db0_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6230_fd67e717fd_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_ports_ts_open_2668____b03ffaa10e(state, value_13)
            with _roots.heap.statement_context:
                value_15 = local_t2p_l6230_fd67e717fd_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l6234_4d36006db0_10.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l6231_b27167efae_1.get()
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l6233_7ba1ab34af_3.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(0.0)
                _roots.operands[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_22, value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = fn_t2p_rt_browser_ports_ts_handler_3637____8316d9480a(state, value_16, value_18, value_20, value_25)
            with _roots.heap.statement_context:
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_388daedadd = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_388daedadd(state, local_t2p_l6235_1dcd85f26c_0, local_t2p_l6236_08bc91a1e9_1, local_t2p_l6237_abbfd0bd7d_2):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_388daedadd"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_388daedadd, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_388daedadd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_388daedadd = True
    with state._heap.frame(state, (local_t2p_l6235_1dcd85f26c_0, local_t2p_l6236_08bc91a1e9_1, local_t2p_l6237_abbfd0bd7d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6235_1dcd85f26c_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6236_08bc91a1e9_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_ports_ts_port_1941____f8dc890c0a(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l6238_639404409c_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l6235_1dcd85f26c_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_ports_ts_open_2668____b03ffaa10e(state, value_12)
            with _roots.heap.statement_context:
                value_14 = local_t2p_l6238_639404409c_9.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = fn_t2p_rt_browser_ports_ts_start_3228____b7ef828c22(state, value_15)
            with _roots.heap.statement_context:
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_72_293cd8906d = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_72_293cd8906d(state, local_t2p_l6239_325ec038f4_0, local_t2p_l6240_f95bc8cd60_1, local_t2p_l6241_93a3db1c0e_2):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_72_293cd8906d"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_72_293cd8906d, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_72_293cd8906d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_72_293cd8906d = True
    with state._heap.frame(state, (local_t2p_l6239_325ec038f4_0, local_t2p_l6240_f95bc8cd60_1, local_t2p_l6241_93a3db1c0e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6239_325ec038f4_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6240_f95bc8cd60_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_ports_ts_port_1941____f8dc890c0a(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l6242_0f3e9f2cd1_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l6239_325ec038f4_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_ports_ts_open_2668____b03ffaa10e(state, value_12)
            with _roots.heap.statement_context:
                value_14 = local_t2p_l6239_325ec038f4_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l6242_0f3e9f2cd1_9.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_rt_browser_ports_ts_close_3325____e04d776a86(state, value_15, value_17)
            with _roots.heap.statement_context:
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_74_c3833e0dff = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_74_c3833e0dff(state, local_t2p_l6243_ca3ae49ea7_0, local_t2p_l6244_e26f7ff7cf_1, local_t2p_l6245_01f462cd09_2, local_t2p_l6246_cf97d302ca_3):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_74_c3833e0dff"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_74_c3833e0dff, unit_15889def3e77, unit_557cc4ea44b0, unit_73e301235121, unit_8bbb157562b1, unit_8e554d95005e, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_74_c3833e0dff:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_74_c3833e0dff = True
    with state._heap.frame(state, (local_t2p_l6243_ca3ae49ea7_0, local_t2p_l6244_e26f7ff7cf_1, local_t2p_l6245_01f462cd09_2, local_t2p_l6246_cf97d302ca_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6243_ca3ae49ea7_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6245_01f462cd09_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_ports_ts_port_1941____f8dc890c0a(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l6247_14d0fd7388_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6243_ca3ae49ea7_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_ports_ts_open_2668____b03ffaa10e(state, value_13)
            try:
                local_t2p_l6248_2170c3a652_14 = "Failed to execute 'postMessage' on 'MessagePort': "
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_16 = local_t2p_l6246_cf97d302ca_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(1.0)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l6248_2170c3a652_14
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_17, value_18, value_20)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l6246_cf97d302ca_3.get()
                _roots.operands[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _roots.operands[-1].append(value_23)
                value_24 = _roots.keep(len(value_23.cells))
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                value_27 = value_26 > 1.0
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l6246_cf97d302ca_3.get()
                    _roots.operands[-1].append(value_29)
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _roots.keep(1.0)
                    if math.isnan(value_31):
                        value_31 = 0
                    elif math.isinf(value_31):
                        value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                    else:
                        value_31 = int(value_31)
                    value_32 = int(value_31) & ((1 << 64) - 1)
                    if value_32 < 0 or value_32 >= len(value_30.cells):
                        raise PortableFault(1, None)
                    value_33 = value_30.cells[value_32].get()
                    _roots.operands[-1].append(value_33)
                    value_34 = _storage._read_tag_37f69ecb266d05(value_33, _roots.operands[-1])
                    value_35 = value_34 != 0
                    value_28 = value_35
                if value_28:
                    with _roots.heap.statement_context:
                        value_36 = _Cell("t2p: browser port transfer/options need their original WebIDL protocol")
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_36)
                        _roots.operands[-1].append(value_37)
                        raise _Return(value_37)
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l6247_14d0fd7388_10.get()
                _roots.operands[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _roots.operands[-1].append(value_39)
                value_40 = (value_39._fields[4].get() if value_39._addressed & (1 << 4) else value_39._fields[4])
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l6247_14d0fd7388_10.get()
                    _roots.operands[-1].append(value_42)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _roots.operands[-1].append(value_43)
                    value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                    value_45 = value_44 < 0.0
                    value_41 = value_45
                if value_41:
                    with _roots.heap.statement_context:
                        value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_46)
                        raise _Return(value_46)
                else:
                    pass
            try:
                value_47 = local_t2p_l6247_14d0fd7388_10.get()
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                value_49 = (value_48._fields[3].get() if value_48._addressed & (1 << 3) else value_48._fields[3])
                local_t2p_l6249_84d9916c0c_49 = value_49
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_51 = local_t2p_l6246_cf97d302ca_3.get()
                _roots.operands[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _roots.operands[-1].append(value_52)
                value_53 = _roots.keep(0.0)
                if math.isnan(value_53):
                    value_53 = 0
                elif math.isinf(value_53):
                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                else:
                    value_53 = int(value_53)
                value_54 = int(value_53) & ((1 << 64) - 1)
                if value_54 < 0 or value_54 >= len(value_52.cells):
                    raise PortableFault(1, None)
                value_55 = value_52.cells[value_54].get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_f62f0deb74(state, value_57)
                _roots.operands[-1].append(value_58)
                local_t2p_l6250_24f45a259e_58 = _roots.bind(_Cell(value_58))
            with _roots.heap.statement_context:
                value_60 = local_t2p_l6250_24f45a259e_58.get()
                _roots.operands[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _roots.operands[-1].append(value_61)
                value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                value_63 = _roots.keep(not (value_62))
                if value_63:
                    with _roots.heap.statement_context:
                        value_64 = local_t2p_l6250_24f45a259e_58.get()
                        _roots.operands[-1].append(value_64)
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                        value_67 = value_66 == "Cannot clone object of unsupported type."
                        if value_67:
                            with _roots.heap.statement_context:
                                value_68 = _Cell("t2p: browser host-object clone diagnostics need their original interface")
                                _roots.operands[-1].append(value_68)
                                value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_68)
                                _roots.operands[-1].append(value_69)
                                raise _Return(value_69)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_70 = local_t2p_l6244_e26f7ff7cf_1.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell("DataCloneError")
                        _roots.operands[-1].append(value_72)
                        value_73 = local_t2p_l6248_2170c3a652_14
                        value_74 = local_t2p_l6250_24f45a259e_58.get()
                        _roots.operands[-1].append(value_74)
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74.get()
                        _roots.operands[-1].append(value_75)
                        value_76 = (value_75._fields[2].get() if value_75._addressed & (1 << 2) else value_75._fields[2])
                        value_77 = value_73 + value_76
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db(state, value_71, value_72, value_78)
                        _roots.operands[-1].append(value_79)
                        raise _Thrown("_exception_37f69ecb266d05", value_79, True)
                else:
                    pass
            with _roots.heap.statement_context:
                value_80 = local_t2p_l6247_14d0fd7388_10.get()
                _roots.operands[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _roots.operands[-1].append(value_81)
                value_82 = (value_81._fields[4].get() if value_81._addressed & (1 << 4) else value_81._fields[4])
                value_83 = value_82
                if not value_82:
                    value_84 = local_t2p_l6247_14d0fd7388_10.get()
                    _roots.operands[-1].append(value_84)
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84.get()
                    _roots.operands[-1].append(value_85)
                    value_86 = (value_85._fields[3].get() if value_85._addressed & (1 << 3) else value_85._fields[3])
                    value_87 = local_t2p_l6249_84d9916c0c_49
                    value_88 = value_86 != value_87
                    value_83 = value_88
                if value_83:
                    with _roots.heap.statement_context:
                        value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_89)
                        raise _Return(value_89)
                else:
                    pass
            with _roots.heap.statement_context:
                value_90 = local_t2p_l6243_ca3ae49ea7_0.get()
                _roots.operands[-1].append(value_90)
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90.get()
                _roots.operands[-1].append(value_91)
                value_92 = (value_91._fields[4].get() if value_91._addressed & (1 << 4) else value_91._fields[4])
                _roots.operands[-1].append(value_92)
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                _roots.operands[-1].append(value_93)
                with _roots.heap.scope_context:
                    try:
                        value_94 = local_t2p_l6249_84d9916c0c_49
                        value_95 = local_t2p_l6250_24f45a259e_58.get()
                        if value_95 is None:
                            raise PortableFault(1, None)
                        value_96 = value_95.get()
                        value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                        value_98 = Type_t2p_rt_browser_ports_ts_Packet_1306____0f56027842(value_94, value_97)
                        local_t2p_l6251_4561e5f72d_98 = _roots.bind(_Cell(value_98))
                    finally:
                        _roots.heap.poll()
                    value_100 = _roots.keep(local_t2p_l6251_4561e5f72d_98)
                    value_101 = _roots.keep(value_100)
                value_102 = _roots.keep(value_93.capacity)
                try:
                    value_93.cells.append(_Cell(value_101))
                    value_103 = _roots.keep(len(value_93.cells))
                    value_93.capacity = value_102 if value_103 <= value_102 else max(value_103, max(1, value_102 * 2))
                    if value_93.capacity != value_102:
                        value_93.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_104 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeSignal_685___1f41927476(state)
            with _roots.heap.statement_context:
                value_105 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_105)
                raise _Return(value_105)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_86_0a0d32b00b = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_86_0a0d32b00b(state, local_t2p_l6252_95add26d2c_0, local_t2p_l6253_861af21cf2_1, local_t2p_l6254_63ad7718ea_2, local_t2p_l6255_61f04f4f02_3):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_86_0a0d32b00b"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_86_0a0d32b00b, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_86_0a0d32b00b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_86_0a0d32b00b = True
    with state._heap.frame(state, (local_t2p_l6252_95add26d2c_0, local_t2p_l6253_861af21cf2_1, local_t2p_l6254_63ad7718ea_2, local_t2p_l6255_61f04f4f02_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6252_95add26d2c_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6254_63ad7718ea_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_ports_ts_message_2403____5a0b4b746b(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l6256_48c2c389f6_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6253_861af21cf2_1.get()
                value_13 = value_12 == "data"
                if value_13:
                    value_15 = local_t2p_l6256_48c2c389f6_10.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _roots.operands[-1].append(value_18)
                    value_14 = value_18
                else:
                    value_19 = local_t2p_l6253_861af21cf2_1.get()
                    value_20 = value_19 == "ports"
                    if value_20:
                        value_22 = local_t2p_l6256_48c2c389f6_10.get()
                        _roots.operands[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                        _roots.operands[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _roots.operands[-1].append(value_25)
                        value_21 = value_25
                    else:
                        value_26 = local_t2p_l6253_861af21cf2_1.get()
                        value_27 = value_26 == "source"
                        if value_27:
                            value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                            _roots.operands[-1].append(value_29)
                            value_28 = value_29
                        else:
                            value_30 = _Cell("")
                            _roots.operands[-1].append(value_30)
                            value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_30)
                            _roots.operands[-1].append(value_31)
                            value_28 = value_31
                        value_21 = value_28
                    value_14 = value_21
                _roots.operands[0].append(value_14)
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_91_77a9f540e9 = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_91_77a9f540e9(state, local_t2p_l6257_6463b6b031_0, local_t2p_l6258_5860ca55ca_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_91_77a9f540e9"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_91_77a9f540e9, unit_15889def3e77, unit_6ae9d39a37b1, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_b33da46ed721, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_91_77a9f540e9:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_91_77a9f540e9 = True
    with state._heap.frame(state, (local_t2p_l6257_6463b6b031_0, local_t2p_l6258_5860ca55ca_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe(state)
            try:
                value_4 = -(1.0)
                local_t2p_l6259_bacbc054ca_4 = value_4
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6260_c933b56b4c_5 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = local_t2p_l6260_c933b56b4c_5
                            value_8 = local_t2p_l6257_6463b6b031_0.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_7 < value_14
                            value_16 = value_15
                            if value_15:
                                value_17 = local_t2p_l6259_bacbc054ca_4
                                value_18 = value_17 < 0.0
                                value_16 = value_18
                            value_19 = value_16
                        finally:
                            _roots.heap.poll()
                        if not value_19:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_20 = local_t2p_l6257_6463b6b031_0.get()
                                _roots.operands[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                                _roots.operands[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = local_t2p_l6257_6463b6b031_0.get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = (value_25._fields[4].get() if value_25._addressed & (1 << 4) else value_25._fields[4])
                                _roots.operands[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = local_t2p_l6260_c933b56b4c_5
                                value_29 = _roots.keep(value_28)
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
                                _roots.operands[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                value_34 = _roots.keep(value_33)
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_23.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_23.cells[value_35].get()
                                _roots.operands[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                                if value_38:
                                    try:
                                        value_39 = local_t2p_l6260_c933b56b4c_5
                                        local_t2p_l6259_bacbc054ca_4 = value_39
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_40 = local_t2p_l6260_c933b56b4c_5
                                value_41 = value_40 + 1.0
                                local_t2p_l6260_c933b56b4c_5 = value_41
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_42 = local_t2p_l6259_bacbc054ca_4
                value_43 = value_42 < 0.0
                if value_43:
                    with _roots.heap.statement_context:
                        value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_44)
                        raise _Return(value_44)
                else:
                    pass
            try:
                value_45 = local_t2p_l6257_6463b6b031_0.get()
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                value_47 = (value_46._fields[4].get() if value_46._addressed & (1 << 4) else value_46._fields[4])
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                value_49 = local_t2p_l6259_bacbc054ca_4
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
                value_52 = value_48.cells[value_51].get()
                local_t2p_l6261_7b2fc3383d_52 = _roots.bind(_Cell(value_52))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_54 = _Vector([], 0)
                        local_t2p_l6262_cca46fd89e_54 = _roots.bind(_Cell(value_54))
                    finally:
                        _roots.heap.poll()
                    value_56 = _roots.keep(local_t2p_l6262_cca46fd89e_54)
                    value_57 = _roots.keep(value_56)
                local_t2p_l6263_902f47f3b0_57 = _roots.bind(_Cell(value_57))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6264_453cf0ff26_58 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_60 = local_t2p_l6264_453cf0ff26_58
                            value_61 = local_t2p_l6257_6463b6b031_0.get()
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_63 = (value_62._fields[4].get() if value_62._addressed & (1 << 4) else value_62._fields[4])
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63.get()
                            value_65 = len(value_64.cells)
                            value_66 = int(value_65) & ((1 << 64) - 1)
                            value_67 = float(value_66)
                            value_68 = value_60 < value_67
                            value_69 = value_68
                        finally:
                            _roots.heap.poll()
                        if not value_69:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_70 = local_t2p_l6264_453cf0ff26_58
                                value_71 = local_t2p_l6259_bacbc054ca_4
                                value_72 = value_70 != value_71
                                if value_72:
                                    with _roots.heap.statement_context:
                                        value_73 = local_t2p_l6263_902f47f3b0_57.get()
                                        _roots.operands[-1].append(value_73)
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _roots.operands[-1].append(value_74)
                                        value_75 = local_t2p_l6257_6463b6b031_0.get()
                                        _roots.operands[-1].append(value_75)
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_76 = value_75.get()
                                        _roots.operands[-1].append(value_76)
                                        value_77 = (value_76._fields[4].get() if value_76._addressed & (1 << 4) else value_76._fields[4])
                                        _roots.operands[-1].append(value_77)
                                        if value_77 is None:
                                            raise PortableFault(1, None)
                                        value_78 = value_77.get()
                                        _roots.operands[-1].append(value_78)
                                        value_79 = local_t2p_l6264_453cf0ff26_58
                                        value_80 = _roots.keep(value_79)
                                        if math.isnan(value_80):
                                            value_80 = 0
                                        elif math.isinf(value_80):
                                            value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                                        else:
                                            value_80 = int(value_80)
                                        value_81 = int(value_80) & ((1 << 64) - 1)
                                        if value_81 < 0 or value_81 >= len(value_78.cells):
                                            raise PortableFault(1, None)
                                        value_82 = value_78.cells[value_81].get()
                                        _roots.operands[-1].append(value_82)
                                        value_83 = _roots.keep(value_74.capacity)
                                        try:
                                            value_74.cells.append(_Cell(value_82))
                                            value_84 = _roots.keep(len(value_74.cells))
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
                            try:
                                value_85 = local_t2p_l6264_453cf0ff26_58
                                value_86 = value_85 + 1.0
                                local_t2p_l6264_453cf0ff26_58 = value_86
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_87 = None
                try:
                    value_89 = local_t2p_l6257_6463b6b031_0.get()
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89.get()
                    value_88 = value_90
                except PortableFault as value_91:
                    value_87 = value_91
                    value_88 = None
                value_92 = local_t2p_l6263_902f47f3b0_57.get()
                if value_87 is not None:
                    raise value_87
                value_88._cell(4).value = value_92
            finally:
                _roots.heap.poll()
            try:
                value_93 = local_t2p_l6257_6463b6b031_0.get()
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95.get()
                value_97 = local_t2p_l6261_7b2fc3383d_52.get()
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97.get()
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
                value_102 = value_96.cells[value_101].get()
                local_t2p_l6265_71da0ec888_102 = _roots.bind(_Cell(value_102))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_104 = local_t2p_l6257_6463b6b031_0.get()
                _roots.operands[-1].append(value_104)
                if value_104 is None:
                    raise PortableFault(1, None)
                value_105 = value_104.get()
                _roots.operands[-1].append(value_105)
                value_106 = (value_105._fields[0].get() if value_105._addressed & (1 << 0) else value_105._fields[0])
                _roots.operands[-1].append(value_106)
                value_107 = _Cell(value_106)
                _roots.operands[-1].append(value_107)
                value_108 = _Cell("MessageEvent")
                _roots.operands[-1].append(value_108)
                value_109 = _Cell("message")
                _roots.operands[-1].append(value_109)
                value_110 = _Cell(False)
                _roots.operands[-1].append(value_110)
                value_111 = _Cell(False)
                _roots.operands[-1].append(value_111)
                value_112 = _Cell(False)
                _roots.operands[-1].append(value_112)
                value_113 = _Cell(True)
                _roots.operands[-1].append(value_113)
                value_114 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_107, value_108, value_109, value_110, value_111, value_112, value_113)
                _roots.operands[-1].append(value_114)
                local_t2p_l6266_e2b8a06d0c_114 = _roots.bind(_Cell(value_114))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_116 = _Vector([], 0)
                        local_t2p_l6267_3b5669b2c8_116 = _roots.bind(_Cell(value_116))
                    finally:
                        _roots.heap.poll()
                    value_118 = _roots.keep(local_t2p_l6267_3b5669b2c8_116)
                    value_119 = _roots.keep(value_118)
                value_120 = _Cell(value_119)
                _roots.operands[-1].append(value_120)
                value_121 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_120)
                _roots.operands[-1].append(value_121)
                local_t2p_l6268_4601fe3912_121 = _roots.bind(_Cell(value_121))
            with _roots.heap.statement_context:
                value_123 = local_t2p_l6268_4601fe3912_121.get()
                _roots.operands[-1].append(value_123)
                value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                _roots.operands[-1].append(value_124)
                value_125 = _Cell(value_124)
                _roots.operands[-1].append(value_125)
                value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayFreeze_51675____38e2ceb4b3(state, value_125)
            with _roots.heap.statement_context:
                value_127 = local_t2p_l6266_e2b8a06d0c_114.get()
                _roots.operands[-1].append(value_127)
                if value_127 is None:
                    raise PortableFault(1, None)
                value_128 = value_127.get()
                _roots.operands[-1].append(value_128)
                value_129 = (value_128._fields[3].get() if value_128._addressed & (1 << 3) else value_128._fields[3])
                _roots.operands[-1].append(value_129)
                value_130 = _storage._read_tag_37f69ecb266d05(value_129, _roots.operands[-1])
                value_131 = value_130 == 6
                if value_131:
                    with _roots.heap.statement_context:
                        value_132 = local_t2p_l6257_6463b6b031_0.get()
                        _roots.operands[-1].append(value_132)
                        if value_132 is None:
                            raise PortableFault(1, None)
                        value_133 = value_132.get()
                        _roots.operands[-1].append(value_133)
                        value_134 = (value_133._fields[3].get() if value_133._addressed & (1 << 3) else value_133._fields[3])
                        _roots.operands[-1].append(value_134)
                        value_135 = local_t2p_l6266_e2b8a06d0c_114.get()
                        _roots.operands[-1].append(value_135)
                        if value_135 is None:
                            raise PortableFault(1, None)
                        value_136 = value_135.get()
                        _roots.operands[-1].append(value_136)
                        value_137 = (value_136._fields[3].get() if value_136._addressed & (1 << 3) else value_136._fields[3])
                        _roots.operands[-1].append(value_137)
                        if value_137.tag != 6:
                            raise PortableFault(1, None)
                        value_138 = value_137._read(0)
                        _roots.operands[-1].append(value_138)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_139 = local_t2p_l6266_e2b8a06d0c_114.get()
                                        _roots.operands[-1].append(value_139)
                                        if value_139 is None:
                                            raise PortableFault(1, None)
                                        value_140 = value_139.get()
                                        _roots.operands[-1].append(value_140)
                                        value_141 = (value_140._fields[3].get() if value_140._addressed & (1 << 3) else value_140._fields[3])
                                        _roots.operands[-1].append(value_141)
                                        value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                                        _roots.operands[-1].append(value_142)
                                        value_143 = local_t2p_l6261_7b2fc3383d_52.get()
                                        _roots.operands[-1].append(value_143)
                                        if value_143 is None:
                                            raise PortableFault(1, None)
                                        value_144 = value_143.get()
                                        _roots.operands[-1].append(value_144)
                                        value_145 = (value_144._fields[1].get() if value_144._addressed & (1 << 1) else value_144._fields[1])
                                        _roots.operands[-1].append(value_145)
                                        value_146 = _Cell(value_145)
                                        _roots.operands[-1].append(value_146)
                                        value_147 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_99_9b339c4217(state, value_146)
                                        _roots.operands[-1].append(value_147)
                                        value_148 = local_t2p_l6268_4601fe3912_121.get()
                                        _roots.operands[-1].append(value_148)
                                        value_149 = _storage._copy_37f69ecb266d05(value_148, False)
                                        _roots.operands[-1].append(value_149)
                                        value_150 = _roots.keep(Type_t2p_rt_browser_ports_ts_Message_1382____3bcefc0324(value_142, value_147, value_149))
                                        local_t2p_l6269_c7218f3067_150 = _roots.bind(_Cell(value_150))
                                    value_152 = _roots.keep(local_t2p_l6269_c7218f3067_150)
                                    value_153 = _roots.keep(value_152)
                                value_154 = _Cell(value_153)
                                _roots.operands[-1].append(value_154)
                                value_155 = _roots.keep(_Vector([value_154], 1))
                                local_t2p_l6270_83671160af_155 = _roots.bind(_Cell(value_155))
                            value_157 = _roots.keep(local_t2p_l6270_83671160af_155)
                            value_158 = _roots.keep(value_157)
                        if not isinstance(value_134, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_134.check(state._heap, value_138, 1, "t2p: invalid weak-table handle")
                        value_134.set_entry(value_138, value_158)
                else:
                    pass
            with _roots.heap.statement_context:
                value_159 = local_t2p_l6258_5860ca55ca_1.get()
                _roots.operands[-1].append(value_159)
                if value_159 is None:
                    raise PortableFault(1, None)
                value_159.value = True
            with _roots.heap.statement_context:
                value_160 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_162 = local_t2p_l6265_71da0ec888_102.get()
                            _roots.operands[-1].append(value_162)
                            if value_162 is None:
                                raise PortableFault(1, None)
                            value_163 = value_162.get()
                            _roots.operands[-1].append(value_163)
                            value_164 = (value_163._fields[1].get() if value_163._addressed & (1 << 1) else value_163._fields[1])
                            _roots.operands[-1].append(value_164)
                            value_165 = _Cell(value_164)
                            _roots.operands[-1].append(value_165)
                            value_166 = local_t2p_l6266_e2b8a06d0c_114.get()
                            _roots.operands[-1].append(value_166)
                            value_167 = _Cell(value_166)
                            _roots.operands[-1].append(value_167)
                            def value_168():
                                def invoke():
                                    return unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe(state)
                                def clone():
                                    return value_168()
                                return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe), (state, ))
                            value_169 = _roots.keep(value_168())
                            value_170 = _Cell(value_169)
                            _roots.operands[-1].append(value_170)
                            value_171 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_df473f9670(state, value_165, value_167, value_170)
                    except _Thrown as value_161:
                        raise
                except BaseException as value_161:
                    value_160 = value_161
                if not isinstance(value_160, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_160):
                            with _roots.heap.statement_context:
                                value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe(state)
                    except BaseException as value_161:
                        value_160 = value_161
                if value_160 is not None:
                    raise value_160
            with _roots.heap.statement_context:
                value_173 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_173)
                raise _Return(value_173)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_ports_ts_noMessages_1726__e35b57c1c3(state):
    "Generated function: fn_t2p_rt_browser_ports_ts_noMessages_1726__e35b57c1c3"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45816_956c5192ad_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45816_956c5192ad_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_ports_ts_t2p_u7432705f727_46208650e0(state):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_u7432705f727_46208650e0"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_browser_ports_ts_noMessages_1726__e35b57c1c3(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
