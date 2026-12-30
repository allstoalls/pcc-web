# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_inputs_ts_InputState_744__75394d451a(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663639366537303735373437333566373437335f7334393665373037353734353337343631373436353566333733343334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_file_3b9c358f36(self):
        return self._cell(1)

    @property
    def _slot_files_3d7db37d08(self):
        return self._cell(2)

    @property
    def _slot_dirty_d0c92c764c(self):
        return self._cell(3)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(4)

    @property
    def _slot_checkedDirty_0c73f7121a(self):
        return self._cell(5)

    @property
    def _slot_checked_e61a3d78c6(self):
        return self._cell(6)

    @property
    def _slot_start_cced28c6dc(self):
        return self._cell(7)

    @property
    def _slot_end_361e48d030(self):
        return self._cell(8)

    @property
    def _slot_direction_93c4abe27c(self):
        return self._cell(9)

class Type_t2p_rt_browser_inputs_ts_JsBrowserInputs_74c6e5bd5d(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663639366537303735373437333566373437335f733461373334323732366637373733363537323439366537303735373437333566333933313338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_dom_7e6e9877ff(self):
        return self._cell(0)

    @property
    def _slot_states_923b4b90ea(self):
        return self._cell(1)

    @property
    def _slot_selected_d7cbbb688b(self):
        return self._cell(2)

    @property
    def _slot_activate_200c7e6220(self):
        return self._cell(3)

_linked_fn_t2p_rt_browser_inputs_ts_attr_1187____c0a89cf455 = False
def fn_t2p_rt_browser_inputs_ts_attr_1187____c0a89cf455(state, local_t2p_l10059_bd63c5ea94_0, local_t2p_l10060_9b14105fde_1, local_t2p_l10061_77493b54d2_2) -> str:
    "Generated function: fn_t2p_rt_browser_inputs_ts_attr_1187____c0a89cf455"
    global _linked_fn_t2p_rt_browser_inputs_ts_attr_1187____c0a89cf455, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_inputs_ts_attr_1187____c0a89cf455:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_inputs_ts_attr_1187____c0a89cf455 = True
    with state._heap.frame(state, (local_t2p_l10059_bd63c5ea94_0, local_t2p_l10060_9b14105fde_1, local_t2p_l10061_77493b54d2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10059_bd63c5ea94_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10060_9b14105fde_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l10061_77493b54d2_2.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l10062_3c04703eb3_14 = value_14
                _roots.scopes[-1].append(local_t2p_l10062_3c04703eb3_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l10062_3c04703eb3_14
                value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                value_18 = value_17 == 4
                if value_18:
                    value_20 = local_t2p_l10062_3c04703eb3_14
                    if value_20.tag != 4:
                        raise PortableFault(1, None)
                    value_21 = value_20._read(0)
                    value_19 = value_21
                else:
                    value_19 = ""
                return value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_kind_1361____24007e3cca = False
def fn_t2p_rt_browser_inputs_ts_kind_1361____24007e3cca(state, local_t2p_l10063_5c98e95302_0, local_t2p_l10064_f41b9db3ff_1) -> str:
    "Generated function: fn_t2p_rt_browser_inputs_ts_kind_1361____24007e3cca"
    global _linked_fn_t2p_rt_browser_inputs_ts_kind_1361____24007e3cca, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_inputs_ts_kind_1361____24007e3cca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_inputs_ts_kind_1361____24007e3cca = True
    with state._heap.frame(state, (local_t2p_l10063_5c98e95302_0, local_t2p_l10064_f41b9db3ff_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10063_5c98e95302_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l10064_f41b9db3ff_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("type")
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_inputs_ts_attr_1187____c0a89cf455(state, value_4, value_6, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_9)
                local_t2p_l10065_944baa7417_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l10065_944baa7417_10
                value_13 = value_12 == "password"
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l10065_944baa7417_10
                    value_16 = value_15 == "file"
                    value_14 = value_16
                if value_14:
                    try:
                        value_17 = local_t2p_l10065_944baa7417_10
                        return value_17
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_18 = [_Cell(item) for item in ("hidden", "search", "tel", "url", "email", "date", "month", "week", "time", "datetime-local", "number", "range", "color", "checkbox", "radio", "submit", "image", "reset", "button",)]
                        value_19 = _Vector(value_18, 19)
                        local_t2p_l10066_ad4058643a_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l10066_ad4058643a_19)
                    value_22 = value_21
                local_t2p_l10067_4f7b039c8d_22 = value_22
                _roots.scopes[-1].append(local_t2p_l10067_4f7b039c8d_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l10068_016ffa6c72_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_25 = local_t2p_l10068_016ffa6c72_23
                            value_26 = local_t2p_l10067_4f7b039c8d_22
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_25 < value_30
                            value_32 = value_31
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_32:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l10065_944baa7417_10
                                value_34 = local_t2p_l10067_4f7b039c8d_22
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l10068_016ffa6c72_23
                                value_37 = value_36
                                if math.isnan(value_37):
                                    value_37 = 0
                                elif math.isinf(value_37):
                                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                else:
                                    value_37 = int(value_37)
                                value_38 = int(value_37) & ((1 << 64) - 1)
                                if value_38 < 0 or value_38 >= len(value_35.cells):
                                    raise PortableFault(1, None)
                                value_39 = value_35.cells[value_38].get()
                                value_40 = value_33 == value_39
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l10065_944baa7417_10
                                        value_42 = "t2p: input value mode needs its native protocol: " + value_41
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_43)
                                        _stmt_stack[-1].append(value_44)
                                    try:
                                        return ""
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_45 = local_t2p_l10068_016ffa6c72_23
                                value_46 = value_45 + 1.0
                                local_t2p_l10068_016ffa6c72_23 = value_46
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                return "text"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8 = False
def fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8(state, local_t2p_l10069_817c40d437_0, local_t2p_l10070_3c484b19eb_1):
    "Generated function: fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8"
    global _linked_fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8 = True
    with state._heap.frame(state, (local_t2p_l10069_817c40d437_0, local_t2p_l10070_3c484b19eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10069_817c40d437_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l10070_3c484b19eb_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_browser_inputs_ts_kind_1361____24007e3cca(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l10071_0051f30581_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l10071_0051f30581_7
                            value_10 = local_t2p_l10069_817c40d437_0.get()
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
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l10069_817c40d437_0.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l10071_0051f30581_7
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
                                value_26 = value_22.cells[value_25].get()
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                                value_29 = local_t2p_l10070_3c484b19eb_1.get()
                                value_30 = value_28 == value_29
                                if value_30:
                                    try:
                                        value_31 = local_t2p_l10069_817c40d437_0.get()
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = local_t2p_l10071_0051f30581_7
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
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_39 = local_t2p_l10071_0051f30581_7
                                value_40 = value_39 + 1.0
                                local_t2p_l10071_0051f30581_7 = value_40
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l10070_3c484b19eb_1.get()
                        value_42 = local_t2p_l10069_817c40d437_0.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l10070_3c484b19eb_1.get()
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = fn_t2p_rt_browser_inputs_ts_kind_1361____24007e3cca(state, value_43, value_45)
                        value_47 = value_46 == "file"
                        value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _roots.keep(Type_t2p_rt_browser_inputs_ts_InputState_744__75394d451a(value_41, value_47, value_48, False, "", False, False, 0.0, 0.0, "none"))
                        local_t2p_l10072_8aec521917_49 = _roots.bind(_Cell(value_49))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l10072_8aec521917_49)
                    value_52 = value_51
                local_t2p_l10073_0b5b437c85_52 = value_52
                _roots.scopes[-1].append(local_t2p_l10073_0b5b437c85_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l10069_817c40d437_0.get()
                _stmt_stack[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                _stmt_stack[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l10073_0b5b437c85_52
                value_59 = value_57.capacity
                try:
                    value_57.cells.append(_Cell(value_58))
                    value_60 = len(value_57.cells)
                    value_57.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                    if value_57.capacity != value_59:
                        value_57.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_61 = local_t2p_l10073_0b5b437c85_52
                _roots.operands[0].append(value_61)
                return value_61
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_inputs_ts_sanitize_2253___730a2993f2(state, local_t2p_l10074_ea416cd5a5_0) -> str:
    "Generated function: fn_t2p_rt_browser_inputs_ts_sanitize_2253___730a2993f2"
    with state._heap.frame(state, (local_t2p_l10074_ea416cd5a5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l10074_ea416cd5a5_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l10075_100d18ddc8_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l10075_100d18ddc8_5)
                    value_8 = value_7
                local_t2p_l10076_d6d5ec7f0b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l10076_d6d5ec7f0b_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l10077_4f675884cd_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l10077_4f675884cd_10)
                    value_13 = value_12
                local_t2p_l10078_2dfb27ed8f_13 = value_13
                _roots.scopes[-1].append(local_t2p_l10078_2dfb27ed8f_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l10079_98cf69adfd_14 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l10079_98cf69adfd_14
                            value_17 = local_t2p_l10076_d6d5ec7f0b_8
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = len(value_18.cells)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            value_21 = float(value_20)
                            value_22 = value_16 < value_21
                            value_23 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_23:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l10076_d6d5ec7f0b_8
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l10079_98cf69adfd_14
                                value_27 = value_26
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
                                    value_32 = local_t2p_l10076_d6d5ec7f0b_8
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l10079_98cf69adfd_14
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
                                    value_38 = value_37 != 13.0
                                    value_31 = value_38
                                if value_31:
                                    with _roots.heap.statement_context:
                                        value_39 = local_t2p_l10078_2dfb27ed8f_13
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = local_t2p_l10076_d6d5ec7f0b_8
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = local_t2p_l10079_98cf69adfd_14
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
                                        value_46 = value_42.cells[value_45].get()
                                        value_47 = value_40.capacity
                                        try:
                                            value_40.cells.append(_Cell(value_46))
                                            value_48 = len(value_40.cells)
                                            value_40.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                                            if value_40.capacity != value_47:
                                                value_40.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_49 = local_t2p_l10079_98cf69adfd_14
                                value_50 = value_49 + 1.0
                                local_t2p_l10079_98cf69adfd_14 = value_50
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l10078_2dfb27ed8f_13
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _stmt_stack[-1].append(value_52)
                value_53 = 0.0
                if math.isnan(value_53):
                    value_53 = 0
                elif math.isinf(value_53):
                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                else:
                    value_53 = int(value_53)
                value_54 = int(value_53) & ((1 << 64) - 1)
                value_55 = local_t2p_l10078_2dfb27ed8f_13
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _stmt_stack[-1].append(value_56)
                value_57 = len(value_56.cells)
                value_58 = int(value_57) & ((1 << 64) - 1)
                value_59 = float(value_58)
                value_60 = value_59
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
                    value_65 = int(value_64)
                    value_62.append(value_65 & 255)
                    value_62.append(value_65 >> 8)
                try:
                    value_66 = value_62.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_66
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_index_2487____e11c80101e = False
def fn_t2p_rt_browser_inputs_ts_index_2487____e11c80101e(state, local_t2p_l10080_b5911d4d76_0, local_t2p_l10081_82ea94d80c_1) -> float:
    "Generated function: fn_t2p_rt_browser_inputs_ts_index_2487____e11c80101e"
    global _linked_fn_t2p_rt_browser_inputs_ts_index_2487____e11c80101e, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_inputs_ts_index_2487____e11c80101e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_inputs_ts_index_2487____e11c80101e = True
    with state._heap.frame(state, (local_t2p_l10080_b5911d4d76_0, local_t2p_l10081_82ea94d80c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10080_b5911d4d76_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10081_82ea94d80c_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("Element")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_6, value_9, value_10)
                local_t2p_l10082_6d71e667fb_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l10080_b5911d4d76_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l10082_6d71e667fb_11
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_18, value_20)
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                value_24 = value_23 != "input"
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_25)
                        _stmt_stack[-1].append(value_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_27 = -(1.0)
                        return value_27
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_28 = local_t2p_l10082_6d71e667fb_11
                return value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_inputs_ts_inputText_2722__8e1fe37dcb(state, local_t2p_l10083_3312007f5f_0, local_t2p_l10084_379666f2b0_1) -> str:
    "Generated function: fn_t2p_rt_browser_inputs_ts_inputText_2722__8e1fe37dcb"
    with state._heap.frame(state, (local_t2p_l10083_3312007f5f_0, local_t2p_l10084_379666f2b0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10084_379666f2b0_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                if value_5:
                    value_7 = local_t2p_l10084_379666f2b0_1.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[4].get() if value_8._addressed & (1 << 4) else value_8._fields[4])
                    value_6 = value_9
                else:
                    value_10 = local_t2p_l10083_3312007f5f_0.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = local_t2p_l10084_379666f2b0_1.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell("value")
                    _stmt_stack[-1].append(value_16)
                    value_17 = fn_t2p_rt_browser_inputs_ts_attr_1187____c0a89cf455(state, value_11, value_15, value_16)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = fn_t2p_rt_browser_inputs_ts_sanitize_2253___730a2993f2(state, value_18)
                    value_6 = value_19
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_inputs_ts_range_2875____04b5149944(state, local_t2p_l10085_ce39502e35_0, local_t2p_l10086_4273bea5c2_1, local_t2p_l10087_af4323712b_2, local_t2p_l10088_f9a1a542e9_3, local_t2p_l10089_ccedb26e1c_4) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_range_2875____04b5149944"
    with state._heap.frame(state, (local_t2p_l10085_ce39502e35_0, local_t2p_l10086_4273bea5c2_1, local_t2p_l10087_af4323712b_2, local_t2p_l10088_f9a1a542e9_3, local_t2p_l10089_ccedb26e1c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l10085_ce39502e35_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l10086_4273bea5c2_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = fn_t2p_rt_browser_inputs_ts_inputText_2722__8e1fe37dcb(state, value_7, value_9)
                        value_11 = value_10.encode('utf-16-le')
                        def value_12(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_13 = _roots.keep(value_12(value_11))
                        local_t2p_l10090_e06f33721f_13 = _roots.bind(_Cell(value_13))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l10090_e06f33721f_13)
                    value_16 = value_15
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                local_t2p_l10091_67eeb642ab_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = None
                try:
                    value_24 = local_t2p_l10086_4273bea5c2_1.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_23 = value_25
                except PortableFault as value_26:
                    value_22 = value_26
                    value_23 = None
                value_27 = local_t2p_l10088_f9a1a542e9_3.get()
                value_28 = local_t2p_l10091_67eeb642ab_20
                value_29 = value_27 > value_28
                if value_29:
                    value_31 = local_t2p_l10091_67eeb642ab_20
                    value_30 = value_31
                else:
                    value_32 = local_t2p_l10088_f9a1a542e9_3.get()
                    value_30 = value_32
                if value_22 is not None:
                    raise value_22
                value_23._cell(8).value = value_30
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = None
                try:
                    value_35 = local_t2p_l10086_4273bea5c2_1.get()
                    _stmt_stack[-1].append(value_35)
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    _stmt_stack[-1].append(value_36)
                    value_34 = value_36
                except PortableFault as value_37:
                    value_33 = value_37
                    value_34 = None
                value_38 = local_t2p_l10087_af4323712b_2.get()
                value_39 = local_t2p_l10086_4273bea5c2_1.get()
                _stmt_stack[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _stmt_stack[-1].append(value_40)
                value_41 = (value_40._fields[8].get() if value_40._addressed & (1 << 8) else value_40._fields[8])
                value_42 = value_38 > value_41
                if value_42:
                    value_44 = local_t2p_l10086_4273bea5c2_1.get()
                    _stmt_stack[-1].append(value_44)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    _stmt_stack[-1].append(value_45)
                    value_46 = (value_45._fields[8].get() if value_45._addressed & (1 << 8) else value_45._fields[8])
                    value_43 = value_46
                else:
                    value_47 = local_t2p_l10087_af4323712b_2.get()
                    value_43 = value_47
                if value_33 is not None:
                    raise value_33
                value_34._cell(7).value = value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l10089_ccedb26e1c_4.get()
                value_49 = value_48 == "backward"
                value_50 = value_49
                if value_49:
                    value_51 = local_t2p_l10086_4273bea5c2_1.get()
                    _stmt_stack[-1].append(value_51)
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    _stmt_stack[-1].append(value_52)
                    value_53 = (value_52._fields[7].get() if value_52._addressed & (1 << 7) else value_52._fields[7])
                    value_54 = local_t2p_l10086_4273bea5c2_1.get()
                    _stmt_stack[-1].append(value_54)
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    _stmt_stack[-1].append(value_55)
                    value_56 = (value_55._fields[8].get() if value_55._addressed & (1 << 8) else value_55._fields[8])
                    value_57 = value_53 == value_56
                    value_50 = value_57
                value_58 = value_50
                if value_50:
                    value_59 = local_t2p_l10085_ce39502e35_0.get()
                    _stmt_stack[-1].append(value_59)
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59.get()
                    _stmt_stack[-1].append(value_60)
                    value_61 = (value_60._fields[2].get() if value_60._addressed & (1 << 2) else value_60._fields[2])
                    _stmt_stack[-1].append(value_61)
                    value_62 = local_t2p_l10086_4273bea5c2_1.get()
                    _stmt_stack[-1].append(value_62)
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62.get()
                    _stmt_stack[-1].append(value_63)
                    value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_65 = value_61.invoke(value_64)
                    value_58 = value_65
                if value_58:
                    try:
                        local_t2p_l10089_ccedb26e1c_4.value = "forward"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = None
                try:
                    value_68 = local_t2p_l10086_4273bea5c2_1.get()
                    _stmt_stack[-1].append(value_68)
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68.get()
                    _stmt_stack[-1].append(value_69)
                    value_67 = value_69
                except PortableFault as value_70:
                    value_66 = value_70
                    value_67 = None
                value_71 = local_t2p_l10089_ccedb26e1c_4.get()
                value_72 = value_71 == "forward"
                value_73 = value_72
                if not value_72:
                    value_74 = local_t2p_l10089_ccedb26e1c_4.get()
                    value_75 = value_74 == "backward"
                    value_73 = value_75
                if value_73:
                    value_77 = local_t2p_l10089_ccedb26e1c_4.get()
                    value_76 = value_77
                else:
                    value_76 = "none"
                if value_66 is not None:
                    raise value_66
                value_67._cell(9).value = value_76
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_inputs_ts_replaceText_346_9a69bcae56(state, local_t2p_l10092_5324e1a3cb_0, local_t2p_l10093_8544fa40b6_1, local_t2p_l10094_f018536746_2, local_t2p_l10095_2242e3ee69_3) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_replaceText_346_9a69bcae56"
    with state._heap.frame(state, (local_t2p_l10092_5324e1a3cb_0, local_t2p_l10093_8544fa40b6_1, local_t2p_l10094_f018536746_2, local_t2p_l10095_2242e3ee69_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10092_5324e1a3cb_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10093_8544fa40b6_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_inputs_ts_inputText_2722__8e1fe37dcb(state, value_6, value_8)
                local_t2p_l10096_4a87bbbf9c_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l10094_f018536746_2.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_inputs_ts_sanitize_2253___730a2993f2(state, value_12)
                local_t2p_l10097_aac51a9aef_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = None
                try:
                    value_17 = local_t2p_l10093_8544fa40b6_1.get()
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                value_20 = local_t2p_l10097_aac51a9aef_13
                if value_15 is not None:
                    raise value_15
                value_16._cell(4).value = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_21 = None
                try:
                    value_23 = local_t2p_l10093_8544fa40b6_1.get()
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_22 = value_24
                except PortableFault as value_25:
                    value_21 = value_25
                    value_22 = None
                if value_21 is not None:
                    raise value_21
                value_22._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l10095_2242e3ee69_3.get()
                value_27 = value_26
                if not value_26:
                    value_28 = local_t2p_l10096_4a87bbbf9c_9
                    value_29 = local_t2p_l10097_aac51a9aef_13
                    value_30 = value_28 != value_29
                    value_27 = value_30
                if value_27:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_31 = local_t2p_l10097_aac51a9aef_13
                                value_32 = value_31.encode('utf-16-le')
                                def value_33(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_34 = value_33(value_32)
                                local_t2p_l10098_922b96b564_34 = _roots.bind(_Cell(value_34))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = _roots.keep(local_t2p_l10098_922b96b564_34)
                            value_37 = value_36
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = len(value_38.cells)
                        value_40 = int(value_39) & ((1 << 64) - 1)
                        value_41 = float(value_40)
                        local_t2p_l10099_773139a2e0_41 = value_41
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_43 = None
                        try:
                            value_45 = local_t2p_l10093_8544fa40b6_1.get()
                            if value_45 is None:
                                raise PortableFault(1, None)
                            value_46 = value_45.get()
                            value_44 = value_46
                        except PortableFault as value_47:
                            value_43 = value_47
                            value_44 = None
                        value_48 = local_t2p_l10099_773139a2e0_41
                        if value_43 is not None:
                            raise value_43
                        value_44._cell(7).value = value_48
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_49 = None
                        try:
                            value_51 = local_t2p_l10093_8544fa40b6_1.get()
                            if value_51 is None:
                                raise PortableFault(1, None)
                            value_52 = value_51.get()
                            value_50 = value_52
                        except PortableFault as value_53:
                            value_49 = value_53
                            value_50 = None
                        value_54 = local_t2p_l10099_773139a2e0_41
                        if value_49 is not None:
                            raise value_49
                        value_50._cell(8).value = value_54
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_55 = None
                        try:
                            value_57 = local_t2p_l10093_8544fa40b6_1.get()
                            if value_57 is None:
                                raise PortableFault(1, None)
                            value_58 = value_57.get()
                            value_56 = value_58
                        except PortableFault as value_59:
                            value_55 = value_59
                            value_56 = None
                        if value_55 is not None:
                            raise value_55
                        value_56._cell(9).value = "none"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_checkSelection__060615d1eb = False
def fn_t2p_rt_browser_inputs_ts_checkSelection__060615d1eb(state, local_t2p_l10100_2434d94b6c_0, local_t2p_l10101_74e5da8999_1, local_t2p_l10102_c67d4dc5da_2) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_checkSelection__060615d1eb"
    global _linked_fn_t2p_rt_browser_inputs_ts_checkSelection__060615d1eb, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_inputs_ts_checkSelection__060615d1eb:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_inputs_ts_checkSelection__060615d1eb = True
    with state._heap.frame(state, (local_t2p_l10100_2434d94b6c_0, local_t2p_l10101_74e5da8999_1, local_t2p_l10102_c67d4dc5da_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10101_74e5da8999_1.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l10100_2434d94b6c_0.get()
                        _stmt_stack[-1].append(value_7)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("InvalidStateError")
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l10102_c67d4dc5da_2.get()
                        value_13 = value_12 + "The input element's type ('file') does not support selection."
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_10, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        raise _Thrown("_exception_722c8d56560652", value_15, True)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_installSelectio_598f44833e = False
def fn_t2p_rt_browser_inputs_ts_installSelectio_598f44833e(state, local_t2p_l10103_df7ab54e16_0, local_t2p_l10104_43a74bd733_1) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_installSelectio_598f44833e"
    global _linked_fn_t2p_rt_browser_inputs_ts_installSelectio_598f44833e, unit_1b146fe98089
    if not _linked_fn_t2p_rt_browser_inputs_ts_installSelectio_598f44833e:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        _linked_fn_t2p_rt_browser_inputs_ts_installSelectio_598f44833e = True
    with state._heap.frame(state, (local_t2p_l10103_df7ab54e16_0, local_t2p_l10104_43a74bd733_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Cell("selectionStart")
                        value_4 = _Cell("selectionEnd")
                        value_5 = _Cell("selectionDirection")
                        value_6 = _Vector([value_3, value_4, value_5], 3)
                        local_t2p_l10105_d2c88b64bd_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l10105_d2c88b64bd_6)
                    value_9 = value_8
                local_t2p_l10106_414b664198_9 = value_9
                _roots.scopes[-1].append(local_t2p_l10106_414b664198_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l10107_8fb2bd5d43_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l10107_8fb2bd5d43_10
                            value_13 = local_t2p_l10106_414b664198_9
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 < value_17
                            value_19 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            try:
                                value_20 = local_t2p_l10106_414b664198_9
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                value_22 = local_t2p_l10107_8fb2bd5d43_10
                                value_23 = value_22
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
                                local_t2p_l10108_7e18cfd403_25 = value_25
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l10104_43a74bd733_1.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell("HTMLInputElement.prototype")
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l10108_7e18cfd403_25
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell("get")
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l10103_df7ab54e16_0.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l10108_7e18cfd403_25
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                def value_38(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_6e9e0aed31(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_39 = capture0.get()
                                        value_40 = _Cell(value_39)
                                        value_41 = capture1.get()
                                        value_42 = _Cell(value_41)
                                        return value_38(value_40, value_42)
                                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_6e9e0aed31, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_6e9e0aed31), (state, capture0, capture1,))
                                value_43 = _roots.keep(value_38(value_35, value_37))
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_29, value_30, value_32, value_33, value_44)
                                _stmt_stack[-1].append(value_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l10104_43a74bd733_1.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _storage._copy_722c8d56560652(value_46, False)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell("HTMLInputElement.prototype")
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l10108_7e18cfd403_25
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell("set")
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l10103_df7ab54e16_0.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l10108_7e18cfd403_25
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                def value_57(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_1f441ddbe1(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_58 = capture0.get()
                                        value_59 = _Cell(value_58)
                                        value_60 = capture1.get()
                                        value_61 = _Cell(value_60)
                                        return value_57(value_59, value_61)
                                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_1f441ddbe1, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_1f441ddbe1), (state, capture0, capture1,))
                                value_62 = _roots.keep(value_57(value_54, value_56))
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_48, value_49, value_51, value_52, value_63)
                                _stmt_stack[-1].append(value_64)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_65 = local_t2p_l10107_8fb2bd5d43_10
                                value_66 = value_65 + 1.0
                                local_t2p_l10107_8fb2bd5d43_10 = value_66
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = local_t2p_l10104_43a74bd733_1.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _storage._copy_722c8d56560652(value_67, False)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("HTMLInputElement.prototype")
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("setSelectionRange")
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("value")
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l10103_df7ab54e16_0.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                def value_75(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_cef375d9e7(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_76 = capture0.get()
                        value_77 = _Cell(value_76)
                        return value_75(value_77)
                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_cef375d9e7, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_cef375d9e7), (state, capture0,))
                value_78 = _roots.keep(value_75(value_74))
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_69, value_70, value_71, value_72, value_79)
                _stmt_stack[-1].append(value_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l10104_43a74bd733_1.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _storage._copy_722c8d56560652(value_81, False)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("HTMLInputElement.prototype")
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("select")
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("value")
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l10103_df7ab54e16_0.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                def value_89(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_536dedac21(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_90 = capture0.get()
                        value_91 = _Cell(value_90)
                        return value_89(value_91)
                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_536dedac21, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_536dedac21), (state, capture0,))
                value_92 = _roots.keep(value_89(value_88))
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_83, value_84, value_85, value_86, value_93)
                _stmt_stack[-1].append(value_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_2a79483cd5 = False
def fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_2a79483cd5(state, local_t2p_l10109_375710bc96_0):
    "Generated function: fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_2a79483cd5"
    global _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_2a79483cd5, unit_1b146fe98089, unit_557cc4ea44b0, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_2a79483cd5:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_2a79483cd5 = True
    with state._heap.frame(state, (local_t2p_l10109_375710bc96_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l10109_375710bc96_0.get()
                        _stmt_stack[-1].append(value_2)
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l10110_6b277c28a0_3 = _roots.bind(_Cell(value_3))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_5 = _roots.keep(local_t2p_l10110_6b277c28a0_3)
                            value_6 = value_5
                        def value_7():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_8745af50fc(state, _Cell(argument0))
                            def clone():
                                return value_7()
                            return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_8745af50fc, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_8745af50fc), (state, ))
                        value_8 = _roots.keep(value_7())
                        def value_9():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_975f00b83e(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_975f00b83e, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_975f00b83e), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _roots.keep(Type_t2p_rt_browser_inputs_ts_JsBrowserInputs_74c6e5bd5d(value_2, value_6, value_8, value_10))
                        local_t2p_l10111_6f68eb72d2_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l10111_6f68eb72d2_11)
                    value_14 = value_13
                local_t2p_l10112_a1da53a506_14 = value_14
                _roots.scopes[-1].append(local_t2p_l10112_a1da53a506_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l10109_375710bc96_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("HTMLInputElement")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_17, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l10113_a1c454582a_20 = value_20
                _roots.scopes[-1].append(local_t2p_l10113_a1c454582a_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l10112_a1da53a506_14
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l10113_a1c454582a_20
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_t2p_rt_browser_inputs_ts_installSelectio_598f44833e(state, value_23, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_28 = [_Cell(item) for item in ("type", "value", "defaultValue", "checked", "defaultChecked", "disabled", "required", "readOnly", "multiple", "name", "placeholder", "autocomplete", "accept", "alt",)]
                        value_29 = _Vector(value_28, 14)
                        local_t2p_l10114_4335aeebc0_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l10114_4335aeebc0_29)
                    value_32 = value_31
                local_t2p_l10115_9403558870_32 = value_32
                _roots.scopes[-1].append(local_t2p_l10115_9403558870_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l10116_2333df5c15_33 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_35 = local_t2p_l10116_2333df5c15_33
                            value_36 = local_t2p_l10115_9403558870_32
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_38 = len(value_37.cells)
                            value_39 = int(value_38) & ((1 << 64) - 1)
                            value_40 = float(value_39)
                            value_41 = value_35 < value_40
                            value_42 = value_41
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_42:
                            break
                        try:
                            try:
                                value_43 = local_t2p_l10115_9403558870_32
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                value_45 = local_t2p_l10116_2333df5c15_33
                                value_46 = value_45
                                if math.isnan(value_46):
                                    value_46 = 0
                                elif math.isinf(value_46):
                                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                else:
                                    value_46 = int(value_46)
                                value_47 = int(value_46) & ((1 << 64) - 1)
                                if value_47 < 0 or value_47 >= len(value_44.cells):
                                    raise PortableFault(1, None)
                                value_48 = value_44.cells[value_47].get()
                                local_t2p_l10117_1d74fc4490_48 = value_48
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_50 = local_t2p_l10117_1d74fc4490_48
                                value_51 = value_50 == "defaultValue"
                                if value_51:
                                    value_52 = "value"
                                else:
                                    value_53 = local_t2p_l10117_1d74fc4490_48
                                    value_54 = value_53 == "defaultChecked"
                                    if value_54:
                                        value_55 = "checked"
                                    else:
                                        value_56 = local_t2p_l10117_1d74fc4490_48
                                        value_57 = value_56 == "readOnly"
                                        if value_57:
                                            value_58 = "readonly"
                                        else:
                                            value_59 = local_t2p_l10117_1d74fc4490_48
                                            value_58 = value_59
                                        value_55 = value_58
                                    value_52 = value_55
                                local_t2p_l10118_ec759eb0ac_59 = value_52
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_61 = local_t2p_l10117_1d74fc4490_48
                                value_62 = value_61 == "checked"
                                value_63 = value_62
                                if not value_62:
                                    value_64 = local_t2p_l10117_1d74fc4490_48
                                    value_65 = value_64 == "defaultChecked"
                                    value_63 = value_65
                                value_66 = value_63
                                if not value_63:
                                    value_67 = local_t2p_l10117_1d74fc4490_48
                                    value_68 = value_67 == "disabled"
                                    value_66 = value_68
                                value_69 = value_66
                                if not value_66:
                                    value_70 = local_t2p_l10117_1d74fc4490_48
                                    value_71 = value_70 == "required"
                                    value_69 = value_71
                                value_72 = value_69
                                if not value_69:
                                    value_73 = local_t2p_l10117_1d74fc4490_48
                                    value_74 = value_73 == "readOnly"
                                    value_72 = value_74
                                value_75 = value_72
                                if not value_72:
                                    value_76 = local_t2p_l10117_1d74fc4490_48
                                    value_77 = value_76 == "multiple"
                                    value_75 = value_77
                                local_t2p_l10119_eb852ef865_77 = value_75
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_79 = local_t2p_l10113_a1c454582a_20
                                value_80 = _storage._copy_722c8d56560652(value_79, False)
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell("HTMLInputElement.prototype")
                                _stmt_stack[-1].append(value_82)
                                value_83 = local_t2p_l10117_1d74fc4490_48
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell("get")
                                _stmt_stack[-1].append(value_85)
                                value_86 = local_t2p_l10109_375710bc96_0.get()
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = local_t2p_l10112_a1da53a506_14
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = local_t2p_l10117_1d74fc4490_48
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l10118_ec759eb0ac_59
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = local_t2p_l10119_eb852ef865_77
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                def value_96(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_03d178c846(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_97 = capture0.get()
                                        value_98 = _Cell(value_97)
                                        value_99 = capture1.get()
                                        value_100 = _Cell(value_99)
                                        value_101 = capture2.get()
                                        value_102 = _Cell(value_101)
                                        value_103 = capture3.get()
                                        value_104 = _Cell(value_103)
                                        value_105 = capture4.get()
                                        value_106 = _Cell(value_105)
                                        return value_96(value_98, value_100, value_102, value_104, value_106)
                                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_03d178c846, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_03d178c846), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_107 = _roots.keep(value_96(value_87, value_89, value_91, value_93, value_95))
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_81, value_82, value_84, value_85, value_108)
                                _stmt_stack[-1].append(value_109)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_110 = local_t2p_l10113_a1c454582a_20
                                value_111 = _storage._copy_722c8d56560652(value_110, False)
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell("HTMLInputElement.prototype")
                                _stmt_stack[-1].append(value_113)
                                value_114 = local_t2p_l10117_1d74fc4490_48
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell("set")
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l10109_375710bc96_0.get()
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l10112_a1da53a506_14
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = local_t2p_l10117_1d74fc4490_48
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l10118_ec759eb0ac_59
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = local_t2p_l10119_eb852ef865_77
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                def value_127(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_ffe4e5d184(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_128 = capture0.get()
                                        value_129 = _Cell(value_128)
                                        value_130 = capture1.get()
                                        value_131 = _Cell(value_130)
                                        value_132 = capture2.get()
                                        value_133 = _Cell(value_132)
                                        value_134 = capture3.get()
                                        value_135 = _Cell(value_134)
                                        value_136 = capture4.get()
                                        value_137 = _Cell(value_136)
                                        return value_127(value_129, value_131, value_133, value_135, value_137)
                                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_ffe4e5d184, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_ffe4e5d184), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_138 = _roots.keep(value_127(value_118, value_120, value_122, value_124, value_126))
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_112, value_113, value_115, value_116, value_139)
                                _stmt_stack[-1].append(value_140)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_141 = local_t2p_l10116_2333df5c15_33
                                value_142 = value_141 + 1.0
                                local_t2p_l10116_2333df5c15_33 = value_142
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_143 = local_t2p_l10109_375710bc96_0.get()
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("FileList")
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(True)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_144, value_145, value_146)
                _stmt_stack[-1].append(value_147)
                local_t2p_l10120_4ae6e877e4_147 = value_147
                _roots.scopes[-1].append(local_t2p_l10120_4ae6e877e4_147)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_149 = local_t2p_l10112_a1da53a506_14
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                def value_151(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_8_d4403cbe07(state, capture0, _Cell(argument1))
                    def clone():
                        value_152 = capture0.get()
                        value_153 = _Cell(value_152)
                        return value_151(value_153)
                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_8_d4403cbe07, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_8_d4403cbe07), (state, capture0,))
                value_154 = _roots.keep(value_151(value_150))
                local_t2p_l10121_5a0c806da9_154 = value_154
                _roots.scopes[-1].append(local_t2p_l10121_5a0c806da9_154)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_156 = local_t2p_l10113_a1c454582a_20
                value_157 = _storage._copy_722c8d56560652(value_156, False)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("HTMLInputElement.prototype")
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell("files")
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell("get")
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l10112_a1da53a506_14
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = local_t2p_l10120_4ae6e877e4_147
                value_165 = _storage._copy_722c8d56560652(value_164, False)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                def value_167(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_06a0a1b84c(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_168 = capture0.get()
                        value_169 = _Cell(value_168)
                        value_170 = capture1.get()
                        value_171 = _storage._copy_722c8d56560652(value_170, True)
                        value_172 = _Cell(value_171)
                        return value_167(value_169, value_172)
                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_06a0a1b84c, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_06a0a1b84c), (state, capture0, capture1,))
                value_173 = _roots.keep(value_167(value_163, value_166))
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_158, value_159, value_160, value_161, value_174)
                _stmt_stack[-1].append(value_175)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_176 = local_t2p_l10120_4ae6e877e4_147
                value_177 = _storage._copy_722c8d56560652(value_176, False)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("FileList.prototype")
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("length")
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell("get")
                _stmt_stack[-1].append(value_181)
                value_182 = local_t2p_l10121_5a0c806da9_154
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                def value_184(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_8d293502b2(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_185 = capture0.get()
                        value_186 = value_185.clone() if value_185 is not None else None
                        value_187 = _Cell(value_186)
                        return value_184(value_187)
                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_8d293502b2, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_8d293502b2), (state, capture0,))
                value_188 = _roots.keep(value_184(value_183))
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_178, value_179, value_180, value_181, value_189)
                _stmt_stack[-1].append(value_190)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_191 = local_t2p_l10120_4ae6e877e4_147
                value_192 = _storage._copy_722c8d56560652(value_191, False)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell("FileList.prototype")
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell("item")
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell("value")
                _stmt_stack[-1].append(value_196)
                value_197 = local_t2p_l10121_5a0c806da9_154
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                def value_199(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_c1a9495c0f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_200 = capture0.get()
                        value_201 = value_200.clone() if value_200 is not None else None
                        value_202 = _Cell(value_201)
                        return value_199(value_202)
                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_c1a9495c0f, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_c1a9495c0f), (state, capture0,))
                value_203 = _roots.keep(value_199(value_198))
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_193, value_194, value_195, value_196, value_204)
                _stmt_stack[-1].append(value_205)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_206 = local_t2p_l10120_4ae6e877e4_147
                value_207 = _storage._read_tag_722c8d56560652(value_206, _roots.operands[-1])
                value_208 = value_207 == 7
                if value_208:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l10122_50b9fbc216_208 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_210 = local_t2p_l10122_50b9fbc216_208
                                    value_211 = local_t2p_l10120_4ae6e877e4_147
                                    if value_211.tag != 7:
                                        raise PortableFault(1, None)
                                    value_212 = value_211._read(0)
                                    if value_212 is None:
                                        raise PortableFault(1, None)
                                    value_213 = value_212.get()
                                    value_214 = (value_213._fields[3].get() if value_213._addressed & (1 << 3) else value_213._fields[3])
                                    if value_214 is None:
                                        raise PortableFault(1, None)
                                    value_215 = value_214.get()
                                    value_216 = len(value_215.cells)
                                    value_217 = int(value_216) & ((1 << 64) - 1)
                                    value_218 = float(value_217)
                                    value_219 = value_210 < value_218
                                    value_220 = value_219
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_220:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_221 = local_t2p_l10120_4ae6e877e4_147
                                            if value_221.tag != 7:
                                                raise PortableFault(1, None)
                                            value_222 = value_221._read(0)
                                            if value_222 is None:
                                                raise PortableFault(1, None)
                                            value_223 = value_222.get()
                                            value_224 = (value_223._fields[3].get() if value_223._addressed & (1 << 3) else value_223._fields[3])
                                            if value_224 is None:
                                                raise PortableFault(1, None)
                                            value_225 = value_224.get()
                                            value_226 = local_t2p_l10122_50b9fbc216_208
                                            value_227 = value_226
                                            if math.isnan(value_227):
                                                value_227 = 0
                                            elif math.isinf(value_227):
                                                value_227 = ((1 << 64) - 1) if value_227 > 0 else 0
                                            else:
                                                value_227 = int(value_227)
                                            value_228 = int(value_227) & ((1 << 64) - 1)
                                            if value_228 < 0 or value_228 >= len(value_225.cells):
                                                raise PortableFault(1, None)
                                            value_229 = value_225.cells[value_228].get()
                                            local_t2p_l10123_4b7640a0c3_229 = _roots.bind(_Cell(value_229))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_231 = local_t2p_l10123_4b7640a0c3_229.get()
                                            _stmt_stack[-1].append(value_231)
                                            if value_231 is None:
                                                raise PortableFault(1, None)
                                            value_232 = value_231.get()
                                            _stmt_stack[-1].append(value_232)
                                            value_233 = (value_232._fields[0].get() if value_232._addressed & (1 << 0) else value_232._fields[0])
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = _storage._copy_722c8d56560652(value_233, False)
                                            _stmt_stack[-1].append(value_234)
                                            value_235 = _Cell(value_234)
                                            _stmt_stack[-1].append(value_235)
                                            value_236 = _Cell("iterator")
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_236)
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = _Cell(value_237)
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_235, value_238)
                                            if value_239:
                                                def value_240():
                                                    nonlocal local_t2p_l10122_50b9fbc216_208
                                                    with _roots.heap.statement_context:
                                                        value_241 = None
                                                        try:
                                                            value_243 = local_t2p_l10123_4b7640a0c3_229.get()
                                                            _stmt_stack[-1].append(value_243)
                                                            if value_243 is None:
                                                                raise PortableFault(1, None)
                                                            value_244 = value_243.get()
                                                            _stmt_stack[-1].append(value_244)
                                                            value_242 = value_244
                                                        except PortableFault as value_245:
                                                            value_241 = value_245
                                                            value_242 = None
                                                        value_246 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                                                        _stmt_stack[-1].append(value_246)
                                                        value_247 = _Cell(value_246)
                                                        _stmt_stack[-1].append(value_247)
                                                        value_248 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_247)
                                                        _stmt_stack[-1].append(value_248)
                                                        value_249 = _Cell(value_248)
                                                        _stmt_stack[-1].append(value_249)
                                                        value_250 = _Cell("values")
                                                        _stmt_stack[-1].append(value_250)
                                                        value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_249, value_250)
                                                        _stmt_stack[-1].append(value_251)
                                                        if value_241 is not None:
                                                            raise value_241
                                                        value_242._cell(1).value = _storage._store_722c8d56560652(value_242._cell(1).value, value_251)
                                                    try:
                                                        value_252 = None
                                                        try:
                                                            value_254 = local_t2p_l10123_4b7640a0c3_229.get()
                                                            if value_254 is None:
                                                                raise PortableFault(1, None)
                                                            value_255 = value_254.get()
                                                            value_253 = value_255
                                                        except PortableFault as value_256:
                                                            value_252 = value_256
                                                            value_253 = None
                                                        if value_252 is not None:
                                                            raise value_252
                                                        value_253._cell(8).value = ""
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_240()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_257 = local_t2p_l10122_50b9fbc216_208
                                        value_258 = value_257 + 1.0
                                        local_t2p_l10122_50b9fbc216_208 = value_258
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            try:
                value_259 = local_t2p_l10109_375710bc96_0.get()
                if value_259 is None:
                    raise PortableFault(1, None)
                value_260 = value_259.get()
                value_261 = (value_260._fields[0].get() if value_260._addressed & (1 << 0) else value_260._fields[0])
                if value_261 is None:
                    raise PortableFault(1, None)
                value_262 = value_261.get()
                value_263 = (value_262._fields[6].get() if value_262._addressed & (1 << 6) else value_262._fields[6])
                local_t2p_l10124_29b487df43_263 = value_263
                _roots.scopes[-1].append(local_t2p_l10124_29b487df43_263)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_265 = None
                try:
                    value_267 = local_t2p_l10109_375710bc96_0.get()
                    _stmt_stack[-1].append(value_267)
                    if value_267 is None:
                        raise PortableFault(1, None)
                    value_268 = value_267.get()
                    _stmt_stack[-1].append(value_268)
                    value_269 = (value_268._fields[0].get() if value_268._addressed & (1 << 0) else value_268._fields[0])
                    _stmt_stack[-1].append(value_269)
                    if value_269 is None:
                        raise PortableFault(1, None)
                    value_270 = value_269.get()
                    _stmt_stack[-1].append(value_270)
                    value_266 = value_270
                except PortableFault as value_271:
                    value_265 = value_271
                    value_266 = None
                value_272 = local_t2p_l10109_375710bc96_0.get()
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = local_t2p_l10112_a1da53a506_14
                value_275 = _Cell(value_274)
                _stmt_stack[-1].append(value_275)
                value_276 = local_t2p_l10124_29b487df43_263
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                def value_278(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_inputs_ts_t2p_static_fn_1_f2b0f923d7(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_279 = capture0.get()
                        value_280 = _Cell(value_279)
                        value_281 = capture1.get()
                        value_282 = _Cell(value_281)
                        value_283 = capture2.get()
                        value_284 = value_283.clone() if value_283 is not None else None
                        value_285 = _Cell(value_284)
                        return value_278(value_280, value_282, value_285)
                    return _Function(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_1_f2b0f923d7, invoke, clone, state._function_code(fn_t2p_rt_browser_inputs_ts_t2p_static_fn_1_f2b0f923d7), (state, capture0, capture1, capture2,))
                value_286 = _roots.keep(value_278(value_273, value_275, value_277))
                if value_265 is not None:
                    raise value_265
                value_266._cell(6).value = value_286
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_287 = local_t2p_l10112_a1da53a506_14
                _roots.operands[0].append(value_287)
                return value_287
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_df156bed7f = False
def fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_df156bed7f(state, local_t2p_l10125_07da31d8e1_0, local_t2p_l10126_a4aed2b950_1, local_t2p_l10127_3d1c196346_2) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_df156bed7f"
    global _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_df156bed7f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_df156bed7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_df156bed7f = True
    with state._heap.frame(state, (local_t2p_l10125_07da31d8e1_0, local_t2p_l10126_a4aed2b950_1, local_t2p_l10127_3d1c196346_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10125_07da31d8e1_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10126_a4aed2b950_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l10128_a3b35ae457_8 = value_8
                _roots.scopes[-1].append(local_t2p_l10128_a3b35ae457_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l10128_a3b35ae457_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: file selection requires a native file chooser")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_13)
                        _stmt_stack[-1].append(value_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return None
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l10125_07da31d8e1_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l10128_a3b35ae457_8
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l10127_3d1c196346_2.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_browser_inputs_ts_replaceText_346_9a69bcae56(state, value_16, value_18, value_20, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_7cd94efcfe = False
def fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_7cd94efcfe(state, local_t2p_l10129_d826c3ff6f_0, local_t2p_l10130_7c060fd5e7_1, local_t2p_l10131_b614aa8c22_2, local_t2p_l10132_9c3f7db16d_3) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_7cd94efcfe"
    global _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_7cd94efcfe, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_7cd94efcfe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_7cd94efcfe = True
    with state._heap.frame(state, (local_t2p_l10129_d826c3ff6f_0, local_t2p_l10130_7c060fd5e7_1, local_t2p_l10131_b614aa8c22_2, local_t2p_l10132_9c3f7db16d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10129_d826c3ff6f_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10130_7c060fd5e7_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l10133_f092da1a37_9 = value_9
                _roots.scopes[-1].append(local_t2p_l10133_f092da1a37_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l10133_f092da1a37_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l10131_b614aa8c22_2.get()
                    value_16 = value_15 < 0.0
                    value_14 = value_16
                value_17 = value_14
                if not value_14:
                    value_18 = local_t2p_l10132_9c3f7db16d_3.get()
                    value_19 = local_t2p_l10131_b614aa8c22_2.get()
                    value_20 = value_18 < value_19
                    value_17 = value_20
                value_21 = value_17
                if not value_17:
                    value_22 = local_t2p_l10132_9c3f7db16d_3.get()
                    with _roots.heap.scope_context:
                        try:
                            value_23 = local_t2p_l10133_f092da1a37_9
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
                            value_26 = value_25.encode('utf-16-le')
                            def value_27(raw):
                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                            value_28 = value_27(value_26)
                            local_t2p_l10134_b86faf25d7_28 = _roots.bind(_Cell(value_28))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = _roots.keep(local_t2p_l10134_b86faf25d7_28)
                        value_31 = value_30
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = len(value_32.cells)
                    value_34 = int(value_33) & ((1 << 64) - 1)
                    value_35 = float(value_34)
                    value_36 = value_22 > value_35
                    value_21 = value_36
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_37 = _Cell("t2p: invalid native input selection")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_37)
                        _stmt_stack[-1].append(value_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return None
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l10129_d826c3ff6f_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10133_f092da1a37_9
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10131_b614aa8c22_2.get()
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10132_9c3f7db16d_3.get()
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("none")
                _stmt_stack[-1].append(value_47)
                value_48 = fn_t2p_rt_browser_inputs_ts_range_2875____04b5149944(state, value_40, value_42, value_44, value_46, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_6040b962a5(state, local_t2p_l10135_188c2666a4_0) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_6040b962a5"
    with state._heap.frame(state, (local_t2p_l10135_188c2666a4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l10135_188c2666a4_0.get()
                    _stmt_stack[-1].append(value_4)
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    _stmt_stack[-1].append(value_5)
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l10136_b8ba632e20_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l10136_b8ba632e20_7)
                    value_10 = value_9
                if value_2 is not None:
                    raise value_2
                value_3._cell(1).value = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_6e9e0aed31 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_6e9e0aed31(state, local_t2p_l10137_83c1291315_0, local_t2p_l10138_d21c304aeb_1, local_t2p_l10139_a66f89d434_2, local_t2p_l10140_56c80a5e84_3):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_6e9e0aed31"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_6e9e0aed31, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_6e9e0aed31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_6e9e0aed31 = True
    with state._heap.frame(state, (local_t2p_l10137_83c1291315_0, local_t2p_l10138_d21c304aeb_1, local_t2p_l10139_a66f89d434_2, local_t2p_l10140_56c80a5e84_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10137_83c1291315_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10137_83c1291315_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10139_a66f89d434_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_inputs_ts_index_2487____e11c80101e(state, value_8, value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8(state, value_6, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l10141_922a2ba5c4_14 = value_14
                _roots.scopes[-1].append(local_t2p_l10141_922a2ba5c4_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l10141_922a2ba5c4_14
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l10138_d21c304aeb_1.get()
                value_21 = value_20 == "selectionDirection"
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l10141_922a2ba5c4_14
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = (value_23._fields[9].get() if value_23._addressed & (1 << 9) else value_23._fields[9])
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        _roots.operands[0].append(value_26)
                        return value_26
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l10138_d21c304aeb_1.get()
                value_28 = value_27 == "selectionStart"
                if value_28:
                    value_30 = local_t2p_l10141_922a2ba5c4_14
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = (value_31._fields[7].get() if value_31._addressed & (1 << 7) else value_31._fields[7])
                    value_29 = value_32
                else:
                    value_33 = local_t2p_l10141_922a2ba5c4_14
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    _stmt_stack[-1].append(value_34)
                    value_35 = (value_34._fields[8].get() if value_34._addressed & (1 << 8) else value_34._fields[8])
                    value_29 = value_35
                value_36 = _Cell(value_29)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_36)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_1f441ddbe1 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_1f441ddbe1(state, local_t2p_l10142_a1011ec423_0, local_t2p_l10143_97a073eb56_1, local_t2p_l10144_59cf3d306b_2, local_t2p_l10145_2c79213d18_3):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_1f441ddbe1"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_1f441ddbe1, unit_4d89f1d7a209, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_1f441ddbe1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_4_1f441ddbe1 = True
    with state._heap.frame(state, (local_t2p_l10142_a1011ec423_0, local_t2p_l10143_97a073eb56_1, local_t2p_l10144_59cf3d306b_2, local_t2p_l10145_2c79213d18_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10142_a1011ec423_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10142_a1011ec423_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10144_59cf3d306b_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_inputs_ts_index_2487____e11c80101e(state, value_8, value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8(state, value_6, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l10146_08cf0b3b96_14 = value_14
                _roots.scopes[-1].append(local_t2p_l10146_08cf0b3b96_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = local_t2p_l10143_97a073eb56_1.get()
                value_17 = "Failed to set the '" + value_16
                value_18 = value_17 + "' property on 'HTMLInputElement': "
                local_t2p_l10147_11dddcedfc_18 = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l10145_2c79213d18_3.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_24 == 0.0
                if value_25:
                    value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_27)
                    value_26 = value_27
                else:
                    value_28 = local_t2p_l10145_2c79213d18_3.get()
                    _stmt_stack[-1].append(value_28)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _stmt_stack[-1].append(value_29)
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
                    value_32 = value_29.cells[value_31].get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_26 = value_33
                local_t2p_l10148_38efe2bd6b_33 = value_26
                _roots.scopes[-1].append(local_t2p_l10148_38efe2bd6b_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l10143_97a073eb56_1.get()
                value_36 = value_35 == "selectionDirection"
                if value_36:
                    value_38 = local_t2p_l10148_38efe2bd6b_33
                    value_39 = _storage._copy_722c8d56560652(value_38, False)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l10147_11dddcedfc_18
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_40, value_42)
                    value_37 = value_43
                else:
                    value_44 = local_t2p_l10146_08cf0b3b96_14
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    _stmt_stack[-1].append(value_45)
                    value_46 = (value_45._fields[9].get() if value_45._addressed & (1 << 9) else value_45._fields[9])
                    value_37 = value_46
                local_t2p_l10149_dced62cbf1_46 = value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l10143_97a073eb56_1.get()
                value_49 = value_48 == "selectionDirection"
                if value_49:
                    value_50 = 0.0
                else:
                    value_51 = local_t2p_l10148_38efe2bd6b_33
                    value_52 = _storage._copy_722c8d56560652(value_51, False)
                    _stmt_stack[-1].append(value_52)
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_53)
                    value_50 = value_54
                local_t2p_l10150_8ca4514bd6_54 = value_50
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l10142_a1011ec423_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l10146_08cf0b3b96_14
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l10147_11dddcedfc_18
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = fn_t2p_rt_browser_inputs_ts_checkSelection__060615d1eb(state, value_57, value_59, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l10143_97a073eb56_1.get()
                value_64 = value_63 == "selectionStart"
                if value_64:
                    value_66 = local_t2p_l10150_8ca4514bd6_54
                    value_65 = value_66
                else:
                    value_67 = local_t2p_l10146_08cf0b3b96_14
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67.get()
                    _stmt_stack[-1].append(value_68)
                    value_69 = (value_68._fields[7].get() if value_68._addressed & (1 << 7) else value_68._fields[7])
                    value_65 = value_69
                local_t2p_l10151_1dade8e324_69 = value_65
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l10143_97a073eb56_1.get()
                value_72 = value_71 == "selectionEnd"
                if value_72:
                    value_74 = local_t2p_l10150_8ca4514bd6_54
                    value_73 = value_74
                else:
                    value_75 = local_t2p_l10143_97a073eb56_1.get()
                    value_76 = value_75 == "selectionStart"
                    value_77 = value_76
                    if value_76:
                        value_78 = local_t2p_l10150_8ca4514bd6_54
                        value_79 = local_t2p_l10146_08cf0b3b96_14
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_80 = value_79.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = (value_80._fields[8].get() if value_80._addressed & (1 << 8) else value_80._fields[8])
                        value_82 = value_78 > value_81
                        value_77 = value_82
                    if value_77:
                        value_84 = local_t2p_l10150_8ca4514bd6_54
                        value_83 = value_84
                    else:
                        value_85 = local_t2p_l10146_08cf0b3b96_14
                        if value_85 is None:
                            raise PortableFault(1, None)
                        value_86 = value_85.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = (value_86._fields[8].get() if value_86._addressed & (1 << 8) else value_86._fields[8])
                        value_83 = value_87
                    value_73 = value_83
                local_t2p_l10152_7957288295_87 = value_73
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l10142_a1011ec423_0.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l10146_08cf0b3b96_14
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l10151_1dade8e324_69
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l10152_7957288295_87
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l10149_dced62cbf1_46
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = fn_t2p_rt_browser_inputs_ts_range_2875____04b5149944(state, value_90, value_92, value_94, value_96, value_98)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_100)
                _roots.operands[0].append(value_100)
                return value_100
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_cef375d9e7 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_cef375d9e7(state, local_t2p_l10153_58b790da22_0, local_t2p_l10154_f8d022f8d6_1, local_t2p_l10155_fbc329bd45_2):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_cef375d9e7"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_cef375d9e7, unit_4d89f1d7a209, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_cef375d9e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_5_cef375d9e7 = True
    with state._heap.frame(state, (local_t2p_l10153_58b790da22_0, local_t2p_l10154_f8d022f8d6_1, local_t2p_l10155_fbc329bd45_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10153_58b790da22_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10153_58b790da22_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l10154_f8d022f8d6_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_inputs_ts_index_2487____e11c80101e(state, value_7, value_10)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8(state, value_5, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l10156_3cbe20525d_13 = value_13
                _roots.scopes[-1].append(local_t2p_l10156_3cbe20525d_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l10157_abd91faf1f_14 = "Failed to execute 'setSelectionRange' on 'HTMLInputElement': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l10155_fbc329bd45_2.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = value_20 < 2.0
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l10157_abd91faf1f_14
                        value_23 = value_22 + "2 arguments required, but only "
                        with _roots.heap.scope_context:
                            try:
                                value_24 = local_t2p_l10155_fbc329bd45_2.get()
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                value_26 = len(value_25.cells)
                                value_27 = int(value_26) & ((1 << 64) - 1)
                                value_28 = float(value_27)
                                local_t2p_l10158_926ea371ba_28 = value_28
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = local_t2p_l10158_926ea371ba_28
                            value_31 = value_30 == 0.0
                            if value_31:
                                value_32 = "0"
                            else:
                                value_33 = local_t2p_l10158_926ea371ba_28
                                value_34 = _roots.keep(_t2p_float_text(value_33, 64, "Decimal"))
                                value_32 = value_34
                            value_35 = _roots.keep(value_32)
                        value_36 = value_23 + value_35
                        value_37 = value_36 + " present."
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_38)
                        _stmt_stack[-1].append(value_39)
                        _roots.operands[0].append(value_39)
                        return value_39
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l10155_fbc329bd45_2.get()
                _stmt_stack[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = 0.0
                if math.isnan(value_42):
                    value_42 = 0
                elif math.isinf(value_42):
                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                else:
                    value_42 = int(value_42)
                value_43 = int(value_42) & ((1 << 64) - 1)
                if value_43 < 0 or value_43 >= len(value_41.cells):
                    raise PortableFault(1, None)
                value_44 = value_41.cells[value_43].get()
                _stmt_stack[-1].append(value_44)
                value_45 = _storage._copy_722c8d56560652(value_44, False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_46)
                local_t2p_l10159_310c2e6c1c_47 = value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l10155_fbc329bd45_2.get()
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = 1.0
                if math.isnan(value_51):
                    value_51 = 0
                elif math.isinf(value_51):
                    value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                else:
                    value_51 = int(value_51)
                value_52 = int(value_51) & ((1 << 64) - 1)
                if value_52 < 0 or value_52 >= len(value_50.cells):
                    raise PortableFault(1, None)
                value_53 = value_50.cells[value_52].get()
                _stmt_stack[-1].append(value_53)
                value_54 = _storage._copy_722c8d56560652(value_53, False)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_55)
                local_t2p_l10160_f6e92db51a_56 = value_56
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l10155_fbc329bd45_2.get()
                _stmt_stack[-1].append(value_58)
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _stmt_stack[-1].append(value_59)
                value_60 = len(value_59.cells)
                value_61 = int(value_60) & ((1 << 64) - 1)
                value_62 = float(value_61)
                value_63 = value_62 < 3.0
                value_64 = value_63
                if not value_63:
                    value_65 = local_t2p_l10155_fbc329bd45_2.get()
                    _stmt_stack[-1].append(value_65)
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65.get()
                    _stmt_stack[-1].append(value_66)
                    value_67 = 2.0
                    if math.isnan(value_67):
                        value_67 = 0
                    elif math.isinf(value_67):
                        value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                    else:
                        value_67 = int(value_67)
                    value_68 = int(value_67) & ((1 << 64) - 1)
                    if value_68 < 0 or value_68 >= len(value_66.cells):
                        raise PortableFault(1, None)
                    value_69 = value_66.cells[value_68].get()
                    _stmt_stack[-1].append(value_69)
                    value_70 = _storage._read_tag_722c8d56560652(value_69, _roots.operands[-1])
                    value_71 = value_70 == 0
                    value_64 = value_71
                if value_64:
                    value_72 = "none"
                else:
                    value_73 = local_t2p_l10155_fbc329bd45_2.get()
                    _stmt_stack[-1].append(value_73)
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73.get()
                    _stmt_stack[-1].append(value_74)
                    value_75 = 2.0
                    if math.isnan(value_75):
                        value_75 = 0
                    elif math.isinf(value_75):
                        value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                    else:
                        value_75 = int(value_75)
                    value_76 = int(value_75) & ((1 << 64) - 1)
                    if value_76 < 0 or value_76 >= len(value_74.cells):
                        raise PortableFault(1, None)
                    value_77 = value_74.cells[value_76].get()
                    _stmt_stack[-1].append(value_77)
                    value_78 = _storage._copy_722c8d56560652(value_77, False)
                    _stmt_stack[-1].append(value_78)
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = local_t2p_l10157_abd91faf1f_14
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_79, value_81)
                    value_72 = value_82
                local_t2p_l10161_fa1559f8e7_82 = value_72
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l10153_58b790da22_0.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l10156_3cbe20525d_13
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l10157_abd91faf1f_14
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = fn_t2p_rt_browser_inputs_ts_checkSelection__060615d1eb(state, value_85, value_87, value_89)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_91 = local_t2p_l10153_58b790da22_0.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l10156_3cbe20525d_13
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l10159_310c2e6c1c_47
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l10160_f6e92db51a_56
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l10161_fa1559f8e7_82
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = fn_t2p_rt_browser_inputs_ts_range_2875____04b5149944(state, value_92, value_94, value_96, value_98, value_100)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_102)
                _roots.operands[0].append(value_102)
                return value_102
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_536dedac21 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_536dedac21(state, local_t2p_l10162_5d70ed9745_0, local_t2p_l10163_9a26c0548a_1, local_t2p_l10164_171e763dfb_2):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_536dedac21"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_536dedac21, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_536dedac21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_536dedac21 = True
    with state._heap.frame(state, (local_t2p_l10162_5d70ed9745_0, local_t2p_l10163_9a26c0548a_1, local_t2p_l10164_171e763dfb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10162_5d70ed9745_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10162_5d70ed9745_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l10163_9a26c0548a_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_inputs_ts_index_2487____e11c80101e(state, value_7, value_10)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8(state, value_5, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l10165_61fe3bae70_13 = value_13
                _roots.scopes[-1].append(local_t2p_l10165_61fe3bae70_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l10165_61fe3bae70_13
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                value_18 = not (value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l10162_5d70ed9745_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l10165_61fe3bae70_13
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(0.0)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(4294967295.0)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("none")
                        _stmt_stack[-1].append(value_25)
                        value_26 = fn_t2p_rt_browser_inputs_ts_range_2875____04b5149944(state, value_20, value_22, value_23, value_24, value_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l10162_5d70ed9745_0.get()
                        _stmt_stack[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = (value_28._fields[3].get() if value_28._addressed & (1 << 3) else value_28._fields[3])
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l10165_61fe3bae70_13
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_33 = value_29.invoke(value_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_8745af50fc(state, local_t2p_l10166_5508d5039c_0) -> bool:
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_8745af50fc"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l10166_5508d5039c_0, _leaf_result))

def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_975f00b83e(state, local_t2p_l10167_07831111ae_0) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_6_975f00b83e"
    with state._heap.frame(state, (local_t2p_l10167_07831111ae_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_03d178c846 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_03d178c846(state, local_t2p_l10168_668373531d_0, local_t2p_l10169_c208222c23_1, local_t2p_l10170_71db39effc_2, local_t2p_l10171_9b4ce2eb2c_3, local_t2p_l10172_1b776b58f9_4, local_t2p_l10173_ea172b3882_5, local_t2p_l10174_695f76111f_6):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_03d178c846"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_03d178c846, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_03d178c846:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_03d178c846 = True
    with state._heap.frame(state, (local_t2p_l10168_668373531d_0, local_t2p_l10169_c208222c23_1, local_t2p_l10170_71db39effc_2, local_t2p_l10171_9b4ce2eb2c_3, local_t2p_l10172_1b776b58f9_4, local_t2p_l10173_ea172b3882_5, local_t2p_l10174_695f76111f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10169_c208222c23_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10173_ea172b3882_5.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_inputs_ts_index_2487____e11c80101e(state, value_9, value_12)
                local_t2p_l10175_1f3c8fd6c7_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l10170_71db39effc_2.get()
                value_16 = value_15 == "type"
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l10169_c208222c23_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l10175_1f3c8fd6c7_13
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = fn_t2p_rt_browser_inputs_ts_kind_1361____24007e3cca(state, value_18, value_20)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l10170_71db39effc_2.get()
                value_25 = value_24 == "value"
                if value_25:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l10169_c208222c23_1.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l10175_1f3c8fd6c7_13
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8(state, value_27, value_29)
                            _stmt_stack[-1].append(value_30)
                            local_t2p_l10176_2a3800ef30_30 = value_30
                            _roots.scopes[-1].append(local_t2p_l10176_2a3800ef30_30)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l10176_2a3800ef30_30
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                            if value_34:
                                _stmt_stack.append([])
                                try:
                                    value_35 = _Cell("")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    _roots.operands[0].append(value_36)
                                    return value_36
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l10169_c208222c23_1.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l10176_2a3800ef30_30
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = fn_t2p_rt_browser_inputs_ts_inputText_2722__8e1fe37dcb(state, value_38, value_40)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_42)
                            _stmt_stack[-1].append(value_43)
                            _roots.operands[0].append(value_43)
                            return value_43
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l10170_71db39effc_2.get()
                value_45 = value_44 == "checked"
                if value_45:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l10169_c208222c23_1.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l10175_1f3c8fd6c7_13
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8(state, value_47, value_49)
                            _stmt_stack[-1].append(value_50)
                            local_t2p_l10177_e02f53e33b_50 = value_50
                            _roots.scopes[-1].append(local_t2p_l10177_e02f53e33b_50)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_52 = local_t2p_l10177_e02f53e33b_50
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = (value_53._fields[5].get() if value_53._addressed & (1 << 5) else value_53._fields[5])
                            if value_54:
                                value_56 = local_t2p_l10177_e02f53e33b_50
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = (value_57._fields[6].get() if value_57._addressed & (1 << 6) else value_57._fields[6])
                                value_55 = value_58
                            else:
                                value_59 = local_t2p_l10168_668373531d_0.get()
                                _stmt_stack[-1].append(value_59)
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = local_t2p_l10175_1f3c8fd6c7_13
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell("checked")
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_62, value_64, value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = value_66.tag
                                value_68 = value_67 != 1
                                value_55 = value_68
                            value_69 = _Cell(value_55)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_69)
                            _stmt_stack[-1].append(value_70)
                            _roots.operands[0].append(value_70)
                            return value_70
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l10172_1b776b58f9_4.get()
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l10168_668373531d_0.get()
                        _stmt_stack[-1].append(value_72)
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l10175_1f3c8fd6c7_13
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l10171_9b4ce2eb2c_3.get()
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_75, value_77, value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = value_80.tag
                        value_82 = value_81 != 1
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_83)
                        _stmt_stack[-1].append(value_84)
                        _roots.operands[0].append(value_84)
                        return value_84
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l10169_c208222c23_1.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l10175_1f3c8fd6c7_13
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l10171_9b4ce2eb2c_3.get()
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = fn_t2p_rt_browser_inputs_ts_attr_1187____c0a89cf455(state, value_86, value_88, value_90)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_92)
                _stmt_stack[-1].append(value_93)
                _roots.operands[0].append(value_93)
                return value_93
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_ffe4e5d184 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_ffe4e5d184(state, local_t2p_l10178_e724f2d659_0, local_t2p_l10179_5bd13156b2_1, local_t2p_l10180_4ce492e25c_2, local_t2p_l10181_acd71efc4c_3, local_t2p_l10182_656cee1f70_4, local_t2p_l10183_9814518a3f_5, local_t2p_l10184_ad4f86f66e_6):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_ffe4e5d184"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_ffe4e5d184, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3f5c78ce292, unit_bc6bfd611a40, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_ffe4e5d184:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_7_ffe4e5d184 = True
    with state._heap.frame(state, (local_t2p_l10178_e724f2d659_0, local_t2p_l10179_5bd13156b2_1, local_t2p_l10180_4ce492e25c_2, local_t2p_l10181_acd71efc4c_3, local_t2p_l10182_656cee1f70_4, local_t2p_l10183_9814518a3f_5, local_t2p_l10184_ad4f86f66e_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10179_5bd13156b2_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10183_9814518a3f_5.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_inputs_ts_index_2487____e11c80101e(state, value_9, value_12)
                local_t2p_l10185_8d8ce871a8_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l10184_ad4f86f66e_6.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = len(value_16.cells)
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                value_20 = value_19 == 0.0
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("t2p: direct input setter without argument needs its original conversion profile")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        raise _Return(value_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l10180_4ce492e25c_2.get()
                value_24 = value_23 == "checked"
                if value_24:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_25 = local_t2p_l10179_5bd13156b2_1.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l10185_8d8ce871a8_13
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8(state, value_26, value_28)
                            _stmt_stack[-1].append(value_29)
                            local_t2p_l10186_232a91dcc7_29 = value_29
                            _roots.scopes[-1].append(local_t2p_l10186_232a91dcc7_29)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_31 = None
                            try:
                                value_33 = local_t2p_l10186_232a91dcc7_29
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                value_32 = value_34
                            except PortableFault as value_35:
                                value_31 = value_35
                                value_32 = None
                            if value_31 is not None:
                                raise value_31
                            value_32._cell(5).value = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_36 = None
                            try:
                                value_38 = local_t2p_l10186_232a91dcc7_29
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_37 = value_39
                            except PortableFault as value_40:
                                value_36 = value_40
                                value_37 = None
                            value_41 = local_t2p_l10184_ad4f86f66e_6.get()
                            _stmt_stack[-1].append(value_41)
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_42 = value_41.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = 0.0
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
                            _stmt_stack[-1].append(value_45)
                            value_46 = _storage._copy_722c8d56560652(value_45, False)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47)
                            if value_36 is not None:
                                raise value_36
                            value_37._cell(6).value = value_48
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                            _stmt_stack[-1].append(value_49)
                            raise _Return(value_49)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l10182_656cee1f70_4.get()
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l10184_ad4f86f66e_6.get()
                        _stmt_stack[-1].append(value_51)
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = 0.0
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
                        _stmt_stack[-1].append(value_55)
                        value_56 = _storage._copy_722c8d56560652(value_55, False)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57)
                        if value_58:
                            _stmt_stack.append([])
                            try:
                                value_59 = local_t2p_l10178_e724f2d659_0.get()
                                _stmt_stack[-1].append(value_59)
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = local_t2p_l10185_8d8ce871a8_13
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = local_t2p_l10181_acd71efc4c_3.get()
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell("")
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_62, value_64, value_66, value_67)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_69 = local_t2p_l10178_e724f2d659_0.get()
                                _stmt_stack[-1].append(value_69)
                                if value_69 is None:
                                    raise PortableFault(1, None)
                                value_70 = value_69.get()
                                _stmt_stack[-1].append(value_70)
                                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = local_t2p_l10185_8d8ce871a8_13
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l10181_acd71efc4c_3.get()
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, value_72, value_74, value_76)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_78)
                        raise _Return(value_78)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l10180_4ce492e25c_2.get()
                value_80 = value_79 == "value"
                value_81 = value_80
                if value_80:
                    value_82 = local_t2p_l10184_ad4f86f66e_6.get()
                    _stmt_stack[-1].append(value_82)
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82.get()
                    _stmt_stack[-1].append(value_83)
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
                    value_86 = value_83.cells[value_85].get()
                    _stmt_stack[-1].append(value_86)
                    value_87 = _storage._read_tag_722c8d56560652(value_86, _roots.operands[-1])
                    value_88 = value_87 == 1
                    value_81 = value_88
                if value_81:
                    value_89 = ""
                else:
                    value_90 = local_t2p_l10184_ad4f86f66e_6.get()
                    _stmt_stack[-1].append(value_90)
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90.get()
                    _stmt_stack[-1].append(value_91)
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
                    value_94 = value_91.cells[value_93].get()
                    _stmt_stack[-1].append(value_94)
                    value_95 = _storage._copy_722c8d56560652(value_94, False)
                    _stmt_stack[-1].append(value_95)
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = local_t2p_l10180_4ce492e25c_2.get()
                    value_98 = "Failed to set the '" + value_97
                    value_99 = value_98 + "' property on 'HTMLInputElement': "
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_96, value_100)
                    value_89 = value_101
                local_t2p_l10187_744139c742_101 = value_89
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l10180_4ce492e25c_2.get()
                value_104 = value_103 == "value"
                if value_104:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_105 = local_t2p_l10179_5bd13156b2_1.get()
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l10185_8d8ce871a8_13
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8(state, value_106, value_108)
                            _stmt_stack[-1].append(value_109)
                            local_t2p_l10188_7b9ad4946a_109 = value_109
                            _roots.scopes[-1].append(local_t2p_l10188_7b9ad4946a_109)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_111 = local_t2p_l10188_7b9ad4946a_109
                            if value_111 is None:
                                raise PortableFault(1, None)
                            value_112 = value_111.get()
                            _stmt_stack[-1].append(value_112)
                            value_113 = (value_112._fields[1].get() if value_112._addressed & (1 << 1) else value_112._fields[1])
                            if value_113:
                                _stmt_stack.append([])
                                try:
                                    value_114 = local_t2p_l10187_744139c742_101
                                    value_115 = value_114 != ""
                                    if value_115:
                                        def value_116():
                                            nonlocal local_t2p_l10185_8d8ce871a8_13, local_t2p_l10187_744139c742_101
                                            with _roots.heap.statement_context:
                                                value_117 = local_t2p_l10178_e724f2d659_0.get()
                                                _stmt_stack[-1].append(value_117)
                                                value_118 = _Cell(value_117)
                                                _stmt_stack[-1].append(value_118)
                                                value_119 = _Cell("InvalidStateError")
                                                _stmt_stack[-1].append(value_119)
                                                value_120 = _Cell("Failed to set the 'value' property on 'HTMLInputElement': This input element accepts a filename, which may only be programmatically set to the empty string.")
                                                _stmt_stack[-1].append(value_120)
                                                value_121 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_118, value_119, value_120)
                                                _stmt_stack[-1].append(value_121)
                                                raise _Thrown("_exception_722c8d56560652", value_121, True)
                                        value_116()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_122)
                                    raise _Return(value_122)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_123 = local_t2p_l10179_5bd13156b2_1.get()
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = local_t2p_l10188_7b9ad4946a_109
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = local_t2p_l10187_744139c742_101
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(False)
                            _stmt_stack[-1].append(value_129)
                            value_130 = fn_t2p_rt_browser_inputs_ts_replaceText_346_9a69bcae56(state, value_124, value_126, value_128, value_129)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_131 = local_t2p_l10178_e724f2d659_0.get()
                        _stmt_stack[-1].append(value_131)
                        if value_131 is None:
                            raise PortableFault(1, None)
                        value_132 = value_131.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = (value_132._fields[0].get() if value_132._addressed & (1 << 0) else value_132._fields[0])
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = local_t2p_l10185_8d8ce871a8_13
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = local_t2p_l10181_acd71efc4c_3.get()
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = local_t2p_l10187_744139c742_101
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_134, value_136, value_138, value_140)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_142 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_142)
                raise _Return(value_142)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_8_d4403cbe07 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_8_d4403cbe07(state, local_t2p_l10189_ce96763410_0, local_t2p_l10190_ea0db78a92_1) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_8_d4403cbe07"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_8_d4403cbe07, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_8_d4403cbe07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_8_d4403cbe07 = True
    with state._heap.frame(state, (local_t2p_l10189_ce96763410_0, local_t2p_l10190_ea0db78a92_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l10191_2c59714774_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l10191_2c59714774_2
                            value_5 = local_t2p_l10189_ce96763410_0.get()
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
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l10190_ea0db78a92_1.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                                value_16 = value_15 == 7
                                value_17 = value_16
                                if value_16:
                                    value_18 = local_t2p_l10189_ce96763410_0.get()
                                    _stmt_stack[-1].append(value_18)
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                                    _stmt_stack[-1].append(value_20)
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = local_t2p_l10191_2c59714774_2
                                    value_23 = value_22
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
                                    _stmt_stack[-1].append(value_25)
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _storage._copy_722c8d56560652(value_27, False)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = local_t2p_l10190_ea0db78a92_1.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_29, value_32)
                                    value_17 = value_33
                                if value_17:
                                    try:
                                        return None
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_34 = local_t2p_l10191_2c59714774_2
                                value_35 = value_34 + 1.0
                                local_t2p_l10191_2c59714774_2 = value_35
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_36)
                _stmt_stack[-1].append(value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_06a0a1b84c = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_06a0a1b84c(state, local_t2p_l10192_09b21d4611_0, local_t2p_l10193_9041ba5276_1, local_t2p_l10194_c2e2c34e70_2, local_t2p_l10195_8a834ea0a1_3):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_06a0a1b84c"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_06a0a1b84c, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_06a0a1b84c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_06a0a1b84c = True
    with state._heap.frame(state, (local_t2p_l10192_09b21d4611_0, local_t2p_l10193_9041ba5276_1, local_t2p_l10194_c2e2c34e70_2, local_t2p_l10195_8a834ea0a1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10192_09b21d4611_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10192_09b21d4611_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10194_c2e2c34e70_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_inputs_ts_index_2487____e11c80101e(state, value_8, value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8(state, value_6, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l10196_8a5f131e9c_14 = value_14
                _roots.scopes[-1].append(local_t2p_l10196_8a5f131e9c_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l10196_8a5f131e9c_14
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                value_19 = not (value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l10196_8a5f131e9c_14
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._read_tag_722c8d56560652(value_23, _roots.operands[-1])
                value_25 = value_24 == 0
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = None
                        try:
                            value_28 = local_t2p_l10196_8a5f131e9c_14
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            _stmt_stack[-1].append(value_29)
                            value_27 = value_29
                        except PortableFault as value_30:
                            value_26 = value_30
                            value_27 = None
                        value_31 = local_t2p_l10193_9041ba5276_1.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_37)
                        _stmt_stack[-1].append(value_38)
                        if value_26 is not None:
                            raise value_26
                        value_27._cell(2).value = _storage._store_722c8d56560652(value_27._cell(2).value, value_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l10196_8a5f131e9c_14
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                        _stmt_stack[-1].append(value_41)
                        value_42 = _storage._read_tag_722c8d56560652(value_41, _roots.operands[-1])
                        value_43 = value_42 == 7
                        if value_43:
                            try:
                                value_44 = None
                                try:
                                    value_46 = local_t2p_l10196_8a5f131e9c_14
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                                    if value_48.tag != 7:
                                        raise PortableFault(1, None)
                                    value_49 = value_48._read(0)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    value_45 = value_50
                                except PortableFault as value_51:
                                    value_44 = value_51
                                    value_45 = None
                                if value_44 is not None:
                                    raise value_44
                                value_45._cell(10).value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_52 = local_t2p_l10196_8a5f131e9c_14
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                value_55 = _storage._copy_722c8d56560652(value_54, False)
                _roots.operands[0].append(value_55)
                return value_55
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_8d293502b2 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_8d293502b2(state, local_t2p_l10197_3150bb9929_0, local_t2p_l10198_e1fea643af_1, local_t2p_l10199_9e08536ece_2):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_8d293502b2"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_8d293502b2, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_8d293502b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_8d293502b2 = True
    with state._heap.frame(state, (local_t2p_l10197_3150bb9929_0, local_t2p_l10198_e1fea643af_1, local_t2p_l10199_9e08536ece_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10197_3150bb9929_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l10198_e1fea643af_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke(value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_c1a9495c0f = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_c1a9495c0f(state, local_t2p_l10200_a32f5e96d4_0, local_t2p_l10201_754fb86ca3_1, local_t2p_l10202_ec54185539_2):
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_c1a9495c0f"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_c1a9495c0f, unit_4d89f1d7a209, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_c1a9495c0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_9_c1a9495c0f = True
    with state._heap.frame(state, (local_t2p_l10200_a32f5e96d4_0, local_t2p_l10201_754fb86ca3_1, local_t2p_l10202_ec54185539_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10200_a32f5e96d4_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l10201_754fb86ca3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke(value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10202_ec54185539_2.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_12 == 0.0
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("Failed to execute 'item' on 'FileList': 1 argument required, but only 0 present.")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        _roots.operands[0].append(value_15)
                        return value_15
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l10202_ec54185539_2.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = 0.0
                if math.isnan(value_18):
                    value_18 = 0
                elif math.isinf(value_18):
                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                else:
                    value_18 = int(value_18)
                value_19 = int(value_18) & ((1 << 64) - 1)
                if value_19 < 0 or value_19 >= len(value_17.cells):
                    raise PortableFault(1, None)
                value_20 = value_17.cells[value_19].get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_1_f2b0f923d7 = False
def fn_t2p_rt_browser_inputs_ts_t2p_static_fn_1_f2b0f923d7(state, local_t2p_l10203_5f97ab85f9_0, local_t2p_l10204_2fa018f4bd_1, local_t2p_l10205_1fe7716ffd_2, local_t2p_l10206_9ec5e7b8c4_3, local_t2p_l10207_ce2d24a980_4) -> None:
    "Generated function: fn_t2p_rt_browser_inputs_ts_t2p_static_fn_1_f2b0f923d7"
    global _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_1_f2b0f923d7, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_1_f2b0f923d7:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_inputs_ts_t2p_static_fn_1_f2b0f923d7 = True
    with state._heap.frame(state, (local_t2p_l10203_5f97ab85f9_0, local_t2p_l10204_2fa018f4bd_1, local_t2p_l10205_1fe7716ffd_2, local_t2p_l10206_9ec5e7b8c4_3, local_t2p_l10207_ce2d24a980_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l10205_1fe7716ffd_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10206_9ec5e7b8c4_3.get()
                value_8 = local_t2p_l10207_ce2d24a980_4.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_9 = value_6.invoke(value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l10207_ce2d24a980_4.get()
                value_11 = value_10 != "type"
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l10207_ce2d24a980_4.get()
                    value_14 = value_13 != "value"
                    value_12 = value_14
                value_15 = value_12
                if not value_12:
                    value_16 = local_t2p_l10203_5f97ab85f9_0.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = local_t2p_l10206_9ec5e7b8c4_3.get()
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_19, value_21)
                    _stmt_stack[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                    value_25 = value_24 != "input"
                    value_15 = value_25
                if value_15:
                    try:
                        return None
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_26 = local_t2p_l10207_ce2d24a980_4.get()
                value_27 = value_26 == "value"
                if value_27:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l10208_6b22410eb8_27 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_29 = local_t2p_l10208_6b22410eb8_27
                                    value_30 = local_t2p_l10204_2fa018f4bd_1.get()
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    value_34 = len(value_33.cells)
                                    value_35 = int(value_34) & ((1 << 64) - 1)
                                    value_36 = float(value_35)
                                    value_37 = value_29 < value_36
                                    value_38 = value_37
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_38:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_39 = local_t2p_l10204_2fa018f4bd_1.get()
                                            if value_39 is None:
                                                raise PortableFault(1, None)
                                            value_40 = value_39.get()
                                            value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                                            if value_41 is None:
                                                raise PortableFault(1, None)
                                            value_42 = value_41.get()
                                            value_43 = local_t2p_l10208_6b22410eb8_27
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
                                            value_46 = value_42.cells[value_45].get()
                                            local_t2p_l10209_e4c8fc49cb_46 = _roots.bind(_Cell(value_46))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_48 = local_t2p_l10209_e4c8fc49cb_46.get()
                                            _stmt_stack[-1].append(value_48)
                                            if value_48 is None:
                                                raise PortableFault(1, None)
                                            value_49 = value_48.get()
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                                            value_51 = local_t2p_l10206_9ec5e7b8c4_3.get()
                                            value_52 = value_50 == value_51
                                            value_53 = value_52
                                            if value_52:
                                                value_54 = local_t2p_l10209_e4c8fc49cb_46.get()
                                                _stmt_stack[-1].append(value_54)
                                                if value_54 is None:
                                                    raise PortableFault(1, None)
                                                value_55 = value_54.get()
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                                value_57 = not (value_56)
                                                value_53 = value_57
                                            value_58 = value_53
                                            if value_53:
                                                value_59 = local_t2p_l10209_e4c8fc49cb_46.get()
                                                _stmt_stack[-1].append(value_59)
                                                if value_59 is None:
                                                    raise PortableFault(1, None)
                                                value_60 = value_59.get()
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = (value_60._fields[3].get() if value_60._addressed & (1 << 3) else value_60._fields[3])
                                                value_62 = not (value_61)
                                                value_58 = value_62
                                            if value_58:
                                                def value_63():
                                                    nonlocal local_t2p_l10208_6b22410eb8_27
                                                    with _roots.heap.statement_context:
                                                        value_64 = local_t2p_l10204_2fa018f4bd_1.get()
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = local_t2p_l10209_e4c8fc49cb_46.get()
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _Cell(value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = local_t2p_l10209_e4c8fc49cb_46.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        if value_68 is None:
                                                            raise PortableFault(1, None)
                                                        value_69 = value_68.get()
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = (value_69._fields[7].get() if value_69._addressed & (1 << 7) else value_69._fields[7])
                                                        value_71 = _Cell(value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = local_t2p_l10209_e4c8fc49cb_46.get()
                                                        _stmt_stack[-1].append(value_72)
                                                        if value_72 is None:
                                                            raise PortableFault(1, None)
                                                        value_73 = value_72.get()
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = (value_73._fields[8].get() if value_73._addressed & (1 << 8) else value_73._fields[8])
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = local_t2p_l10209_e4c8fc49cb_46.get()
                                                        _stmt_stack[-1].append(value_76)
                                                        if value_76 is None:
                                                            raise PortableFault(1, None)
                                                        value_77 = value_76.get()
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = (value_77._fields[9].get() if value_77._addressed & (1 << 9) else value_77._fields[9])
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = fn_t2p_rt_browser_inputs_ts_range_2875____04b5149944(state, value_65, value_67, value_71, value_75, value_79)
                                                value_63()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_81 = local_t2p_l10208_6b22410eb8_27
                                        value_82 = value_81 + 1.0
                                        local_t2p_l10208_6b22410eb8_27 = value_82
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                    try:
                        return None
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_83 = local_t2p_l10204_2fa018f4bd_1.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l10206_9ec5e7b8c4_3.get()
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = fn_t2p_rt_browser_inputs_ts_state_1865____d3632d80a8(state, value_84, value_86)
                _stmt_stack[-1].append(value_87)
                local_t2p_l10210_913fd72ae6_87 = value_87
                _roots.scopes[-1].append(local_t2p_l10210_913fd72ae6_87)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l10204_2fa018f4bd_1.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l10206_9ec5e7b8c4_3.get()
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = fn_t2p_rt_browser_inputs_ts_kind_1361____24007e3cca(state, value_90, value_92)
                value_94 = value_93 == "file"
                local_t2p_l10211_3991b5e6ab_94 = value_94
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_96 = local_t2p_l10210_913fd72ae6_87
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96.get()
                _stmt_stack[-1].append(value_97)
                value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
                value_99 = local_t2p_l10211_3991b5e6ab_94
                value_100 = value_98 != value_99
                if value_100:
                    try:
                        value_101 = None
                        try:
                            value_103 = local_t2p_l10210_913fd72ae6_87
                            if value_103 is None:
                                raise PortableFault(1, None)
                            value_104 = value_103.get()
                            value_102 = value_104
                        except PortableFault as value_105:
                            value_101 = value_105
                            value_102 = None
                        if value_101 is not None:
                            raise value_101
                        value_102._cell(3).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_106 = None
                        try:
                            value_108 = local_t2p_l10210_913fd72ae6_87
                            if value_108 is None:
                                raise PortableFault(1, None)
                            value_109 = value_108.get()
                            value_107 = value_109
                        except PortableFault as value_110:
                            value_106 = value_110
                            value_107 = None
                        if value_106 is not None:
                            raise value_106
                        value_107._cell(4).value = ""
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_111 = None
                        try:
                            value_113 = local_t2p_l10210_913fd72ae6_87
                            if value_113 is None:
                                raise PortableFault(1, None)
                            value_114 = value_113.get()
                            value_112 = value_114
                        except PortableFault as value_115:
                            value_111 = value_115
                            value_112 = None
                        value_116 = local_t2p_l10211_3991b5e6ab_94
                        if value_111 is not None:
                            raise value_111
                        value_112._cell(1).value = value_116
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_117 = None
                        try:
                            value_119 = local_t2p_l10210_913fd72ae6_87
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119.get()
                            value_118 = value_120
                        except PortableFault as value_121:
                            value_117 = value_121
                            value_118 = None
                        if value_117 is not None:
                            raise value_117
                        value_118._cell(7).value = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_122 = None
                        try:
                            value_124 = local_t2p_l10210_913fd72ae6_87
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124.get()
                            value_123 = value_125
                        except PortableFault as value_126:
                            value_122 = value_126
                            value_123 = None
                        if value_122 is not None:
                            raise value_122
                        value_123._cell(8).value = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_127 = None
                        try:
                            value_129 = local_t2p_l10210_913fd72ae6_87
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129.get()
                            value_128 = value_130
                        except PortableFault as value_131:
                            value_127 = value_131
                            value_128 = None
                        if value_127 is not None:
                            raise value_127
                        value_128._cell(9).value = "none"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
