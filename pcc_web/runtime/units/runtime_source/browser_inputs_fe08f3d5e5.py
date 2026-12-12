# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_inputs_ts_InputState_597__78022e9520(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663639366537303735373437333566373437335f7334393665373037353734353337343631373436353566333533393337"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_dirty_d0c92c764c(self):
        return self._cell(1)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(2)

    @property
    def _slot_checkedDirty_0c73f7121a(self):
        return self._cell(3)

    @property
    def _slot_checked_e61a3d78c6(self):
        return self._cell(4)

class Type_t2p_rt_browser_inputs_ts_JsBrowserInputs_46d6d740b9(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663639366537303735373437333566373437335f733461373334323732366637373733363537323439366537303735373437333566333733303333"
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

_linked_fn_t2p_rt_browser_inputs_ts_attr_911____6728479912 = False
def fn_t2p_rt_browser_inputs_ts_attr_911____6728479912(state, local_t2p_l6506_c2756ad14e_0, local_t2p_l6507_9b8ef28dda_1, local_t2p_l6508_4bc0603350_2) -> str:
    "Generated function: fn_t2p_rt_browser_inputs_ts_attr_911____6728479912"
    global _linked_fn_t2p_rt_browser_inputs_ts_attr_911____6728479912, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_inputs_ts_attr_911____6728479912:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_inputs_ts_attr_911____6728479912 = True
    with state._heap.frame(state, (local_t2p_l6506_c2756ad14e_0, local_t2p_l6507_9b8ef28dda_1, local_t2p_l6508_4bc0603350_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6506_c2756ad14e_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l6507_9b8ef28dda_1.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l6508_4bc0603350_2.get()
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_9, value_11, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l6509_644764e5f6_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l6509_644764e5f6_14.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                value_18 = value_17 == 4
                if value_18:
                    value_20 = local_t2p_l6509_644764e5f6_14.get()
                    _roots.operands[-1].append(value_20)
                    if value_20.tag != 4:
                        raise PortableFault(1, None)
                    value_21 = value_20._read(0)
                    value_19 = value_21
                else:
                    value_19 = ""
                return value_19
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_kind_1085____dd3f422fe6 = False
def fn_t2p_rt_browser_inputs_ts_kind_1085____dd3f422fe6(state, local_t2p_l6510_8f253158b7_0, local_t2p_l6511_c3bfecc4f7_1) -> str:
    "Generated function: fn_t2p_rt_browser_inputs_ts_kind_1085____dd3f422fe6"
    global _linked_fn_t2p_rt_browser_inputs_ts_kind_1085____dd3f422fe6, unit_73e301235121, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_inputs_ts_kind_1085____dd3f422fe6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_inputs_ts_kind_1085____dd3f422fe6 = True
    with state._heap.frame(state, (local_t2p_l6510_8f253158b7_0, local_t2p_l6511_c3bfecc4f7_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6510_8f253158b7_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l6511_c3bfecc4f7_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("type")
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_inputs_ts_attr_911____6728479912(state, value_4, value_6, value_7)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_9)
                local_t2p_l6512_c989fb5b14_10 = value_10
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6512_c989fb5b14_10
                value_13 = value_12 == "password"
                if value_13:
                    try:
                        value_14 = local_t2p_l6512_c989fb5b14_10
                        return value_14
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_15 = [_Cell(item) for item in ("hidden", "search", "tel", "url", "email", "date", "month", "week", "time", "datetime-local", "number", "range", "color", "checkbox", "radio", "file", "submit", "image", "reset", "button",)]
                        value_16 = _Vector(value_15, 20)
                        local_t2p_l6513_a0a8959731_16 = _roots.bind(_Cell(value_16))
                    finally:
                        _roots.heap.poll()
                    value_18 = _roots.keep(local_t2p_l6513_a0a8959731_16)
                    value_19 = _roots.keep(value_18)
                local_t2p_l6514_8736a95228_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6515_f89b8bcc38_20 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_22 = local_t2p_l6515_f89b8bcc38_20
                            value_23 = local_t2p_l6514_8736a95228_19.get()
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = len(value_24.cells)
                            value_26 = int(value_25) & ((1 << 64) - 1)
                            value_27 = float(value_26)
                            value_28 = value_22 < value_27
                            value_29 = value_28
                        finally:
                            _roots.heap.poll()
                        if not value_29:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_30 = local_t2p_l6512_c989fb5b14_10
                                value_31 = local_t2p_l6514_8736a95228_19.get()
                                _roots.operands[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = local_t2p_l6515_f89b8bcc38_20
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
                                value_37 = value_30 == value_36
                                if value_37:
                                    with _roots.heap.statement_context:
                                        value_38 = local_t2p_l6512_c989fb5b14_10
                                        value_39 = "t2p: input value mode needs its native protocol: " + value_38
                                        value_40 = _Cell(value_39)
                                        _roots.operands[-1].append(value_40)
                                        value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_40)
                                        _roots.operands[-1].append(value_41)
                                    try:
                                        return ""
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
                                value_42 = local_t2p_l6515_f89b8bcc38_20
                                value_43 = value_42 + 1.0
                                local_t2p_l6515_f89b8bcc38_20 = value_43
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return "text"
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_inputs_ts_state_1580____2cefc4a329(state, local_t2p_l6516_0fee957a4a_0, local_t2p_l6517_af8f700a50_1):
    "Generated function: fn_t2p_rt_browser_inputs_ts_state_1580____2cefc4a329"
    with state._heap.frame(state, (local_t2p_l6516_0fee957a4a_0, local_t2p_l6517_af8f700a50_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6516_0fee957a4a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l6517_af8f700a50_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_browser_inputs_ts_kind_1085____dd3f422fe6(state, value_4, value_6)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6518_88f3df5354_7 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l6518_88f3df5354_7
                            value_10 = local_t2p_l6516_0fee957a4a_0.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_9 < value_16
                            value_18 = value_17
                        finally:
                            _roots.heap.poll()
                        if not value_18:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_19 = local_t2p_l6516_0fee957a4a_0.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = local_t2p_l6518_88f3df5354_7
                                value_24 = _roots.keep(value_23)
                                if math.isnan(value_24):
                                    value_24 = 0
                                elif math.isinf(value_24):
                                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                else:
                                    value_24 = int(value_24)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                if value_25 < 0 or value_25 >= len(value_22.cells):
                                    raise PortableFault(1, None)
                                value_26 = value_22.cells[value_25].get()
                                _roots.operands[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                                value_29 = local_t2p_l6517_af8f700a50_1.get()
                                value_30 = value_28 == value_29
                                if value_30:
                                    try:
                                        value_31 = local_t2p_l6516_0fee957a4a_0.get()
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = local_t2p_l6518_88f3df5354_7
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
                                        value_38 = value_34.cells[value_37].get()
                                        _roots.operands[0].append(value_38)
                                        return value_38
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
                                value_39 = local_t2p_l6518_88f3df5354_7
                                value_40 = value_39 + 1.0
                                local_t2p_l6518_88f3df5354_7 = value_40
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_41 = local_t2p_l6517_af8f700a50_1.get()
                        value_42 = Type_t2p_rt_browser_inputs_ts_InputState_597__78022e9520(value_41, False, "", False, False)
                        local_t2p_l6519_220ce08e9f_42 = _roots.bind(_Cell(value_42))
                    finally:
                        _roots.heap.poll()
                    value_44 = _roots.keep(local_t2p_l6519_220ce08e9f_42)
                    value_45 = _roots.keep(value_44)
                local_t2p_l6520_bb41b1859a_45 = _roots.bind(_Cell(value_45))
            with _roots.heap.statement_context:
                value_47 = local_t2p_l6516_0fee957a4a_0.get()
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
                value_51 = local_t2p_l6520_bb41b1859a_45.get()
                _roots.operands[-1].append(value_51)
                value_52 = _roots.keep(value_50.capacity)
                try:
                    value_50.cells.append(_Cell(value_51))
                    value_53 = _roots.keep(len(value_50.cells))
                    value_50.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                    if value_50.capacity != value_52:
                        value_50.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_54 = local_t2p_l6520_bb41b1859a_45.get()
                _roots.operands[0].append(value_54)
                return value_54
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_inputs_ts_sanitize_1885___83ee850b23(state, local_t2p_l6521_5cd6f7ed4e_0) -> str:
    "Generated function: fn_t2p_rt_browser_inputs_ts_sanitize_1885___83ee850b23"
    with state._heap.frame(state, (local_t2p_l6521_5cd6f7ed4e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l6521_5cd6f7ed4e_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l6522_36c9243cdf_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l6522_36c9243cdf_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l6523_425ce90d16_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l6524_c07c613ec7_10 = _roots.bind(_Cell(value_10))
                    finally:
                        _roots.heap.poll()
                    value_12 = _roots.keep(local_t2p_l6524_c07c613ec7_10)
                    value_13 = _roots.keep(value_12)
                local_t2p_l6525_022a7509bd_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6526_2564d25af2_14 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_16 = local_t2p_l6526_2564d25af2_14
                            value_17 = local_t2p_l6523_425ce90d16_8.get()
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = len(value_18.cells)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            value_21 = float(value_20)
                            value_22 = value_16 < value_21
                            value_23 = value_22
                        finally:
                            _roots.heap.poll()
                        if not value_23:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_24 = local_t2p_l6523_425ce90d16_8.get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = local_t2p_l6526_2564d25af2_14
                                value_27 = _roots.keep(value_26)
                                if math.isnan(value_27):
                                    value_27 = 0
                                elif math.isinf(value_27):
                                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                else:
                                    value_27 = int(value_27)
                                value_28 = int(value_27) & ((1 << 64) - 1)
                                if value_28 < 0 or value_28 >= len(value_25.cells):
                                    raise PortableFault(1, None)
                                value_29 = value_25.cells[value_28].get()
                                value_30 = value_29 != 10.0
                                value_31 = value_30
                                if value_30:
                                    value_32 = local_t2p_l6523_425ce90d16_8.get()
                                    _roots.operands[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _roots.operands[-1].append(value_33)
                                    value_34 = local_t2p_l6526_2564d25af2_14
                                    value_35 = _roots.keep(value_34)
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
                                    value_38 = value_37 != 13.0
                                    value_31 = value_38
                                if value_31:
                                    with _roots.heap.statement_context:
                                        value_39 = local_t2p_l6525_022a7509bd_13.get()
                                        _roots.operands[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _roots.operands[-1].append(value_40)
                                        value_41 = local_t2p_l6523_425ce90d16_8.get()
                                        _roots.operands[-1].append(value_41)
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        _roots.operands[-1].append(value_42)
                                        value_43 = local_t2p_l6526_2564d25af2_14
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
                                        value_47 = _roots.keep(value_40.capacity)
                                        try:
                                            value_40.cells.append(_Cell(value_46))
                                            value_48 = _roots.keep(len(value_40.cells))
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
                            try:
                                value_49 = local_t2p_l6526_2564d25af2_14
                                value_50 = value_49 + 1.0
                                local_t2p_l6526_2564d25af2_14 = value_50
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_51 = local_t2p_l6525_022a7509bd_13.get()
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
                value_55 = local_t2p_l6525_022a7509bd_13.get()
                _roots.operands[-1].append(value_55)
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _roots.operands[-1].append(value_56)
                value_57 = _roots.keep(len(value_56.cells))
                value_58 = int(value_57) & ((1 << 64) - 1)
                value_59 = float(value_58)
                value_60 = _roots.keep(value_59)
                if math.isnan(value_60):
                    value_60 = 0
                elif math.isinf(value_60):
                    value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                else:
                    value_60 = int(value_60)
                value_61 = int(value_60) & ((1 << 64) - 1)
                if value_54 < 0 or value_61 < value_54 or value_61 > len(value_52.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_62 = _roots.keep(bytearray())
                for value_63 in range(value_54, value_61):
                    value_64 = _roots.keep(value_52.cells[value_63].get())
                    if not (0 <= value_64 <= 65535) or int(value_64) != value_64:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_65 = _roots.keep(int(value_64))
                    value_62.append(value_65 & 255)
                    value_62.append(value_65 >> 8)
                try:
                    value_66 = value_62.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_66
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_index_2119____24158b58dd = False
def fn_t2p_rt_browser_inputs_ts_index_2119____24158b58dd(state, local_t2p_l6527_aeb4457e06_0, local_t2p_l6528_02c99c3619_1) -> float:
    "Generated function: fn_t2p_rt_browser_inputs_ts_index_2119____24158b58dd"
    global _linked_fn_t2p_rt_browser_inputs_ts_index_2119____24158b58dd, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_inputs_ts_index_2119____24158b58dd:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_inputs_ts_index_2119____24158b58dd = True
    with state._heap.frame(state, (local_t2p_l6527_aeb4457e06_0, local_t2p_l6528_02c99c3619_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6527_aeb4457e06_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6528_02c99c3619_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("Element")
                _roots.operands[-1].append(value_10)
                value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_6, value_9, value_10)
                local_t2p_l6529_7dc311a21f_11 = value_11
            with _roots.heap.statement_context:
                value_13 = local_t2p_l6527_aeb4457e06_0.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l6529_7dc311a21f_11
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_18, value_20)
                _roots.operands[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _roots.operands[-1].append(value_22)
                value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                value_24 = value_23 != "input"
                if value_24:
                    with _roots.heap.statement_context:
                        value_25 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_25)
                        _roots.operands[-1].append(value_26)
                    try:
                        value_27 = -(1.0)
                        return value_27
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_28 = local_t2p_l6529_7dc311a21f_11
                return value_28
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_e359641629 = False
def fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_e359641629(state, local_t2p_l6530_789115355d_0):
    "Generated function: fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_e359641629"
    global _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_e359641629, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_e359641629:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_e359641629 = True
    with state._heap.frame(state, (local_t2p_l6530_789115355d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l6530_789115355d_0.get()
                        _roots.operands[-1].append(value_2)
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l6531_24bcb27197_3 = _roots.bind(_Cell(value_3))
                            finally:
                                _roots.heap.poll()
                            value_5 = _roots.keep(local_t2p_l6531_24bcb27197_3)
                            value_6 = _roots.keep(value_5)
                        value_7 = _roots.keep(Type_t2p_rt_browser_inputs_ts_JsBrowserInputs_46d6d740b9(value_2, value_6))
                        local_t2p_l6532_5973bf3aed_7 = _roots.bind(_Cell(value_7))
                    value_9 = _roots.keep(local_t2p_l6532_5973bf3aed_7)
                    value_10 = _roots.keep(value_9)
                local_t2p_l6533_872977be08_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6530_789115355d_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("HTMLInputElement")
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(True)
                _roots.operands[-1].append(value_15)
                value_16 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_13, value_14, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l6534_6010908fc6_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_18 = [_Cell(item) for item in ("type", "value", "defaultValue", "checked", "defaultChecked", "disabled", "required", "readOnly", "multiple", "name", "placeholder", "autocomplete", "accept", "alt",)]
                        value_19 = _Vector(value_18, 14)
                        local_t2p_l6535_b0e6977acf_19 = _roots.bind(_Cell(value_19))
                    finally:
                        _roots.heap.poll()
                    value_21 = _roots.keep(local_t2p_l6535_b0e6977acf_19)
                    value_22 = _roots.keep(value_21)
                local_t2p_l6536_e4d082f582_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6537_5bdf853459_23 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l6537_5bdf853459_23
                            value_26 = local_t2p_l6536_e4d082f582_22.get()
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_25 < value_30
                            value_32 = value_31
                        finally:
                            _roots.heap.poll()
                        if not value_32:
                            break
                        try:
                            try:
                                value_33 = local_t2p_l6536_e4d082f582_22.get()
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                value_35 = local_t2p_l6537_5bdf853459_23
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
                                value_38 = value_34.cells[value_37].get()
                                local_t2p_l6538_798d019a84_38 = value_38
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_40 = local_t2p_l6538_798d019a84_38
                                value_41 = value_40 == "defaultValue"
                                if value_41:
                                    value_42 = "value"
                                else:
                                    value_43 = local_t2p_l6538_798d019a84_38
                                    value_44 = value_43 == "defaultChecked"
                                    if value_44:
                                        value_45 = "checked"
                                    else:
                                        value_46 = local_t2p_l6538_798d019a84_38
                                        value_47 = value_46 == "readOnly"
                                        if value_47:
                                            value_48 = "readonly"
                                        else:
                                            value_49 = local_t2p_l6538_798d019a84_38
                                            value_48 = value_49
                                        value_45 = value_48
                                    value_42 = value_45
                                local_t2p_l6539_507c36c799_49 = value_42
                            try:
                                value_51 = local_t2p_l6538_798d019a84_38
                                value_52 = value_51 == "checked"
                                value_53 = value_52
                                if not value_52:
                                    value_54 = local_t2p_l6538_798d019a84_38
                                    value_55 = value_54 == "defaultChecked"
                                    value_53 = value_55
                                value_56 = value_53
                                if not value_53:
                                    value_57 = local_t2p_l6538_798d019a84_38
                                    value_58 = value_57 == "disabled"
                                    value_56 = value_58
                                value_59 = value_56
                                if not value_56:
                                    value_60 = local_t2p_l6538_798d019a84_38
                                    value_61 = value_60 == "required"
                                    value_59 = value_61
                                value_62 = value_59
                                if not value_59:
                                    value_63 = local_t2p_l6538_798d019a84_38
                                    value_64 = value_63 == "readOnly"
                                    value_62 = value_64
                                value_65 = value_62
                                if not value_62:
                                    value_66 = local_t2p_l6538_798d019a84_38
                                    value_67 = value_66 == "multiple"
                                    value_65 = value_67
                                local_t2p_l6540_5fca83cdcb_67 = value_65
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_69 = local_t2p_l6534_6010908fc6_16.get()
                                _roots.operands[-1].append(value_69)
                                value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                _roots.operands[-1].append(value_70)
                                value_71 = _Cell(value_70)
                                _roots.operands[-1].append(value_71)
                                value_72 = _Cell("HTMLInputElement.prototype")
                                _roots.operands[-1].append(value_72)
                                value_73 = local_t2p_l6538_798d019a84_38
                                value_74 = _Cell(value_73)
                                _roots.operands[-1].append(value_74)
                                value_75 = _Cell("get")
                                _roots.operands[-1].append(value_75)
                                value_76 = local_t2p_l6530_789115355d_0.get()
                                _roots.operands[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _roots.operands[-1].append(value_77)
                                value_78 = local_t2p_l6533_872977be08_10.get()
                                _roots.operands[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _roots.operands[-1].append(value_79)
                                value_80 = local_t2p_l6538_798d019a84_38
                                value_81 = _Cell(value_80)
                                _roots.operands[-1].append(value_81)
                                value_82 = local_t2p_l6539_507c36c799_49
                                value_83 = _Cell(value_82)
                                _roots.operands[-1].append(value_83)
                                value_84 = local_t2p_l6540_5fca83cdcb_67
                                value_85 = _Cell(value_84)
                                _roots.operands[-1].append(value_85)
                                def value_86(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_fd189bef89(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_87 = capture0.get()
                                        value_88 = _Cell(value_87)
                                        value_89 = capture1.get()
                                        value_90 = _Cell(value_89)
                                        value_91 = capture2.get()
                                        value_92 = _Cell(value_91)
                                        value_93 = capture3.get()
                                        value_94 = _Cell(value_93)
                                        value_95 = capture4.get()
                                        value_96 = _Cell(value_95)
                                        return value_86(value_88, value_90, value_92, value_94, value_96)
                                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_fd189bef89, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_fd189bef89), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_97 = _roots.keep(value_86(value_77, value_79, value_81, value_83, value_85))
                                value_98 = _Cell(value_97)
                                _roots.operands[-1].append(value_98)
                                value_99 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_71, value_72, value_74, value_75, value_98)
                                _roots.operands[-1].append(value_99)
                            with _roots.heap.statement_context:
                                value_100 = local_t2p_l6534_6010908fc6_16.get()
                                _roots.operands[-1].append(value_100)
                                value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                                _roots.operands[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _roots.operands[-1].append(value_102)
                                value_103 = _Cell("HTMLInputElement.prototype")
                                _roots.operands[-1].append(value_103)
                                value_104 = local_t2p_l6538_798d019a84_38
                                value_105 = _Cell(value_104)
                                _roots.operands[-1].append(value_105)
                                value_106 = _Cell("set")
                                _roots.operands[-1].append(value_106)
                                value_107 = local_t2p_l6530_789115355d_0.get()
                                _roots.operands[-1].append(value_107)
                                value_108 = _Cell(value_107)
                                _roots.operands[-1].append(value_108)
                                value_109 = local_t2p_l6533_872977be08_10.get()
                                _roots.operands[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _roots.operands[-1].append(value_110)
                                value_111 = local_t2p_l6538_798d019a84_38
                                value_112 = _Cell(value_111)
                                _roots.operands[-1].append(value_112)
                                value_113 = local_t2p_l6539_507c36c799_49
                                value_114 = _Cell(value_113)
                                _roots.operands[-1].append(value_114)
                                value_115 = local_t2p_l6540_5fca83cdcb_67
                                value_116 = _Cell(value_115)
                                _roots.operands[-1].append(value_116)
                                def value_117(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_549bc4c7a9(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_118 = capture0.get()
                                        value_119 = _Cell(value_118)
                                        value_120 = capture1.get()
                                        value_121 = _Cell(value_120)
                                        value_122 = capture2.get()
                                        value_123 = _Cell(value_122)
                                        value_124 = capture3.get()
                                        value_125 = _Cell(value_124)
                                        value_126 = capture4.get()
                                        value_127 = _Cell(value_126)
                                        return value_117(value_119, value_121, value_123, value_125, value_127)
                                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_549bc4c7a9, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_549bc4c7a9), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_128 = _roots.keep(value_117(value_108, value_110, value_112, value_114, value_116))
                                value_129 = _Cell(value_128)
                                _roots.operands[-1].append(value_129)
                                value_130 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_102, value_103, value_105, value_106, value_129)
                                _roots.operands[-1].append(value_130)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_131 = local_t2p_l6537_5bdf853459_23
                                value_132 = value_131 + 1.0
                                local_t2p_l6537_5bdf853459_23 = value_132
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_133 = local_t2p_l6530_789115355d_0.get()
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133.get()
                value_135 = (value_134._fields[0].get() if value_134._addressed & (1 << 0) else value_134._fields[0])
                if value_135 is None:
                    raise PortableFault(1, None)
                value_136 = value_135.get()
                value_137 = (value_136._fields[5].get() if value_136._addressed & (1 << 5) else value_136._fields[5])
                local_t2p_l6541_f30035942f_137 = _roots.bind(_Cell(value_137))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_139 = _roots.keep(None)
                try:
                    value_141 = local_t2p_l6530_789115355d_0.get()
                    _roots.operands[-1].append(value_141)
                    if value_141 is None:
                        raise PortableFault(1, None)
                    value_142 = value_141.get()
                    _roots.operands[-1].append(value_142)
                    value_143 = (value_142._fields[0].get() if value_142._addressed & (1 << 0) else value_142._fields[0])
                    _roots.operands[-1].append(value_143)
                    if value_143 is None:
                        raise PortableFault(1, None)
                    value_144 = value_143.get()
                    _roots.operands[-1].append(value_144)
                    value_140 = value_144
                except PortableFault as value_145:
                    value_139 = value_145
                    value_140 = None
                value_146 = local_t2p_l6530_789115355d_0.get()
                _roots.operands[-1].append(value_146)
                value_147 = _Cell(value_146)
                _roots.operands[-1].append(value_147)
                value_148 = local_t2p_l6533_872977be08_10.get()
                _roots.operands[-1].append(value_148)
                value_149 = _Cell(value_148)
                _roots.operands[-1].append(value_149)
                value_150 = local_t2p_l6541_f30035942f_137.get()
                _roots.operands[-1].append(value_150)
                value_151 = _Cell(value_150)
                _roots.operands[-1].append(value_151)
                def value_152(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_dc698b056b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_153 = capture0.get()
                        value_154 = _Cell(value_153)
                        value_155 = capture1.get()
                        value_156 = _Cell(value_155)
                        value_157 = capture2.get()
                        value_158 = value_157.clone() if value_157 is not None else None
                        value_159 = _Cell(value_158)
                        return value_152(value_154, value_156, value_159)
                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_dc698b056b, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_dc698b056b), (state, capture0, capture1, capture2,))
                value_160 = _roots.keep(value_152(value_147, value_149, value_151))
                if value_139 is not None:
                    raise value_139
                value_140._cell(5).value = value_160
            try:
                value_161 = local_t2p_l6533_872977be08_10.get()
                _roots.operands[0].append(value_161)
                return value_161
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_7d03e78d95(state, local_t2p_l6542_f77df8c19f_0, local_t2p_l6543_df3091c911_1, local_t2p_l6544_dfd4a1af93_2) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_7d03e78d95"
    with state._heap.frame(state, (local_t2p_l6542_f77df8c19f_0, local_t2p_l6543_df3091c911_1, local_t2p_l6544_dfd4a1af93_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6542_f77df8c19f_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6543_df3091c911_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_inputs_ts_state_1580____2cefc4a329(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l6545_1549f38f03_8 = _roots.bind(_Cell(value_8))
            try:
                value_10 = None
                try:
                    value_12 = local_t2p_l6545_1549f38f03_8.get()
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                if value_10 is not None:
                    raise value_10
                value_11._cell(1).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_15 = _roots.keep(None)
                try:
                    value_17 = local_t2p_l6545_1549f38f03_8.get()
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                value_20 = local_t2p_l6544_dfd4a1af93_2.get()
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = fn_t2p_rt_browser_inputs_ts_sanitize_1885___83ee850b23(state, value_21)
                if value_15 is not None:
                    raise value_15
                value_16._cell(2).value = value_22
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_5d06246a37(state, local_t2p_l6546_0fff4ba5ef_0) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_5d06246a37"
    with state._heap.frame(state, (local_t2p_l6546_0fff4ba5ef_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _roots.keep(None)
                try:
                    value_4 = local_t2p_l6546_0fff4ba5ef_0.get()
                    _roots.operands[-1].append(value_4)
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    _roots.operands[-1].append(value_5)
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l6547_dcf185c969_7 = _roots.bind(_Cell(value_7))
                    finally:
                        _roots.heap.poll()
                    value_9 = _roots.keep(local_t2p_l6547_dcf185c969_7)
                    value_10 = _roots.keep(value_9)
                if value_2 is not None:
                    raise value_2
                value_3._cell(1).value = value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_fd189bef89 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_fd189bef89(state, local_t2p_l6548_0fc2d80c01_0, local_t2p_l6549_aabfbf58b1_1, local_t2p_l6550_07eaf84b60_2, local_t2p_l6551_cf90a2f975_3, local_t2p_l6552_8b57377e91_4, local_t2p_l6553_c129766ba8_5, local_t2p_l6554_9caa5209d9_6):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_fd189bef89"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_fd189bef89, unit_a3f5c78ce292, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_fd189bef89:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_fd189bef89 = True
    with state._heap.frame(state, (local_t2p_l6548_0fc2d80c01_0, local_t2p_l6549_aabfbf58b1_1, local_t2p_l6550_07eaf84b60_2, local_t2p_l6551_cf90a2f975_3, local_t2p_l6552_8b57377e91_4, local_t2p_l6553_c129766ba8_5, local_t2p_l6554_9caa5209d9_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l6549_aabfbf58b1_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l6553_c129766ba8_5.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_inputs_ts_index_2119____24158b58dd(state, value_9, value_12)
                local_t2p_l6555_2fdfd50c84_13 = value_13
            with _roots.heap.statement_context:
                value_15 = local_t2p_l6550_07eaf84b60_2.get()
                value_16 = value_15 == "type"
                if value_16:
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l6549_aabfbf58b1_1.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l6555_2fdfd50c84_13
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = fn_t2p_rt_browser_inputs_ts_kind_1085____dd3f422fe6(state, value_18, value_20)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_22)
                        _roots.operands[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l6550_07eaf84b60_2.get()
                value_25 = value_24 == "value"
                if value_25:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_26 = local_t2p_l6549_aabfbf58b1_1.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = local_t2p_l6555_2fdfd50c84_13
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = fn_t2p_rt_browser_inputs_ts_state_1580____2cefc4a329(state, value_27, value_29)
                            _roots.operands[-1].append(value_30)
                            local_t2p_l6556_6c877bd7cc_30 = _roots.bind(_Cell(value_30))
                        with _roots.heap.statement_context:
                            value_32 = local_t2p_l6556_6c877bd7cc_30.get()
                            _roots.operands[-1].append(value_32)
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                            if value_34:
                                value_36 = local_t2p_l6556_6c877bd7cc_30.get()
                                _roots.operands[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
                                value_35 = value_38
                            else:
                                value_39 = local_t2p_l6549_aabfbf58b1_1.get()
                                _roots.operands[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _roots.operands[-1].append(value_40)
                                value_41 = local_t2p_l6555_2fdfd50c84_13
                                value_42 = _Cell(value_41)
                                _roots.operands[-1].append(value_42)
                                value_43 = _Cell("value")
                                _roots.operands[-1].append(value_43)
                                value_44 = fn_t2p_rt_browser_inputs_ts_attr_911____6728479912(state, value_40, value_42, value_43)
                                value_45 = _Cell(value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = fn_t2p_rt_browser_inputs_ts_sanitize_1885___83ee850b23(state, value_45)
                                value_35 = value_46
                            value_47 = _Cell(value_35)
                            _roots.operands[-1].append(value_47)
                            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_47)
                            _roots.operands[-1].append(value_48)
                            _roots.operands[0].append(value_48)
                            return value_48
                else:
                    pass
            with _roots.heap.statement_context:
                value_49 = local_t2p_l6550_07eaf84b60_2.get()
                value_50 = value_49 == "checked"
                if value_50:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_51 = local_t2p_l6549_aabfbf58b1_1.get()
                            _roots.operands[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _roots.operands[-1].append(value_52)
                            value_53 = local_t2p_l6555_2fdfd50c84_13
                            value_54 = _Cell(value_53)
                            _roots.operands[-1].append(value_54)
                            value_55 = fn_t2p_rt_browser_inputs_ts_state_1580____2cefc4a329(state, value_52, value_54)
                            _roots.operands[-1].append(value_55)
                            local_t2p_l6557_a729e496ff_55 = _roots.bind(_Cell(value_55))
                        with _roots.heap.statement_context:
                            value_57 = local_t2p_l6557_a729e496ff_55.get()
                            _roots.operands[-1].append(value_57)
                            if value_57 is None:
                                raise PortableFault(1, None)
                            value_58 = value_57.get()
                            _roots.operands[-1].append(value_58)
                            value_59 = (value_58._fields[3].get() if value_58._addressed & (1 << 3) else value_58._fields[3])
                            if value_59:
                                value_61 = local_t2p_l6557_a729e496ff_55.get()
                                _roots.operands[-1].append(value_61)
                                if value_61 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_61.get()
                                _roots.operands[-1].append(value_62)
                                value_63 = (value_62._fields[4].get() if value_62._addressed & (1 << 4) else value_62._fields[4])
                                value_60 = value_63
                            else:
                                value_64 = local_t2p_l6548_0fc2d80c01_0.get()
                                _roots.operands[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _roots.operands[-1].append(value_65)
                                value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                                _roots.operands[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _roots.operands[-1].append(value_67)
                                value_68 = local_t2p_l6555_2fdfd50c84_13
                                value_69 = _Cell(value_68)
                                _roots.operands[-1].append(value_69)
                                value_70 = _Cell("checked")
                                _roots.operands[-1].append(value_70)
                                value_71 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_67, value_69, value_70)
                                _roots.operands[-1].append(value_71)
                                value_72 = value_71.tag
                                value_73 = value_72 != 1
                                value_60 = value_73
                            value_74 = _Cell(value_60)
                            _roots.operands[-1].append(value_74)
                            value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_74)
                            _roots.operands[-1].append(value_75)
                            _roots.operands[0].append(value_75)
                            return value_75
                else:
                    pass
            with _roots.heap.statement_context:
                value_76 = local_t2p_l6552_8b57377e91_4.get()
                if value_76:
                    with _roots.heap.statement_context:
                        value_77 = local_t2p_l6548_0fc2d80c01_0.get()
                        _roots.operands[-1].append(value_77)
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        _roots.operands[-1].append(value_78)
                        value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = local_t2p_l6555_2fdfd50c84_13
                        value_82 = _Cell(value_81)
                        _roots.operands[-1].append(value_82)
                        value_83 = local_t2p_l6551_cf90a2f975_3.get()
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_80, value_82, value_84)
                        _roots.operands[-1].append(value_85)
                        value_86 = value_85.tag
                        value_87 = value_86 != 1
                        value_88 = _Cell(value_87)
                        _roots.operands[-1].append(value_88)
                        value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_88)
                        _roots.operands[-1].append(value_89)
                        _roots.operands[0].append(value_89)
                        return value_89
                else:
                    pass
            with _roots.heap.statement_context:
                value_90 = local_t2p_l6549_aabfbf58b1_1.get()
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = local_t2p_l6555_2fdfd50c84_13
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = local_t2p_l6551_cf90a2f975_3.get()
                value_95 = _Cell(value_94)
                _roots.operands[-1].append(value_95)
                value_96 = fn_t2p_rt_browser_inputs_ts_attr_911____6728479912(state, value_91, value_93, value_95)
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_97)
                _roots.operands[-1].append(value_98)
                _roots.operands[0].append(value_98)
                return value_98
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_549bc4c7a9 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_549bc4c7a9(state, local_t2p_l6558_09499a7dc4_0, local_t2p_l6559_bf3118e9d6_1, local_t2p_l6560_a4404a44bf_2, local_t2p_l6561_8540b43738_3, local_t2p_l6562_21faeeacf8_4, local_t2p_l6563_25b9b16e88_5, local_t2p_l6564_95eff74d71_6):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_549bc4c7a9"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_549bc4c7a9, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_bc6bfd611a40, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_549bc4c7a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_3_549bc4c7a9 = True
    with state._heap.frame(state, (local_t2p_l6558_09499a7dc4_0, local_t2p_l6559_bf3118e9d6_1, local_t2p_l6560_a4404a44bf_2, local_t2p_l6561_8540b43738_3, local_t2p_l6562_21faeeacf8_4, local_t2p_l6563_25b9b16e88_5, local_t2p_l6564_95eff74d71_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l6559_bf3118e9d6_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l6563_25b9b16e88_5.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_inputs_ts_index_2119____24158b58dd(state, value_9, value_12)
                local_t2p_l6565_6888ebfed5_13 = value_13
            with _roots.heap.statement_context:
                value_15 = local_t2p_l6564_95eff74d71_6.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = _roots.keep(len(value_16.cells))
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                value_20 = value_19 == 0.0
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = _Cell("t2p: direct input setter without argument needs its original conversion profile")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_21)
                        _roots.operands[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l6560_a4404a44bf_2.get()
                value_24 = value_23 == "checked"
                if value_24:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_25 = local_t2p_l6559_bf3118e9d6_1.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = local_t2p_l6565_6888ebfed5_13
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = fn_t2p_rt_browser_inputs_ts_state_1580____2cefc4a329(state, value_26, value_28)
                            _roots.operands[-1].append(value_29)
                            local_t2p_l6566_5b81dd0497_29 = _roots.bind(_Cell(value_29))
                        try:
                            value_31 = None
                            try:
                                value_33 = local_t2p_l6566_5b81dd0497_29.get()
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                value_32 = value_34
                            except PortableFault as value_35:
                                value_31 = value_35
                                value_32 = None
                            if value_31 is not None:
                                raise value_31
                            value_32._cell(3).value = True
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_36 = _roots.keep(None)
                            try:
                                value_38 = local_t2p_l6566_5b81dd0497_29.get()
                                _roots.operands[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _roots.operands[-1].append(value_39)
                                value_37 = value_39
                            except PortableFault as value_40:
                                value_36 = value_40
                                value_37 = None
                            value_41 = local_t2p_l6564_95eff74d71_6.get()
                            _roots.operands[-1].append(value_41)
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_42 = value_41.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _roots.keep(0.0)
                            if math.isnan(value_43):
                                value_43 = 0
                            elif math.isinf(value_43):
                                value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                            else:
                                value_43 = int(value_43)
                            value_44 = int(value_43) & ((1 << 64) - 1)
                            if value_44 < 0 or value_44 >= len(value_42.cells):
                                raise PortableFault(1, None)
                            value_45 = value_42.cells[value_44].get()
                            _roots.operands[-1].append(value_45)
                            value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_47)
                            if value_36 is not None:
                                raise value_36
                            value_37._cell(4).value = value_48
                        with _roots.heap.statement_context:
                            value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_49)
                            _roots.operands[0].append(value_49)
                            return value_49
                else:
                    pass
            with _roots.heap.statement_context:
                value_50 = local_t2p_l6562_21faeeacf8_4.get()
                if value_50:
                    with _roots.heap.statement_context:
                        value_51 = local_t2p_l6564_95eff74d71_6.get()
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
                        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_57)
                        if value_58:
                            with _roots.heap.statement_context:
                                value_59 = local_t2p_l6558_09499a7dc4_0.get()
                                _roots.operands[-1].append(value_59)
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _roots.operands[-1].append(value_60)
                                value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                                _roots.operands[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _roots.operands[-1].append(value_62)
                                value_63 = local_t2p_l6565_6888ebfed5_13
                                value_64 = _Cell(value_63)
                                _roots.operands[-1].append(value_64)
                                value_65 = local_t2p_l6561_8540b43738_3.get()
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = _Cell("")
                                _roots.operands[-1].append(value_67)
                                value_68 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d(state, value_62, value_64, value_66, value_67)
                        else:
                            with _roots.heap.statement_context:
                                value_69 = local_t2p_l6558_09499a7dc4_0.get()
                                _roots.operands[-1].append(value_69)
                                if value_69 is None:
                                    raise PortableFault(1, None)
                                value_70 = value_69.get()
                                _roots.operands[-1].append(value_70)
                                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                                _roots.operands[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _roots.operands[-1].append(value_72)
                                value_73 = local_t2p_l6565_6888ebfed5_13
                                value_74 = _Cell(value_73)
                                _roots.operands[-1].append(value_74)
                                value_75 = local_t2p_l6561_8540b43738_3.get()
                                value_76 = _Cell(value_75)
                                _roots.operands[-1].append(value_76)
                                value_77 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_6759f16e67(state, value_72, value_74, value_76)
                    with _roots.heap.statement_context:
                        value_78 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_78)
                        _roots.operands[0].append(value_78)
                        return value_78
                else:
                    pass
            with _roots.heap.statement_context:
                value_79 = local_t2p_l6560_a4404a44bf_2.get()
                value_80 = value_79 == "value"
                value_81 = value_80
                if value_80:
                    value_82 = local_t2p_l6564_95eff74d71_6.get()
                    _roots.operands[-1].append(value_82)
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82.get()
                    _roots.operands[-1].append(value_83)
                    value_84 = _roots.keep(0.0)
                    if math.isnan(value_84):
                        value_84 = 0
                    elif math.isinf(value_84):
                        value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                    else:
                        value_84 = int(value_84)
                    value_85 = int(value_84) & ((1 << 64) - 1)
                    if value_85 < 0 or value_85 >= len(value_83.cells):
                        raise PortableFault(1, None)
                    value_86 = value_83.cells[value_85].get()
                    _roots.operands[-1].append(value_86)
                    value_87 = _storage._read_tag_37f69ecb266d05(value_86, _roots.operands[-1])
                    value_88 = value_87 == 1
                    value_81 = value_88
                if value_81:
                    value_89 = ""
                else:
                    value_90 = local_t2p_l6564_95eff74d71_6.get()
                    _roots.operands[-1].append(value_90)
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90.get()
                    _roots.operands[-1].append(value_91)
                    value_92 = _roots.keep(0.0)
                    if math.isnan(value_92):
                        value_92 = 0
                    elif math.isinf(value_92):
                        value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                    else:
                        value_92 = int(value_92)
                    value_93 = int(value_92) & ((1 << 64) - 1)
                    if value_93 < 0 or value_93 >= len(value_91.cells):
                        raise PortableFault(1, None)
                    value_94 = value_91.cells[value_93].get()
                    _roots.operands[-1].append(value_94)
                    value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                    _roots.operands[-1].append(value_95)
                    value_96 = _Cell(value_95)
                    _roots.operands[-1].append(value_96)
                    value_97 = local_t2p_l6560_a4404a44bf_2.get()
                    value_98 = "Failed to set the '" + value_97
                    value_99 = value_98 + "' property on 'HTMLInputElement': "
                    value_100 = _Cell(value_99)
                    _roots.operands[-1].append(value_100)
                    value_101 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_96, value_100)
                    value_89 = value_101
                local_t2p_l6567_6e3162f63c_101 = value_89
            with _roots.heap.statement_context:
                value_103 = local_t2p_l6560_a4404a44bf_2.get()
                value_104 = value_103 == "value"
                if value_104:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_105 = local_t2p_l6559_bf3118e9d6_1.get()
                            _roots.operands[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _roots.operands[-1].append(value_106)
                            value_107 = local_t2p_l6565_6888ebfed5_13
                            value_108 = _Cell(value_107)
                            _roots.operands[-1].append(value_108)
                            value_109 = fn_t2p_rt_browser_inputs_ts_state_1580____2cefc4a329(state, value_106, value_108)
                            _roots.operands[-1].append(value_109)
                            local_t2p_l6568_319934f613_109 = _roots.bind(_Cell(value_109))
                        try:
                            value_111 = None
                            try:
                                value_113 = local_t2p_l6568_319934f613_109.get()
                                if value_113 is None:
                                    raise PortableFault(1, None)
                                value_114 = value_113.get()
                                value_112 = value_114
                            except PortableFault as value_115:
                                value_111 = value_115
                                value_112 = None
                            if value_111 is not None:
                                raise value_111
                            value_112._cell(1).value = True
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_116 = _roots.keep(None)
                            try:
                                value_118 = local_t2p_l6568_319934f613_109.get()
                                _roots.operands[-1].append(value_118)
                                if value_118 is None:
                                    raise PortableFault(1, None)
                                value_119 = value_118.get()
                                _roots.operands[-1].append(value_119)
                                value_117 = value_119
                            except PortableFault as value_120:
                                value_116 = value_120
                                value_117 = None
                            value_121 = local_t2p_l6567_6e3162f63c_101
                            value_122 = _Cell(value_121)
                            _roots.operands[-1].append(value_122)
                            value_123 = fn_t2p_rt_browser_inputs_ts_sanitize_1885___83ee850b23(state, value_122)
                            if value_116 is not None:
                                raise value_116
                            value_117._cell(2).value = value_123
                else:
                    with _roots.heap.statement_context:
                        value_124 = local_t2p_l6558_09499a7dc4_0.get()
                        _roots.operands[-1].append(value_124)
                        if value_124 is None:
                            raise PortableFault(1, None)
                        value_125 = value_124.get()
                        _roots.operands[-1].append(value_125)
                        value_126 = (value_125._fields[0].get() if value_125._addressed & (1 << 0) else value_125._fields[0])
                        _roots.operands[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _roots.operands[-1].append(value_127)
                        value_128 = local_t2p_l6565_6888ebfed5_13
                        value_129 = _Cell(value_128)
                        _roots.operands[-1].append(value_129)
                        value_130 = local_t2p_l6561_8540b43738_3.get()
                        value_131 = _Cell(value_130)
                        _roots.operands[-1].append(value_131)
                        value_132 = local_t2p_l6567_6e3162f63c_101
                        value_133 = _Cell(value_132)
                        _roots.operands[-1].append(value_133)
                        value_134 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d(state, value_127, value_129, value_131, value_133)
            with _roots.heap.statement_context:
                value_135 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_135)
                _roots.operands[0].append(value_135)
                return value_135
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_dc698b056b = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_dc698b056b(state, local_t2p_l6569_33e52f9f5d_0, local_t2p_l6570_ef6a40b465_1, local_t2p_l6571_897328f847_2, local_t2p_l6572_7d74477b0a_3, local_t2p_l6573_39ea9881a1_4) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_dc698b056b"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_dc698b056b, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_dc698b056b:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_dc698b056b = True
    with state._heap.frame(state, (local_t2p_l6569_33e52f9f5d_0, local_t2p_l6570_ef6a40b465_1, local_t2p_l6571_897328f847_2, local_t2p_l6572_7d74477b0a_3, local_t2p_l6573_39ea9881a1_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l6571_897328f847_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6572_7d74477b0a_3.get()
                value_8 = local_t2p_l6573_39ea9881a1_4.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_9 = value_6.invoke(value_7, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l6569_33e52f9f5d_0.get()
                _roots.operands[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _roots.operands[-1].append(value_11)
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l6572_7d74477b0a_3.get()
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_13, value_15)
                _roots.operands[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _roots.operands[-1].append(value_17)
                value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                value_19 = value_18 == "input"
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l6573_39ea9881a1_4.get()
                    value_22 = value_21 == "type"
                    value_20 = value_22
                if value_20:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l6570_ef6a40b465_1.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l6572_7d74477b0a_3.get()
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = fn_t2p_rt_browser_inputs_ts_kind_1085____dd3f422fe6(state, value_24, value_26)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value
