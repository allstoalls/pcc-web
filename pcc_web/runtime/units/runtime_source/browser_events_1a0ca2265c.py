# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_events_ts_JsBrowserEvents_740f7367bc(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663635373636353665373437333566373437335f7334613733343237323666373737333635373234353736363536653734373335663331333333363339"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_swapEvent_db698a9b9c(self):
        return self._cell(0)

    @property
    def _slot_dom_7e6e9877ff(self):
        return self._cell(1)

    @property
    def _slot_window_44ff7b02c8(self):
        return self._cell(2)

    @property
    def _slot_targets_26cafb9400(self):
        return self._cell(3)

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(4)

    @property
    def _slot_report_845e918313(self):
        return self._cell(5)

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(6)

    @property
    def _slot_signalCheck_f612fb1ad7(self):
        return self._cell(7)

    @property
    def _slot_signalListen_3227bf71d2(self):
        return self._cell(8)

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a = False
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, local_t2p_l4223_4dd8fc9f3e_0, local_t2p_l4224_475dc8e800_1):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a, unit_232313f05355, unit_51fda80c043a, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a = True
    with state._heap.frame(state, (local_t2p_l4223_4dd8fc9f3e_0, local_t2p_l4224_475dc8e800_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4225_3dad83616b_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l4225_3dad83616b_2
                            value_5 = local_t2p_l4223_4dd8fc9f3e_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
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
                                value_14 = local_t2p_l4223_4dd8fc9f3e_0.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l4225_3dad83616b_2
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
                                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                                _roots.operands[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = local_t2p_l4224_475dc8e800_1.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_25, value_28)
                                if value_29:
                                    try:
                                        value_30 = local_t2p_l4223_4dd8fc9f3e_0.get()
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_34 = local_t2p_l4225_3dad83616b_2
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
                                value_38 = local_t2p_l4225_3dad83616b_2
                                value_39 = value_38 + 1.0
                                local_t2p_l4225_3dad83616b_2 = value_39
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_40 = local_t2p_l4224_475dc8e800_1.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._read_tag_37f69ecb266d05(value_40, _roots.operands[-1])
                value_42 = value_41 == 6
                value_43 = value_42
                if value_42:
                    value_44 = local_t2p_l4224_475dc8e800_1.get()
                    _roots.operands[-1].append(value_44)
                    if value_44.tag != 6:
                        raise PortableFault(1, None)
                    value_45 = value_44._read(0)
                    _roots.operands[-1].append(value_45)
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    _roots.operands[-1].append(value_46)
                    value_47 = (value_46._fields[5].get() if value_46._addressed & (1 << 5) else value_46._fields[5])
                    _roots.operands[-1].append(value_47)
                    value_48 = _storage._copy_798546d244897c(value_47, False)
                    _roots.operands[-1].append(value_48)
                    value_49 = value_48.tag
                    value_50 = value_49 == 35
                    value_43 = value_50
                if value_43:
                    with _roots.heap.statement_context:
                        value_51 = local_t2p_l4223_4dd8fc9f3e_0.get()
                        _roots.operands[-1].append(value_51)
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = local_t2p_l4224_475dc8e800_1.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell("Node")
                        _roots.operands[-1].append(value_58)
                        value_59 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_54, value_57, value_58)
                    with _roots.heap.statement_context:
                        value_60 = local_t2p_l4223_4dd8fc9f3e_0.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = local_t2p_l4224_475dc8e800_1.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_61, value_64)
                        _roots.operands[-1].append(value_65)
                        _roots.operands[0].append(value_65)
                        return value_65
                else:
                    pass
            with _roots.heap.statement_context:
                value_66 = _Cell("Illegal invocation")
                _roots.operands[-1].append(value_66)
                value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_66)
                _roots.operands[-1].append(value_67)
            with _roots.heap.statement_context:
                value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = local_t2p_l4223_4dd8fc9f3e_0.get()
                _roots.operands[-1].append(value_70)
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                _roots.operands[-1].append(value_71)
                value_72 = (value_71._fields[5].get() if value_71._addressed & (1 << 5) else value_71._fields[5])
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf(state, value_69, value_73)
                _roots.operands[-1].append(value_74)
                _roots.operands[0].append(value_74)
                return value_74
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711 = False
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, local_t2p_l4226_8d368234c7_0, local_t2p_l4227_b88b0e01ce_1):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711 = True
    with state._heap.frame(state, (local_t2p_l4226_8d368234c7_0, local_t2p_l4227_b88b0e01ce_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4227_b88b0e01ce_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4226_8d368234c7_0.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf(state, value_5, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l4228_d14ce1e9de_10 = _roots.bind(_Cell(value_10))
            try:
                value_12 = None
                try:
                    value_14 = local_t2p_l4228_d14ce1e9de_10.get()
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    value_13 = value_15
                except PortableFault as value_16:
                    value_12 = value_16
                    value_13 = None
                value_17 = local_t2p_l4226_8d368234c7_0.get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                if value_12 is not None:
                    raise value_12
                value_13._cell(0).value = value_19
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_20 = local_t2p_l4226_8d368234c7_0.get()
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                _roots.operands[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l4228_d14ce1e9de_10.get()
                _roots.operands[-1].append(value_24)
                value_25 = _roots.keep(value_23.capacity)
                try:
                    value_23.cells.append(_Cell(value_24))
                    value_26 = _roots.keep(len(value_23.cells))
                    value_23.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
                    if value_23.capacity != value_25:
                        value_23.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_27 = local_t2p_l4228_d14ce1e9de_10.get()
                _roots.operands[0].append(value_27)
                return value_27
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd = False
def fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, local_t2p_l4229_d4d720e5c6_0, local_t2p_l4230_408727ff8f_1):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd, unit_51fda80c043a, unit_ac2a4879f67a, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd = True
    with state._heap.frame(state, (local_t2p_l4229_d4d720e5c6_0, local_t2p_l4230_408727ff8f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4230_408727ff8f_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_6 = local_t2p_l4229_d4d720e5c6_0.get()
                            _roots.operands[-1].append(value_6)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            _roots.operands[-1].append(value_7)
                            value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
                            _roots.operands[-1].append(value_8)
                            value_9 = local_t2p_l4230_408727ff8f_1.get()
                            _roots.operands[-1].append(value_9)
                            if value_9.tag != 6:
                                raise PortableFault(1, None)
                            value_10 = value_9._read(0)
                            _roots.operands[-1].append(value_10)
                            value_11 = state.global_t2p_rt_browser_events_ts_noEvents_1318___b3ef19f543.get()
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
                            local_t2p_l4231_f8f19fe226_14 = _roots.bind(_Cell(value_14))
                        with _roots.heap.statement_context:
                            value_16 = local_t2p_l4231_f8f19fe226_14.get()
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
                                    value_22 = local_t2p_l4231_f8f19fe226_14.get()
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
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell("")
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(False)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(False)
                _roots.operands[-1].append(value_35)
                value_36 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db(state, value_30, value_31, value_32, value_33, value_34, value_35)
                _roots.operands[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2 = False
def fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, local_t2p_l4232_cbca53041f_0, local_t2p_l4233_c7cb9f66cb_1, local_t2p_l4234_16a7da340c_2, local_t2p_l4235_1784fe8546_3, local_t2p_l4236_f57f35920f_4, local_t2p_l4237_3c4a466ad6_5, local_t2p_l4238_faa1db3e32_6):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2, unit_1b146fe98089, unit_232313f05355, unit_3e8550d7330a, unit_557cc4ea44b0, unit_8bbb157562b1, unit_a3f5c78ce292, unit_b33da46ed721, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2 = True
    with state._heap.frame(state, (local_t2p_l4232_cbca53041f_0, local_t2p_l4233_c7cb9f66cb_1, local_t2p_l4234_16a7da340c_2, local_t2p_l4235_1784fe8546_3, local_t2p_l4236_f57f35920f_4, local_t2p_l4237_3c4a466ad6_5, local_t2p_l4238_faa1db3e32_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l4232_cbca53041f_0.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l4233_c7cb9f66cb_1.get()
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(True)
                _roots.operands[-1].append(value_14)
                value_15 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_11, value_13, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_16, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_20)
                _roots.operands[-1].append(value_21)
                local_t2p_l4239_e758695e12_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                value_23 = local_t2p_l4239_e758695e12_21.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._read_tag_37f69ecb266d05(value_23, _roots.operands[-1])
                value_25 = value_24 == 6
                if value_25:
                    try:
                        value_26 = None
                        try:
                            value_28 = local_t2p_l4239_e758695e12_21.get()
                            if value_28.tag != 6:
                                raise PortableFault(1, None)
                            value_29 = value_28._read(0)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_27 = value_30
                        except PortableFault as value_31:
                            value_26 = value_31
                            value_27 = None
                        if value_26 is not None:
                            raise value_26
                        value_27._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l4239_e758695e12_21.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l4234_16a7da340c_2.get()
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l4235_1784fe8546_3.get()
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l4236_f57f35920f_4.get()
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l4237_3c4a466ad6_5.get()
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l4238_faa1db3e32_6.get()
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db(state, value_34, value_36, value_38, value_40, value_42, value_44)
                _roots.operands[-1].append(value_45)
                local_t2p_l4240_45ee4ab1a3_45 = _roots.bind(_Cell(value_45))
            with _roots.heap.statement_context:
                value_47 = local_t2p_l4239_e758695e12_21.get()
                _roots.operands[-1].append(value_47)
                value_48 = _storage._read_tag_37f69ecb266d05(value_47, _roots.operands[-1])
                value_49 = value_48 == 6
                if value_49:
                    with _roots.heap.statement_context:
                        value_50 = local_t2p_l4232_cbca53041f_0.get()
                        _roots.operands[-1].append(value_50)
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = (value_51._fields[4].get() if value_51._addressed & (1 << 4) else value_51._fields[4])
                        _roots.operands[-1].append(value_52)
                        value_53 = local_t2p_l4239_e758695e12_21.get()
                        _roots.operands[-1].append(value_53)
                        if value_53.tag != 6:
                            raise PortableFault(1, None)
                        value_54 = value_53._read(0)
                        _roots.operands[-1].append(value_54)
                        with _roots.heap.scope_context:
                            try:
                                value_55 = local_t2p_l4240_45ee4ab1a3_45.get()
                                value_56 = _Cell(value_55)
                                value_57 = _Vector([value_56], 1)
                                local_t2p_l4241_2567d66000_57 = _roots.bind(_Cell(value_57))
                            finally:
                                _roots.heap.poll()
                            value_59 = _roots.keep(local_t2p_l4241_2567d66000_57)
                            value_60 = _roots.keep(value_59)
                        if not isinstance(value_52, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_52.check(state._heap, value_54, 1, "t2p: invalid weak-table handle")
                        value_52.set_entry(value_54, value_60)
                else:
                    pass
            with _roots.heap.statement_context:
                value_61 = _Cell("Event.instance")
                _roots.operands[-1].append(value_61)
                value_62 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domProper_16a45798fc(state, value_61)
                _roots.operands[-1].append(value_62)
                local_t2p_l4242_5408507277_62 = _roots.bind(_Cell(value_62))
            with _roots.heap.statement_context:
                value_64 = local_t2p_l4239_e758695e12_21.get()
                _roots.operands[-1].append(value_64)
                value_65 = _storage._read_tag_37f69ecb266d05(value_64, _roots.operands[-1])
                value_66 = value_65 == 6
                if value_66:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l4243_216da8f98f_66 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_68 = local_t2p_l4243_216da8f98f_66
                                    value_69 = local_t2p_l4242_5408507277_62.get()
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    value_71 = len(value_70.cells)
                                    value_72 = int(value_71) & ((1 << 64) - 1)
                                    value_73 = float(value_72)
                                    value_74 = value_68 < value_73
                                    value_75 = value_74
                                finally:
                                    _roots.heap.poll()
                                if not value_75:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_76 = local_t2p_l4242_5408507277_62.get()
                                            if value_76 is None:
                                                raise PortableFault(1, None)
                                            value_77 = value_76.get()
                                            value_78 = local_t2p_l4243_216da8f98f_66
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
                                            value_81 = value_77.cells[value_80].get()
                                            local_t2p_l4244_6b8076311e_81 = _roots.bind(_Cell(value_81))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_83 = local_t2p_l4244_6b8076311e_81.get()
                                            _roots.operands[-1].append(value_83)
                                            if value_83 is None:
                                                raise PortableFault(1, None)
                                            value_84 = value_83.get()
                                            _roots.operands[-1].append(value_84)
                                            value_85 = (value_84._fields[0].get() if value_84._addressed & (1 << 0) else value_84._fields[0])
                                            value_86 = value_85 == "isTrusted"
                                            if value_86:
                                                def value_87():
                                                    nonlocal local_t2p_l4243_216da8f98f_66
                                                    with _roots.heap.statement_context:
                                                        value_88 = local_t2p_l4239_e758695e12_21.get()
                                                        _roots.operands[-1].append(value_88)
                                                        if value_88.tag != 6:
                                                            raise PortableFault(1, None)
                                                        value_89 = value_88._read(0)
                                                        _roots.operands[-1].append(value_89)
                                                        if value_89 is None:
                                                            raise PortableFault(1, None)
                                                        value_90 = value_89.get()
                                                        _roots.operands[-1].append(value_90)
                                                        value_91 = (value_90._fields[3].get() if value_90._addressed & (1 << 3) else value_90._fields[3])
                                                        _roots.operands[-1].append(value_91)
                                                        if value_91 is None:
                                                            raise PortableFault(1, None)
                                                        value_92 = value_91.get()
                                                        _roots.operands[-1].append(value_92)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_93 = local_t2p_l4244_6b8076311e_81.get()
                                                                _roots.operands[-1].append(value_93)
                                                                if value_93 is None:
                                                                    raise PortableFault(1, None)
                                                                value_94 = value_93.get()
                                                                _roots.operands[-1].append(value_94)
                                                                value_95 = (value_94._fields[0].get() if value_94._addressed & (1 << 0) else value_94._fields[0])
                                                                value_96 = _Cell(value_95)
                                                                _roots.operands[-1].append(value_96)
                                                                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_96)
                                                                _roots.operands[-1].append(value_97)
                                                                value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                                _roots.operands[-1].append(value_98)
                                                                value_99 = local_t2p_l4244_6b8076311e_81.get()
                                                                _roots.operands[-1].append(value_99)
                                                                if value_99 is None:
                                                                    raise PortableFault(1, None)
                                                                value_100 = value_99.get()
                                                                _roots.operands[-1].append(value_100)
                                                                value_101 = (value_100._fields[9].get() if value_100._addressed & (1 << 9) else value_100._fields[9])
                                                                _roots.operands[-1].append(value_101)
                                                                value_102 = _Cell(value_101)
                                                                _roots.operands[-1].append(value_102)
                                                                value_103 = local_t2p_l4232_cbca53041f_0.get()
                                                                _roots.operands[-1].append(value_103)
                                                                value_104 = _Cell(value_103)
                                                                _roots.operands[-1].append(value_104)
                                                                def value_105(capture0):
                                                                    def invoke(argument1, argument2):
                                                                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c(state, capture0, _Cell(argument1), _Cell(argument2))
                                                                    def clone():
                                                                        value_106 = capture0.get()
                                                                        value_107 = _Cell(value_106)
                                                                        return value_105(value_107)
                                                                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c), (state, capture0,))
                                                                value_108 = _roots.keep(value_105(value_104))
                                                                value_109 = _Cell(value_108)
                                                                _roots.operands[-1].append(value_109)
                                                                value_110 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86(state, value_102, value_109)
                                                                _roots.operands[-1].append(value_110)
                                                                value_111 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                                _roots.operands[-1].append(value_111)
                                                                value_112 = local_t2p_l4244_6b8076311e_81.get()
                                                                _roots.operands[-1].append(value_112)
                                                                if value_112 is None:
                                                                    raise PortableFault(1, None)
                                                                value_113 = value_112.get()
                                                                _roots.operands[-1].append(value_113)
                                                                value_114 = (value_113._fields[2].get() if value_113._addressed & (1 << 2) else value_113._fields[2])
                                                                value_115 = local_t2p_l4244_6b8076311e_81.get()
                                                                _roots.operands[-1].append(value_115)
                                                                if value_115 is None:
                                                                    raise PortableFault(1, None)
                                                                value_116 = value_115.get()
                                                                _roots.operands[-1].append(value_116)
                                                                value_117 = (value_116._fields[4].get() if value_116._addressed & (1 << 4) else value_116._fields[4])
                                                                value_118 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_97, value_98, value_110, value_111, True, value_114, False, value_117, ""))
                                                                local_t2p_l4245_34010e6767_118 = _roots.bind(_Cell(value_118))
                                                            value_120 = _roots.keep(local_t2p_l4245_34010e6767_118)
                                                            value_121 = _roots.keep(value_120)
                                                        value_122 = _roots.keep(value_92.capacity)
                                                        try:
                                                            value_92.cells.append(_Cell(value_121))
                                                            value_123 = _roots.keep(len(value_92.cells))
                                                            value_92.capacity = value_122 if value_123 <= value_122 else max(value_123, max(1, value_122 * 2))
                                                            if value_92.capacity != value_122:
                                                                value_92.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_87()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_124 = local_t2p_l4243_216da8f98f_66
                                        value_125 = value_124 + 1.0
                                        local_t2p_l4243_216da8f98f_66 = value_125
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            try:
                value_126 = local_t2p_l4240_45ee4ab1a3_45.get()
                _roots.operands[0].append(value_126)
                return value_126
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e = False
def fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e(state, local_t2p_l4246_c3654b9083_0, local_t2p_l4247_bf538428bc_1) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e"
    global _linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e = True
    with state._heap.frame(state, (local_t2p_l4246_c3654b9083_0, local_t2p_l4247_bf538428bc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4246_c3654b9083_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l4246_c3654b9083_0.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 != 0
                    value_6 = value_9
                value_10 = value_6
                if value_6:
                    value_11 = local_t2p_l4246_c3654b9083_0.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                if value_10:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l4247_bf538428bc_1.get()
                        value_15 = value_14 + "The provided value is not of type 'EventInit'."
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_16)
                        _roots.operands[-1].append(value_17)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f = False
def fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, local_t2p_l4248_fcc08e2e7b_0, local_t2p_l4249_aa9f1090b6_1):
    "Generated function: fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f"
    global _linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f = True
    with state._heap.frame(state, (local_t2p_l4248_fcc08e2e7b_0, local_t2p_l4249_aa9f1090b6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4248_fcc08e2e7b_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    value_7 = local_t2p_l4248_fcc08e2e7b_0.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                    _roots.operands[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _roots.operands[-1].append(value_9)
                    value_10 = local_t2p_l4249_aa9f1090b6_1.get()
                    value_11 = _Cell(value_10)
                    _roots.operands[-1].append(value_11)
                    value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_9, value_11)
                    _roots.operands[-1].append(value_12)
                    value_6 = value_12
                else:
                    value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_13)
                    value_6 = value_13
                _roots.operands[0].append(value_6)
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4 = False
def fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4(state, local_t2p_l4250_44b32217f4_0, local_t2p_l4251_6a86f525d6_1, local_t2p_l4252_fea0afc20e_2):
    "Generated function: fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4"
    global _linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4, unit_557cc4ea44b0, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4 = True
    with state._heap.frame(state, (local_t2p_l4250_44b32217f4_0, local_t2p_l4251_6a86f525d6_1, local_t2p_l4252_fea0afc20e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l4253_b76cbf9ac1_4 = _roots.bind(_Cell(value_4))
                    finally:
                        _roots.heap.poll()
                    value_6 = _roots.keep(local_t2p_l4253_b76cbf9ac1_4)
                    value_7 = _roots.keep(value_6)
                local_t2p_l4254_94a0d22d09_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l4250_44b32217f4_0.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l4251_6a86f525d6_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("Node")
                _roots.operands[-1].append(value_16)
                value_17 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_12, value_15, value_16)
                local_t2p_l4255_e3bc759354_17 = value_17
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_19 = local_t2p_l4255_e3bc759354_17
                        value_20 = value_19 >= 0.0
                        value_21 = value_20
                    finally:
                        _roots.heap.poll()
                    if not value_21:
                        break
                    try:
                        with _roots.heap.statement_context:
                            value_22 = local_t2p_l4254_94a0d22d09_7.get()
                            _roots.operands[-1].append(value_22)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l4250_44b32217f4_0.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = local_t2p_l4250_44b32217f4_0.get()
                            _roots.operands[-1].append(value_26)
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            _roots.operands[-1].append(value_27)
                            value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = local_t2p_l4255_e3bc759354_17
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_29, value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_25, value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _roots.keep(value_23.capacity)
                            try:
                                value_23.cells.append(_Cell(value_34))
                                value_36 = _roots.keep(len(value_23.cells))
                                value_23.capacity = value_35 if value_36 <= value_35 else max(value_36, max(1, value_35 * 2))
                                if value_23.capacity != value_35:
                                    value_23.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        with _roots.heap.statement_context:
                            value_37 = local_t2p_l4255_e3bc759354_17
                            value_38 = value_37 == 0.0
                            if value_38:
                                with _roots.heap.statement_context:
                                    value_39 = local_t2p_l4252_fea0afc20e_2.get()
                                    _roots.operands[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _roots.operands[-1].append(value_40)
                                    value_41 = (value_40._fields[4].get() if value_40._addressed & (1 << 4) else value_40._fields[4])
                                    value_42 = value_41 != "load"
                                    value_43 = value_42
                                    if value_42:
                                        value_44 = local_t2p_l4250_44b32217f4_0.get()
                                        _roots.operands[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _roots.operands[-1].append(value_45)
                                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                        _roots.operands[-1].append(value_46)
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _roots.operands[-1].append(value_47)
                                        value_48 = (value_47._fields[6].get() if value_47._addressed & (1 << 6) else value_47._fields[6])
                                        _roots.operands[-1].append(value_48)
                                        value_49 = _storage._read_tag_37f69ecb266d05(value_48, _roots.operands[-1])
                                        value_50 = value_49 != 1
                                        value_43 = value_50
                                    if value_43:
                                        def value_51():
                                            nonlocal local_t2p_l4255_e3bc759354_17
                                            with _roots.heap.statement_context:
                                                value_52 = local_t2p_l4254_94a0d22d09_7.get()
                                                _roots.operands[-1].append(value_52)
                                                if value_52 is None:
                                                    raise PortableFault(1, None)
                                                value_53 = value_52.get()
                                                _roots.operands[-1].append(value_53)
                                                value_54 = local_t2p_l4250_44b32217f4_0.get()
                                                _roots.operands[-1].append(value_54)
                                                value_55 = _Cell(value_54)
                                                _roots.operands[-1].append(value_55)
                                                value_56 = local_t2p_l4250_44b32217f4_0.get()
                                                _roots.operands[-1].append(value_56)
                                                if value_56 is None:
                                                    raise PortableFault(1, None)
                                                value_57 = value_56.get()
                                                _roots.operands[-1].append(value_57)
                                                value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                                                _roots.operands[-1].append(value_58)
                                                if value_58 is None:
                                                    raise PortableFault(1, None)
                                                value_59 = value_58.get()
                                                _roots.operands[-1].append(value_59)
                                                value_60 = (value_59._fields[6].get() if value_59._addressed & (1 << 6) else value_59._fields[6])
                                                _roots.operands[-1].append(value_60)
                                                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                                _roots.operands[-1].append(value_61)
                                                value_62 = _Cell(value_61)
                                                _roots.operands[-1].append(value_62)
                                                value_63 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_55, value_62)
                                                _roots.operands[-1].append(value_63)
                                                value_64 = _roots.keep(value_53.capacity)
                                                try:
                                                    value_53.cells.append(_Cell(value_63))
                                                    value_65 = _roots.keep(len(value_53.cells))
                                                    value_53.capacity = value_64 if value_65 <= value_64 else max(value_65, max(1, value_64 * 2))
                                                    if value_53.capacity != value_64:
                                                        value_53.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_51()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    raise _Break()
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_66 = local_t2p_l4250_44b32217f4_0.get()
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
                            value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                            _roots.operands[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _roots.operands[-1].append(value_71)
                            value_72 = local_t2p_l4255_e3bc759354_17
                            value_73 = _Cell(value_72)
                            _roots.operands[-1].append(value_73)
                            value_74 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_71, value_73)
                            _roots.operands[-1].append(value_74)
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            _roots.operands[-1].append(value_75)
                            value_76 = (value_75._fields[5].get() if value_75._addressed & (1 << 5) else value_75._fields[5])
                            local_t2p_l4255_e3bc759354_17 = value_76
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
                value_77 = local_t2p_l4254_94a0d22d09_7.get()
                _roots.operands[0].append(value_77)
                return value_77
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17 = False
def fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17(state, local_t2p_l4256_29536ebe3d_0, local_t2p_l4257_da4c2f2c35_1) -> bool:
    "Generated function: fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17"
    global _linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17, unit_232313f05355, unit_557cc4ea44b0, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17 = True
    with state._heap.frame(state, (local_t2p_l4256_29536ebe3d_0, local_t2p_l4257_da4c2f2c35_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4257_da4c2f2c35_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4256_29536ebe3d_0.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_5, value_10)
                if value_11:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l4257_da4c2f2c35_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                value_14 = value_13 != 6
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l4257_da4c2f2c35_1.get()
                    _roots.operands[-1].append(value_16)
                    if value_16.tag != 6:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                    _roots.operands[-1].append(value_19)
                    value_20 = _storage._copy_798546d244897c(value_19, False)
                    _roots.operands[-1].append(value_20)
                    value_21 = value_20.tag
                    value_22 = value_21 != 35
                    value_15 = value_22
                if value_15:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l4256_29536ebe3d_0.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l4257_da4c2f2c35_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell("Node")
                _roots.operands[-1].append(value_30)
                value_31 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_26, value_29, value_30)
                local_t2p_l4258_01d19f9eea_31 = value_31
            with _roots.heap.statement_context:
                value_33 = local_t2p_l4256_29536ebe3d_0.get()
                _roots.operands[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _roots.operands[-1].append(value_34)
                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                _roots.operands[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _roots.operands[-1].append(value_36)
                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(0.0)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell("html")
                _roots.operands[-1].append(value_40)
                value_41 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__a8c14193b1(state, value_38, value_39, value_40)
                local_t2p_l4259_aa76fa41b1_41 = value_41
            with _roots.heap.statement_context:
                value_43 = local_t2p_l4259_aa76fa41b1_41
                value_44 = value_43 < 0.0
                if value_44:
                    value_46 = _roots.keep(-(1.0))
                    value_45 = value_46
                else:
                    value_47 = local_t2p_l4256_29536ebe3d_0.get()
                    _roots.operands[-1].append(value_47)
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    _roots.operands[-1].append(value_48)
                    value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                    _roots.operands[-1].append(value_49)
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49.get()
                    _roots.operands[-1].append(value_50)
                    value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                    _roots.operands[-1].append(value_51)
                    value_52 = _Cell(value_51)
                    _roots.operands[-1].append(value_52)
                    value_53 = local_t2p_l4259_aa76fa41b1_41
                    value_54 = _Cell(value_53)
                    _roots.operands[-1].append(value_54)
                    value_55 = _Cell("body")
                    _roots.operands[-1].append(value_55)
                    value_56 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__a8c14193b1(state, value_52, value_54, value_55)
                    value_45 = value_56
                local_t2p_l4260_1bc4f61d73_56 = value_45
            try:
                value_58 = local_t2p_l4258_01d19f9eea_31
                value_59 = value_58 == 0.0
                value_60 = value_59
                if not value_59:
                    value_61 = local_t2p_l4258_01d19f9eea_31
                    value_62 = local_t2p_l4259_aa76fa41b1_41
                    value_63 = value_61 == value_62
                    value_60 = value_63
                value_64 = value_60
                if not value_60:
                    value_65 = local_t2p_l4258_01d19f9eea_31
                    value_66 = local_t2p_l4260_1bc4f61d73_56
                    value_67 = value_65 == value_66
                    value_64 = value_67
                return value_64
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d(state, local_t2p_l4261_c92c6d500f_0, local_t2p_l4262_952a5bf17c_1, local_t2p_l4263_fa0dcd3202_2) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d"
    with state._heap.frame(state, (local_t2p_l4261_c92c6d500f_0, local_t2p_l4262_952a5bf17c_1, local_t2p_l4263_fa0dcd3202_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4261_c92c6d500f_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("Event")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4263_fa0dcd3202_2.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(True)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_5, value_6, value_8, value_9, value_10, value_11, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l4264_ac292226d6_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = local_t2p_l4261_c92c6d500f_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l4262_952a5bf17c_1.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l4264_ac292226d6_13.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_16, value_19, value_21)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, local_t2p_l4265_e10c4480f4_0, local_t2p_l4266_b7d53d7eaf_1, local_t2p_l4267_f1042771cb_2) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032"
    with state._heap.frame(state, (local_t2p_l4265_e10c4480f4_0, local_t2p_l4266_b7d53d7eaf_1, local_t2p_l4267_f1042771cb_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4265_e10c4480f4_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4266_b7d53d7eaf_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l4267_f1042771cb_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4(state, value_5, value_8, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l4268_6a1e7d0e44_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l4265_e10c4480f4_0.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l4267_f1042771cb_2.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l4268_6a1e7d0e44_11.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                def value_20(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9(state, capture0, capture1)
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        return value_20(value_22, value_24)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9), (state, capture0, capture1,))
                value_25 = _roots.keep(value_20(value_17, value_19))
                if value_15 is None:
                    raise PortableFault(1, None)
                value_26 = value_15.invoke(value_25)
                _roots.operands[-1].append(value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38 = False
def fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38(state, local_t2p_l4269_8145876937_0, local_t2p_l4270_0a9a859562_1, local_t2p_l4271_6545b11008_2) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38, unit_557cc4ea44b0, unit_73e301235121, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38 = True
    with state._heap.frame(state, (local_t2p_l4269_8145876937_0, local_t2p_l4270_0a9a859562_1, local_t2p_l4271_6545b11008_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4271_6545b11008_2.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
                if value_6:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_7 = local_t2p_l4269_8145876937_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                local_t2p_l4272_dfcda0a17f_11 = _roots.bind(_Cell(value_11))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_13 = local_t2p_l4272_dfcda0a17f_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l4270_0a9a859562_1.get()
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__6ed7313968(state, value_14, value_16)
                local_t2p_l4273_33d9de1bca_17 = value_17
            with _roots.heap.statement_context:
                value_19 = local_t2p_l4273_33d9de1bca_17
                value_20 = value_19 < 0.0
                if value_20:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l4272_dfcda0a17f_11.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l4273_33d9de1bca_17
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("novalidate")
                _roots.operands[-1].append(value_25)
                value_26 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_22, value_24, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = value_26.tag
                value_28 = value_27 == 1
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l4272_dfcda0a17f_11.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = local_t2p_l4270_0a9a859562_1.get()
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell("formnovalidate")
                    _roots.operands[-1].append(value_34)
                    value_35 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_31, value_33, value_34)
                    _roots.operands[-1].append(value_35)
                    value_36 = value_35.tag
                    value_37 = value_36 == 1
                    value_29 = value_37
                if value_29:
                    with _roots.heap.statement_context:
                        value_38 = _Cell("t2p: form submission requires interactive constraint validation")
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_38)
                        _roots.operands[-1].append(value_39)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = local_t2p_l4269_8145876937_0.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell("SubmitEvent")
                _roots.operands[-1].append(value_42)
                value_43 = _Cell("submit")
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(True)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(True)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(False)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(True)
                _roots.operands[-1].append(value_47)
                value_48 = fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_41, value_42, value_43, value_44, value_45, value_46, value_47)
                _roots.operands[-1].append(value_48)
                local_t2p_l4274_301e01ba8d_48 = _roots.bind(_Cell(value_48))
            try:
                value_50 = None
                try:
                    value_52 = local_t2p_l4274_301e01ba8d_48.get()
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52.get()
                    value_51 = value_53
                except PortableFault as value_54:
                    value_50 = value_54
                    value_51 = None
                if value_50 is not None:
                    raise value_50
                value_51._cell(0).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_55 = _roots.keep(None)
                try:
                    value_57 = local_t2p_l4274_301e01ba8d_48.get()
                    _roots.operands[-1].append(value_57)
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _roots.operands[-1].append(value_58)
                    value_56 = value_58
                except PortableFault as value_59:
                    value_55 = value_59
                    value_56 = None
                value_60 = local_t2p_l4269_8145876937_0.get()
                _roots.operands[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _roots.operands[-1].append(value_61)
                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = local_t2p_l4270_0a9a859562_1.get()
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_63, value_65)
                _roots.operands[-1].append(value_66)
                if value_55 is not None:
                    raise value_55
                value_56._cell(1).value = _storage._store_37f69ecb266d05(value_56._cell(1).value, value_66)
            with _roots.heap.statement_context:
                value_67 = local_t2p_l4269_8145876937_0.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = local_t2p_l4269_8145876937_0.get()
                _roots.operands[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _roots.operands[-1].append(value_70)
                value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = local_t2p_l4273_33d9de1bca_17
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_72, value_74)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = local_t2p_l4274_301e01ba8d_48.get()
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_68, value_76, value_78)
            with _roots.heap.statement_context:
                value_80 = local_t2p_l4274_301e01ba8d_48.get()
                _roots.operands[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _roots.operands[-1].append(value_81)
                value_82 = (value_81._fields[14].get() if value_81._addressed & (1 << 14) else value_81._fields[14])
                value_83 = _roots.keep(not (value_82))
                if value_83:
                    with _roots.heap.statement_context:
                        value_84 = _Cell("t2p: uncancelled form submission requires document navigation")
                        _roots.operands[-1].append(value_84)
                        value_85 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_84)
                        _roots.operands[-1].append(value_85)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac = False
def fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac(state, local_t2p_l4275_4887de9b97_0, local_t2p_l4276_2a9bba854d_1, local_t2p_l4277_f7740a64d2_2, local_t2p_l4278_937884eb08_3):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac, unit_557cc4ea44b0, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_b33da46ed721, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac = True
    with state._heap.frame(state, (local_t2p_l4275_4887de9b97_0, local_t2p_l4276_2a9bba854d_1, local_t2p_l4277_f7740a64d2_2, local_t2p_l4278_937884eb08_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4276_2a9bba854d_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 == 0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l4276_2a9bba854d_1.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                    value_11 = value_10 == 1
                    value_8 = value_11
                if value_8:
                    value_13 = local_t2p_l4275_4887de9b97_0.get()
                    _roots.operands[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_12 = value_16
                else:
                    value_17 = local_t2p_l4276_2a9bba854d_1.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _roots.operands[-1].append(value_18)
                    value_12 = value_18
                local_t2p_l4279_964c692a8f_18 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_20 = local_t2p_l4275_4887de9b97_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l4279_964c692a8f_18.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_21, value_24)
                _roots.operands[-1].append(value_25)
                local_t2p_l4280_f484d919b3_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = _Cell("EventTarget")
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l4278_937884eb08_3.get()
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_27, value_29)
                local_t2p_l4281_46d64b3d15_30 = value_30
            with _roots.heap.statement_context:
                value_32 = local_t2p_l4277_f7740a64d2_2.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l4278_937884eb08_3.get()
                value_35 = value_34 == "dispatchEvent"
                if value_35:
                    value_36 = 1.0
                else:
                    value_36 = 2.0
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l4281_46d64b3d15_30
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_33, value_37, value_39)
            with _roots.heap.statement_context:
                value_41 = local_t2p_l4278_937884eb08_3.get()
                value_42 = value_41 == "dispatchEvent"
                if value_42:
                    with _roots.heap.scope_context:
                        try:
                            value_43 = local_t2p_l4277_f7740a64d2_2.get()
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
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
                            value_47 = value_44.cells[value_46].get()
                            value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                            local_t2p_l4282_31a240acd7_48 = _roots.bind(_Cell(value_48))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_50 = local_t2p_l4282_31a240acd7_48.get()
                            _roots.operands[-1].append(value_50)
                            value_51 = _storage._read_tag_37f69ecb266d05(value_50, _roots.operands[-1])
                            value_52 = value_51 == 6
                            value_53 = value_52
                            if value_52:
                                value_54 = local_t2p_l4275_4887de9b97_0.get()
                                _roots.operands[-1].append(value_54)
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _roots.operands[-1].append(value_55)
                                value_56 = (value_55._fields[4].get() if value_55._addressed & (1 << 4) else value_55._fields[4])
                                _roots.operands[-1].append(value_56)
                                value_57 = local_t2p_l4282_31a240acd7_48.get()
                                _roots.operands[-1].append(value_57)
                                if value_57.tag != 6:
                                    raise PortableFault(1, None)
                                value_58 = value_57._read(0)
                                _roots.operands[-1].append(value_58)
                                if not isinstance(value_56, _WeakMap):
                                    raise PortableFault(1, "t2p: invalid weak-table handle")
                                value_56.check(state._heap, value_58, 1, "t2p: invalid weak-table handle")
                                value_59 = id(value_58) in value_56.entries
                                value_53 = value_59
                            local_t2p_l4283_c7fccaae41_59 = value_53
                        with _roots.heap.statement_context:
                            value_61 = local_t2p_l4283_c7fccaae41_59
                            value_62 = _roots.keep(not (value_61))
                            if value_62:
                                with _roots.heap.statement_context:
                                    value_63 = local_t2p_l4281_46d64b3d15_30
                                    value_64 = value_63 + "parameter 1 is not of type 'Event'."
                                    value_65 = _Cell(value_64)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_65)
                                    _roots.operands[-1].append(value_66)
                                    raise _Return(value_66)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_67 = local_t2p_l4275_4887de9b97_0.get()
                            _roots.operands[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _roots.operands[-1].append(value_68)
                            value_69 = local_t2p_l4277_f7740a64d2_2.get()
                            _roots.operands[-1].append(value_69)
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69.get()
                            _roots.operands[-1].append(value_70)
                            value_71 = _roots.keep(0.0)
                            if math.isnan(value_71):
                                value_71 = 0
                            elif math.isinf(value_71):
                                value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                            else:
                                value_71 = int(value_71)
                            value_72 = int(value_71) & ((1 << 64) - 1)
                            if value_72 < 0 or value_72 >= len(value_70.cells):
                                raise PortableFault(1, None)
                            value_73 = value_70.cells[value_72].get()
                            _roots.operands[-1].append(value_73)
                            value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                            _roots.operands[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _roots.operands[-1].append(value_75)
                            value_76 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_68, value_75)
                            _roots.operands[-1].append(value_76)
                            local_t2p_l4284_dab42161b0_76 = _roots.bind(_Cell(value_76))
                        with _roots.heap.statement_context:
                            value_78 = local_t2p_l4284_dab42161b0_76.get()
                            _roots.operands[-1].append(value_78)
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78.get()
                            _roots.operands[-1].append(value_79)
                            value_80 = (value_79._fields[12].get() if value_79._addressed & (1 << 12) else value_79._fields[12])
                            if value_80:
                                with _roots.heap.statement_context:
                                    value_81 = local_t2p_l4275_4887de9b97_0.get()
                                    _roots.operands[-1].append(value_81)
                                    if value_81 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.get()
                                    _roots.operands[-1].append(value_82)
                                    value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                                    _roots.operands[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _roots.operands[-1].append(value_84)
                                    value_85 = _Cell("InvalidStateError")
                                    _roots.operands[-1].append(value_85)
                                    value_86 = local_t2p_l4281_46d64b3d15_30
                                    value_87 = value_86 + "The event is already being dispatched."
                                    value_88 = _Cell(value_87)
                                    _roots.operands[-1].append(value_88)
                                    value_89 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db(state, value_84, value_85, value_88)
                                    _roots.operands[-1].append(value_89)
                                    raise _Thrown("_exception_37f69ecb266d05", value_89, True)
                            else:
                                pass
                        try:
                            value_90 = None
                            try:
                                value_92 = local_t2p_l4284_dab42161b0_76.get()
                                if value_92 is None:
                                    raise PortableFault(1, None)
                                value_93 = value_92.get()
                                value_91 = value_93
                            except PortableFault as value_94:
                                value_90 = value_94
                                value_91 = None
                            if value_90 is not None:
                                raise value_90
                            value_91._cell(8).value = False
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_95 = local_t2p_l4280_f484d919b3_25.get()
                            _roots.operands[-1].append(value_95)
                            if value_95 is None:
                                raise PortableFault(1, None)
                            value_96 = value_95.get()
                            _roots.operands[-1].append(value_96)
                            value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                            _roots.operands[-1].append(value_97)
                            value_98 = _storage._read_tag_37f69ecb266d05(value_97, _roots.operands[-1])
                            value_99 = value_98 == 6
                            value_100 = value_99
                            if value_99:
                                value_101 = local_t2p_l4280_f484d919b3_25.get()
                                _roots.operands[-1].append(value_101)
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101.get()
                                _roots.operands[-1].append(value_102)
                                value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                                _roots.operands[-1].append(value_103)
                                if value_103.tag != 6:
                                    raise PortableFault(1, None)
                                value_104 = value_103._read(0)
                                _roots.operands[-1].append(value_104)
                                if value_104 is None:
                                    raise PortableFault(1, None)
                                value_105 = value_104.get()
                                _roots.operands[-1].append(value_105)
                                value_106 = (value_105._fields[5].get() if value_105._addressed & (1 << 5) else value_105._fields[5])
                                _roots.operands[-1].append(value_106)
                                value_107 = _storage._copy_798546d244897c(value_106, False)
                                _roots.operands[-1].append(value_107)
                                value_108 = value_107.tag
                                value_109 = value_108 == 35
                                value_100 = value_109
                            if value_100:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_110 = local_t2p_l4275_4887de9b97_0.get()
                                        _roots.operands[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _roots.operands[-1].append(value_111)
                                        value_112 = local_t2p_l4280_f484d919b3_25.get()
                                        _roots.operands[-1].append(value_112)
                                        if value_112 is None:
                                            raise PortableFault(1, None)
                                        value_113 = value_112.get()
                                        _roots.operands[-1].append(value_113)
                                        value_114 = (value_113._fields[1].get() if value_113._addressed & (1 << 1) else value_113._fields[1])
                                        _roots.operands[-1].append(value_114)
                                        value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                                        _roots.operands[-1].append(value_115)
                                        value_116 = _Cell(value_115)
                                        _roots.operands[-1].append(value_116)
                                        value_117 = local_t2p_l4284_dab42161b0_76.get()
                                        _roots.operands[-1].append(value_117)
                                        value_118 = _Cell(value_117)
                                        _roots.operands[-1].append(value_118)
                                        value_119 = fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4(state, value_111, value_116, value_118)
                                        _roots.operands[-1].append(value_119)
                                        local_t2p_l4285_a52ad4008d_119 = _roots.bind(_Cell(value_119))
                                    with _roots.heap.statement_context:
                                        value_121 = local_t2p_l4275_4887de9b97_0.get()
                                        _roots.operands[-1].append(value_121)
                                        if value_121 is None:
                                            raise PortableFault(1, None)
                                        value_122 = value_121.get()
                                        _roots.operands[-1].append(value_122)
                                        value_123 = (value_122._fields[6].get() if value_122._addressed & (1 << 6) else value_122._fields[6])
                                        _roots.operands[-1].append(value_123)
                                        value_124 = local_t2p_l4284_dab42161b0_76.get()
                                        _roots.operands[-1].append(value_124)
                                        value_125 = _Cell(value_124)
                                        _roots.operands[-1].append(value_125)
                                        value_126 = local_t2p_l4285_a52ad4008d_119.get()
                                        _roots.operands[-1].append(value_126)
                                        value_127 = _Cell(value_126)
                                        _roots.operands[-1].append(value_127)
                                        def value_128(capture0, capture1):
                                            def invoke():
                                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed(state, capture0, capture1)
                                            def clone():
                                                value_129 = capture0.get()
                                                value_130 = _Cell(value_129)
                                                value_131 = capture1.get()
                                                value_132 = _Cell(value_131)
                                                return value_128(value_130, value_132)
                                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed), (state, capture0, capture1,))
                                        value_133 = _roots.keep(value_128(value_125, value_127))
                                        if value_123 is None:
                                            raise PortableFault(1, None)
                                        value_134 = value_123.invoke(value_133)
                                        _roots.operands[-1].append(value_134)
                                        raise _Return(value_134)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_135 = local_t2p_l4275_4887de9b97_0.get()
                            _roots.operands[-1].append(value_135)
                            if value_135 is None:
                                raise PortableFault(1, None)
                            value_136 = value_135.get()
                            _roots.operands[-1].append(value_136)
                            value_137 = (value_136._fields[6].get() if value_136._addressed & (1 << 6) else value_136._fields[6])
                            _roots.operands[-1].append(value_137)
                            value_138 = local_t2p_l4280_f484d919b3_25.get()
                            _roots.operands[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _roots.operands[-1].append(value_139)
                            value_140 = local_t2p_l4284_dab42161b0_76.get()
                            _roots.operands[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _roots.operands[-1].append(value_141)
                            def value_142(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d(state, capture0, capture1)
                                def clone():
                                    value_143 = capture0.get()
                                    value_144 = _Cell(value_143)
                                    value_145 = capture1.get()
                                    value_146 = _Cell(value_145)
                                    return value_142(value_144, value_146)
                                return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d), (state, capture0, capture1,))
                            value_147 = _roots.keep(value_142(value_139, value_141))
                            if value_137 is None:
                                raise PortableFault(1, None)
                            value_148 = value_137.invoke(value_147)
                            _roots.operands[-1].append(value_148)
                            raise _Return(value_148)
                else:
                    pass
            with _roots.heap.statement_context:
                value_149 = local_t2p_l4277_f7740a64d2_2.get()
                _roots.operands[-1].append(value_149)
                if value_149 is None:
                    raise PortableFault(1, None)
                value_150 = value_149.get()
                _roots.operands[-1].append(value_150)
                value_151 = _roots.keep(0.0)
                if math.isnan(value_151):
                    value_151 = 0
                elif math.isinf(value_151):
                    value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
                else:
                    value_151 = int(value_151)
                value_152 = int(value_151) & ((1 << 64) - 1)
                if value_152 < 0 or value_152 >= len(value_150.cells):
                    raise PortableFault(1, None)
                value_153 = value_150.cells[value_152].get()
                _roots.operands[-1].append(value_153)
                value_154 = _storage._copy_37f69ecb266d05(value_153, False)
                _roots.operands[-1].append(value_154)
                value_155 = _Cell(value_154)
                _roots.operands[-1].append(value_155)
                value_156 = local_t2p_l4281_46d64b3d15_30
                value_157 = _Cell(value_156)
                _roots.operands[-1].append(value_157)
                value_158 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_155, value_157)
                local_t2p_l4286_514436db6c_158 = value_158
            try:
                value_160 = local_t2p_l4277_f7740a64d2_2.get()
                if value_160 is None:
                    raise PortableFault(1, None)
                value_161 = value_160.get()
                value_162 = 1.0
                if math.isnan(value_162):
                    value_162 = 0
                elif math.isinf(value_162):
                    value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                else:
                    value_162 = int(value_162)
                value_163 = int(value_162) & ((1 << 64) - 1)
                if value_163 < 0 or value_163 >= len(value_161.cells):
                    raise PortableFault(1, None)
                value_164 = value_161.cells[value_163].get()
                value_165 = _storage._copy_37f69ecb266d05(value_164, False)
                local_t2p_l4287_78a9bb7e94_165 = _roots.bind(_Cell(value_165))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_167 = local_t2p_l4277_f7740a64d2_2.get()
                _roots.operands[-1].append(value_167)
                value_168 = _Cell(value_167)
                _roots.operands[-1].append(value_168)
                value_169 = _Cell(2.0)
                _roots.operands[-1].append(value_169)
                value_170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_168, value_169)
                _roots.operands[-1].append(value_170)
                local_t2p_l4288_bb71eeed3c_170 = _roots.bind(_Cell(value_170))
            with _roots.heap.statement_context:
                value_172 = local_t2p_l4287_78a9bb7e94_165.get()
                _roots.operands[-1].append(value_172)
                value_173 = _storage._read_tag_37f69ecb266d05(value_172, _roots.operands[-1])
                value_174 = value_173 != 6
                value_175 = value_174
                if value_174:
                    value_176 = local_t2p_l4287_78a9bb7e94_165.get()
                    _roots.operands[-1].append(value_176)
                    value_177 = _storage._read_tag_37f69ecb266d05(value_176, _roots.operands[-1])
                    value_178 = value_177 != 1
                    value_175 = value_178
                value_179 = value_175
                if value_175:
                    value_180 = local_t2p_l4287_78a9bb7e94_165.get()
                    _roots.operands[-1].append(value_180)
                    value_181 = _storage._read_tag_37f69ecb266d05(value_180, _roots.operands[-1])
                    value_182 = value_181 != 0
                    value_179 = value_182
                if value_179:
                    with _roots.heap.statement_context:
                        value_183 = local_t2p_l4281_46d64b3d15_30
                        value_184 = value_183 + "parameter 2 is not of type 'Object'."
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        value_186 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_185)
                        _roots.operands[-1].append(value_186)
                        raise _Return(value_186)
                else:
                    pass
            try:
                local_t2p_l4289_96c43f19d3_186 = False
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l4290_48f6d03f1f_187 = False
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l4291_a93d966478_188 = False
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l4292_f2f1684746_189 = False
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l4293_e9a95daf35_190 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_192 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_192)
                local_t2p_l4294_6c49dd3e9d_192 = _roots.bind(_Cell(value_192))
            with _roots.heap.statement_context:
                value_194 = local_t2p_l4288_bb71eeed3c_170.get()
                _roots.operands[-1].append(value_194)
                value_195 = _storage._read_tag_37f69ecb266d05(value_194, _roots.operands[-1])
                value_196 = value_195 == 6
                if value_196:
                    with _roots.heap.statement_context:
                        value_197 = local_t2p_l4288_bb71eeed3c_170.get()
                        _roots.operands[-1].append(value_197)
                        value_198 = _storage._copy_37f69ecb266d05(value_197, False)
                        _roots.operands[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _roots.operands[-1].append(value_199)
                        value_200 = _Cell("capture")
                        _roots.operands[-1].append(value_200)
                        value_201 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_199, value_200)
                        _roots.operands[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _roots.operands[-1].append(value_202)
                        value_203 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_202)
                        local_t2p_l4289_96c43f19d3_186 = value_203
                    with _roots.heap.statement_context:
                        value_204 = local_t2p_l4278_937884eb08_3.get()
                        value_205 = value_204 == "addEventListener"
                        if value_205:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_206 = local_t2p_l4288_bb71eeed3c_170.get()
                                    _roots.operands[-1].append(value_206)
                                    value_207 = _storage._copy_37f69ecb266d05(value_206, False)
                                    _roots.operands[-1].append(value_207)
                                    value_208 = _Cell(value_207)
                                    _roots.operands[-1].append(value_208)
                                    value_209 = _Cell("once")
                                    _roots.operands[-1].append(value_209)
                                    value_210 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_208, value_209)
                                    _roots.operands[-1].append(value_210)
                                    value_211 = _Cell(value_210)
                                    _roots.operands[-1].append(value_211)
                                    value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_211)
                                    local_t2p_l4290_48f6d03f1f_187 = value_212
                                with _roots.heap.statement_context:
                                    value_213 = local_t2p_l4288_bb71eeed3c_170.get()
                                    _roots.operands[-1].append(value_213)
                                    value_214 = _storage._copy_37f69ecb266d05(value_213, False)
                                    _roots.operands[-1].append(value_214)
                                    value_215 = _Cell(value_214)
                                    _roots.operands[-1].append(value_215)
                                    value_216 = _Cell("passive")
                                    _roots.operands[-1].append(value_216)
                                    value_217 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_215, value_216)
                                    _roots.operands[-1].append(value_217)
                                    local_t2p_l4295_72d754f6b5_217 = _roots.bind(_Cell(value_217))
                                with _roots.heap.statement_context:
                                    value_219 = local_t2p_l4295_72d754f6b5_217.get()
                                    _roots.operands[-1].append(value_219)
                                    value_220 = _storage._copy_37f69ecb266d05(value_219, False)
                                    _roots.operands[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _roots.operands[-1].append(value_221)
                                    value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_221)
                                    local_t2p_l4291_a93d966478_188 = value_222
                                try:
                                    value_223 = local_t2p_l4295_72d754f6b5_217.get()
                                    value_224 = _storage._read_tag_37f69ecb266d05(value_223, None)
                                    value_225 = value_224 != 0
                                    local_t2p_l4292_f2f1684746_189 = value_225
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_226 = local_t2p_l4288_bb71eeed3c_170.get()
                                    _roots.operands[-1].append(value_226)
                                    value_227 = _storage._copy_37f69ecb266d05(value_226, False)
                                    _roots.operands[-1].append(value_227)
                                    value_228 = _Cell(value_227)
                                    _roots.operands[-1].append(value_228)
                                    value_229 = _Cell("signal")
                                    _roots.operands[-1].append(value_229)
                                    value_230 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_228, value_229)
                                    _roots.operands[-1].append(value_230)
                                    local_t2p_l4294_6c49dd3e9d_192.value = _storage._store_37f69ecb266d05(local_t2p_l4294_6c49dd3e9d_192.value, value_230)
                                with _roots.heap.statement_context:
                                    value_231 = local_t2p_l4294_6c49dd3e9d_192.get()
                                    _roots.operands[-1].append(value_231)
                                    value_232 = _storage._read_tag_37f69ecb266d05(value_231, _roots.operands[-1])
                                    value_233 = value_232 != 0
                                    if value_233:
                                        def value_234():
                                            nonlocal local_t2p_l4281_46d64b3d15_30, local_t2p_l4286_514436db6c_158, local_t2p_l4289_96c43f19d3_186, local_t2p_l4290_48f6d03f1f_187, local_t2p_l4291_a93d966478_188, local_t2p_l4292_f2f1684746_189, local_t2p_l4293_e9a95daf35_190
                                            with _roots.heap.statement_context:
                                                value_235 = local_t2p_l4275_4887de9b97_0.get()
                                                _roots.operands[-1].append(value_235)
                                                if value_235 is None:
                                                    raise PortableFault(1, None)
                                                value_236 = value_235.get()
                                                _roots.operands[-1].append(value_236)
                                                value_237 = (value_236._fields[7].get() if value_236._addressed & (1 << 7) else value_236._fields[7])
                                                _roots.operands[-1].append(value_237)
                                                value_238 = local_t2p_l4294_6c49dd3e9d_192.get()
                                                _roots.operands[-1].append(value_238)
                                                value_239 = _storage._copy_37f69ecb266d05(value_238, False)
                                                _roots.operands[-1].append(value_239)
                                                value_240 = local_t2p_l4281_46d64b3d15_30
                                                if value_237 is None:
                                                    raise PortableFault(1, None)
                                                value_241 = value_237.invoke(value_239, value_240)
                                                local_t2p_l4293_e9a95daf35_190 = value_241
                                        value_234()
                                    else:
                                        pass
                        else:
                            pass
                else:
                    with _roots.heap.statement_context:
                        value_242 = local_t2p_l4288_bb71eeed3c_170.get()
                        _roots.operands[-1].append(value_242)
                        value_243 = _storage._copy_37f69ecb266d05(value_242, False)
                        _roots.operands[-1].append(value_243)
                        value_244 = _Cell(value_243)
                        _roots.operands[-1].append(value_244)
                        value_245 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_244)
                        local_t2p_l4289_96c43f19d3_186 = value_245
            with _roots.heap.statement_context:
                value_246 = local_t2p_l4287_78a9bb7e94_165.get()
                _roots.operands[-1].append(value_246)
                value_247 = _storage._read_tag_37f69ecb266d05(value_246, _roots.operands[-1])
                value_248 = value_247 == 1
                value_249 = value_248
                if not value_248:
                    value_250 = local_t2p_l4287_78a9bb7e94_165.get()
                    _roots.operands[-1].append(value_250)
                    value_251 = _storage._read_tag_37f69ecb266d05(value_250, _roots.operands[-1])
                    value_252 = value_251 == 0
                    value_249 = value_252
                if value_249:
                    with _roots.heap.statement_context:
                        value_253 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_253)
                        raise _Return(value_253)
                else:
                    pass
            with _roots.heap.statement_context:
                value_254 = local_t2p_l4293_e9a95daf35_190
                if value_254:
                    with _roots.heap.statement_context:
                        value_255 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_255)
                        raise _Return(value_255)
                else:
                    pass
            with _roots.heap.statement_context:
                value_256 = local_t2p_l4278_937884eb08_3.get()
                value_257 = value_256 == "addEventListener"
                value_258 = value_257
                if value_257:
                    value_259 = local_t2p_l4292_f2f1684746_189
                    value_260 = _roots.keep(not (value_259))
                    value_258 = value_260
                value_261 = value_258
                if value_258:
                    value_262 = local_t2p_l4275_4887de9b97_0.get()
                    _roots.operands[-1].append(value_262)
                    value_263 = _Cell(value_262)
                    _roots.operands[-1].append(value_263)
                    value_264 = local_t2p_l4280_f484d919b3_25.get()
                    _roots.operands[-1].append(value_264)
                    if value_264 is None:
                        raise PortableFault(1, None)
                    value_265 = value_264.get()
                    _roots.operands[-1].append(value_265)
                    value_266 = (value_265._fields[1].get() if value_265._addressed & (1 << 1) else value_265._fields[1])
                    _roots.operands[-1].append(value_266)
                    value_267 = _storage._copy_37f69ecb266d05(value_266, False)
                    _roots.operands[-1].append(value_267)
                    value_268 = _Cell(value_267)
                    _roots.operands[-1].append(value_268)
                    value_269 = fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17(state, value_263, value_268)
                    value_261 = value_269
                value_270 = value_261
                if value_261:
                    value_271 = local_t2p_l4286_514436db6c_158
                    value_272 = value_271 == "wheel"
                    value_273 = value_272
                    if not value_272:
                        value_274 = local_t2p_l4286_514436db6c_158
                        value_275 = value_274 == "mousewheel"
                        value_273 = value_275
                    value_276 = value_273
                    if not value_273:
                        value_277 = local_t2p_l4286_514436db6c_158
                        value_278 = value_277 == "touchstart"
                        value_276 = value_278
                    value_279 = value_276
                    if not value_276:
                        value_280 = local_t2p_l4286_514436db6c_158
                        value_281 = value_280 == "touchmove"
                        value_279 = value_281
                    value_270 = value_279
                if value_270:
                    try:
                        local_t2p_l4291_a93d966478_188 = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_282 = local_t2p_l4278_937884eb08_3.get()
                value_283 = value_282 == "addEventListener"
                if value_283:
                    with _roots.heap.statement_context:
                        value_284 = local_t2p_l4294_6c49dd3e9d_192.get()
                        _roots.operands[-1].append(value_284)
                        value_285 = _storage._read_tag_37f69ecb266d05(value_284, _roots.operands[-1])
                        value_286 = value_285 == 0
                        if value_286:
                            with _roots.heap.statement_context:
                                value_287 = local_t2p_l4280_f484d919b3_25.get()
                                _roots.operands[-1].append(value_287)
                                value_288 = _Cell(value_287)
                                _roots.operands[-1].append(value_288)
                                value_289 = local_t2p_l4286_514436db6c_158
                                value_290 = _Cell(value_289)
                                _roots.operands[-1].append(value_290)
                                value_291 = local_t2p_l4287_78a9bb7e94_165.get()
                                _roots.operands[-1].append(value_291)
                                value_292 = _storage._copy_37f69ecb266d05(value_291, False)
                                _roots.operands[-1].append(value_292)
                                value_293 = _Cell(value_292)
                                _roots.operands[-1].append(value_293)
                                value_294 = local_t2p_l4289_96c43f19d3_186
                                value_295 = _Cell(value_294)
                                _roots.operands[-1].append(value_295)
                                value_296 = local_t2p_l4290_48f6d03f1f_187
                                value_297 = _Cell(value_296)
                                _roots.operands[-1].append(value_297)
                                value_298 = local_t2p_l4291_a93d966478_188
                                value_299 = _Cell(value_298)
                                _roots.operands[-1].append(value_299)
                                value_300 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_288, value_290, value_293, value_295, value_297, value_299)
                        else:
                            with _roots.heap.statement_context:
                                value_301 = local_t2p_l4275_4887de9b97_0.get()
                                _roots.operands[-1].append(value_301)
                                if value_301 is None:
                                    raise PortableFault(1, None)
                                value_302 = value_301.get()
                                _roots.operands[-1].append(value_302)
                                value_303 = (value_302._fields[8].get() if value_302._addressed & (1 << 8) else value_302._fields[8])
                                _roots.operands[-1].append(value_303)
                                value_304 = local_t2p_l4294_6c49dd3e9d_192.get()
                                _roots.operands[-1].append(value_304)
                                value_305 = _storage._copy_37f69ecb266d05(value_304, False)
                                _roots.operands[-1].append(value_305)
                                value_306 = local_t2p_l4280_f484d919b3_25.get()
                                _roots.operands[-1].append(value_306)
                                value_307 = local_t2p_l4286_514436db6c_158
                                value_308 = local_t2p_l4287_78a9bb7e94_165.get()
                                _roots.operands[-1].append(value_308)
                                value_309 = _storage._copy_37f69ecb266d05(value_308, False)
                                _roots.operands[-1].append(value_309)
                                value_310 = local_t2p_l4289_96c43f19d3_186
                                value_311 = local_t2p_l4290_48f6d03f1f_187
                                value_312 = local_t2p_l4291_a93d966478_188
                                if value_303 is None:
                                    raise PortableFault(1, None)
                                value_313 = value_303.invoke(value_305, value_306, value_307, value_309, value_310, value_311, value_312)
                else:
                    with _roots.heap.statement_context:
                        value_314 = local_t2p_l4280_f484d919b3_25.get()
                        _roots.operands[-1].append(value_314)
                        value_315 = _Cell(value_314)
                        _roots.operands[-1].append(value_315)
                        value_316 = local_t2p_l4286_514436db6c_158
                        value_317 = _Cell(value_316)
                        _roots.operands[-1].append(value_317)
                        value_318 = local_t2p_l4287_78a9bb7e94_165.get()
                        _roots.operands[-1].append(value_318)
                        value_319 = _storage._copy_37f69ecb266d05(value_318, False)
                        _roots.operands[-1].append(value_319)
                        value_320 = _Cell(value_319)
                        _roots.operands[-1].append(value_320)
                        value_321 = local_t2p_l4289_96c43f19d3_186
                        value_322 = _Cell(value_321)
                        _roots.operands[-1].append(value_322)
                        value_323 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_315, value_317, value_320, value_322)
            with _roots.heap.statement_context:
                value_324 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_324)
                raise _Return(value_324)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_events_ts_jsBrowserEvents_5c4846973c(state, local_t2p_l4296_4536c748fc_0, local_t2p_l4297_842e97df38_1, local_t2p_l4298_4e0839c57d_2):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_5c4846973c"
    with state._heap.frame(state, (local_t2p_l4296_4536c748fc_0, local_t2p_l4297_842e97df38_1, local_t2p_l4298_4e0839c57d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4296_4536c748fc_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4297_842e97df38_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l4298_4e0839c57d_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584(state, _Cell(argument0))
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85(state, value_5, value_8, value_10, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85 = False
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85(state, local_t2p_l4299_c7f88130e9_0, local_t2p_l4300_0890868588_1, local_t2p_l4301_41b7b18b3e_2, local_t2p_l4302_b83e4fafd0_3):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85 = True
    with state._heap.frame(state, (local_t2p_l4299_c7f88130e9_0, local_t2p_l4300_0890868588_1, local_t2p_l4301_41b7b18b3e_2, local_t2p_l4302_b83e4fafd0_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l4299_c7f88130e9_0.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l4300_0890868588_1.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = local_t2p_l4301_41b7b18b3e_2.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = local_t2p_l4302_b83e4fafd0_3.get()
                        _roots.operands[-1].append(value_9)
                        with _roots.heap.scope_context:
                            try:
                                value_10 = _Vector([], 0)
                                local_t2p_l4303_c00054f792_10 = _roots.bind(_Cell(value_10))
                            finally:
                                _roots.heap.poll()
                            value_12 = _roots.keep(local_t2p_l4303_c00054f792_10)
                            value_13 = _roots.keep(value_12)
                        value_14 = _roots.keep(_WeakMap(state._heap))
                        def value_15():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122), (state, ))
                        value_16 = _roots.keep(value_15())
                        def value_17():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_17()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98), (state, ))
                        value_18 = _roots.keep(value_17())
                        def value_19():
                            def invoke(argument0, argument1, argument2, argument3, argument4, argument5, argument6):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                return value_19()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3), (state, ))
                        value_20 = _roots.keep(value_19())
                        value_21 = _roots.keep(Type_t2p_rt_browser_events_ts_JsBrowserEvents_740f7367bc(value_9, value_5, value_7, value_13, value_14, value_8, value_16, value_18, value_20))
                        local_t2p_l4304_86f08bc0e3_21 = _roots.bind(_Cell(value_21))
                    value_23 = _roots.keep(local_t2p_l4304_86f08bc0e3_21)
                    value_24 = _roots.keep(value_23)
                local_t2p_l4305_3b4d08c942_24 = _roots.bind(_Cell(value_24))
            with _roots.heap.statement_context:
                value_26 = local_t2p_l4305_3b4d08c942_24.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l4300_0890868588_1.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_27, value_30)
                _roots.operands[-1].append(value_31)
            with _roots.heap.statement_context:
                value_32 = local_t2p_l4299_c7f88130e9_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("EventTarget")
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(True)
                _roots.operands[-1].append(value_35)
                value_36 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_33, value_34, value_35)
                _roots.operands[-1].append(value_36)
                local_t2p_l4306_2a80341208_36 = _roots.bind(_Cell(value_36))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_38 = _Cell("addEventListener")
                        value_39 = _Cell("removeEventListener")
                        value_40 = _Cell("dispatchEvent")
                        value_41 = _Vector([value_38, value_39, value_40], 3)
                        local_t2p_l4307_437e88982c_41 = _roots.bind(_Cell(value_41))
                    finally:
                        _roots.heap.poll()
                    value_43 = _roots.keep(local_t2p_l4307_437e88982c_41)
                    value_44 = _roots.keep(value_43)
                local_t2p_l4308_d3d6beabab_44 = _roots.bind(_Cell(value_44))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4309_e1aa11c7e6_45 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_47 = local_t2p_l4309_e1aa11c7e6_45
                            value_48 = local_t2p_l4308_d3d6beabab_44.get()
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            value_50 = len(value_49.cells)
                            value_51 = int(value_50) & ((1 << 64) - 1)
                            value_52 = float(value_51)
                            value_53 = value_47 < value_52
                            value_54 = value_53
                        finally:
                            _roots.heap.poll()
                        if not value_54:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_55 = local_t2p_l4308_d3d6beabab_44.get()
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    value_57 = local_t2p_l4309_e1aa11c7e6_45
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
                                    value_60 = value_56.cells[value_59].get()
                                    local_t2p_l4310_dac793c51a_60 = value_60
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_62 = local_t2p_l4306_2a80341208_36.get()
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _Cell("EventTarget.prototype")
                                    _roots.operands[-1].append(value_65)
                                    value_66 = local_t2p_l4310_dac793c51a_60
                                    value_67 = _Cell(value_66)
                                    _roots.operands[-1].append(value_67)
                                    value_68 = _Cell("value")
                                    _roots.operands[-1].append(value_68)
                                    value_69 = local_t2p_l4305_3b4d08c942_24.get()
                                    _roots.operands[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _roots.operands[-1].append(value_70)
                                    value_71 = local_t2p_l4310_dac793c51a_60
                                    value_72 = _Cell(value_71)
                                    _roots.operands[-1].append(value_72)
                                    def value_73(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_74 = capture0.get()
                                            value_75 = _Cell(value_74)
                                            value_76 = capture1.get()
                                            value_77 = _Cell(value_76)
                                            return value_73(value_75, value_77)
                                        return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de), (state, capture0, capture1,))
                                    value_78 = _roots.keep(value_73(value_70, value_72))
                                    value_79 = _Cell(value_78)
                                    _roots.operands[-1].append(value_79)
                                    value_80 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_64, value_65, value_67, value_68, value_79)
                                    _roots.operands[-1].append(value_80)
                                    local_t2p_l4311_48b617a487_80 = _roots.bind(_Cell(value_80))
                                with _roots.heap.statement_context:
                                    value_82 = local_t2p_l4300_0890868588_1.get()
                                    _roots.operands[-1].append(value_82)
                                    value_83 = _storage._read_tag_37f69ecb266d05(value_82, _roots.operands[-1])
                                    value_84 = value_83 == 6
                                    if value_84:
                                        def value_85():
                                            nonlocal local_t2p_l4309_e1aa11c7e6_45, local_t2p_l4310_dac793c51a_60
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l4312_a46070ef31_85 = 0.0
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_87 = local_t2p_l4312_a46070ef31_85
                                                            value_88 = local_t2p_l4300_0890868588_1.get()
                                                            if value_88.tag != 6:
                                                                raise PortableFault(1, None)
                                                            value_89 = value_88._read(0)
                                                            if value_89 is None:
                                                                raise PortableFault(1, None)
                                                            value_90 = value_89.get()
                                                            value_91 = (value_90._fields[3].get() if value_90._addressed & (1 << 3) else value_90._fields[3])
                                                            if value_91 is None:
                                                                raise PortableFault(1, None)
                                                            value_92 = value_91.get()
                                                            value_93 = len(value_92.cells)
                                                            value_94 = int(value_93) & ((1 << 64) - 1)
                                                            value_95 = float(value_94)
                                                            value_96 = value_87 < value_95
                                                            value_97 = value_96
                                                        finally:
                                                            _roots.heap.poll()
                                                        if not value_97:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_98 = local_t2p_l4300_0890868588_1.get()
                                                                    if value_98.tag != 6:
                                                                        raise PortableFault(1, None)
                                                                    value_99 = value_98._read(0)
                                                                    if value_99 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_100 = value_99.get()
                                                                    value_101 = (value_100._fields[3].get() if value_100._addressed & (1 << 3) else value_100._fields[3])
                                                                    if value_101 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_102 = value_101.get()
                                                                    value_103 = local_t2p_l4312_a46070ef31_85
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
                                                                    value_106 = value_102.cells[value_105].get()
                                                                    local_t2p_l4313_6f09dfef19_106 = _roots.bind(_Cell(value_106))
                                                                finally:
                                                                    _roots.heap.poll()
                                                                with _roots.heap.statement_context:
                                                                    value_108 = local_t2p_l4313_6f09dfef19_106.get()
                                                                    _roots.operands[-1].append(value_108)
                                                                    if value_108 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_109 = value_108.get()
                                                                    _roots.operands[-1].append(value_109)
                                                                    value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                                                                    _roots.operands[-1].append(value_110)
                                                                    value_111 = _storage._read_tag_37f69ecb266d05(value_110, _roots.operands[-1])
                                                                    value_112 = value_111 == 4
                                                                    value_113 = value_112
                                                                    if value_112:
                                                                        value_114 = local_t2p_l4313_6f09dfef19_106.get()
                                                                        _roots.operands[-1].append(value_114)
                                                                        if value_114 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_115 = value_114.get()
                                                                        _roots.operands[-1].append(value_115)
                                                                        value_116 = (value_115._fields[0].get() if value_115._addressed & (1 << 0) else value_115._fields[0])
                                                                        _roots.operands[-1].append(value_116)
                                                                        if value_116.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_117 = value_116._read(0)
                                                                        value_118 = local_t2p_l4310_dac793c51a_60
                                                                        value_119 = value_117 == value_118
                                                                        value_113 = value_119
                                                                    if value_113:
                                                                        try:
                                                                            value_120 = None
                                                                            try:
                                                                                value_122 = local_t2p_l4313_6f09dfef19_106.get()
                                                                                if value_122 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_123 = value_122.get()
                                                                                value_121 = value_123
                                                                            except PortableFault as value_124:
                                                                                value_120 = value_124
                                                                                value_121 = None
                                                                            value_125 = local_t2p_l4311_48b617a487_80.get()
                                                                            value_126 = _storage._copy_37f69ecb266d05(value_125, False)
                                                                            if value_120 is not None:
                                                                                raise value_120
                                                                            value_121._cell(1).value = _storage._store_37f69ecb266d05(value_121._cell(1).value, value_126)
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                        try:
                                                                            value_127 = None
                                                                            try:
                                                                                value_129 = local_t2p_l4313_6f09dfef19_106.get()
                                                                                if value_129 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_130 = value_129.get()
                                                                                value_128 = value_130
                                                                            except PortableFault as value_131:
                                                                                value_127 = value_131
                                                                                value_128 = None
                                                                            if value_127 is not None:
                                                                                raise value_127
                                                                            value_128._cell(8).value = ""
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
                                                                value_132 = local_t2p_l4312_a46070ef31_85
                                                                value_133 = value_132 + 1.0
                                                                local_t2p_l4312_a46070ef31_85 = value_133
                                                            finally:
                                                                _roots.heap.poll()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_85()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_134 = local_t2p_l4309_e1aa11c7e6_45
                                value_135 = value_134 + 1.0
                                local_t2p_l4309_e1aa11c7e6_45 = value_135
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_136 = local_t2p_l4299_c7f88130e9_0.get()
                _roots.operands[-1].append(value_136)
                value_137 = _Cell(value_136)
                _roots.operands[-1].append(value_137)
                value_138 = _Cell("EventTarget")
                _roots.operands[-1].append(value_138)
                value_139 = _Cell(False)
                _roots.operands[-1].append(value_139)
                value_140 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_137, value_138, value_139)
                _roots.operands[-1].append(value_140)
                local_t2p_l4314_d9cd71c613_140 = _roots.bind(_Cell(value_140))
            with _roots.heap.statement_context:
                value_142 = _Cell("EventTarget")
                _roots.operands[-1].append(value_142)
                value_143 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_fcdef3aaaa(state, value_142)
                _roots.operands[-1].append(value_143)
                local_t2p_l4315_95ac4f011e_143 = _roots.bind(_Cell(value_143))
            with _roots.heap.statement_context:
                value_145 = local_t2p_l4314_d9cd71c613_140.get()
                _roots.operands[-1].append(value_145)
                value_146 = _storage._read_tag_37f69ecb266d05(value_145, _roots.operands[-1])
                value_147 = value_146 == 6
                if value_147:
                    with _roots.heap.statement_context:
                        value_148 = _roots.keep(None)
                        try:
                            value_150 = local_t2p_l4314_d9cd71c613_140.get()
                            _roots.operands[-1].append(value_150)
                            if value_150.tag != 6:
                                raise PortableFault(1, None)
                            value_151 = value_150._read(0)
                            _roots.operands[-1].append(value_151)
                            if value_151 is None:
                                raise PortableFault(1, None)
                            value_152 = value_151.get()
                            _roots.operands[-1].append(value_152)
                            value_149 = value_152
                        except PortableFault as value_153:
                            value_148 = value_153
                            value_149 = None
                        value_154 = _Cell("EventTarget")
                        _roots.operands[-1].append(value_154)
                        def value_155():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_155()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976), (state, ))
                        value_156 = _roots.keep(value_155())
                        value_157 = _Cell(value_156)
                        _roots.operands[-1].append(value_157)
                        value_158 = local_t2p_l4305_3b4d08c942_24.get()
                        _roots.operands[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _roots.operands[-1].append(value_159)
                        def value_160(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_161 = capture0.get()
                                value_162 = _Cell(value_161)
                                return value_160(value_162)
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31), (state, capture0,))
                        value_163 = _roots.keep(value_160(value_159))
                        value_164 = _Cell(value_163)
                        _roots.operands[-1].append(value_164)
                        value_165 = local_t2p_l4315_95ac4f011e_143.get()
                        _roots.operands[-1].append(value_165)
                        if value_165 is None:
                            raise PortableFault(1, None)
                        value_166 = value_165.get()
                        _roots.operands[-1].append(value_166)
                        value_167 = (value_166._fields[2].get() if value_166._addressed & (1 << 2) else value_166._fields[2])
                        value_168 = _Cell(value_167)
                        _roots.operands[-1].append(value_168)
                        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, [value_154, value_157, value_164, value_168])
                        _roots.operands[-1].append(value_169)
                        if value_148 is not None:
                            raise value_148
                        value_149._cell(5).value = _storage._store_798546d244897c(value_149._cell(5).value, value_169)
                else:
                    pass
            with _roots.heap.statement_context:
                value_170 = local_t2p_l4299_c7f88130e9_0.get()
                _roots.operands[-1].append(value_170)
                value_171 = _Cell(value_170)
                _roots.operands[-1].append(value_171)
                value_172 = _Cell("Event")
                _roots.operands[-1].append(value_172)
                value_173 = _Cell(True)
                _roots.operands[-1].append(value_173)
                value_174 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_171, value_172, value_173)
                _roots.operands[-1].append(value_174)
                local_t2p_l4316_7ef57c711d_174 = _roots.bind(_Cell(value_174))
            with _roots.heap.statement_context:
                value_176 = local_t2p_l4299_c7f88130e9_0.get()
                _roots.operands[-1].append(value_176)
                value_177 = _Cell(value_176)
                _roots.operands[-1].append(value_177)
                value_178 = _Cell("Event")
                _roots.operands[-1].append(value_178)
                value_179 = _Cell(False)
                _roots.operands[-1].append(value_179)
                value_180 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_177, value_178, value_179)
                _roots.operands[-1].append(value_180)
                local_t2p_l4317_66468745b5_180 = _roots.bind(_Cell(value_180))
            with _roots.heap.statement_context:
                value_182 = _Cell("Event")
                _roots.operands[-1].append(value_182)
                value_183 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_fcdef3aaaa(state, value_182)
                _roots.operands[-1].append(value_183)
                local_t2p_l4318_9d92ce6339_183 = _roots.bind(_Cell(value_183))
            with _roots.heap.statement_context:
                value_185 = local_t2p_l4317_66468745b5_180.get()
                _roots.operands[-1].append(value_185)
                value_186 = _storage._read_tag_37f69ecb266d05(value_185, _roots.operands[-1])
                value_187 = value_186 == 6
                if value_187:
                    with _roots.heap.statement_context:
                        value_188 = _roots.keep(None)
                        try:
                            value_190 = local_t2p_l4317_66468745b5_180.get()
                            _roots.operands[-1].append(value_190)
                            if value_190.tag != 6:
                                raise PortableFault(1, None)
                            value_191 = value_190._read(0)
                            _roots.operands[-1].append(value_191)
                            if value_191 is None:
                                raise PortableFault(1, None)
                            value_192 = value_191.get()
                            _roots.operands[-1].append(value_192)
                            value_189 = value_192
                        except PortableFault as value_193:
                            value_188 = value_193
                            value_189 = None
                        value_194 = _Cell("Event")
                        _roots.operands[-1].append(value_194)
                        def value_195():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_195()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6), (state, ))
                        value_196 = _roots.keep(value_195())
                        value_197 = _Cell(value_196)
                        _roots.operands[-1].append(value_197)
                        value_198 = local_t2p_l4305_3b4d08c942_24.get()
                        _roots.operands[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _roots.operands[-1].append(value_199)
                        def value_200(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_201 = capture0.get()
                                value_202 = _Cell(value_201)
                                return value_200(value_202)
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3), (state, capture0,))
                        value_203 = _roots.keep(value_200(value_199))
                        value_204 = _Cell(value_203)
                        _roots.operands[-1].append(value_204)
                        value_205 = local_t2p_l4318_9d92ce6339_183.get()
                        _roots.operands[-1].append(value_205)
                        if value_205 is None:
                            raise PortableFault(1, None)
                        value_206 = value_205.get()
                        _roots.operands[-1].append(value_206)
                        value_207 = (value_206._fields[2].get() if value_206._addressed & (1 << 2) else value_206._fields[2])
                        value_208 = _Cell(value_207)
                        _roots.operands[-1].append(value_208)
                        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, [value_194, value_197, value_204, value_208])
                        _roots.operands[-1].append(value_209)
                        if value_188 is not None:
                            raise value_188
                        value_189._cell(5).value = _storage._store_798546d244897c(value_189._cell(5).value, value_209)
                else:
                    pass
            with _roots.heap.statement_context:
                value_210 = local_t2p_l4299_c7f88130e9_0.get()
                _roots.operands[-1].append(value_210)
                value_211 = _Cell(value_210)
                _roots.operands[-1].append(value_211)
                value_212 = _Cell("SubmitEvent")
                _roots.operands[-1].append(value_212)
                value_213 = _Cell(True)
                _roots.operands[-1].append(value_213)
                value_214 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_211, value_212, value_213)
                _roots.operands[-1].append(value_214)
                value_215 = _Cell(value_214)
                _roots.operands[-1].append(value_215)
                value_216 = _Cell("SubmitEvent.prototype")
                _roots.operands[-1].append(value_216)
                value_217 = _Cell("submitter")
                _roots.operands[-1].append(value_217)
                value_218 = _Cell("get")
                _roots.operands[-1].append(value_218)
                value_219 = local_t2p_l4305_3b4d08c942_24.get()
                _roots.operands[-1].append(value_219)
                value_220 = _Cell(value_219)
                _roots.operands[-1].append(value_220)
                def value_221(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_222 = capture0.get()
                        value_223 = _Cell(value_222)
                        return value_221(value_223)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9), (state, capture0,))
                value_224 = _roots.keep(value_221(value_220))
                value_225 = _Cell(value_224)
                _roots.operands[-1].append(value_225)
                value_226 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_215, value_216, value_217, value_218, value_225)
                _roots.operands[-1].append(value_226)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_227 = [_Cell(item) for item in ("type", "target", "srcElement", "currentTarget", "eventPhase", "bubbles", "cancelable", "composed", "defaultPrevented", "cancelBubble", "returnValue",)]
                        value_228 = _Vector(value_227, 11)
                        local_t2p_l4319_cc14708586_228 = _roots.bind(_Cell(value_228))
                    finally:
                        _roots.heap.poll()
                    value_230 = _roots.keep(local_t2p_l4319_cc14708586_228)
                    value_231 = _roots.keep(value_230)
                local_t2p_l4320_69d8ca7aeb_231 = _roots.bind(_Cell(value_231))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4321_d87744cfc1_232 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_234 = local_t2p_l4321_d87744cfc1_232
                            value_235 = local_t2p_l4320_69d8ca7aeb_231.get()
                            if value_235 is None:
                                raise PortableFault(1, None)
                            value_236 = value_235.get()
                            value_237 = len(value_236.cells)
                            value_238 = int(value_237) & ((1 << 64) - 1)
                            value_239 = float(value_238)
                            value_240 = value_234 < value_239
                            value_241 = value_240
                        finally:
                            _roots.heap.poll()
                        if not value_241:
                            break
                        try:
                            try:
                                value_242 = local_t2p_l4320_69d8ca7aeb_231.get()
                                if value_242 is None:
                                    raise PortableFault(1, None)
                                value_243 = value_242.get()
                                value_244 = local_t2p_l4321_d87744cfc1_232
                                value_245 = value_244
                                if math.isnan(value_245):
                                    value_245 = 0
                                elif math.isinf(value_245):
                                    value_245 = ((1 << 64) - 1) if value_245 > 0 else 0
                                else:
                                    value_245 = int(value_245)
                                value_246 = int(value_245) & ((1 << 64) - 1)
                                if value_246 < 0 or value_246 >= len(value_243.cells):
                                    raise PortableFault(1, None)
                                value_247 = value_243.cells[value_246].get()
                                local_t2p_l4322_3f0f56b7c1_247 = value_247
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_249 = local_t2p_l4316_7ef57c711d_174.get()
                                _roots.operands[-1].append(value_249)
                                value_250 = _storage._copy_37f69ecb266d05(value_249, False)
                                _roots.operands[-1].append(value_250)
                                value_251 = _Cell(value_250)
                                _roots.operands[-1].append(value_251)
                                value_252 = _Cell("Event.prototype")
                                _roots.operands[-1].append(value_252)
                                value_253 = local_t2p_l4322_3f0f56b7c1_247
                                value_254 = _Cell(value_253)
                                _roots.operands[-1].append(value_254)
                                value_255 = _Cell("get")
                                _roots.operands[-1].append(value_255)
                                value_256 = local_t2p_l4305_3b4d08c942_24.get()
                                _roots.operands[-1].append(value_256)
                                value_257 = _Cell(value_256)
                                _roots.operands[-1].append(value_257)
                                value_258 = local_t2p_l4322_3f0f56b7c1_247
                                value_259 = _Cell(value_258)
                                _roots.operands[-1].append(value_259)
                                def value_260(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_261 = capture0.get()
                                        value_262 = _Cell(value_261)
                                        value_263 = capture1.get()
                                        value_264 = _Cell(value_263)
                                        return value_260(value_262, value_264)
                                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff), (state, capture0, capture1,))
                                value_265 = _roots.keep(value_260(value_257, value_259))
                                value_266 = _Cell(value_265)
                                _roots.operands[-1].append(value_266)
                                value_267 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_251, value_252, value_254, value_255, value_266)
                                _roots.operands[-1].append(value_267)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_268 = local_t2p_l4321_d87744cfc1_232
                                value_269 = value_268 + 1.0
                                local_t2p_l4321_d87744cfc1_232 = value_269
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4323_656f5dfdcb_269 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_271 = local_t2p_l4323_656f5dfdcb_269
                            value_272 = value_271 < 2.0
                            value_273 = value_272
                        finally:
                            _roots.heap.poll()
                        if not value_273:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_274 = local_t2p_l4323_656f5dfdcb_269
                                value_275 = value_274 == 0.0
                                if value_275:
                                    value_276 = "cancelBubble"
                                else:
                                    value_276 = "returnValue"
                                local_t2p_l4324_a48a89fd0f_276 = value_276
                            with _roots.heap.statement_context:
                                value_278 = local_t2p_l4316_7ef57c711d_174.get()
                                _roots.operands[-1].append(value_278)
                                value_279 = _storage._copy_37f69ecb266d05(value_278, False)
                                _roots.operands[-1].append(value_279)
                                value_280 = _Cell(value_279)
                                _roots.operands[-1].append(value_280)
                                value_281 = _Cell("Event.prototype")
                                _roots.operands[-1].append(value_281)
                                value_282 = local_t2p_l4324_a48a89fd0f_276
                                value_283 = _Cell(value_282)
                                _roots.operands[-1].append(value_283)
                                value_284 = _Cell("set")
                                _roots.operands[-1].append(value_284)
                                value_285 = local_t2p_l4305_3b4d08c942_24.get()
                                _roots.operands[-1].append(value_285)
                                value_286 = _Cell(value_285)
                                _roots.operands[-1].append(value_286)
                                value_287 = local_t2p_l4324_a48a89fd0f_276
                                value_288 = _Cell(value_287)
                                _roots.operands[-1].append(value_288)
                                def value_289(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_290 = capture0.get()
                                        value_291 = _Cell(value_290)
                                        value_292 = capture1.get()
                                        value_293 = _Cell(value_292)
                                        return value_289(value_291, value_293)
                                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d), (state, capture0, capture1,))
                                value_294 = _roots.keep(value_289(value_286, value_288))
                                value_295 = _Cell(value_294)
                                _roots.operands[-1].append(value_295)
                                value_296 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_280, value_281, value_283, value_284, value_295)
                                _roots.operands[-1].append(value_296)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_297 = local_t2p_l4323_656f5dfdcb_269
                                value_298 = value_297 + 1.0
                                local_t2p_l4323_656f5dfdcb_269 = value_298
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4325_b5aa6e0875_298 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_300 = local_t2p_l4325_b5aa6e0875_298
                            value_301 = value_300 < 3.0
                            value_302 = value_301
                        finally:
                            _roots.heap.poll()
                        if not value_302:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_303 = local_t2p_l4325_b5aa6e0875_298
                                value_304 = value_303 == 0.0
                                if value_304:
                                    value_305 = "preventDefault"
                                else:
                                    value_306 = local_t2p_l4325_b5aa6e0875_298
                                    value_307 = value_306 == 1.0
                                    if value_307:
                                        value_308 = "stopPropagation"
                                    else:
                                        value_308 = "stopImmediatePropagation"
                                    value_305 = value_308
                                local_t2p_l4326_532073a9bf_308 = value_305
                            with _roots.heap.statement_context:
                                value_310 = local_t2p_l4316_7ef57c711d_174.get()
                                _roots.operands[-1].append(value_310)
                                value_311 = _storage._copy_37f69ecb266d05(value_310, False)
                                _roots.operands[-1].append(value_311)
                                value_312 = _Cell(value_311)
                                _roots.operands[-1].append(value_312)
                                value_313 = _Cell("Event.prototype")
                                _roots.operands[-1].append(value_313)
                                value_314 = local_t2p_l4326_532073a9bf_308
                                value_315 = _Cell(value_314)
                                _roots.operands[-1].append(value_315)
                                value_316 = _Cell("value")
                                _roots.operands[-1].append(value_316)
                                value_317 = local_t2p_l4305_3b4d08c942_24.get()
                                _roots.operands[-1].append(value_317)
                                value_318 = _Cell(value_317)
                                _roots.operands[-1].append(value_318)
                                value_319 = local_t2p_l4326_532073a9bf_308
                                value_320 = _Cell(value_319)
                                _roots.operands[-1].append(value_320)
                                def value_321(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_322 = capture0.get()
                                        value_323 = _Cell(value_322)
                                        value_324 = capture1.get()
                                        value_325 = _Cell(value_324)
                                        return value_321(value_323, value_325)
                                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9), (state, capture0, capture1,))
                                value_326 = _roots.keep(value_321(value_318, value_320))
                                value_327 = _Cell(value_326)
                                _roots.operands[-1].append(value_327)
                                value_328 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_312, value_313, value_315, value_316, value_327)
                                _roots.operands[-1].append(value_328)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_329 = local_t2p_l4325_b5aa6e0875_298
                                value_330 = value_329 + 1.0
                                local_t2p_l4325_b5aa6e0875_298 = value_330
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_331 = local_t2p_l4316_7ef57c711d_174.get()
                _roots.operands[-1].append(value_331)
                value_332 = _storage._copy_37f69ecb266d05(value_331, False)
                _roots.operands[-1].append(value_332)
                value_333 = _Cell(value_332)
                _roots.operands[-1].append(value_333)
                value_334 = _Cell("Event.prototype")
                _roots.operands[-1].append(value_334)
                value_335 = _Cell("timeStamp")
                _roots.operands[-1].append(value_335)
                value_336 = _Cell("get")
                _roots.operands[-1].append(value_336)
                value_337 = local_t2p_l4305_3b4d08c942_24.get()
                _roots.operands[-1].append(value_337)
                value_338 = _Cell(value_337)
                _roots.operands[-1].append(value_338)
                def value_339(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_340 = capture0.get()
                        value_341 = _Cell(value_340)
                        return value_339(value_341)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865), (state, capture0,))
                value_342 = _roots.keep(value_339(value_338))
                value_343 = _Cell(value_342)
                _roots.operands[-1].append(value_343)
                value_344 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_333, value_334, value_335, value_336, value_343)
                _roots.operands[-1].append(value_344)
            with _roots.heap.statement_context:
                value_345 = local_t2p_l4316_7ef57c711d_174.get()
                _roots.operands[-1].append(value_345)
                value_346 = _storage._copy_37f69ecb266d05(value_345, False)
                _roots.operands[-1].append(value_346)
                value_347 = _Cell(value_346)
                _roots.operands[-1].append(value_347)
                value_348 = _Cell("Event.prototype")
                _roots.operands[-1].append(value_348)
                value_349 = _Cell("composedPath")
                _roots.operands[-1].append(value_349)
                value_350 = _Cell("value")
                _roots.operands[-1].append(value_350)
                value_351 = local_t2p_l4305_3b4d08c942_24.get()
                _roots.operands[-1].append(value_351)
                value_352 = _Cell(value_351)
                _roots.operands[-1].append(value_352)
                def value_353(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_354 = capture0.get()
                        value_355 = _Cell(value_354)
                        return value_353(value_355)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da), (state, capture0,))
                value_356 = _roots.keep(value_353(value_352))
                value_357 = _Cell(value_356)
                _roots.operands[-1].append(value_357)
                value_358 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_347, value_348, value_349, value_350, value_357)
                _roots.operands[-1].append(value_358)
            try:
                value_359 = local_t2p_l4305_3b4d08c942_24.get()
                _roots.operands[0].append(value_359)
                return value_359
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad = False
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad(state, local_t2p_l4327_60778b0a06_0) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad = True
    with state._heap.frame(state, (local_t2p_l4327_60778b0a06_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4328_fa8c40996a_1 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = local_t2p_l4328_fa8c40996a_1
                            value_4 = local_t2p_l4327_60778b0a06_0.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_3 < value_10
                            value_12 = value_11
                        finally:
                            _roots.heap.poll()
                        if not value_12:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_13 = local_t2p_l4327_60778b0a06_0.get()
                                _roots.operands[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _roots.operands[-1].append(value_14)
                                value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                                _roots.operands[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _roots.operands[-1].append(value_16)
                                value_17 = local_t2p_l4328_fa8c40996a_1
                                value_18 = _roots.keep(value_17)
                                if math.isnan(value_18):
                                    value_18 = 0
                                elif math.isinf(value_18):
                                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                                else:
                                    value_18 = int(value_18)
                                value_19 = int(value_18) & ((1 << 64) - 1)
                                if value_19 < 0 or value_19 >= len(value_16.cells):
                                    raise PortableFault(1, None)
                                value_20 = value_16.cells[value_19].get()
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_3e1b0d10f2(state, value_21)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_23 = local_t2p_l4328_fa8c40996a_1
                                value_24 = value_23 + 1.0
                                local_t2p_l4328_fa8c40996a_1 = value_24
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_25 = _roots.keep(None)
                try:
                    value_27 = local_t2p_l4327_60778b0a06_0.get()
                    _roots.operands[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _roots.operands[-1].append(value_28)
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                with _roots.heap.scope_context:
                    try:
                        value_30 = _Vector([], 0)
                        local_t2p_l4329_4d69d6f241_30 = _roots.bind(_Cell(value_30))
                    finally:
                        _roots.heap.poll()
                    value_32 = _roots.keep(local_t2p_l4329_4d69d6f241_30)
                    value_33 = _roots.keep(value_32)
                if value_25 is not None:
                    raise value_25
                value_26._cell(3).value = value_33
            with _roots.heap.statement_context:
                value_34 = _roots.keep(None)
                try:
                    value_36 = local_t2p_l4327_60778b0a06_0.get()
                    _roots.operands[-1].append(value_36)
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    _roots.operands[-1].append(value_37)
                    value_35 = value_37
                except PortableFault as value_38:
                    value_34 = value_38
                    value_35 = None
                value_39 = _roots.keep(_WeakMap(state._heap))
                if value_34 is not None:
                    raise value_34
                value_35._cell(4).value = value_39
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c(state, local_t2p_l4330_20a0f63e1a_0, local_t2p_l4331_935fde7894_1, local_t2p_l4332_0829010def_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c = True
    with state._heap.frame(state, (local_t2p_l4330_20a0f63e1a_0, local_t2p_l4331_935fde7894_1, local_t2p_l4332_0829010def_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4330_20a0f63e1a_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4331_935fde7894_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[8].get() if value_10._addressed & (1 << 8) else value_10._fields[8])
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9(state, local_t2p_l4333_0d107f8b4b_0, local_t2p_l4334_786f59896d_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9, unit_b33da46ed721, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9 = True
    with state._heap.frame(state, (local_t2p_l4333_0d107f8b4b_0, local_t2p_l4334_786f59896d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4334_786f59896d_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l4333_0d107f8b4b_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b(state, value_4, value_6)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed(state, local_t2p_l4335_19ab2afd94_0, local_t2p_l4336_ea826434d8_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed, unit_b33da46ed721, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed = True
    with state._heap.frame(state, (local_t2p_l4335_19ab2afd94_0, local_t2p_l4336_ea826434d8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4336_ea826434d8_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l4335_19ab2afd94_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b(state, value_4, value_6)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d(state, local_t2p_l4337_9eb41f09ce_0, local_t2p_l4338_d51f62dc48_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d, unit_b33da46ed721, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d = True
    with state._heap.frame(state, (local_t2p_l4337_9eb41f09ce_0, local_t2p_l4338_d51f62dc48_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4337_9eb41f09ce_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l4338_d51f62dc48_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_4, value_6)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584(state, local_t2p_l4339_a76bcf148f_0):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584 = True
    with state._heap.frame(state, (local_t2p_l4339_a76bcf148f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122(state, local_t2p_l4340_f1f0a701ad_0):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122"
    with state._heap.frame(state, (local_t2p_l4340_f1f0a701ad_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4340_f1f0a701ad_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.invoke()
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98(state, local_t2p_l4341_10865d4261_0, local_t2p_l4342_5c002719ae_1) -> bool:
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98 = True
    with state._heap.frame(state, (local_t2p_l4341_10865d4261_0, local_t2p_l4342_5c002719ae_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("t2p: browser AbortSignal owner is not installed")
                _roots.operands[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _roots.operands[-1].append(value_4)
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3(state, local_t2p_l4343_330fc9791c_0, local_t2p_l4344_f58ade77d7_1, local_t2p_l4345_a9096d26d2_2, local_t2p_l4346_a752d5c676_3, local_t2p_l4347_62edc0081d_4, local_t2p_l4348_f56d93a151_5, local_t2p_l4349_47820b002c_6) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3 = True
    with state._heap.frame(state, (local_t2p_l4343_330fc9791c_0, local_t2p_l4344_f58ade77d7_1, local_t2p_l4345_a9096d26d2_2, local_t2p_l4346_a752d5c676_3, local_t2p_l4347_62edc0081d_4, local_t2p_l4348_f56d93a151_5, local_t2p_l4349_47820b002c_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = _Cell("t2p: browser AbortSignal owner is not installed")
                _roots.operands[-1].append(value_8)
                value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_8)
                _roots.operands[-1].append(value_9)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de(state, local_t2p_l4350_b24e8bbbd6_0, local_t2p_l4351_a95e97438c_1, local_t2p_l4352_ffaff7ad9d_2, local_t2p_l4353_e874e62071_3):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de"
    with state._heap.frame(state, (local_t2p_l4350_b24e8bbbd6_0, local_t2p_l4351_a95e97438c_1, local_t2p_l4352_ffaff7ad9d_2, local_t2p_l4353_e874e62071_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4350_b24e8bbbd6_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4352_ffaff7ad9d_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l4353_e874e62071_3.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l4351_a95e97438c_1.get()
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac(state, value_6, value_9, value_11, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976(state, local_t2p_l4354_3adce3c0e7_0, local_t2p_l4355_6722a799b8_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976 = True
    with state._heap.frame(state, (local_t2p_l4354_3adce3c0e7_0, local_t2p_l4355_6722a799b8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("Failed to construct 'EventTarget': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _roots.operands[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31(state, local_t2p_l4356_179738b0be_0, local_t2p_l4357_784cea7dc8_1, local_t2p_l4358_a47eb8db5c_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31"
    with state._heap.frame(state, (local_t2p_l4356_179738b0be_0, local_t2p_l4357_784cea7dc8_1, local_t2p_l4358_a47eb8db5c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4356_179738b0be_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4357_784cea7dc8_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
            try:
                value_10 = local_t2p_l4357_784cea7dc8_1.get()
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[0].append(value_11)
                return value_11
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6(state, local_t2p_l4359_5eb4276d7b_0, local_t2p_l4360_217da523b2_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6 = True
    with state._heap.frame(state, (local_t2p_l4359_5eb4276d7b_0, local_t2p_l4360_217da523b2_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("Failed to construct 'Event': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _roots.operands[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3(state, local_t2p_l4361_0f7ae1c850_0, local_t2p_l4362_e11180e598_1, local_t2p_l4363_77fc7a9483_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3, unit_978244ecfe9e, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3 = True
    with state._heap.frame(state, (local_t2p_l4361_0f7ae1c850_0, local_t2p_l4362_e11180e598_1, local_t2p_l4363_77fc7a9483_2,)) as _roots:
        try:
            try:
                local_t2p_l4364_4f27da44be_3 = "Failed to construct 'Event': "
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4363_77fc7a9483_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(1.0)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l4364_4f27da44be_3
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_6, value_7, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l4363_77fc7a9483_2.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = _roots.keep(0.0)
                if math.isnan(value_13):
                    value_13 = 0
                elif math.isinf(value_13):
                    value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                else:
                    value_13 = int(value_13)
                value_14 = int(value_13) & ((1 << 64) - 1)
                if value_14 < 0 or value_14 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_15 = value_12.cells[value_14].get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l4364_4f27da44be_3
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_17, value_19)
                local_t2p_l4365_e0c37aaae7_20 = value_20
            with _roots.heap.statement_context:
                value_22 = local_t2p_l4363_77fc7a9483_2.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(1.0)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                local_t2p_l4366_c156d70470_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = local_t2p_l4366_c156d70470_25.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l4364_4f27da44be_3
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e(state, value_29, value_31)
            with _roots.heap.statement_context:
                value_33 = local_t2p_l4366_c156d70470_25.get()
                _roots.operands[-1].append(value_33)
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell("bubbles")
                _roots.operands[-1].append(value_36)
                value_37 = fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, value_35, value_36)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_38)
                local_t2p_l4367_2e028d1c01_39 = value_39
            with _roots.heap.statement_context:
                value_41 = local_t2p_l4366_c156d70470_25.get()
                _roots.operands[-1].append(value_41)
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell("cancelable")
                _roots.operands[-1].append(value_44)
                value_45 = fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, value_43, value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_46)
                local_t2p_l4368_ff458be6b8_47 = value_47
            with _roots.heap.statement_context:
                value_49 = local_t2p_l4366_c156d70470_25.get()
                _roots.operands[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell("composed")
                _roots.operands[-1].append(value_52)
                value_53 = fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, value_51, value_52)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_54)
                local_t2p_l4369_10b889d5c3_55 = value_55
            with _roots.heap.statement_context:
                value_57 = local_t2p_l4361_0f7ae1c850_0.get()
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell("Event")
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l4365_e0c37aaae7_20
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = local_t2p_l4367_2e028d1c01_39
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = local_t2p_l4368_ff458be6b8_47
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = local_t2p_l4369_10b889d5c3_55
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(False)
                _roots.operands[-1].append(value_68)
                value_69 = fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_58, value_59, value_61, value_63, value_65, value_67, value_68)
                _roots.operands[-1].append(value_69)
                local_t2p_l4370_1982171ee0_69 = _roots.bind(_Cell(value_69))
            with _roots.heap.statement_context:
                value_71 = local_t2p_l4370_1982171ee0_69.get()
                _roots.operands[-1].append(value_71)
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                _roots.operands[-1].append(value_72)
                value_73 = (value_72._fields[3].get() if value_72._addressed & (1 << 3) else value_72._fields[3])
                _roots.operands[-1].append(value_73)
                value_74 = _storage._read_tag_37f69ecb266d05(value_73, _roots.operands[-1])
                value_75 = value_74 == 6
                value_76 = value_75
                if value_75:
                    value_77 = local_t2p_l4362_e11180e598_1.get()
                    _roots.operands[-1].append(value_77)
                    value_78 = _storage._read_tag_37f69ecb266d05(value_77, _roots.operands[-1])
                    value_79 = value_78 == 6
                    value_76 = value_79
                if value_76:
                    try:
                        value_80 = None
                        try:
                            value_82 = local_t2p_l4370_1982171ee0_69.get()
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                            if value_84.tag != 6:
                                raise PortableFault(1, None)
                            value_85 = value_84._read(0)
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85.get()
                            value_81 = value_86
                        except PortableFault as value_87:
                            value_80 = value_87
                            value_81 = None
                        value_88 = local_t2p_l4362_e11180e598_1.get()
                        if value_88.tag != 6:
                            raise PortableFault(1, None)
                        value_89 = value_88._read(0)
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89.get()
                        value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                        value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                        if value_80 is not None:
                            raise value_80
                        value_81._cell(0).value = _storage._store_37f69ecb266d05(value_81._cell(0).value, value_92)
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_93 = local_t2p_l4370_1982171ee0_69.get()
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                value_95 = (value_94._fields[3].get() if value_94._addressed & (1 << 3) else value_94._fields[3])
                value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                _roots.operands[0].append(value_96)
                return value_96
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9(state, local_t2p_l4371_77c1142e05_0, local_t2p_l4372_9c2d854f71_1, local_t2p_l4373_d409b4a947_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9 = True
    with state._heap.frame(state, (local_t2p_l4371_77c1142e05_0, local_t2p_l4372_9c2d854f71_1, local_t2p_l4373_d409b4a947_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4371_77c1142e05_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4372_9c2d854f71_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l4374_e0c9ee155b_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l4374_e0c9ee155b_9.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                value_14 = _roots.keep(not (value_13))
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_15)
                        _roots.operands[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                else:
                    pass
            try:
                value_17 = local_t2p_l4374_e0c9ee155b_9.get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[0].append(value_20)
                return value_20
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff(state, local_t2p_l4375_6f691e3b8b_0, local_t2p_l4376_d81b473d27_1, local_t2p_l4377_dffec84233_2, local_t2p_l4378_d68eed581e_3):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff, unit_232313f05355, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff = True
    with state._heap.frame(state, (local_t2p_l4375_6f691e3b8b_0, local_t2p_l4376_d81b473d27_1, local_t2p_l4377_dffec84233_2, local_t2p_l4378_d68eed581e_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4375_6f691e3b8b_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4377_dffec84233_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l4379_d3a6347d35_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l4376_d81b473d27_1.get()
                value_13 = value_12 == "type"
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l4379_d3a6347d35_10.get()
                        _roots.operands[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_17)
                        _roots.operands[-1].append(value_18)
                        _roots.operands[0].append(value_18)
                        return value_18
                else:
                    pass
            with _roots.heap.statement_context:
                value_19 = local_t2p_l4376_d81b473d27_1.get()
                value_20 = value_19 == "target"
                value_21 = value_20
                if not value_20:
                    value_22 = local_t2p_l4376_d81b473d27_1.get()
                    value_23 = value_22 == "srcElement"
                    value_21 = value_23
                if value_21:
                    try:
                        value_24 = local_t2p_l4379_d3a6347d35_10.get()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = (value_25._fields[9].get() if value_25._addressed & (1 << 9) else value_25._fields[9])
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _roots.operands[0].append(value_27)
                        return value_27
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l4376_d81b473d27_1.get()
                value_29 = value_28 == "currentTarget"
                if value_29:
                    try:
                        value_30 = local_t2p_l4379_d3a6347d35_10.get()
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[10].get() if value_31._addressed & (1 << 10) else value_31._fields[10])
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _roots.operands[0].append(value_33)
                        return value_33
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l4376_d81b473d27_1.get()
                value_35 = value_34 == "eventPhase"
                if value_35:
                    with _roots.heap.statement_context:
                        value_36 = local_t2p_l4379_d3a6347d35_10.get()
                        _roots.operands[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = (value_37._fields[11].get() if value_37._addressed & (1 << 11) else value_37._fields[11])
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_39)
                        _roots.operands[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
                else:
                    pass
            with _roots.heap.statement_context:
                value_41 = local_t2p_l4376_d81b473d27_1.get()
                value_42 = value_41 == "bubbles"
                if value_42:
                    value_44 = local_t2p_l4379_d3a6347d35_10.get()
                    _roots.operands[-1].append(value_44)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    _roots.operands[-1].append(value_45)
                    value_46 = (value_45._fields[5].get() if value_45._addressed & (1 << 5) else value_45._fields[5])
                    value_43 = value_46
                else:
                    value_47 = local_t2p_l4376_d81b473d27_1.get()
                    value_48 = value_47 == "cancelable"
                    if value_48:
                        value_50 = local_t2p_l4379_d3a6347d35_10.get()
                        _roots.operands[-1].append(value_50)
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = (value_51._fields[6].get() if value_51._addressed & (1 << 6) else value_51._fields[6])
                        value_49 = value_52
                    else:
                        value_53 = local_t2p_l4376_d81b473d27_1.get()
                        value_54 = value_53 == "composed"
                        if value_54:
                            value_56 = local_t2p_l4379_d3a6347d35_10.get()
                            _roots.operands[-1].append(value_56)
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            _roots.operands[-1].append(value_57)
                            value_58 = (value_57._fields[7].get() if value_57._addressed & (1 << 7) else value_57._fields[7])
                            value_55 = value_58
                        else:
                            value_59 = local_t2p_l4376_d81b473d27_1.get()
                            value_60 = value_59 == "defaultPrevented"
                            if value_60:
                                value_62 = local_t2p_l4379_d3a6347d35_10.get()
                                _roots.operands[-1].append(value_62)
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _roots.operands[-1].append(value_63)
                                value_64 = (value_63._fields[14].get() if value_63._addressed & (1 << 14) else value_63._fields[14])
                                value_61 = value_64
                            else:
                                value_65 = local_t2p_l4376_d81b473d27_1.get()
                                value_66 = value_65 == "cancelBubble"
                                if value_66:
                                    value_68 = local_t2p_l4379_d3a6347d35_10.get()
                                    _roots.operands[-1].append(value_68)
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _roots.operands[-1].append(value_69)
                                    value_70 = (value_69._fields[16].get() if value_69._addressed & (1 << 16) else value_69._fields[16])
                                    value_67 = value_70
                                else:
                                    value_71 = local_t2p_l4379_d3a6347d35_10.get()
                                    _roots.operands[-1].append(value_71)
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    _roots.operands[-1].append(value_72)
                                    value_73 = (value_72._fields[14].get() if value_72._addressed & (1 << 14) else value_72._fields[14])
                                    value_74 = _roots.keep(not (value_73))
                                    value_67 = value_74
                                value_61 = value_67
                            value_55 = value_61
                        value_49 = value_55
                    value_43 = value_49
                value_75 = _Cell(value_43)
                _roots.operands[-1].append(value_75)
                value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_75)
                _roots.operands[-1].append(value_76)
                _roots.operands[0].append(value_76)
                return value_76
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d(state, local_t2p_l4380_748d17fabb_0, local_t2p_l4381_48e05e8534_1, local_t2p_l4382_33f216c8cd_2, local_t2p_l4383_b7e2eeb6f2_3):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d = True
    with state._heap.frame(state, (local_t2p_l4380_748d17fabb_0, local_t2p_l4381_48e05e8534_1, local_t2p_l4382_33f216c8cd_2, local_t2p_l4383_b7e2eeb6f2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4380_748d17fabb_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4382_33f216c8cd_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l4384_c9f9591cb1_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l4383_b7e2eeb6f2_3.get()
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = _roots.keep(len(value_13.cells))
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 == 0.0
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = _Cell("t2p: zero-argument Event setter needs its original protocol")
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_18)
                        _roots.operands[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l4381_48e05e8534_1.get()
                value_21 = value_20 == "cancelBubble"
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l4383_b7e2eeb6f2_3.get()
                        _roots.operands[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _roots.keep(0.0)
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
                        _roots.operands[-1].append(value_26)
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_28)
                        if value_29:
                            with _roots.heap.statement_context:
                                value_30 = local_t2p_l4384_c9f9591cb1_10.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(False)
                                _roots.operands[-1].append(value_32)
                                value_33 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9(state, value_31, value_32)
                        else:
                            pass
                else:
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l4383_b7e2eeb6f2_3.get()
                        _roots.operands[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _roots.keep(0.0)
                        if math.isnan(value_36):
                            value_36 = 0
                        elif math.isinf(value_36):
                            value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                        else:
                            value_36 = int(value_36)
                        value_37 = int(value_36) & ((1 << 64) - 1)
                        if value_37 < 0 or value_37 >= len(value_35.cells):
                            raise PortableFault(1, None)
                        value_38 = value_35.cells[value_37].get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_40)
                        value_42 = _roots.keep(not (value_41))
                        if value_42:
                            with _roots.heap.statement_context:
                                value_43 = local_t2p_l4384_c9f9591cb1_10.get()
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _roots.operands[-1].append(value_44)
                                value_45 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_44)
                        else:
                            pass
            with _roots.heap.statement_context:
                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9(state, local_t2p_l4385_fce79bd100_0, local_t2p_l4386_42d358b2da_1, local_t2p_l4387_a1246c13e4_2, local_t2p_l4388_72065f51d2_3):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9, unit_8bbb157562b1, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9 = True
    with state._heap.frame(state, (local_t2p_l4385_fce79bd100_0, local_t2p_l4386_42d358b2da_1, local_t2p_l4387_a1246c13e4_2, local_t2p_l4388_72065f51d2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4385_fce79bd100_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4387_a1246c13e4_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l4389_9358db11ee_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l4386_42d358b2da_1.get()
                value_13 = value_12 == "preventDefault"
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l4389_9358db11ee_10.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_15)
                else:
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l4389_9358db11ee_10.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l4386_42d358b2da_1.get()
                        value_20 = value_19 == "stopImmediatePropagation"
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9(state, value_18, value_21)
            with _roots.heap.statement_context:
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865(state, local_t2p_l4390_a44832fefc_0, local_t2p_l4391_4cd8ebd8c6_1, local_t2p_l4392_eac7993259_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865 = True
    with state._heap.frame(state, (local_t2p_l4390_a44832fefc_0, local_t2p_l4391_4cd8ebd8c6_1, local_t2p_l4392_eac7993259_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4390_a44832fefc_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4391_4cd8ebd8c6_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da(state, local_t2p_l4393_24c99acb13_0, local_t2p_l4394_59d64e4a19_1, local_t2p_l4395_dfd8ef36df_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da = True
    with state._heap.frame(state, (local_t2p_l4393_24c99acb13_0, local_t2p_l4394_59d64e4a19_1, local_t2p_l4395_dfd8ef36df_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4393_24c99acb13_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4394_59d64e4a19_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l4396_912d7539aa_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l4397_fa1a301610_11 = _roots.bind(_Cell(value_11))
                    finally:
                        _roots.heap.poll()
                    value_13 = _roots.keep(local_t2p_l4397_fa1a301610_11)
                    value_14 = _roots.keep(value_13)
                local_t2p_l4398_d58d484934_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4399_5040843cd2_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l4399_5040843cd2_15
                            value_18 = local_t2p_l4396_912d7539aa_9.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = (value_19._fields[20].get() if value_19._addressed & (1 << 20) else value_19._fields[20])
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_17 < value_24
                            value_26 = value_25
                        finally:
                            _roots.heap.poll()
                        if not value_26:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_27 = local_t2p_l4398_d58d484934_14.get()
                                _roots.operands[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _roots.operands[-1].append(value_28)
                                value_29 = local_t2p_l4396_912d7539aa_9.get()
                                _roots.operands[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = (value_30._fields[20].get() if value_30._addressed & (1 << 20) else value_30._fields[20])
                                _roots.operands[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = local_t2p_l4399_5040843cd2_15
                                value_34 = _roots.keep(value_33)
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_32.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_32.cells[value_35].get()
                                _roots.operands[-1].append(value_36)
                                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                _roots.operands[-1].append(value_37)
                                value_38 = _roots.keep(value_28.capacity)
                                try:
                                    value_28.cells.append(_Cell(value_37))
                                    value_39 = _roots.keep(len(value_28.cells))
                                    value_28.capacity = value_38 if value_39 <= value_38 else max(value_39, max(1, value_38 * 2))
                                    if value_28.capacity != value_38:
                                        value_28.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_40 = local_t2p_l4399_5040843cd2_15
                                value_41 = value_40 + 1.0
                                local_t2p_l4399_5040843cd2_15 = value_41
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_42 = local_t2p_l4398_d58d484934_14.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_43)
                _roots.operands[-1].append(value_44)
                _roots.operands[0].append(value_44)
                return value_44
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_events_ts_noEvents_1318___4f577b617f(state):
    "Generated function: fn_t2p_rt_browser_events_ts_noEvents_1318___4f577b617f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45809_f170d86008_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45809_f170d86008_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_events_ts_t2p_u7432705f72_f34b7befdc(state):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_u7432705f72_f34b7befdc"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_browser_events_ts_noEvents_1318___4f577b617f(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
