# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_focus_ts_FocusData_631____ca9cd5da98(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363636663633373537333566373437335f733436366636333735373334343631373436313566333633333331"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_related_e0f86f8ffc(self):
        return self._cell(0)

    @property
    def _slot_view_2bcb43cbc8(self):
        return self._cell(1)

class Type_t2p_rt_browser_focus_ts_JsBrowserFocus_9_d9e9e5e551(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363636663633373537333566373437335f73346137333432373236663737373336353732343636663633373537333566333933373338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_focused_b0185429c6(self):
        return self._cell(1)

    @property
    def _slot_documentFocused_d198396906(self):
        return self._cell(2)

    @property
    def _slot_hostKnown_e90acde604(self):
        return self._cell(3)

    @property
    def _slot_changing_da729f24e4(self):
        return self._cell(4)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(5)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(6)

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(7)

_linked_fn_t2p_rt_browser_focus_ts_connected_1235___4195d5259a = False
def fn_t2p_rt_browser_focus_ts_connected_1235___4195d5259a(state, local_t2p_l6625_666ae533e4_0, local_t2p_l6626_321d13c9ec_1) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_connected_1235___4195d5259a"
    global _linked_fn_t2p_rt_browser_focus_ts_connected_1235___4195d5259a, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_connected_1235___4195d5259a:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_connected_1235___4195d5259a = True
    with state._heap.frame(state, (local_t2p_l6625_666ae533e4_0, local_t2p_l6626_321d13c9ec_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_3 = local_t2p_l6626_321d13c9ec_1.get()
                        value_4 = value_3 >= 0.0
                        value_5 = value_4
                    finally:
                        _roots.heap.poll()
                    if not value_5:
                        break
                    try:
                        with _roots.heap.statement_context:
                            value_6 = local_t2p_l6626_321d13c9ec_1.get()
                            value_7 = value_6 == 0.0
                            if value_7:
                                try:
                                    return True
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_8 = local_t2p_l6625_666ae533e4_0.get()
                            _roots.operands[-1].append(value_8)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            _roots.operands[-1].append(value_9)
                            value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                            _roots.operands[-1].append(value_10)
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            _roots.operands[-1].append(value_11)
                            value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                            _roots.operands[-1].append(value_12)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            _roots.operands[-1].append(value_13)
                            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = local_t2p_l6626_321d13c9ec_1.get()
                            value_17 = _Cell(value_16)
                            _roots.operands[-1].append(value_17)
                            value_18 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_15, value_17)
                            _roots.operands[-1].append(value_18)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                            local_t2p_l6626_321d13c9ec_1.value = value_20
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
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_active_1411____ad47dc0992 = False
def fn_t2p_rt_browser_focus_ts_active_1411____ad47dc0992(state, local_t2p_l6627_e6ec1351c5_0):
    "Generated function: fn_t2p_rt_browser_focus_ts_active_1411____ad47dc0992"
    global _linked_fn_t2p_rt_browser_focus_ts_active_1411____ad47dc0992, unit_51fda80c043a, unit_557cc4ea44b0, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_active_1411____ad47dc0992:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_active_1411____ad47dc0992 = True
    with state._heap.frame(state, (local_t2p_l6627_e6ec1351c5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l6627_e6ec1351c5_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_6)
                        _roots.operands[0].append(value_6)
                        return value_6
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = local_t2p_l6627_e6ec1351c5_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = value_9 >= 0.0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l6627_e6ec1351c5_0.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _roots.operands[-1].append(value_13)
                    value_14 = local_t2p_l6627_e6ec1351c5_0.get()
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = fn_t2p_rt_browser_focus_ts_connected_1235___4195d5259a(state, value_13, value_17)
                    value_11 = value_18
                if value_11:
                    with _roots.heap.statement_context:
                        value_19 = local_t2p_l6627_e6ec1351c5_0.get()
                        _roots.operands[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                        _roots.operands[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l6627_e6ec1351c5_0.get()
                        _roots.operands[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_24, value_28)
                        _roots.operands[-1].append(value_29)
                        _roots.operands[0].append(value_29)
                        return value_29
                else:
                    pass
            try:
                value_30 = local_t2p_l6627_e6ec1351c5_0.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                local_t2p_l6628_0c0c57ada7_36 = _roots.bind(_Cell(value_36))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_38 = local_t2p_l6628_0c0c57ada7_36.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(0.0)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell("html")
                _roots.operands[-1].append(value_41)
                value_42 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__a8c14193b1(state, value_39, value_40, value_41)
                local_t2p_l6629_aa00f124e4_42 = value_42
            with _roots.heap.statement_context:
                value_44 = local_t2p_l6627_e6ec1351c5_0.get()
                _roots.operands[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _roots.operands[-1].append(value_45)
                value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                _roots.operands[-1].append(value_46)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _roots.operands[-1].append(value_47)
                value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l6629_aa00f124e4_42
                value_51 = value_50 < 0.0
                if value_51:
                    value_53 = _roots.keep(-(1.0))
                    value_52 = value_53
                else:
                    value_54 = local_t2p_l6628_0c0c57ada7_36.get()
                    _roots.operands[-1].append(value_54)
                    value_55 = _Cell(value_54)
                    _roots.operands[-1].append(value_55)
                    value_56 = local_t2p_l6629_aa00f124e4_42
                    value_57 = _Cell(value_56)
                    _roots.operands[-1].append(value_57)
                    value_58 = _Cell("body")
                    _roots.operands[-1].append(value_58)
                    value_59 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__a8c14193b1(state, value_55, value_57, value_58)
                    value_52 = value_59
                value_60 = _Cell(value_52)
                _roots.operands[-1].append(value_60)
                value_61 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_49, value_60)
                _roots.operands[-1].append(value_61)
                _roots.operands[0].append(value_61)
                return value_61
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_data_1765____65545ce500 = False
def fn_t2p_rt_browser_focus_ts_data_1765____65545ce500(state, local_t2p_l6630_327dc096d0_0, local_t2p_l6631_25d184094d_1):
    "Generated function: fn_t2p_rt_browser_focus_ts_data_1765____65545ce500"
    global _linked_fn_t2p_rt_browser_focus_ts_data_1765____65545ce500, unit_51fda80c043a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_focus_ts_data_1765____65545ce500:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_focus_ts_data_1765____65545ce500 = True
    with state._heap.frame(state, (local_t2p_l6630_327dc096d0_0, local_t2p_l6631_25d184094d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6631_25d184094d_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_6 = local_t2p_l6630_327dc096d0_0.get()
                            _roots.operands[-1].append(value_6)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            _roots.operands[-1].append(value_7)
                            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                            _roots.operands[-1].append(value_8)
                            value_9 = local_t2p_l6631_25d184094d_1.get()
                            _roots.operands[-1].append(value_9)
                            if value_9.tag != 6:
                                raise PortableFault(1, None)
                            value_10 = value_9._read(0)
                            _roots.operands[-1].append(value_10)
                            value_11 = state.global_t2p_rt_browser_focus_ts_missing_938____398cbe536f.get()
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
                            local_t2p_l6632_eb0fd42407_14 = _roots.bind(_Cell(value_14))
                        with _roots.heap.statement_context:
                            value_16 = local_t2p_l6632_eb0fd42407_14.get()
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
                                    value_22 = local_t2p_l6632_eb0fd42407_14.get()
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_30)
                        value_31 = _roots.keep(Type_t2p_rt_browser_focus_ts_FocusData_631____ca9cd5da98(value_29, value_30))
                        local_t2p_l6633_5dc962b70f_31 = _roots.bind(_Cell(value_31))
                    value_33 = _roots.keep(local_t2p_l6633_5dc962b70f_31)
                    value_34 = _roots.keep(value_33)
                _roots.operands[0].append(value_34)
                return value_34
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_event_2034____36dbaeb2a5 = False
def fn_t2p_rt_browser_focus_ts_event_2034____36dbaeb2a5(state, local_t2p_l6634_edf577b3a3_0, local_t2p_l6635_109bdacd54_1, local_t2p_l6636_1ddbc12240_2, local_t2p_l6637_b4f278170d_3) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_event_2034____36dbaeb2a5"
    global _linked_fn_t2p_rt_browser_focus_ts_event_2034____36dbaeb2a5, unit_557cc4ea44b0, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_focus_ts_event_2034____36dbaeb2a5:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_focus_ts_event_2034____36dbaeb2a5 = True
    with state._heap.frame(state, (local_t2p_l6634_edf577b3a3_0, local_t2p_l6635_109bdacd54_1, local_t2p_l6636_1ddbc12240_2, local_t2p_l6637_b4f278170d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6634_edf577b3a3_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("FocusEvent")
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l6636_1ddbc12240_2.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l6636_1ddbc12240_2.get()
                value_13 = value_12 == "focusin"
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l6636_1ddbc12240_2.get()
                    value_16 = value_15 == "focusout"
                    value_14 = value_16
                value_17 = _Cell(value_14)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(True)
                _roots.operands[-1].append(value_20)
                value_21 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_8, value_9, value_11, value_17, value_18, value_19, value_20)
                _roots.operands[-1].append(value_21)
                local_t2p_l6638_7d213eda16_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l6634_edf577b3a3_0.get()
                        _roots.operands[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                        _roots.operands[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l6637_b4f278170d_3.get()
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_28, value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = local_t2p_l6634_edf577b3a3_0.get()
                        _roots.operands[-1].append(value_32)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                        _roots.operands[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                        _roots.operands[-1].append(value_36)
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _roots.operands[-1].append(value_37)
                        value_38 = _roots.keep(Type_t2p_rt_browser_focus_ts_FocusData_631____ca9cd5da98(value_31, value_37))
                        local_t2p_l6639_336b099077_38 = _roots.bind(_Cell(value_38))
                    value_40 = _roots.keep(local_t2p_l6639_336b099077_38)
                    value_41 = _roots.keep(value_40)
                local_t2p_l6640_b8a4db76c5_41 = _roots.bind(_Cell(value_41))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_43 = local_t2p_l6640_b8a4db76c5_41.get()
                        value_44 = _Cell(value_43)
                        value_45 = _Vector([value_44], 1)
                        local_t2p_l6641_6c9dbc84c6_45 = _roots.bind(_Cell(value_45))
                    finally:
                        _roots.heap.poll()
                    value_47 = _roots.keep(local_t2p_l6641_6c9dbc84c6_45)
                    value_48 = _roots.keep(value_47)
                local_t2p_l6642_31f0c89b7e_48 = _roots.bind(_Cell(value_48))
            with _roots.heap.statement_context:
                value_50 = local_t2p_l6638_7d213eda16_21.get()
                _roots.operands[-1].append(value_50)
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _roots.operands[-1].append(value_51)
                value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                _roots.operands[-1].append(value_52)
                value_53 = _storage._read_tag_37f69ecb266d05(value_52, _roots.operands[-1])
                value_54 = value_53 == 6
                if value_54:
                    with _roots.heap.statement_context:
                        value_55 = local_t2p_l6634_edf577b3a3_0.get()
                        _roots.operands[-1].append(value_55)
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _roots.operands[-1].append(value_56)
                        value_57 = (value_56._fields[6].get() if value_56._addressed & (1 << 6) else value_56._fields[6])
                        _roots.operands[-1].append(value_57)
                        value_58 = local_t2p_l6638_7d213eda16_21.get()
                        _roots.operands[-1].append(value_58)
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58.get()
                        _roots.operands[-1].append(value_59)
                        value_60 = (value_59._fields[3].get() if value_59._addressed & (1 << 3) else value_59._fields[3])
                        _roots.operands[-1].append(value_60)
                        if value_60.tag != 6:
                            raise PortableFault(1, None)
                        value_61 = value_60._read(0)
                        _roots.operands[-1].append(value_61)
                        value_62 = local_t2p_l6642_31f0c89b7e_48.get()
                        _roots.operands[-1].append(value_62)
                        if not isinstance(value_57, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_57.check(state._heap, value_61, 1, "t2p: invalid weak-table handle")
                        value_57.set_entry(value_61, value_62)
                else:
                    pass
            with _roots.heap.statement_context:
                value_63 = local_t2p_l6634_edf577b3a3_0.get()
                _roots.operands[-1].append(value_63)
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _roots.operands[-1].append(value_64)
                value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = local_t2p_l6634_edf577b3a3_0.get()
                _roots.operands[-1].append(value_67)
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _roots.operands[-1].append(value_68)
                value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                _roots.operands[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _roots.operands[-1].append(value_70)
                value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = local_t2p_l6635_109bdacd54_1.get()
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_72, value_74)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = local_t2p_l6638_7d213eda16_21.get()
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_66, value_76, value_78)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_a5918c0eb2 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_a5918c0eb2(state, local_t2p_l6643_51806e7c14_0, local_t2p_l6644_8922bd0a90_1) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_a5918c0eb2"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_a5918c0eb2, unit_73e301235121, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_a5918c0eb2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_a5918c0eb2 = True
    with state._heap.frame(state, (local_t2p_l6643_51806e7c14_0, local_t2p_l6644_8922bd0a90_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6643_51806e7c14_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = _roots.keep(not (value_5))
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("t2p: document focus owner is retired")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                        _roots.operands[-1].append(value_8)
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l6644_8922bd0a90_1.get()
                value_10 = _roots.keep(-(1.0))
                value_11 = value_9 < value_10
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l6644_8922bd0a90_1.get()
                    if 1.0 == 0.0:
                        value_14 = float('nan')
                    else:
                        try:
                            value_14 = math.fmod(value_13, 1.0)
                        except ValueError:
                            value_14 = float('nan')
                    value_15 = value_14 != 0.0
                    value_12 = value_15
                if value_12:
                    with _roots.heap.statement_context:
                        value_16 = _Cell("t2p: native focus selection requires an owned element index or no element")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_16)
                        _roots.operands[-1].append(value_17)
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l6644_8922bd0a90_1.get()
                value_19 = value_18 >= 0.0
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l6643_51806e7c14_0.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = local_t2p_l6644_8922bd0a90_1.get()
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = fn_t2p_rt_browser_focus_ts_connected_1235___4195d5259a(state, value_22, value_24)
                    value_26 = _roots.keep(not (value_25))
                    value_27 = value_26
                    if not value_26:
                        value_28 = local_t2p_l6643_51806e7c14_0.get()
                        _roots.operands[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                        _roots.operands[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                        _roots.operands[-1].append(value_32)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = local_t2p_l6644_8922bd0a90_1.get()
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_35, value_37)
                        _roots.operands[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                        value_41 = value_40 == ""
                        value_27 = value_41
                    value_20 = value_27
                if value_20:
                    with _roots.heap.statement_context:
                        value_42 = _Cell("t2p: native focus selection must name a connected element")
                        _roots.operands[-1].append(value_42)
                        value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_42)
                        _roots.operands[-1].append(value_43)
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_44 = local_t2p_l6644_8922bd0a90_1.get()
                value_45 = local_t2p_l6643_51806e7c14_0.get()
                _roots.operands[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _roots.operands[-1].append(value_46)
                value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                value_48 = value_44 == value_47
                if value_48:
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_49 = local_t2p_l6643_51806e7c14_0.get()
                _roots.operands[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _roots.operands[-1].append(value_50)
                value_51 = (value_50._fields[4].get() if value_50._addressed & (1 << 4) else value_50._fields[4])
                if value_51:
                    with _roots.heap.statement_context:
                        value_52 = _Cell("t2p: reentrant focus selection requires its native transition protocol")
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_52)
                        _roots.operands[-1].append(value_53)
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            try:
                value_54 = None
                try:
                    value_56 = local_t2p_l6643_51806e7c14_0.get()
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    value_55 = value_57
                except PortableFault as value_58:
                    value_54 = value_58
                    value_55 = None
                if value_54 is not None:
                    raise value_54
                value_55._cell(4).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_59 = _roots.keep(None)
                try:
                    try:
                        try:
                            value_61 = local_t2p_l6643_51806e7c14_0.get()
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                            local_t2p_l6645_7b0f1d6f7b_63 = value_63
                        finally:
                            _roots.heap.poll()
                        try:
                            value_65 = None
                            try:
                                value_67 = local_t2p_l6643_51806e7c14_0.get()
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67.get()
                                value_66 = value_68
                            except PortableFault as value_69:
                                value_65 = value_69
                                value_66 = None
                            value_70 = -(1.0)
                            if value_65 is not None:
                                raise value_65
                            value_66._cell(1).value = value_70
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_71 = local_t2p_l6643_51806e7c14_0.get()
                            _roots.operands[-1].append(value_71)
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            _roots.operands[-1].append(value_72)
                            value_73 = (value_72._fields[2].get() if value_72._addressed & (1 << 2) else value_72._fields[2])
                            value_74 = value_73
                            if value_73:
                                value_75 = local_t2p_l6645_7b0f1d6f7b_63
                                value_76 = value_75 >= 0.0
                                value_74 = value_76
                            if value_74:
                                with _roots.heap.statement_context:
                                    value_77 = local_t2p_l6643_51806e7c14_0.get()
                                    _roots.operands[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _roots.operands[-1].append(value_78)
                                    value_79 = local_t2p_l6645_7b0f1d6f7b_63
                                    value_80 = _Cell(value_79)
                                    _roots.operands[-1].append(value_80)
                                    value_81 = _Cell("blur")
                                    _roots.operands[-1].append(value_81)
                                    value_82 = local_t2p_l6644_8922bd0a90_1.get()
                                    value_83 = _Cell(value_82)
                                    _roots.operands[-1].append(value_83)
                                    value_84 = fn_t2p_rt_browser_focus_ts_event_2034____36dbaeb2a5(state, value_78, value_80, value_81, value_83)
                                with _roots.heap.statement_context:
                                    value_85 = local_t2p_l6643_51806e7c14_0.get()
                                    _roots.operands[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = local_t2p_l6645_7b0f1d6f7b_63
                                    value_88 = _Cell(value_87)
                                    _roots.operands[-1].append(value_88)
                                    value_89 = _Cell("focusout")
                                    _roots.operands[-1].append(value_89)
                                    value_90 = local_t2p_l6644_8922bd0a90_1.get()
                                    value_91 = _Cell(value_90)
                                    _roots.operands[-1].append(value_91)
                                    value_92 = fn_t2p_rt_browser_focus_ts_event_2034____36dbaeb2a5(state, value_86, value_88, value_89, value_91)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_93 = local_t2p_l6644_8922bd0a90_1.get()
                            value_94 = value_93 >= 0.0
                            value_95 = value_94
                            if value_94:
                                value_96 = local_t2p_l6643_51806e7c14_0.get()
                                _roots.operands[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _roots.operands[-1].append(value_97)
                                value_98 = local_t2p_l6644_8922bd0a90_1.get()
                                value_99 = _Cell(value_98)
                                _roots.operands[-1].append(value_99)
                                value_100 = fn_t2p_rt_browser_focus_ts_connected_1235___4195d5259a(state, value_97, value_99)
                                value_101 = _roots.keep(not (value_100))
                                value_95 = value_101
                            if value_95:
                                with _roots.heap.statement_context:
                                    raise _Return(None)
                            else:
                                pass
                        try:
                            value_102 = None
                            try:
                                value_104 = local_t2p_l6643_51806e7c14_0.get()
                                if value_104 is None:
                                    raise PortableFault(1, None)
                                value_105 = value_104.get()
                                value_103 = value_105
                            except PortableFault as value_106:
                                value_102 = value_106
                                value_103 = None
                            value_107 = local_t2p_l6644_8922bd0a90_1.get()
                            if value_102 is not None:
                                raise value_102
                            value_103._cell(1).value = value_107
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_108 = local_t2p_l6643_51806e7c14_0.get()
                            _roots.operands[-1].append(value_108)
                            if value_108 is None:
                                raise PortableFault(1, None)
                            value_109 = value_108.get()
                            _roots.operands[-1].append(value_109)
                            value_110 = (value_109._fields[2].get() if value_109._addressed & (1 << 2) else value_109._fields[2])
                            value_111 = value_110
                            if value_110:
                                value_112 = local_t2p_l6644_8922bd0a90_1.get()
                                value_113 = value_112 >= 0.0
                                value_111 = value_113
                            if value_111:
                                with _roots.heap.statement_context:
                                    value_114 = local_t2p_l6643_51806e7c14_0.get()
                                    _roots.operands[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _roots.operands[-1].append(value_115)
                                    value_116 = local_t2p_l6644_8922bd0a90_1.get()
                                    value_117 = _Cell(value_116)
                                    _roots.operands[-1].append(value_117)
                                    value_118 = _Cell("focus")
                                    _roots.operands[-1].append(value_118)
                                    value_119 = local_t2p_l6645_7b0f1d6f7b_63
                                    value_120 = _Cell(value_119)
                                    _roots.operands[-1].append(value_120)
                                    value_121 = fn_t2p_rt_browser_focus_ts_event_2034____36dbaeb2a5(state, value_115, value_117, value_118, value_120)
                                with _roots.heap.statement_context:
                                    value_122 = local_t2p_l6643_51806e7c14_0.get()
                                    _roots.operands[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _roots.operands[-1].append(value_123)
                                    value_124 = local_t2p_l6644_8922bd0a90_1.get()
                                    value_125 = _Cell(value_124)
                                    _roots.operands[-1].append(value_125)
                                    value_126 = _Cell("focusin")
                                    _roots.operands[-1].append(value_126)
                                    value_127 = local_t2p_l6645_7b0f1d6f7b_63
                                    value_128 = _Cell(value_127)
                                    _roots.operands[-1].append(value_128)
                                    value_129 = fn_t2p_rt_browser_focus_ts_event_2034____36dbaeb2a5(state, value_123, value_125, value_126, value_128)
                            else:
                                pass
                    except _Thrown as value_60:
                        raise
                except BaseException as value_60:
                    value_59 = value_60
                if not isinstance(value_59, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_59):
                            try:
                                value_130 = None
                                try:
                                    value_132 = local_t2p_l6643_51806e7c14_0.get()
                                    if value_132 is None:
                                        raise PortableFault(1, None)
                                    value_133 = value_132.get()
                                    value_131 = value_133
                                except PortableFault as value_134:
                                    value_130 = value_134
                                    value_131 = None
                                if value_130 is not None:
                                    raise value_130
                                value_131._cell(4).value = False
                            finally:
                                _roots.heap.poll()
                    except BaseException as value_60:
                        value_59 = value_60
                if value_59 is not None:
                    raise value_59
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_e96a1b6fa5 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_e96a1b6fa5(state, local_t2p_l6646_355ed939ee_0, local_t2p_l6647_a0a1e320df_1, local_t2p_l6648_fafbde6f70_2) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_e96a1b6fa5"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_e96a1b6fa5, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_e96a1b6fa5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_e96a1b6fa5 = True
    with state._heap.frame(state, (local_t2p_l6646_355ed939ee_0, local_t2p_l6647_a0a1e320df_1, local_t2p_l6648_fafbde6f70_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6646_355ed939ee_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l6646_355ed939ee_0.get()
                    _roots.operands[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                    value_11 = value_10 >= 0.0
                    value_7 = value_11
                if value_7:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("t2p: document focus host is already bound")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                        _roots.operands[-1].append(value_13)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_14 = None
                try:
                    value_16 = local_t2p_l6646_355ed939ee_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                if value_14 is not None:
                    raise value_14
                value_15._cell(3).value = True
            finally:
                _roots.heap.poll()
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l6646_355ed939ee_0.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l6647_a0a1e320df_1.get()
                if value_19 is not None:
                    raise value_19
                value_20._cell(2).value = value_24
            finally:
                _roots.heap.poll()
            try:
                value_25 = None
                try:
                    value_27 = local_t2p_l6646_355ed939ee_0.get()
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                value_30 = local_t2p_l6648_fafbde6f70_2.get()
                if value_25 is not None:
                    raise value_25
                value_26._cell(7).value = value_30
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_e1aba513ff = False
def fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_e1aba513ff(state, local_t2p_l6649_73d6632e0d_0):
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_e1aba513ff"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_e1aba513ff, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_e1aba513ff:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_e1aba513ff = True
    with state._heap.frame(state, (local_t2p_l6649_73d6632e0d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l6649_73d6632e0d_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _roots.keep(-(1.0))
                        value_4 = _roots.keep(_WeakMap(state._heap))
                        def value_5():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_44_b137cb438a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_44_b137cb438a, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_44_b137cb438a), (state, ))
                        value_6 = _roots.keep(value_5())
                        value_7 = _roots.keep(Type_t2p_rt_browser_focus_ts_JsBrowserFocus_9_d9e9e5e551(value_2, value_3, False, False, False, True, value_4, value_6))
                        local_t2p_l6650_214ad90205_7 = _roots.bind(_Cell(value_7))
                    value_9 = _roots.keep(local_t2p_l6650_214ad90205_7)
                    value_10 = _roots.keep(value_9)
                local_t2p_l6651_04b37ae7a0_10 = _roots.bind(_Cell(value_10))
            try:
                value_12 = local_t2p_l6649_73d6632e0d_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                local_t2p_l6652_05922c53f5_14 = _roots.bind(_Cell(value_14))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_16 = local_t2p_l6652_05922c53f5_14.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("Document")
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_17, value_18, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell("Document.prototype")
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("activeElement")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("get")
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l6651_04b37ae7a0_10.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l6652_05922c53f5_14.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                def value_29(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_47_101be1c7ac(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        return value_29(value_31, value_33)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_47_101be1c7ac, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_47_101be1c7ac), (state, capture0, capture1,))
                value_34 = _roots.keep(value_29(value_26, value_28))
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_21, value_22, value_23, value_24, value_35)
                _roots.operands[-1].append(value_36)
            with _roots.heap.statement_context:
                value_37 = local_t2p_l6652_05922c53f5_14.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell("Document")
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(True)
                _roots.operands[-1].append(value_40)
                value_41 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_38, value_39, value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell("Document.prototype")
                _roots.operands[-1].append(value_43)
                value_44 = _Cell("hasFocus")
                _roots.operands[-1].append(value_44)
                value_45 = _Cell("value")
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l6651_04b37ae7a0_10.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l6652_05922c53f5_14.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                def value_50(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_9617d8730b(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        return value_50(value_52, value_54)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_9617d8730b, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_9617d8730b), (state, capture0, capture1,))
                value_55 = _roots.keep(value_50(value_47, value_49))
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_42, value_43, value_44, value_45, value_56)
                _roots.operands[-1].append(value_57)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_58 = _Cell("HTMLElement")
                        value_59 = _Cell("SVGElement")
                        value_60 = _Vector([value_58, value_59], 2)
                        local_t2p_l6653_4586a63925_60 = _roots.bind(_Cell(value_60))
                    finally:
                        _roots.heap.poll()
                    value_62 = _roots.keep(local_t2p_l6653_4586a63925_60)
                    value_63 = _roots.keep(value_62)
                local_t2p_l6654_d5b783adde_63 = _roots.bind(_Cell(value_63))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6655_39185951e8_64 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_66 = local_t2p_l6655_39185951e8_64
                            value_67 = local_t2p_l6654_d5b783adde_63.get()
                            if value_67 is None:
                                raise PortableFault(1, None)
                            value_68 = value_67.get()
                            value_69 = len(value_68.cells)
                            value_70 = int(value_69) & ((1 << 64) - 1)
                            value_71 = float(value_70)
                            value_72 = value_66 < value_71
                            value_73 = value_72
                        finally:
                            _roots.heap.poll()
                        if not value_73:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_74 = local_t2p_l6654_d5b783adde_63.get()
                                    if value_74 is None:
                                        raise PortableFault(1, None)
                                    value_75 = value_74.get()
                                    value_76 = local_t2p_l6655_39185951e8_64
                                    value_77 = value_76
                                    if math.isnan(value_77):
                                        value_77 = 0
                                    elif math.isinf(value_77):
                                        value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                    else:
                                        value_77 = int(value_77)
                                    value_78 = int(value_77) & ((1 << 64) - 1)
                                    if value_78 < 0 or value_78 >= len(value_75.cells):
                                        raise PortableFault(1, None)
                                    value_79 = value_75.cells[value_78].get()
                                    local_t2p_l6656_1697523cec_79 = value_79
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_81 = local_t2p_l6652_05922c53f5_14.get()
                                    _roots.operands[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _roots.operands[-1].append(value_82)
                                    value_83 = local_t2p_l6656_1697523cec_79
                                    value_84 = _Cell(value_83)
                                    _roots.operands[-1].append(value_84)
                                    value_85 = _Cell(True)
                                    _roots.operands[-1].append(value_85)
                                    value_86 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_82, value_84, value_85)
                                    _roots.operands[-1].append(value_86)
                                    local_t2p_l6657_3da0c8b737_86 = _roots.bind(_Cell(value_86))
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l6658_c350bedf52_87 = 0.0
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_89 = local_t2p_l6658_c350bedf52_87
                                                value_90 = value_89 < 2.0
                                                value_91 = value_90
                                            finally:
                                                _roots.heap.poll()
                                            if not value_91:
                                                break
                                            try:
                                                def value_92():
                                                    nonlocal local_t2p_l6655_39185951e8_64, local_t2p_l6656_1697523cec_79, local_t2p_l6658_c350bedf52_87
                                                    with _roots.heap.statement_context:
                                                        value_93 = local_t2p_l6658_c350bedf52_87
                                                        value_94 = value_93 == 0.0
                                                        if value_94:
                                                            value_95 = "focus"
                                                        else:
                                                            value_95 = "blur"
                                                        local_t2p_l6659_e402225c91_95 = value_95
                                                    with _roots.heap.statement_context:
                                                        value_97 = local_t2p_l6657_3da0c8b737_86.get()
                                                        _roots.operands[-1].append(value_97)
                                                        value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                                        _roots.operands[-1].append(value_98)
                                                        value_99 = _Cell(value_98)
                                                        _roots.operands[-1].append(value_99)
                                                        value_100 = local_t2p_l6656_1697523cec_79
                                                        value_101 = value_100 + ".prototype"
                                                        value_102 = _Cell(value_101)
                                                        _roots.operands[-1].append(value_102)
                                                        value_103 = local_t2p_l6659_e402225c91_95
                                                        value_104 = _Cell(value_103)
                                                        _roots.operands[-1].append(value_104)
                                                        value_105 = _Cell("value")
                                                        _roots.operands[-1].append(value_105)
                                                        value_106 = local_t2p_l6651_04b37ae7a0_10.get()
                                                        _roots.operands[-1].append(value_106)
                                                        value_107 = _Cell(value_106)
                                                        _roots.operands[-1].append(value_107)
                                                        value_108 = local_t2p_l6652_05922c53f5_14.get()
                                                        _roots.operands[-1].append(value_108)
                                                        value_109 = _Cell(value_108)
                                                        _roots.operands[-1].append(value_109)
                                                        value_110 = local_t2p_l6656_1697523cec_79
                                                        value_111 = _Cell(value_110)
                                                        _roots.operands[-1].append(value_111)
                                                        value_112 = local_t2p_l6659_e402225c91_95
                                                        value_113 = _Cell(value_112)
                                                        _roots.operands[-1].append(value_113)
                                                        def value_114(capture0, capture1, capture2, capture3):
                                                            def invoke(argument4, argument5):
                                                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_54_74be7d074d(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                                            def clone():
                                                                value_115 = capture0.get()
                                                                value_116 = _Cell(value_115)
                                                                value_117 = capture1.get()
                                                                value_118 = _Cell(value_117)
                                                                value_119 = capture2.get()
                                                                value_120 = _Cell(value_119)
                                                                value_121 = capture3.get()
                                                                value_122 = _Cell(value_121)
                                                                return value_114(value_116, value_118, value_120, value_122)
                                                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_54_74be7d074d, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_54_74be7d074d), (state, capture0, capture1, capture2, capture3,))
                                                        value_123 = _roots.keep(value_114(value_107, value_109, value_111, value_113))
                                                        value_124 = _Cell(value_123)
                                                        _roots.operands[-1].append(value_124)
                                                        value_125 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_99, value_102, value_104, value_105, value_124)
                                                        _roots.operands[-1].append(value_125)
                                                value_92()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_126():
                                                    nonlocal local_t2p_l6655_39185951e8_64, local_t2p_l6656_1697523cec_79, local_t2p_l6658_c350bedf52_87
                                                    try:
                                                        value_127 = local_t2p_l6658_c350bedf52_87
                                                        value_128 = value_127 + 1.0
                                                        local_t2p_l6658_c350bedf52_87 = value_128
                                                    finally:
                                                        _roots.heap.poll()
                                                value_126()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_129 = local_t2p_l6655_39185951e8_64
                                value_130 = value_129 + 1.0
                                local_t2p_l6655_39185951e8_64 = value_130
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_131 = local_t2p_l6652_05922c53f5_14.get()
                _roots.operands[-1].append(value_131)
                value_132 = _Cell(value_131)
                _roots.operands[-1].append(value_132)
                value_133 = _Cell("FocusEvent")
                _roots.operands[-1].append(value_133)
                value_134 = _Cell(True)
                _roots.operands[-1].append(value_134)
                value_135 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_132, value_133, value_134)
                _roots.operands[-1].append(value_135)
                value_136 = _Cell(value_135)
                _roots.operands[-1].append(value_136)
                value_137 = _Cell("FocusEvent.prototype")
                _roots.operands[-1].append(value_137)
                value_138 = _Cell("relatedTarget")
                _roots.operands[-1].append(value_138)
                value_139 = _Cell("get")
                _roots.operands[-1].append(value_139)
                value_140 = local_t2p_l6651_04b37ae7a0_10.get()
                _roots.operands[-1].append(value_140)
                value_141 = _Cell(value_140)
                _roots.operands[-1].append(value_141)
                def value_142(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_65_1ec4f5e45f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_143 = capture0.get()
                        value_144 = _Cell(value_143)
                        return value_142(value_144)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_65_1ec4f5e45f, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_65_1ec4f5e45f), (state, capture0,))
                value_145 = _roots.keep(value_142(value_141))
                value_146 = _Cell(value_145)
                _roots.operands[-1].append(value_146)
                value_147 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_136, value_137, value_138, value_139, value_146)
                _roots.operands[-1].append(value_147)
            with _roots.heap.statement_context:
                value_148 = local_t2p_l6652_05922c53f5_14.get()
                _roots.operands[-1].append(value_148)
                value_149 = _Cell(value_148)
                _roots.operands[-1].append(value_149)
                value_150 = _Cell("UIEvent")
                _roots.operands[-1].append(value_150)
                value_151 = _Cell(True)
                _roots.operands[-1].append(value_151)
                value_152 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_149, value_150, value_151)
                _roots.operands[-1].append(value_152)
                value_153 = _Cell(value_152)
                _roots.operands[-1].append(value_153)
                value_154 = _Cell("UIEvent.prototype")
                _roots.operands[-1].append(value_154)
                value_155 = _Cell("view")
                _roots.operands[-1].append(value_155)
                value_156 = _Cell("get")
                _roots.operands[-1].append(value_156)
                value_157 = local_t2p_l6651_04b37ae7a0_10.get()
                _roots.operands[-1].append(value_157)
                value_158 = _Cell(value_157)
                _roots.operands[-1].append(value_158)
                def value_159(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_67_4bc24828d1(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_160 = capture0.get()
                        value_161 = _Cell(value_160)
                        return value_159(value_161)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_67_4bc24828d1, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_67_4bc24828d1), (state, capture0,))
                value_162 = _roots.keep(value_159(value_158))
                value_163 = _Cell(value_162)
                _roots.operands[-1].append(value_163)
                value_164 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_153, value_154, value_155, value_156, value_163)
                _roots.operands[-1].append(value_164)
            with _roots.heap.statement_context:
                value_165 = local_t2p_l6652_05922c53f5_14.get()
                _roots.operands[-1].append(value_165)
                value_166 = _Cell(value_165)
                _roots.operands[-1].append(value_166)
                value_167 = _Cell("UIEvent")
                _roots.operands[-1].append(value_167)
                value_168 = _Cell(True)
                _roots.operands[-1].append(value_168)
                value_169 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_166, value_167, value_168)
                _roots.operands[-1].append(value_169)
                value_170 = _Cell(value_169)
                _roots.operands[-1].append(value_170)
                value_171 = _Cell("UIEvent.prototype")
                _roots.operands[-1].append(value_171)
                value_172 = _Cell("detail")
                _roots.operands[-1].append(value_172)
                value_173 = _Cell("get")
                _roots.operands[-1].append(value_173)
                value_174 = local_t2p_l6651_04b37ae7a0_10.get()
                _roots.operands[-1].append(value_174)
                value_175 = _Cell(value_174)
                _roots.operands[-1].append(value_175)
                def value_176(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_68_9154c9bb69(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_177 = capture0.get()
                        value_178 = _Cell(value_177)
                        return value_176(value_178)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_68_9154c9bb69, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_68_9154c9bb69), (state, capture0,))
                value_179 = _roots.keep(value_176(value_175))
                value_180 = _Cell(value_179)
                _roots.operands[-1].append(value_180)
                value_181 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_170, value_171, value_172, value_173, value_180)
                _roots.operands[-1].append(value_181)
            try:
                value_182 = local_t2p_l6652_05922c53f5_14.get()
                if value_182 is None:
                    raise PortableFault(1, None)
                value_183 = value_182.get()
                value_184 = (value_183._fields[0].get() if value_183._addressed & (1 << 0) else value_183._fields[0])
                if value_184 is None:
                    raise PortableFault(1, None)
                value_185 = value_184.get()
                value_186 = (value_185._fields[6].get() if value_185._addressed & (1 << 6) else value_185._fields[6])
                local_t2p_l6660_57194b37f9_186 = _roots.bind(_Cell(value_186))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_188 = _roots.keep(None)
                try:
                    value_190 = local_t2p_l6652_05922c53f5_14.get()
                    _roots.operands[-1].append(value_190)
                    if value_190 is None:
                        raise PortableFault(1, None)
                    value_191 = value_190.get()
                    _roots.operands[-1].append(value_191)
                    value_192 = (value_191._fields[0].get() if value_191._addressed & (1 << 0) else value_191._fields[0])
                    _roots.operands[-1].append(value_192)
                    if value_192 is None:
                        raise PortableFault(1, None)
                    value_193 = value_192.get()
                    _roots.operands[-1].append(value_193)
                    value_189 = value_193
                except PortableFault as value_194:
                    value_188 = value_194
                    value_189 = None
                value_195 = local_t2p_l6651_04b37ae7a0_10.get()
                _roots.operands[-1].append(value_195)
                value_196 = _Cell(value_195)
                _roots.operands[-1].append(value_196)
                value_197 = local_t2p_l6652_05922c53f5_14.get()
                _roots.operands[-1].append(value_197)
                value_198 = _Cell(value_197)
                _roots.operands[-1].append(value_198)
                value_199 = local_t2p_l6660_57194b37f9_186.get()
                _roots.operands[-1].append(value_199)
                value_200 = _Cell(value_199)
                _roots.operands[-1].append(value_200)
                def value_201(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_70_d86ee0d8f5(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_202 = capture0.get()
                        value_203 = _Cell(value_202)
                        value_204 = capture1.get()
                        value_205 = _Cell(value_204)
                        value_206 = capture2.get()
                        value_207 = value_206.clone() if value_206 is not None else None
                        value_208 = _Cell(value_207)
                        return value_201(value_203, value_205, value_208)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_70_d86ee0d8f5, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_70_d86ee0d8f5), (state, capture0, capture1, capture2,))
                value_209 = _roots.keep(value_201(value_196, value_198, value_200))
                if value_188 is not None:
                    raise value_188
                value_189._cell(6).value = value_209
            try:
                value_210 = local_t2p_l6652_05922c53f5_14.get()
                if value_210 is None:
                    raise PortableFault(1, None)
                value_211 = value_210.get()
                value_212 = (value_211._fields[0].get() if value_211._addressed & (1 << 0) else value_211._fields[0])
                if value_212 is None:
                    raise PortableFault(1, None)
                value_213 = value_212.get()
                value_214 = (value_213._fields[5].get() if value_213._addressed & (1 << 5) else value_213._fields[5])
                local_t2p_l6661_6b56c66e58_214 = _roots.bind(_Cell(value_214))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_216 = _roots.keep(None)
                try:
                    value_218 = local_t2p_l6652_05922c53f5_14.get()
                    _roots.operands[-1].append(value_218)
                    if value_218 is None:
                        raise PortableFault(1, None)
                    value_219 = value_218.get()
                    _roots.operands[-1].append(value_219)
                    value_220 = (value_219._fields[0].get() if value_219._addressed & (1 << 0) else value_219._fields[0])
                    _roots.operands[-1].append(value_220)
                    if value_220 is None:
                        raise PortableFault(1, None)
                    value_221 = value_220.get()
                    _roots.operands[-1].append(value_221)
                    value_217 = value_221
                except PortableFault as value_222:
                    value_216 = value_222
                    value_217 = None
                value_223 = local_t2p_l6651_04b37ae7a0_10.get()
                _roots.operands[-1].append(value_223)
                value_224 = _Cell(value_223)
                _roots.operands[-1].append(value_224)
                value_225 = local_t2p_l6652_05922c53f5_14.get()
                _roots.operands[-1].append(value_225)
                value_226 = _Cell(value_225)
                _roots.operands[-1].append(value_226)
                value_227 = local_t2p_l6661_6b56c66e58_214.get()
                _roots.operands[-1].append(value_227)
                value_228 = _Cell(value_227)
                _roots.operands[-1].append(value_228)
                def value_229(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_4e59210d45(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_230 = capture0.get()
                        value_231 = _Cell(value_230)
                        value_232 = capture1.get()
                        value_233 = _Cell(value_232)
                        value_234 = capture2.get()
                        value_235 = value_234.clone() if value_234 is not None else None
                        value_236 = _Cell(value_235)
                        return value_229(value_231, value_233, value_236)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_4e59210d45, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_4e59210d45), (state, capture0, capture1, capture2,))
                value_237 = _roots.keep(value_229(value_224, value_226, value_228))
                if value_216 is not None:
                    raise value_216
                value_217._cell(5).value = value_237
            try:
                value_238 = local_t2p_l6651_04b37ae7a0_10.get()
                _roots.operands[0].append(value_238)
                return value_238
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_focus_ts_jsBrowserFocusRe_93baf9b1f6(state, local_t2p_l6662_45695966bc_0) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocusRe_93baf9b1f6"
    with state._heap.frame(state, (local_t2p_l6662_45695966bc_0,)) as _roots:
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l6662_45695966bc_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(5).value = False
            finally:
                _roots.heap.poll()
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l6662_45695966bc_0.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = -(1.0)
                if value_7 is not None:
                    raise value_7
                value_8._cell(1).value = value_12
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_13 = _roots.keep(None)
                try:
                    value_15 = local_t2p_l6662_45695966bc_0.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = _roots.keep(_WeakMap(state._heap))
                if value_13 is not None:
                    raise value_13
                value_14._cell(6).value = value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_44_b137cb438a = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_44_b137cb438a(state, local_t2p_l6663_481ff3de0f_0, local_t2p_l6664_29d0a1e3b3_1, local_t2p_l6665_94c800fd10_2, local_t2p_l6666_370efd326b_3) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_44_b137cb438a"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_44_b137cb438a, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_44_b137cb438a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_44_b137cb438a = True
    with state._heap.frame(state, (local_t2p_l6663_481ff3de0f_0, local_t2p_l6664_29d0a1e3b3_1, local_t2p_l6665_94c800fd10_2, local_t2p_l6666_370efd326b_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("t2p: element focus requires native focusability and window ownership")
                _roots.operands[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_5)
                _roots.operands[-1].append(value_6)
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_47_101be1c7ac = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_47_101be1c7ac(state, local_t2p_l6667_a25078f51e_0, local_t2p_l6668_f53e30ccb1_1, local_t2p_l6669_7981fadbce_2, local_t2p_l6670_49d74933b4_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_47_101be1c7ac"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_47_101be1c7ac, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_47_101be1c7ac:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_47_101be1c7ac = True
    with state._heap.frame(state, (local_t2p_l6667_a25078f51e_0, local_t2p_l6668_f53e30ccb1_1, local_t2p_l6669_7981fadbce_2, local_t2p_l6670_49d74933b4_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6668_f53e30ccb1_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6669_7981fadbce_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("Document")
                _roots.operands[-1].append(value_10)
                value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_6, value_9, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6667_a25078f51e_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_focus_ts_active_1411____ad47dc0992(state, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_9617d8730b = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_9617d8730b(state, local_t2p_l6671_09e4787780_0, local_t2p_l6672_c899f9cbdb_1, local_t2p_l6673_992172eb0d_2, local_t2p_l6674_928052455f_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_9617d8730b"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_9617d8730b, unit_557cc4ea44b0, unit_73e301235121, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_9617d8730b:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_9617d8730b = True
    with state._heap.frame(state, (local_t2p_l6671_09e4787780_0, local_t2p_l6672_c899f9cbdb_1, local_t2p_l6673_992172eb0d_2, local_t2p_l6674_928052455f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6672_c899f9cbdb_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6673_992172eb0d_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("Document")
                _roots.operands[-1].append(value_10)
                value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_6, value_9, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6671_09e4787780_0.get()
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
                value_15 = _roots.keep(not (value_14))
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = _Cell("t2p: document.hasFocus requires native window activation")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_16)
                        _roots.operands[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l6671_09e4787780_0.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l6671_09e4787780_0.get()
                    _roots.operands[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                    value_21 = value_24
                value_25 = _Cell(value_21)
                _roots.operands[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_25)
                _roots.operands[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_54_74be7d074d = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_54_74be7d074d(state, local_t2p_l6675_8c14fe4d6a_0, local_t2p_l6676_cfdf0cb69b_1, local_t2p_l6677_9cc688e88f_2, local_t2p_l6678_08548a8ba5_3, local_t2p_l6679_2aad9bf2a2_4, local_t2p_l6680_2439fa06cc_5):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_54_74be7d074d"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_54_74be7d074d, unit_557cc4ea44b0, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_54_74be7d074d:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_54_74be7d074d = True
    with state._heap.frame(state, (local_t2p_l6675_8c14fe4d6a_0, local_t2p_l6676_cfdf0cb69b_1, local_t2p_l6677_9cc688e88f_2, local_t2p_l6678_08548a8ba5_3, local_t2p_l6679_2aad9bf2a2_4, local_t2p_l6680_2439fa06cc_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l6676_cfdf0cb69b_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l6679_2aad9bf2a2_4.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("Element")
                _roots.operands[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_8, value_11, value_12)
                local_t2p_l6681_06bae5d152_13 = value_13
            with _roots.heap.statement_context:
                value_15 = local_t2p_l6676_cfdf0cb69b_1.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l6681_06bae5d152_13
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_18, value_20)
                _roots.operands[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _roots.operands[-1].append(value_22)
                value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
                local_t2p_l6682_aafc46307c_23 = value_23
            with _roots.heap.statement_context:
                value_25 = local_t2p_l6682_aafc46307c_23
                value_26 = local_t2p_l6677_9cc688e88f_2.get()
                value_27 = value_26 == "HTMLElement"
                if value_27:
                    value_28 = "http://www.w3.org/1999/xhtml"
                else:
                    value_28 = "http://www.w3.org/2000/svg"
                value_29 = value_25 != value_28
                if value_29:
                    with _roots.heap.statement_context:
                        value_30 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_30)
                        _roots.operands[-1].append(value_31)
                        _roots.operands[0].append(value_31)
                        return value_31
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l6678_08548a8ba5_3.get()
                value_33 = value_32 == "blur"
                if value_33:
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l6681_06bae5d152_13
                        value_35 = local_t2p_l6675_8c14fe4d6a_0.get()
                        _roots.operands[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                        value_38 = value_34 == value_37
                        value_39 = value_38
                        if value_38:
                            value_40 = local_t2p_l6675_8c14fe4d6a_0.get()
                            _roots.operands[-1].append(value_40)
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = (value_41._fields[7].get() if value_41._addressed & (1 << 7) else value_41._fields[7])
                            _roots.operands[-1].append(value_42)
                            value_43 = local_t2p_l6681_06bae5d152_13
                            value_44 = _roots.keep(-(1.0))
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_45 = value_42.invoke(value_43, True, False, value_44)
                            value_39 = value_45
                        if value_39:
                            with _roots.heap.statement_context:
                                value_46 = local_t2p_l6675_8c14fe4d6a_0.get()
                                _roots.operands[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _roots.operands[-1].append(value_47)
                                value_48 = _roots.keep(-(1.0))
                                value_49 = _Cell(value_48)
                                _roots.operands[-1].append(value_49)
                                value_50 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_a5918c0eb2(state, value_47, value_49)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_51)
                        _roots.operands[0].append(value_51)
                        return value_51
                else:
                    pass
            try:
                local_t2p_l6683_b152b96698_51 = False
            finally:
                _roots.heap.poll()
            try:
                value_53 = -(1.0)
                local_t2p_l6684_18d16735b1_53 = value_53
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_55 = local_t2p_l6680_2439fa06cc_5.get()
                _roots.operands[-1].append(value_55)
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _roots.operands[-1].append(value_56)
                value_57 = _roots.keep(len(value_56.cells))
                value_58 = int(value_57) & ((1 << 64) - 1)
                value_59 = float(value_58)
                value_60 = value_59 != 0.0
                value_61 = value_60
                if value_60:
                    value_62 = local_t2p_l6680_2439fa06cc_5.get()
                    _roots.operands[-1].append(value_62)
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62.get()
                    _roots.operands[-1].append(value_63)
                    value_64 = _roots.keep(0.0)
                    if math.isnan(value_64):
                        value_64 = 0
                    elif math.isinf(value_64):
                        value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                    else:
                        value_64 = int(value_64)
                    value_65 = int(value_64) & ((1 << 64) - 1)
                    if value_65 < 0 or value_65 >= len(value_63.cells):
                        raise PortableFault(1, None)
                    value_66 = value_63.cells[value_65].get()
                    _roots.operands[-1].append(value_66)
                    value_67 = _storage._read_tag_37f69ecb266d05(value_66, _roots.operands[-1])
                    value_68 = value_67 != 1
                    value_61 = value_68
                value_69 = value_61
                if value_61:
                    value_70 = local_t2p_l6680_2439fa06cc_5.get()
                    _roots.operands[-1].append(value_70)
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    _roots.operands[-1].append(value_71)
                    value_72 = _roots.keep(0.0)
                    if math.isnan(value_72):
                        value_72 = 0
                    elif math.isinf(value_72):
                        value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                    else:
                        value_72 = int(value_72)
                    value_73 = int(value_72) & ((1 << 64) - 1)
                    if value_73 < 0 or value_73 >= len(value_71.cells):
                        raise PortableFault(1, None)
                    value_74 = value_71.cells[value_73].get()
                    _roots.operands[-1].append(value_74)
                    value_75 = _storage._read_tag_37f69ecb266d05(value_74, _roots.operands[-1])
                    value_76 = value_75 != 0
                    value_69 = value_76
                if value_69:
                    with _roots.heap.scope_context:
                        try:
                            value_77 = local_t2p_l6680_2439fa06cc_5.get()
                            if value_77 is None:
                                raise PortableFault(1, None)
                            value_78 = value_77.get()
                            value_79 = 0.0
                            if math.isnan(value_79):
                                value_79 = 0
                            elif math.isinf(value_79):
                                value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                            else:
                                value_79 = int(value_79)
                            value_80 = int(value_79) & ((1 << 64) - 1)
                            if value_80 < 0 or value_80 >= len(value_78.cells):
                                raise PortableFault(1, None)
                            value_81 = value_78.cells[value_80].get()
                            value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                            local_t2p_l6685_7a15bd9b62_82 = _roots.bind(_Cell(value_82))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_84 = local_t2p_l6685_7a15bd9b62_82.get()
                            _roots.operands[-1].append(value_84)
                            value_85 = _storage._read_tag_37f69ecb266d05(value_84, _roots.operands[-1])
                            value_86 = value_85 != 6
                            if value_86:
                                with _roots.heap.statement_context:
                                    value_87 = _Cell("t2p: primitive FocusOptions requires its original dictionary diagnostic")
                                    _roots.operands[-1].append(value_87)
                                    value_88 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_87)
                                    _roots.operands[-1].append(value_88)
                                    _roots.operands[0].append(value_88)
                                    return value_88
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_89 = local_t2p_l6685_7a15bd9b62_82.get()
                            _roots.operands[-1].append(value_89)
                            value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                            _roots.operands[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _roots.operands[-1].append(value_91)
                            value_92 = _Cell("focusVisible")
                            _roots.operands[-1].append(value_92)
                            value_93 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_91, value_92)
                            _roots.operands[-1].append(value_93)
                            local_t2p_l6686_fc7ea91523_93 = _roots.bind(_Cell(value_93))
                        with _roots.heap.statement_context:
                            value_95 = local_t2p_l6686_fc7ea91523_93.get()
                            _roots.operands[-1].append(value_95)
                            value_96 = _storage._read_tag_37f69ecb266d05(value_95, _roots.operands[-1])
                            value_97 = value_96 != 0
                            if value_97:
                                with _roots.heap.statement_context:
                                    value_98 = local_t2p_l6686_fc7ea91523_93.get()
                                    _roots.operands[-1].append(value_98)
                                    value_99 = _storage._copy_37f69ecb266d05(value_98, False)
                                    _roots.operands[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _roots.operands[-1].append(value_100)
                                    value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_100)
                                    if value_101:
                                        value_102 = 1.0
                                    else:
                                        value_102 = 0.0
                                    local_t2p_l6684_18d16735b1_53 = value_102
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_103 = local_t2p_l6685_7a15bd9b62_82.get()
                            _roots.operands[-1].append(value_103)
                            value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                            _roots.operands[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _roots.operands[-1].append(value_105)
                            value_106 = _Cell("preventScroll")
                            _roots.operands[-1].append(value_106)
                            value_107 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_105, value_106)
                            _roots.operands[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _roots.operands[-1].append(value_108)
                            value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_108)
                            local_t2p_l6683_b152b96698_51 = value_109
                else:
                    pass
            with _roots.heap.statement_context:
                value_110 = local_t2p_l6675_8c14fe4d6a_0.get()
                _roots.operands[-1].append(value_110)
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110.get()
                _roots.operands[-1].append(value_111)
                value_112 = (value_111._fields[7].get() if value_111._addressed & (1 << 7) else value_111._fields[7])
                _roots.operands[-1].append(value_112)
                value_113 = local_t2p_l6681_06bae5d152_13
                value_114 = local_t2p_l6683_b152b96698_51
                value_115 = local_t2p_l6684_18d16735b1_53
                if value_112 is None:
                    raise PortableFault(1, None)
                value_116 = value_112.invoke(value_113, False, value_114, value_115)
                if value_116:
                    with _roots.heap.statement_context:
                        value_117 = local_t2p_l6675_8c14fe4d6a_0.get()
                        _roots.operands[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _roots.operands[-1].append(value_118)
                        value_119 = local_t2p_l6681_06bae5d152_13
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        value_121 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_a5918c0eb2(state, value_118, value_120)
                else:
                    pass
            with _roots.heap.statement_context:
                value_122 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_122)
                _roots.operands[0].append(value_122)
                return value_122
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_65_1ec4f5e45f(state, local_t2p_l6687_0688b68b63_0, local_t2p_l6688_d77cc566c6_1, local_t2p_l6689_59ec7e5a22_2):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_65_1ec4f5e45f"
    with state._heap.frame(state, (local_t2p_l6687_0688b68b63_0, local_t2p_l6688_d77cc566c6_1, local_t2p_l6689_59ec7e5a22_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6687_0688b68b63_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6688_d77cc566c6_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_focus_ts_data_1765____65545ce500(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_67_4bc24828d1(state, local_t2p_l6690_5d76ec3ee3_0, local_t2p_l6691_b15ed15c37_1, local_t2p_l6692_6d98d546c8_2):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_67_4bc24828d1"
    with state._heap.frame(state, (local_t2p_l6690_5d76ec3ee3_0, local_t2p_l6691_b15ed15c37_1, local_t2p_l6692_6d98d546c8_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6690_5d76ec3ee3_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6691_b15ed15c37_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_focus_ts_data_1765____65545ce500(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_68_9154c9bb69 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_68_9154c9bb69(state, local_t2p_l6693_1568e2e876_0, local_t2p_l6694_e27c559b41_1, local_t2p_l6695_8aa007aaf4_2):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_68_9154c9bb69"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_68_9154c9bb69, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_68_9154c9bb69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_68_9154c9bb69 = True
    with state._heap.frame(state, (local_t2p_l6693_1568e2e876_0, local_t2p_l6694_e27c559b41_1, local_t2p_l6695_8aa007aaf4_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6693_1568e2e876_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6694_e27c559b41_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_focus_ts_data_1765____65545ce500(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
            with _roots.heap.statement_context:
                value_10 = _Cell(0.0)
                _roots.operands[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_70_d86ee0d8f5 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_70_d86ee0d8f5(state, local_t2p_l6696_d76fa28eb7_0, local_t2p_l6697_ad0359b3fb_1, local_t2p_l6698_9dca06a8aa_2, local_t2p_l6699_2ade193668_3) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_70_d86ee0d8f5"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_70_d86ee0d8f5, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_70_d86ee0d8f5:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_70_d86ee0d8f5 = True
    with state._heap.frame(state, (local_t2p_l6696_d76fa28eb7_0, local_t2p_l6697_ad0359b3fb_1, local_t2p_l6698_9dca06a8aa_2, local_t2p_l6699_2ade193668_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6698_9dca06a8aa_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6699_2ade193668_3.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6)
            try:
                value_8 = local_t2p_l6696_d76fa28eb7_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                local_t2p_l6700_e1f23c1dec_10 = value_10
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_12 = local_t2p_l6700_e1f23c1dec_10
                        value_13 = value_12 >= 0.0
                        value_14 = value_13
                    finally:
                        _roots.heap.poll()
                    if not value_14:
                        break
                    try:
                        with _roots.heap.statement_context:
                            value_15 = local_t2p_l6700_e1f23c1dec_10
                            value_16 = local_t2p_l6699_2ade193668_3.get()
                            value_17 = value_15 == value_16
                            if value_17:
                                with _roots.heap.statement_context:
                                    value_18 = local_t2p_l6696_d76fa28eb7_0.get()
                                    _roots.operands[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _roots.operands[-1].append(value_19)
                                    value_20 = _roots.keep(-(1.0))
                                    value_21 = _Cell(value_20)
                                    _roots.operands[-1].append(value_21)
                                    value_22 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_a5918c0eb2(state, value_19, value_21)
                                try:
                                    return None
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_23 = local_t2p_l6697_ad0359b3fb_1.get()
                            _roots.operands[-1].append(value_23)
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = local_t2p_l6700_e1f23c1dec_10
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_26, value_28)
                            _roots.operands[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = (value_30._fields[5].get() if value_30._addressed & (1 << 5) else value_30._fields[5])
                            local_t2p_l6700_e1f23c1dec_10 = value_31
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_4e59210d45 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_4e59210d45(state, local_t2p_l6701_b3ea44cd86_0, local_t2p_l6702_e989d83d40_1, local_t2p_l6703_7b0bdbe730_2, local_t2p_l6704_46f5013c8e_3, local_t2p_l6705_a9ea99bc5f_4) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_4e59210d45"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_4e59210d45, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_4e59210d45:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_4e59210d45 = True
    with state._heap.frame(state, (local_t2p_l6701_b3ea44cd86_0, local_t2p_l6702_e989d83d40_1, local_t2p_l6703_7b0bdbe730_2, local_t2p_l6704_46f5013c8e_3, local_t2p_l6705_a9ea99bc5f_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l6703_7b0bdbe730_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6704_46f5013c8e_3.get()
                value_8 = local_t2p_l6705_a9ea99bc5f_4.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_9 = value_6.invoke(value_7, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l6704_46f5013c8e_3.get()
                value_11 = local_t2p_l6701_b3ea44cd86_0.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = value_10 == value_13
                value_15 = value_14
                if value_14:
                    value_16 = local_t2p_l6705_a9ea99bc5f_4.get()
                    value_17 = value_16 == "disabled"
                    value_15 = value_17
                value_18 = value_15
                if value_15:
                    value_19 = local_t2p_l6702_e989d83d40_1.get()
                    _roots.operands[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = local_t2p_l6704_46f5013c8e_3.get()
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = local_t2p_l6705_a9ea99bc5f_4.get()
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_22, value_24, value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = value_27.tag
                    value_29 = value_28 != 1
                    value_18 = value_29
                if value_18:
                    with _roots.heap.statement_context:
                        value_30 = local_t2p_l6701_b3ea44cd86_0.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _roots.keep(-(1.0))
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_a5918c0eb2(state, value_31, value_33)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_focus_ts_missing_938___in_2fc83731ba(state):
    "Generated function: fn_t2p_rt_browser_focus_ts_missing_938___in_2fc83731ba"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45817_4a6a8bed84_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45817_4a6a8bed84_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_focus_ts_t2p_u7432705f727_90c2e33e8c(state):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_u7432705f727_90c2e33e8c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_browser_focus_ts_missing_938___in_2fc83731ba(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
