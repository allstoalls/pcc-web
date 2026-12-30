# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_css_animation_values_ts_CssAnimat_de6fc25680(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363337333733356636313665363936643631373436393666366535663736363136633735363537333566373437335f7334333733373334313665363936643631373436393666366535333730363536333566333433333331"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_duration_caa79af4db(self):
        return self._cell(1)

    @property
    def _slot_delay_6e16db1022(self):
        return self._cell(2)

    @property
    def _slot_iterations_2a09eb92d4(self):
        return self._cell(3)

    @property
    def _slot_direction_93c4abe27c(self):
        return self._cell(4)

    @property
    def _slot_fill_dcd32479a7(self):
        return self._cell(5)

    @property
    def _slot_easing_5d22b78816(self):
        return self._cell(6)

    @property
    def _slot_paused_a7a9dc5bcf(self):
        return self._cell(7)

class Type_t2p_rt_css_animation_values_ts_CssAnimat_e473d7ca90(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363337333733356636313665363936643631373436393666366535663736363136633735363537333566373437335f733433373337333431366536393664363137343639366636653536363136633735363537333566333533383334"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_valid_ec654fac95(self):
        return self._cell(0)

    @property
    def _slot_wide_0abaa40b10(self):
        return self._cell(1)

    @property
    def _slot_values_89445ea08b(self):
        return self._cell(2)

class Type_t2p_rt_css_animation_values_ts_Group_667_acc69dcdea(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363337333733356636313665363936643631373436393666366535663736363136633735363537333566373437335f73343737323666373537303566333633363337"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_tokens_c51e455b41(self):
        return self._cell(0)

def fn_t2p_rt_css_animation_values_ts_cssAnimat_0bfe9de917(state):
    "Generated function: fn_t2p_rt_css_animation_values_ts_cssAnimat_0bfe9de917"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = Type_t2p_rt_css_animation_values_ts_CssAnimat_de6fc25680("", 0.0, 0.0, 1.0, "normal", "none", "ease", False)
                        local_t2p_l6748_0351210bed_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l6748_0351210bed_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
                return value_4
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

_linked_fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049 = False
def fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049(state, local_t2p_l6749_b253dce07e_0) -> str:
    "Generated function: fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049"
    global _linked_fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049 = True
    with state._heap.frame(state, (local_t2p_l6749_b253dce07e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l6749_b253dce07e_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l6750_6bb96d2c2e_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l6750_6bb96d2c2e_5)
                    value_8 = value_7
                local_t2p_l6751_1a5c157016_8 = value_8
                _roots.scopes[-1].append(local_t2p_l6751_1a5c157016_8)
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
                    local_t2p_l6752_1051302985_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l6752_1051302985_9
                            value_12 = local_t2p_l6751_1a5c157016_8
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_11 < value_16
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
                                value_19 = local_t2p_l6751_1a5c157016_8
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l6752_1051302985_9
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
                                value_24 = value_20.cells[value_23].get()
                                value_25 = value_24 == 92.0
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = _Cell("t2p: escaped CSS animation names require native identifier decoding")
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_26)
                                        _stmt_stack[-1].append(value_27)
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
                                value_28 = local_t2p_l6752_1051302985_9
                                value_29 = value_28 + 1.0
                                local_t2p_l6752_1051302985_9 = value_29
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
                value_30 = local_t2p_l6749_b253dce07e_0.get()
                return value_30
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

_linked_fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a = False
def fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a(state, local_t2p_l6753_6f8e0d3010_0, local_t2p_l6754_af8fa73282_1) -> float:
    "Generated function: fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a"
    global _linked_fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a, unit_0e067794d24b, unit_978244ecfe9e, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a = True
    with state._heap.frame(state, (local_t2p_l6753_6f8e0d3010_0, local_t2p_l6754_af8fa73282_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6753_6f8e0d3010_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6754_af8fa73282_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("value")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_4, value_6, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_11)
                local_t2p_l6755_87a33d382b_12 = value_12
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
                value_14 = local_t2p_l6755_87a33d382b_12
                value_15 = local_t2p_l6755_87a33d382b_12
                value_16 = value_14 != value_15
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l6755_87a33d382b_12
                    if 0.0 == 0.0:
                        value_19 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_19 = 1.0 / 0.0
                    value_20 = value_18 == value_19
                    value_17 = value_20
                value_21 = value_17
                if not value_17:
                    value_22 = local_t2p_l6755_87a33d382b_12
                    value_23 = -(1.0)
                    if 0.0 == 0.0:
                        value_24 = float('nan') if value_23 == 0.0 or math.isnan(value_23) else math.copysign(float('inf'), value_23 * math.copysign(1.0, 0.0))
                    else:
                        value_24 = value_23 / 0.0
                    value_25 = value_22 == value_24
                    value_21 = value_25
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("t2p: non-finite CSS numeric values need their native range profile")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_26)
                        _stmt_stack[-1].append(value_27)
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
                value_28 = local_t2p_l6755_87a33d382b_12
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

_linked_fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78 = False
def fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78(state, local_t2p_l6756_399261f4da_0, local_t2p_l6757_16540a0489_1) -> float:
    "Generated function: fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78"
    global _linked_fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78, unit_0e067794d24b, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78 = True
    with state._heap.frame(state, (local_t2p_l6756_399261f4da_0, local_t2p_l6757_16540a0489_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6756_399261f4da_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6757_16540a0489_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("unit")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_4, value_6, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_9)
                local_t2p_l6758_40b1ca6a92_10 = value_10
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
                value_12 = local_t2p_l6758_40b1ca6a92_10
                value_13 = value_12 != "s"
                value_14 = value_13
                if value_13:
                    value_15 = local_t2p_l6758_40b1ca6a92_10
                    value_16 = value_15 != "ms"
                    value_14 = value_16
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: CSS animation time needs its original unit")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_17)
                        _stmt_stack[-1].append(value_18)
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
                value_19 = local_t2p_l6756_399261f4da_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6757_16540a0489_1.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a(state, value_20, value_22)
                value_24 = local_t2p_l6758_40b1ca6a92_10
                value_25 = value_24 == "s"
                if value_25:
                    value_26 = 1000.0
                else:
                    value_26 = 1.0
                value_27 = value_23 * value_26
                return value_27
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

def fn_t2p_rt_css_animation_values_ts_direction_c0c4a8f644(state, local_t2p_l6759_350185bcb7_0) -> bool:
    "Generated function: fn_t2p_rt_css_animation_values_ts_direction_c0c4a8f644"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l6759_350185bcb7_0.get()
            value_3 = value_2 == "normal"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l6759_350185bcb7_0.get()
                value_6 = value_5 == "reverse"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l6759_350185bcb7_0.get()
                value_9 = value_8 == "alternate"
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l6759_350185bcb7_0.get()
                value_12 = value_11 == "alternate-reverse"
                value_10 = value_12
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l6759_350185bcb7_0, _leaf_result))

def fn_t2p_rt_css_animation_values_ts_fill_1715_e0580cbd30(state, local_t2p_l6760_c6cb547553_0) -> bool:
    "Generated function: fn_t2p_rt_css_animation_values_ts_fill_1715_e0580cbd30"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l6760_c6cb547553_0.get()
            value_3 = value_2 == "none"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l6760_c6cb547553_0.get()
                value_6 = value_5 == "forwards"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l6760_c6cb547553_0.get()
                value_9 = value_8 == "backwards"
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l6760_c6cb547553_0.get()
                value_12 = value_11 == "both"
                value_10 = value_12
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l6760_c6cb547553_0, _leaf_result))

def fn_t2p_rt_css_animation_values_ts_easing_18_ec876df60c(state, local_t2p_l6761_541eeaee07_0) -> bool:
    "Generated function: fn_t2p_rt_css_animation_values_ts_easing_18_ec876df60c"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l6761_541eeaee07_0.get()
            value_3 = value_2 == "linear"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l6761_541eeaee07_0.get()
                value_6 = value_5 == "ease"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l6761_541eeaee07_0.get()
                value_9 = value_8 == "ease-in"
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l6761_541eeaee07_0.get()
                value_12 = value_11 == "ease-out"
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l6761_541eeaee07_0.get()
                value_15 = value_14 == "ease-in-out"
                value_13 = value_15
            value_16 = value_13
            if not value_13:
                value_17 = local_t2p_l6761_541eeaee07_0.get()
                value_18 = value_17 == "step-start"
                value_16 = value_18
            value_19 = value_16
            if not value_16:
                value_20 = local_t2p_l6761_541eeaee07_0.get()
                value_21 = value_20 == "step-end"
                value_19 = value_21
            _leaf_result = value_19
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l6761_541eeaee07_0, _leaf_result))

def fn_t2p_rt_css_animation_values_ts_reserved__ce5cb62ae5(state, local_t2p_l6762_8059187218_0) -> bool:
    "Generated function: fn_t2p_rt_css_animation_values_ts_reserved__ce5cb62ae5"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l6762_8059187218_0.get()
            value_3 = value_2 == "initial"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l6762_8059187218_0.get()
                value_6 = value_5 == "inherit"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l6762_8059187218_0.get()
                value_9 = value_8 == "unset"
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l6762_8059187218_0.get()
                value_12 = value_11 == "revert"
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l6762_8059187218_0.get()
                value_15 = value_14 == "revert-layer"
                value_13 = value_15
            value_16 = value_13
            if not value_13:
                value_17 = local_t2p_l6762_8059187218_0.get()
                value_18 = value_17 == "default"
                value_16 = value_18
            _leaf_result = value_16
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l6762_8059187218_0, _leaf_result))

_linked_fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60 = False
def fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60(state, local_t2p_l6763_dcf42ce335_0, local_t2p_l6764_3a1f07900f_1):
    "Generated function: fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60"
    global _linked_fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60, unit_0e067794d24b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60 = True
    with state._heap.frame(state, (local_t2p_l6763_dcf42ce335_0, local_t2p_l6764_3a1f07900f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6763_dcf42ce335_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6764_3a1f07900f_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("value")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_4, value_6, value_7)
                local_t2p_l6765_aaa1a3e27d_8 = value_8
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
                value_10 = local_t2p_l6763_dcf42ce335_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6765_aaa1a3e27d_8
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("type")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_11, value_13, value_14)
                value_16 = value_15 != "Value"
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: CSS animation value needs original parsed syntax")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_17)
                        _stmt_stack[-1].append(value_18)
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
                value_19 = local_t2p_l6763_dcf42ce335_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6763_dcf42ce335_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l6765_aaa1a3e27d_8
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("children")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_22, value_24, value_25)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_20, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l6766_d26d83382d_28 = value_28
                _roots.scopes[-1].append(local_t2p_l6766_d26d83382d_28)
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
                        value_30 = _Vector([], 0)
                        local_t2p_l6767_a7a73ef31f_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l6767_a7a73ef31f_30)
                    value_33 = value_32
                local_t2p_l6768_5df949002c_33 = value_33
                _roots.scopes[-1].append(local_t2p_l6768_5df949002c_33)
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
                        with _roots.heap.scope_context:
                            try:
                                value_35 = _Vector([], 0)
                                local_t2p_l6769_604e24fbb3_35 = _roots.bind(_Cell(value_35))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = _roots.keep(local_t2p_l6769_604e24fbb3_35)
                            value_38 = value_37
                        value_39 = _roots.keep(Type_t2p_rt_css_animation_values_ts_Group_667_acc69dcdea(value_38))
                        local_t2p_l6770_7d66fa8583_39 = _roots.bind(_Cell(value_39))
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
                    value_41 = _roots.keep(local_t2p_l6770_7d66fa8583_39)
                    value_42 = value_41
                local_t2p_l6771_e94a55f86d_42 = _roots.bind(_Cell(value_42))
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
                try:
                    local_t2p_l6772_306abe0742_43 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_45 = local_t2p_l6772_306abe0742_43
                            value_46 = local_t2p_l6766_d26d83382d_28
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46.get()
                            value_48 = len(value_47.cells)
                            value_49 = int(value_48) & ((1 << 64) - 1)
                            value_50 = float(value_49)
                            value_51 = value_45 < value_50
                            value_52 = value_51
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_52:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_53 = local_t2p_l6763_dcf42ce335_0.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l6766_d26d83382d_28
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l6772_306abe0742_43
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
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell("type")
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_54, value_61, value_62)
                                value_64 = value_63 == "Operator"
                                value_65 = value_64
                                if value_64:
                                    value_66 = local_t2p_l6763_dcf42ce335_0.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = local_t2p_l6766_d26d83382d_28
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l6772_306abe0742_43
                                    value_71 = value_70
                                    if math.isnan(value_71):
                                        value_71 = 0
                                    elif math.isinf(value_71):
                                        value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                    else:
                                        value_71 = int(value_71)
                                    value_72 = int(value_71) & ((1 << 64) - 1)
                                    if value_72 < 0 or value_72 >= len(value_69.cells):
                                        raise PortableFault(1, None)
                                    value_73 = value_69.cells[value_72].get()
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell("value")
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_67, value_74, value_75)
                                    value_77 = value_76 == ","
                                    value_65 = value_77
                                if value_65:
                                    _stmt_stack.append([])
                                    try:
                                        value_78 = local_t2p_l6768_5df949002c_33
                                        if value_78 is None:
                                            raise PortableFault(1, None)
                                        value_79 = value_78.get()
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = local_t2p_l6771_e94a55f86d_42.get()
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = value_79.capacity
                                        try:
                                            value_79.cells.append(_Cell(value_80))
                                            value_82 = len(value_79.cells)
                                            value_79.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                                            if value_79.capacity != value_81:
                                                value_79.owner = object()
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
                                    with _roots.heap.statement_context:
                                        def value_83():
                                            nonlocal local_t2p_l6765_aaa1a3e27d_8, local_t2p_l6772_306abe0742_43
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_84 = _Vector([], 0)
                                                            local_t2p_l6773_ccdbe55ef7_84 = _roots.bind(_Cell(value_84))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_86 = _roots.keep(local_t2p_l6773_ccdbe55ef7_84)
                                                        value_87 = value_86
                                                    value_88 = _roots.keep(Type_t2p_rt_css_animation_values_ts_Group_667_acc69dcdea(value_87))
                                                    local_t2p_l6774_7ebf8592ae_88 = _roots.bind(_Cell(value_88))
                                                value_90 = _roots.keep(local_t2p_l6774_7ebf8592ae_88)
                                                value_91 = value_90
                                            return value_91
                                        value_92 = _roots.keep(value_83())
                                        local_t2p_l6771_e94a55f86d_42.value = value_92
                                else:
                                    _stmt_stack.append([])
                                    try:
                                        value_93 = local_t2p_l6771_e94a55f86d_42.get()
                                        _stmt_stack[-1].append(value_93)
                                        if value_93 is None:
                                            raise PortableFault(1, None)
                                        value_94 = value_93.get()
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = (value_94._fields[0].get() if value_94._addressed & (1 << 0) else value_94._fields[0])
                                        _stmt_stack[-1].append(value_95)
                                        if value_95 is None:
                                            raise PortableFault(1, None)
                                        value_96 = value_95.get()
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = local_t2p_l6766_d26d83382d_28
                                        if value_97 is None:
                                            raise PortableFault(1, None)
                                        value_98 = value_97.get()
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = local_t2p_l6772_306abe0742_43
                                        value_100 = value_99
                                        if math.isnan(value_100):
                                            value_100 = 0
                                        elif math.isinf(value_100):
                                            value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                                        else:
                                            value_100 = int(value_100)
                                        value_101 = int(value_100) & ((1 << 64) - 1)
                                        if value_101 < 0 or value_101 >= len(value_98.cells):
                                            raise PortableFault(1, None)
                                        value_102 = value_98.cells[value_101].get()
                                        value_103 = value_96.capacity
                                        try:
                                            value_96.cells.append(_Cell(value_102))
                                            value_104 = len(value_96.cells)
                                            value_96.capacity = value_103 if value_104 <= value_103 else max(value_104, max(1, value_103 * 2))
                                            if value_96.capacity != value_103:
                                                value_96.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_105 = local_t2p_l6772_306abe0742_43
                                value_106 = value_105 + 1.0
                                local_t2p_l6772_306abe0742_43 = value_106
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_107 = local_t2p_l6768_5df949002c_33
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107.get()
                _stmt_stack[-1].append(value_108)
                value_109 = local_t2p_l6771_e94a55f86d_42.get()
                _stmt_stack[-1].append(value_109)
                value_110 = value_108.capacity
                try:
                    value_108.cells.append(_Cell(value_109))
                    value_111 = len(value_108.cells)
                    value_108.capacity = value_110 if value_111 <= value_110 else max(value_111, max(1, value_110 * 2))
                    if value_108.capacity != value_110:
                        value_108.owner = object()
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
                value_112 = local_t2p_l6768_5df949002c_33
                _roots.operands[0].append(value_112)
                return value_112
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

_linked_fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6 = False
def fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6(state, local_t2p_l6775_eb6e064cd6_0, local_t2p_l6776_2b77fe933d_1):
    "Generated function: fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6"
    global _linked_fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6, unit_0e067794d24b, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6 = True
    with state._heap.frame(state, (local_t2p_l6775_eb6e064cd6_0, local_t2p_l6776_2b77fe933d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6775_eb6e064cd6_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6776_2b77fe933d_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("property")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_4, value_6, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_9)
                local_t2p_l6777_3badb8e59a_10 = value_10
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
                value_12 = local_t2p_l6775_eb6e064cd6_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6776_2b77fe933d_1.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_css_animation_values_ts_groups_21_107abe9b60(state, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l6778_25e1d81948_16 = value_16
                _roots.scopes[-1].append(local_t2p_l6778_25e1d81948_16)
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
                        with _roots.heap.scope_context:
                            try:
                                value_18 = _Vector([], 0)
                                local_t2p_l6779_9fb235af55_18 = _roots.bind(_Cell(value_18))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = _roots.keep(local_t2p_l6779_9fb235af55_18)
                            value_21 = value_20
                        value_22 = _roots.keep(Type_t2p_rt_css_animation_values_ts_CssAnimat_e473d7ca90(True, "", value_21))
                        local_t2p_l6780_64ce5467a3_22 = _roots.bind(_Cell(value_22))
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
                    value_24 = _roots.keep(local_t2p_l6780_64ce5467a3_22)
                    value_25 = value_24
                local_t2p_l6781_354a4ac9a3_25 = _roots.bind(_Cell(value_25))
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
                value_27 = local_t2p_l6778_25e1d81948_16
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = len(value_28.cells)
                value_30 = int(value_29) & ((1 << 64) - 1)
                value_31 = float(value_30)
                value_32 = value_31 == 1.0
                value_33 = value_32
                if value_32:
                    value_34 = local_t2p_l6778_25e1d81948_16
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = 0.0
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
                    _stmt_stack[-1].append(value_38)
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                    _stmt_stack[-1].append(value_40)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = len(value_41.cells)
                    value_43 = int(value_42) & ((1 << 64) - 1)
                    value_44 = float(value_43)
                    value_45 = value_44 == 1.0
                    value_33 = value_45
                value_46 = value_33
                if value_33:
                    value_47 = local_t2p_l6775_eb6e064cd6_0.get()
                    _stmt_stack[-1].append(value_47)
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l6778_25e1d81948_16
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49.get()
                    _stmt_stack[-1].append(value_50)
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
                    value_53 = value_50.cells[value_52].get()
                    _stmt_stack[-1].append(value_53)
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53.get()
                    _stmt_stack[-1].append(value_54)
                    value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                    _stmt_stack[-1].append(value_55)
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    _stmt_stack[-1].append(value_56)
                    value_57 = 0.0
                    if math.isnan(value_57):
                        value_57 = 0
                    elif math.isinf(value_57):
                        value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                    else:
                        value_57 = int(value_57)
                    value_58 = int(value_57) & ((1 << 64) - 1)
                    if value_58 < 0 or value_58 >= len(value_56.cells):
                        raise PortableFault(1, None)
                    value_59 = value_56.cells[value_58].get()
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell("type")
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_48, value_60, value_61)
                    value_63 = value_62 == "Identifier"
                    value_46 = value_63
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l6775_eb6e064cd6_0.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l6778_25e1d81948_16
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = 0.0
                        if math.isnan(value_68):
                            value_68 = 0
                        elif math.isinf(value_68):
                            value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                        else:
                            value_68 = int(value_68)
                        value_69 = int(value_68) & ((1 << 64) - 1)
                        if value_69 < 0 or value_69 >= len(value_67.cells):
                            raise PortableFault(1, None)
                        value_70 = value_67.cells[value_69].get()
                        _stmt_stack[-1].append(value_70)
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                        _stmt_stack[-1].append(value_72)
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = 0.0
                        if math.isnan(value_74):
                            value_74 = 0
                        elif math.isinf(value_74):
                            value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                        else:
                            value_74 = int(value_74)
                        value_75 = int(value_74) & ((1 << 64) - 1)
                        if value_75 < 0 or value_75 >= len(value_73.cells):
                            raise PortableFault(1, None)
                        value_76 = value_73.cells[value_75].get()
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("name")
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_65, value_77, value_78)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_80)
                        local_t2p_l6782_4b3eb3d749_81 = value_81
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
                        value_83 = local_t2p_l6782_4b3eb3d749_81
                        value_84 = value_83 == "initial"
                        value_85 = value_84
                        if not value_84:
                            value_86 = local_t2p_l6782_4b3eb3d749_81
                            value_87 = value_86 == "unset"
                            value_85 = value_87
                        value_88 = value_85
                        if not value_85:
                            value_89 = local_t2p_l6782_4b3eb3d749_81
                            value_90 = value_89 == "inherit"
                            value_88 = value_90
                        if value_88:
                            try:
                                value_91 = None
                                try:
                                    value_93 = local_t2p_l6781_354a4ac9a3_25.get()
                                    if value_93 is None:
                                        raise PortableFault(1, None)
                                    value_94 = value_93.get()
                                    value_92 = value_94
                                except PortableFault as value_95:
                                    value_91 = value_95
                                    value_92 = None
                                value_96 = local_t2p_l6782_4b3eb3d749_81
                                if value_91 is not None:
                                    raise value_91
                                value_92._cell(1).value = value_96
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_97 = local_t2p_l6781_354a4ac9a3_25.get()
                                _roots.operands[0].append(value_97)
                                return value_97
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
                        value_98 = local_t2p_l6782_4b3eb3d749_81
                        value_99 = value_98 == "revert"
                        value_100 = value_99
                        if not value_99:
                            value_101 = local_t2p_l6782_4b3eb3d749_81
                            value_102 = value_101 == "revert-layer"
                            value_100 = value_102
                        if value_100:
                            _stmt_stack.append([])
                            try:
                                value_103 = _Cell("t2p: CSS animation revert needs its original origin/layer cascade")
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_103)
                                _stmt_stack[-1].append(value_104)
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
                try:
                    local_t2p_l6783_b335603ffc_104 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_106 = local_t2p_l6783_b335603ffc_104
                            value_107 = local_t2p_l6778_25e1d81948_16
                            if value_107 is None:
                                raise PortableFault(1, None)
                            value_108 = value_107.get()
                            value_109 = len(value_108.cells)
                            value_110 = int(value_109) & ((1 << 64) - 1)
                            value_111 = float(value_110)
                            value_112 = value_106 < value_111
                            value_113 = value_112
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_113:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_114 = fn_t2p_rt_css_animation_values_ts_cssAnimat_0bfe9de917(state)
                                    _stmt_stack[-1].append(value_114)
                                    local_t2p_l6784_8d8cc91eef_114 = _roots.bind(_Cell(value_114))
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
                                    value_116 = local_t2p_l6778_25e1d81948_16
                                    if value_116 is None:
                                        raise PortableFault(1, None)
                                    value_117 = value_116.get()
                                    value_118 = local_t2p_l6783_b335603ffc_104
                                    value_119 = value_118
                                    if math.isnan(value_119):
                                        value_119 = 0
                                    elif math.isinf(value_119):
                                        value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                                    else:
                                        value_119 = int(value_119)
                                    value_120 = int(value_119) & ((1 << 64) - 1)
                                    if value_120 < 0 or value_120 >= len(value_117.cells):
                                        raise PortableFault(1, None)
                                    value_121 = value_117.cells[value_120].get()
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121.get()
                                    value_123 = (value_122._fields[0].get() if value_122._addressed & (1 << 0) else value_122._fields[0])
                                    local_t2p_l6785_c8540cd477_123 = _roots.bind(_Cell(value_123))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_125 = local_t2p_l6785_c8540cd477_123.get()
                                    _stmt_stack[-1].append(value_125)
                                    if value_125 is None:
                                        raise PortableFault(1, None)
                                    value_126 = value_125.get()
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = len(value_126.cells)
                                    value_128 = int(value_127) & ((1 << 64) - 1)
                                    value_129 = float(value_128)
                                    value_130 = value_129 == 0.0
                                    if value_130:
                                        def value_131():
                                            nonlocal local_t2p_l6777_3badb8e59a_10, local_t2p_l6783_b335603ffc_104
                                            try:
                                                value_132 = None
                                                try:
                                                    value_134 = local_t2p_l6781_354a4ac9a3_25.get()
                                                    if value_134 is None:
                                                        raise PortableFault(1, None)
                                                    value_135 = value_134.get()
                                                    value_133 = value_135
                                                except PortableFault as value_136:
                                                    value_132 = value_136
                                                    value_133 = None
                                                if value_132 is not None:
                                                    raise value_132
                                                value_133._cell(0).value = False
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                value_137 = local_t2p_l6781_354a4ac9a3_25.get()
                                                _stmt_stack[-1].append(value_137)
                                                _roots.operands[0].append(value_137)
                                                return (value_137,)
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
                                        _forwarded = value_131()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                try:
                                    local_t2p_l6786_37456cbd10_137 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l6787_aa661f5638_138 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l6788_8d1a899eb0_139 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l6789_c6459b6493_140 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l6790_b871c60107_141 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l6791_26c51cb836_142 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l6792_0ed0ad922a_143 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_145 = local_t2p_l6777_3badb8e59a_10
                                    value_146 = value_145 != "animation"
                                    value_147 = value_146
                                    if value_146:
                                        value_148 = local_t2p_l6785_c8540cd477_123.get()
                                        _stmt_stack[-1].append(value_148)
                                        if value_148 is None:
                                            raise PortableFault(1, None)
                                        value_149 = value_148.get()
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = len(value_149.cells)
                                        value_151 = int(value_150) & ((1 << 64) - 1)
                                        value_152 = float(value_151)
                                        value_153 = value_152 != 1.0
                                        value_147 = value_153
                                    if value_147:
                                        def value_154():
                                            nonlocal local_t2p_l6777_3badb8e59a_10, local_t2p_l6783_b335603ffc_104, local_t2p_l6786_37456cbd10_137, local_t2p_l6787_aa661f5638_138, local_t2p_l6788_8d1a899eb0_139, local_t2p_l6789_c6459b6493_140, local_t2p_l6790_b871c60107_141, local_t2p_l6791_26c51cb836_142, local_t2p_l6792_0ed0ad922a_143
                                            try:
                                                value_155 = None
                                                try:
                                                    value_157 = local_t2p_l6781_354a4ac9a3_25.get()
                                                    if value_157 is None:
                                                        raise PortableFault(1, None)
                                                    value_158 = value_157.get()
                                                    value_156 = value_158
                                                except PortableFault as value_159:
                                                    value_155 = value_159
                                                    value_156 = None
                                                if value_155 is not None:
                                                    raise value_155
                                                value_156._cell(0).value = False
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                value_160 = local_t2p_l6781_354a4ac9a3_25.get()
                                                _stmt_stack[-1].append(value_160)
                                                _roots.operands[0].append(value_160)
                                                return (value_160,)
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
                                        _forwarded = value_154()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l6793_1c0e22e31b_160 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_162 = local_t2p_l6793_1c0e22e31b_160
                                                value_163 = local_t2p_l6785_c8540cd477_123.get()
                                                if value_163 is None:
                                                    raise PortableFault(1, None)
                                                value_164 = value_163.get()
                                                value_165 = len(value_164.cells)
                                                value_166 = int(value_165) & ((1 << 64) - 1)
                                                value_167 = float(value_166)
                                                value_168 = value_162 < value_167
                                                value_169 = value_168
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_169:
                                                break
                                            try:
                                                def value_170():
                                                    nonlocal local_t2p_l6777_3badb8e59a_10, local_t2p_l6783_b335603ffc_104, local_t2p_l6786_37456cbd10_137, local_t2p_l6787_aa661f5638_138, local_t2p_l6788_8d1a899eb0_139, local_t2p_l6789_c6459b6493_140, local_t2p_l6790_b871c60107_141, local_t2p_l6791_26c51cb836_142, local_t2p_l6792_0ed0ad922a_143, local_t2p_l6793_1c0e22e31b_160
                                                    try:
                                                        value_171 = local_t2p_l6785_c8540cd477_123.get()
                                                        if value_171 is None:
                                                            raise PortableFault(1, None)
                                                        value_172 = value_171.get()
                                                        value_173 = local_t2p_l6793_1c0e22e31b_160
                                                        value_174 = value_173
                                                        if math.isnan(value_174):
                                                            value_174 = 0
                                                        elif math.isinf(value_174):
                                                            value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                                                        else:
                                                            value_174 = int(value_174)
                                                        value_175 = int(value_174) & ((1 << 64) - 1)
                                                        if value_175 < 0 or value_175 >= len(value_172.cells):
                                                            raise PortableFault(1, None)
                                                        value_176 = value_172.cells[value_175].get()
                                                        local_t2p_l6794_9d541281ad_176 = value_176
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_178 = local_t2p_l6775_eb6e064cd6_0.get()
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = _Cell(value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = local_t2p_l6794_9d541281ad_176
                                                        value_181 = _Cell(value_180)
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = _Cell("type")
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_179, value_181, value_182)
                                                        local_t2p_l6795_df4334e230_183 = value_183
                                                    with _roots.heap.statement_context:
                                                        value_185 = local_t2p_l6795_df4334e230_183
                                                        value_186 = value_185 == "Function"
                                                        value_187 = value_186
                                                        if not value_186:
                                                            value_188 = local_t2p_l6795_df4334e230_183
                                                            value_189 = value_188 == "String"
                                                            value_187 = value_189
                                                        if value_187:
                                                            with _roots.heap.statement_context:
                                                                value_190 = _Cell("t2p: CSS animation functions/quoted names need their original computed-value profile")
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_192 = local_t2p_l6777_3badb8e59a_10
                                                        value_193 = value_192 == "animation"
                                                        if value_193:
                                                            with _roots.heap.statement_context:
                                                                value_194 = local_t2p_l6795_df4334e230_183
                                                                value_195 = value_194 == "Dimension"
                                                                if value_195:
                                                                    with _roots.heap.statement_context:
                                                                        value_196 = local_t2p_l6775_eb6e064cd6_0.get()
                                                                        _stmt_stack[-1].append(value_196)
                                                                        value_197 = _Cell(value_196)
                                                                        _stmt_stack[-1].append(value_197)
                                                                        value_198 = local_t2p_l6794_9d541281ad_176
                                                                        value_199 = _Cell(value_198)
                                                                        _stmt_stack[-1].append(value_199)
                                                                        value_200 = fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78(state, value_197, value_199)
                                                                        local_t2p_l6796_547191277e_200 = value_200
                                                                    with _roots.heap.statement_context:
                                                                        value_202 = local_t2p_l6786_37456cbd10_137
                                                                        value_203 = value_202 == 0.0
                                                                        if value_203:
                                                                            with _roots.heap.statement_context:
                                                                                value_204 = local_t2p_l6796_547191277e_200
                                                                                value_205 = value_204 < 0.0
                                                                                if value_205:
                                                                                    try:
                                                                                        value_206 = None
                                                                                        try:
                                                                                            value_208 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                            if value_208 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_209 = value_208.get()
                                                                                            value_207 = value_209
                                                                                        except PortableFault as value_210:
                                                                                            value_206 = value_210
                                                                                            value_207 = None
                                                                                        if value_206 is not None:
                                                                                            raise value_206
                                                                                        value_207._cell(0).value = False
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_211 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                        _stmt_stack[-1].append(value_211)
                                                                                        raise _Return(value_211)
                                                                                else:
                                                                                    pass
                                                                            try:
                                                                                value_212 = None
                                                                                try:
                                                                                    value_214 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                    if value_214 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_215 = value_214.get()
                                                                                    value_213 = value_215
                                                                                except PortableFault as value_216:
                                                                                    value_212 = value_216
                                                                                    value_213 = None
                                                                                value_217 = local_t2p_l6796_547191277e_200
                                                                                if value_212 is not None:
                                                                                    raise value_212
                                                                                value_213._cell(1).value = value_217
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_218 = local_t2p_l6786_37456cbd10_137
                                                                                value_219 = value_218 == 1.0
                                                                                if value_219:
                                                                                    try:
                                                                                        value_220 = None
                                                                                        try:
                                                                                            value_222 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                            if value_222 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_223 = value_222.get()
                                                                                            value_221 = value_223
                                                                                        except PortableFault as value_224:
                                                                                            value_220 = value_224
                                                                                            value_221 = None
                                                                                        value_225 = local_t2p_l6796_547191277e_200
                                                                                        if value_220 is not None:
                                                                                            raise value_220
                                                                                        value_221._cell(2).value = value_225
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                else:
                                                                                    try:
                                                                                        value_226 = None
                                                                                        try:
                                                                                            value_228 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                            if value_228 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_229 = value_228.get()
                                                                                            value_227 = value_229
                                                                                        except PortableFault as value_230:
                                                                                            value_226 = value_230
                                                                                            value_227 = None
                                                                                        if value_226 is not None:
                                                                                            raise value_226
                                                                                        value_227._cell(0).value = False
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_231 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                        _stmt_stack[-1].append(value_231)
                                                                                        raise _Return(value_231)
                                                                    try:
                                                                        value_232 = local_t2p_l6786_37456cbd10_137
                                                                        value_233 = value_232 + 1.0
                                                                        local_t2p_l6786_37456cbd10_137 = value_233
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        raise _Continue()
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_234 = local_t2p_l6795_df4334e230_183
                                                                value_235 = value_234 == "Number"
                                                                value_236 = value_235
                                                                if value_235:
                                                                    value_237 = local_t2p_l6788_8d1a899eb0_139
                                                                    value_238 = not (value_237)
                                                                    value_236 = value_238
                                                                if value_236:
                                                                    with _roots.heap.statement_context:
                                                                        value_239 = local_t2p_l6775_eb6e064cd6_0.get()
                                                                        _stmt_stack[-1].append(value_239)
                                                                        value_240 = _Cell(value_239)
                                                                        _stmt_stack[-1].append(value_240)
                                                                        value_241 = local_t2p_l6794_9d541281ad_176
                                                                        value_242 = _Cell(value_241)
                                                                        _stmt_stack[-1].append(value_242)
                                                                        value_243 = fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a(state, value_240, value_242)
                                                                        local_t2p_l6797_f5531b80ba_243 = value_243
                                                                    with _roots.heap.statement_context:
                                                                        value_245 = local_t2p_l6797_f5531b80ba_243
                                                                        value_246 = value_245 < 0.0
                                                                        if value_246:
                                                                            try:
                                                                                value_247 = None
                                                                                try:
                                                                                    value_249 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                    if value_249 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_250 = value_249.get()
                                                                                    value_248 = value_250
                                                                                except PortableFault as value_251:
                                                                                    value_247 = value_251
                                                                                    value_248 = None
                                                                                if value_247 is not None:
                                                                                    raise value_247
                                                                                value_248._cell(0).value = False
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_252 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                _stmt_stack[-1].append(value_252)
                                                                                raise _Return(value_252)
                                                                        else:
                                                                            pass
                                                                    try:
                                                                        value_253 = None
                                                                        try:
                                                                            value_255 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                            if value_255 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_256 = value_255.get()
                                                                            value_254 = value_256
                                                                        except PortableFault as value_257:
                                                                            value_253 = value_257
                                                                            value_254 = None
                                                                        value_258 = local_t2p_l6797_f5531b80ba_243
                                                                        if value_253 is not None:
                                                                            raise value_253
                                                                        value_254._cell(3).value = value_258
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    try:
                                                                        local_t2p_l6788_8d1a899eb0_139 = True
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        raise _Continue()
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_259 = local_t2p_l6795_df4334e230_183
                                                                value_260 = value_259 != "Identifier"
                                                                if value_260:
                                                                    try:
                                                                        value_261 = None
                                                                        try:
                                                                            value_263 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                            if value_263 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_264 = value_263.get()
                                                                            value_262 = value_264
                                                                        except PortableFault as value_265:
                                                                            value_261 = value_265
                                                                            value_262 = None
                                                                        if value_261 is not None:
                                                                            raise value_261
                                                                        value_262._cell(0).value = False
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_266 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                        _stmt_stack[-1].append(value_266)
                                                                        raise _Return(value_266)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_267 = local_t2p_l6775_eb6e064cd6_0.get()
                                                                _stmt_stack[-1].append(value_267)
                                                                value_268 = _Cell(value_267)
                                                                _stmt_stack[-1].append(value_268)
                                                                value_269 = local_t2p_l6794_9d541281ad_176
                                                                value_270 = _Cell(value_269)
                                                                _stmt_stack[-1].append(value_270)
                                                                value_271 = _Cell("name")
                                                                _stmt_stack[-1].append(value_271)
                                                                value_272 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_268, value_270, value_271)
                                                                value_273 = _Cell(value_272)
                                                                _stmt_stack[-1].append(value_273)
                                                                value_274 = fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049(state, value_273)
                                                                local_t2p_l6798_1d89beda96_274 = value_274
                                                            with _roots.heap.statement_context:
                                                                value_276 = local_t2p_l6798_1d89beda96_274
                                                                value_277 = _Cell(value_276)
                                                                _stmt_stack[-1].append(value_277)
                                                                value_278 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_277)
                                                                local_t2p_l6799_fe4a9e0b5e_278 = value_278
                                                            with _roots.heap.statement_context:
                                                                value_280 = local_t2p_l6799_fe4a9e0b5e_278
                                                                value_281 = _Cell(value_280)
                                                                _stmt_stack[-1].append(value_281)
                                                                value_282 = fn_t2p_rt_css_animation_values_ts_reserved__ce5cb62ae5(state, value_281)
                                                                if value_282:
                                                                    try:
                                                                        value_283 = None
                                                                        try:
                                                                            value_285 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                            if value_285 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_286 = value_285.get()
                                                                            value_284 = value_286
                                                                        except PortableFault as value_287:
                                                                            value_283 = value_287
                                                                            value_284 = None
                                                                        if value_283 is not None:
                                                                            raise value_283
                                                                        value_284._cell(0).value = False
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_288 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                        _stmt_stack[-1].append(value_288)
                                                                        raise _Return(value_288)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_289 = local_t2p_l6799_fe4a9e0b5e_278
                                                                value_290 = value_289 == "infinite"
                                                                value_291 = value_290
                                                                if value_290:
                                                                    value_292 = local_t2p_l6788_8d1a899eb0_139
                                                                    value_293 = not (value_292)
                                                                    value_291 = value_293
                                                                if value_291:
                                                                    try:
                                                                        value_294 = None
                                                                        try:
                                                                            value_296 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                            if value_296 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_297 = value_296.get()
                                                                            value_295 = value_297
                                                                        except PortableFault as value_298:
                                                                            value_294 = value_298
                                                                            value_295 = None
                                                                        if 0.0 == 0.0:
                                                                            value_299 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                                                                        else:
                                                                            value_299 = 1.0 / 0.0
                                                                        if value_294 is not None:
                                                                            raise value_294
                                                                        value_295._cell(3).value = value_299
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    try:
                                                                        local_t2p_l6788_8d1a899eb0_139 = True
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_300 = local_t2p_l6799_fe4a9e0b5e_278
                                                                        value_301 = _Cell(value_300)
                                                                        _stmt_stack[-1].append(value_301)
                                                                        value_302 = fn_t2p_rt_css_animation_values_ts_direction_c0c4a8f644(state, value_301)
                                                                        value_303 = value_302
                                                                        if value_302:
                                                                            value_304 = local_t2p_l6789_c6459b6493_140
                                                                            value_305 = not (value_304)
                                                                            value_303 = value_305
                                                                        if value_303:
                                                                            try:
                                                                                value_306 = None
                                                                                try:
                                                                                    value_308 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                    if value_308 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_309 = value_308.get()
                                                                                    value_307 = value_309
                                                                                except PortableFault as value_310:
                                                                                    value_306 = value_310
                                                                                    value_307 = None
                                                                                value_311 = local_t2p_l6799_fe4a9e0b5e_278
                                                                                if value_306 is not None:
                                                                                    raise value_306
                                                                                value_307._cell(4).value = value_311
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            try:
                                                                                local_t2p_l6789_c6459b6493_140 = True
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_312 = local_t2p_l6799_fe4a9e0b5e_278
                                                                                value_313 = _Cell(value_312)
                                                                                _stmt_stack[-1].append(value_313)
                                                                                value_314 = fn_t2p_rt_css_animation_values_ts_fill_1715_e0580cbd30(state, value_313)
                                                                                value_315 = value_314
                                                                                if value_314:
                                                                                    value_316 = local_t2p_l6790_b871c60107_141
                                                                                    value_317 = not (value_316)
                                                                                    value_315 = value_317
                                                                                if value_315:
                                                                                    try:
                                                                                        value_318 = None
                                                                                        try:
                                                                                            value_320 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                            if value_320 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_321 = value_320.get()
                                                                                            value_319 = value_321
                                                                                        except PortableFault as value_322:
                                                                                            value_318 = value_322
                                                                                            value_319 = None
                                                                                        value_323 = local_t2p_l6799_fe4a9e0b5e_278
                                                                                        if value_318 is not None:
                                                                                            raise value_318
                                                                                        value_319._cell(5).value = value_323
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    try:
                                                                                        local_t2p_l6790_b871c60107_141 = True
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                else:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_324 = local_t2p_l6799_fe4a9e0b5e_278
                                                                                        value_325 = _Cell(value_324)
                                                                                        _stmt_stack[-1].append(value_325)
                                                                                        value_326 = fn_t2p_rt_css_animation_values_ts_easing_18_ec876df60c(state, value_325)
                                                                                        value_327 = value_326
                                                                                        if value_326:
                                                                                            value_328 = local_t2p_l6791_26c51cb836_142
                                                                                            value_329 = not (value_328)
                                                                                            value_327 = value_329
                                                                                        if value_327:
                                                                                            def value_330():
                                                                                                nonlocal local_t2p_l6777_3badb8e59a_10, local_t2p_l6783_b335603ffc_104, local_t2p_l6786_37456cbd10_137, local_t2p_l6787_aa661f5638_138, local_t2p_l6788_8d1a899eb0_139, local_t2p_l6789_c6459b6493_140, local_t2p_l6790_b871c60107_141, local_t2p_l6791_26c51cb836_142, local_t2p_l6792_0ed0ad922a_143, local_t2p_l6793_1c0e22e31b_160, local_t2p_l6794_9d541281ad_176, local_t2p_l6795_df4334e230_183, local_t2p_l6798_1d89beda96_274, local_t2p_l6799_fe4a9e0b5e_278
                                                                                                try:
                                                                                                    value_331 = None
                                                                                                    try:
                                                                                                        value_333 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                                        if value_333 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_334 = value_333.get()
                                                                                                        value_332 = value_334
                                                                                                    except PortableFault as value_335:
                                                                                                        value_331 = value_335
                                                                                                        value_332 = None
                                                                                                    value_336 = local_t2p_l6799_fe4a9e0b5e_278
                                                                                                    if value_331 is not None:
                                                                                                        raise value_331
                                                                                                    value_332._cell(6).value = value_336
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                try:
                                                                                                    local_t2p_l6791_26c51cb836_142 = True
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                            value_330()
                                                                                        else:
                                                                                            def value_337():
                                                                                                nonlocal local_t2p_l6777_3badb8e59a_10, local_t2p_l6783_b335603ffc_104, local_t2p_l6786_37456cbd10_137, local_t2p_l6787_aa661f5638_138, local_t2p_l6788_8d1a899eb0_139, local_t2p_l6789_c6459b6493_140, local_t2p_l6790_b871c60107_141, local_t2p_l6791_26c51cb836_142, local_t2p_l6792_0ed0ad922a_143, local_t2p_l6793_1c0e22e31b_160, local_t2p_l6794_9d541281ad_176, local_t2p_l6795_df4334e230_183, local_t2p_l6798_1d89beda96_274, local_t2p_l6799_fe4a9e0b5e_278
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_338 = local_t2p_l6799_fe4a9e0b5e_278
                                                                                                    value_339 = value_338 == "running"
                                                                                                    value_340 = value_339
                                                                                                    if not value_339:
                                                                                                        value_341 = local_t2p_l6799_fe4a9e0b5e_278
                                                                                                        value_342 = value_341 == "paused"
                                                                                                        value_340 = value_342
                                                                                                    value_343 = value_340
                                                                                                    if value_340:
                                                                                                        value_344 = local_t2p_l6792_0ed0ad922a_143
                                                                                                        value_345 = not (value_344)
                                                                                                        value_343 = value_345
                                                                                                    if value_343:
                                                                                                        try:
                                                                                                            value_346 = None
                                                                                                            try:
                                                                                                                value_348 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                                                if value_348 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_349 = value_348.get()
                                                                                                                value_347 = value_349
                                                                                                            except PortableFault as value_350:
                                                                                                                value_346 = value_350
                                                                                                                value_347 = None
                                                                                                            value_351 = local_t2p_l6799_fe4a9e0b5e_278
                                                                                                            value_352 = value_351 == "paused"
                                                                                                            if value_346 is not None:
                                                                                                                raise value_346
                                                                                                            value_347._cell(7).value = value_352
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        try:
                                                                                                            local_t2p_l6792_0ed0ad922a_143 = True
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                    else:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_353 = local_t2p_l6787_aa661f5638_138
                                                                                                            value_354 = not (value_353)
                                                                                                            if value_354:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_355 = None
                                                                                                                    try:
                                                                                                                        value_357 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                                                        _stmt_stack[-1].append(value_357)
                                                                                                                        if value_357 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_358 = value_357.get()
                                                                                                                        _stmt_stack[-1].append(value_358)
                                                                                                                        value_356 = value_358
                                                                                                                    except PortableFault as value_359:
                                                                                                                        value_355 = value_359
                                                                                                                        value_356 = None
                                                                                                                    value_360 = local_t2p_l6799_fe4a9e0b5e_278
                                                                                                                    value_361 = value_360 == "none"
                                                                                                                    if value_361:
                                                                                                                        value_362 = ""
                                                                                                                    else:
                                                                                                                        value_363 = local_t2p_l6798_1d89beda96_274
                                                                                                                        value_362 = value_363
                                                                                                                    if value_355 is not None:
                                                                                                                        raise value_355
                                                                                                                    value_356._cell(0).value = value_362
                                                                                                                try:
                                                                                                                    local_t2p_l6787_aa661f5638_138 = True
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                            else:
                                                                                                                try:
                                                                                                                    value_364 = None
                                                                                                                    try:
                                                                                                                        value_366 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                                                        if value_366 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_367 = value_366.get()
                                                                                                                        value_365 = value_367
                                                                                                                    except PortableFault as value_368:
                                                                                                                        value_364 = value_368
                                                                                                                        value_365 = None
                                                                                                                    if value_364 is not None:
                                                                                                                        raise value_364
                                                                                                                    value_365._cell(0).value = False
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_369 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                                                    _stmt_stack[-1].append(value_369)
                                                                                                                    raise _Return(value_369)
                                                                                            value_337()
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_370 = local_t2p_l6777_3badb8e59a_10
                                                                value_371 = value_370 == "animation-name"
                                                                if value_371:
                                                                    with _roots.heap.statement_context:
                                                                        value_372 = local_t2p_l6795_df4334e230_183
                                                                        value_373 = value_372 != "Identifier"
                                                                        if value_373:
                                                                            try:
                                                                                value_374 = None
                                                                                try:
                                                                                    value_376 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                    if value_376 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_377 = value_376.get()
                                                                                    value_375 = value_377
                                                                                except PortableFault as value_378:
                                                                                    value_374 = value_378
                                                                                    value_375 = None
                                                                                if value_374 is not None:
                                                                                    raise value_374
                                                                                value_375._cell(0).value = False
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_379 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                _stmt_stack[-1].append(value_379)
                                                                                raise _Return(value_379)
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_380 = local_t2p_l6775_eb6e064cd6_0.get()
                                                                        _stmt_stack[-1].append(value_380)
                                                                        value_381 = _Cell(value_380)
                                                                        _stmt_stack[-1].append(value_381)
                                                                        value_382 = local_t2p_l6794_9d541281ad_176
                                                                        value_383 = _Cell(value_382)
                                                                        _stmt_stack[-1].append(value_383)
                                                                        value_384 = _Cell("name")
                                                                        _stmt_stack[-1].append(value_384)
                                                                        value_385 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_381, value_383, value_384)
                                                                        value_386 = _Cell(value_385)
                                                                        _stmt_stack[-1].append(value_386)
                                                                        value_387 = fn_t2p_rt_css_animation_values_ts_named_864_ba3ca82049(state, value_386)
                                                                        local_t2p_l6800_c396e44ceb_387 = value_387
                                                                    with _roots.heap.statement_context:
                                                                        value_389 = local_t2p_l6800_c396e44ceb_387
                                                                        value_390 = _Cell(value_389)
                                                                        _stmt_stack[-1].append(value_390)
                                                                        value_391 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_390)
                                                                        local_t2p_l6801_ba615b8c0e_391 = value_391
                                                                    with _roots.heap.statement_context:
                                                                        value_393 = local_t2p_l6801_ba615b8c0e_391
                                                                        value_394 = _Cell(value_393)
                                                                        _stmt_stack[-1].append(value_394)
                                                                        value_395 = fn_t2p_rt_css_animation_values_ts_reserved__ce5cb62ae5(state, value_394)
                                                                        if value_395:
                                                                            try:
                                                                                value_396 = None
                                                                                try:
                                                                                    value_398 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                    if value_398 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_399 = value_398.get()
                                                                                    value_397 = value_399
                                                                                except PortableFault as value_400:
                                                                                    value_396 = value_400
                                                                                    value_397 = None
                                                                                if value_396 is not None:
                                                                                    raise value_396
                                                                                value_397._cell(0).value = False
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_401 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                _stmt_stack[-1].append(value_401)
                                                                                raise _Return(value_401)
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_402 = None
                                                                        try:
                                                                            value_404 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                            _stmt_stack[-1].append(value_404)
                                                                            if value_404 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_405 = value_404.get()
                                                                            _stmt_stack[-1].append(value_405)
                                                                            value_403 = value_405
                                                                        except PortableFault as value_406:
                                                                            value_402 = value_406
                                                                            value_403 = None
                                                                        value_407 = local_t2p_l6801_ba615b8c0e_391
                                                                        value_408 = value_407 == "none"
                                                                        if value_408:
                                                                            value_409 = ""
                                                                        else:
                                                                            value_410 = local_t2p_l6800_c396e44ceb_387
                                                                            value_409 = value_410
                                                                        if value_402 is not None:
                                                                            raise value_402
                                                                        value_403._cell(0).value = value_409
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_411 = local_t2p_l6777_3badb8e59a_10
                                                                        value_412 = value_411 == "animation-duration"
                                                                        value_413 = value_412
                                                                        if not value_412:
                                                                            value_414 = local_t2p_l6777_3badb8e59a_10
                                                                            value_415 = value_414 == "animation-delay"
                                                                            value_413 = value_415
                                                                        if value_413:
                                                                            with _roots.heap.statement_context:
                                                                                value_416 = local_t2p_l6795_df4334e230_183
                                                                                value_417 = value_416 != "Dimension"
                                                                                if value_417:
                                                                                    try:
                                                                                        value_418 = None
                                                                                        try:
                                                                                            value_420 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                            if value_420 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_421 = value_420.get()
                                                                                            value_419 = value_421
                                                                                        except PortableFault as value_422:
                                                                                            value_418 = value_422
                                                                                            value_419 = None
                                                                                        if value_418 is not None:
                                                                                            raise value_418
                                                                                        value_419._cell(0).value = False
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_423 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                        _stmt_stack[-1].append(value_423)
                                                                                        raise _Return(value_423)
                                                                                else:
                                                                                    pass
                                                                            with _roots.heap.statement_context:
                                                                                value_424 = local_t2p_l6775_eb6e064cd6_0.get()
                                                                                _stmt_stack[-1].append(value_424)
                                                                                value_425 = _Cell(value_424)
                                                                                _stmt_stack[-1].append(value_425)
                                                                                value_426 = local_t2p_l6794_9d541281ad_176
                                                                                value_427 = _Cell(value_426)
                                                                                _stmt_stack[-1].append(value_427)
                                                                                value_428 = fn_t2p_rt_css_animation_values_ts_time_1334_cf38cd3c78(state, value_425, value_427)
                                                                                local_t2p_l6802_53e280e717_428 = value_428
                                                                            with _roots.heap.statement_context:
                                                                                value_430 = local_t2p_l6777_3badb8e59a_10
                                                                                value_431 = value_430 == "animation-duration"
                                                                                if value_431:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_432 = local_t2p_l6802_53e280e717_428
                                                                                        value_433 = value_432 < 0.0
                                                                                        if value_433:
                                                                                            def value_434():
                                                                                                nonlocal local_t2p_l6777_3badb8e59a_10, local_t2p_l6783_b335603ffc_104, local_t2p_l6786_37456cbd10_137, local_t2p_l6787_aa661f5638_138, local_t2p_l6788_8d1a899eb0_139, local_t2p_l6789_c6459b6493_140, local_t2p_l6790_b871c60107_141, local_t2p_l6791_26c51cb836_142, local_t2p_l6792_0ed0ad922a_143, local_t2p_l6793_1c0e22e31b_160, local_t2p_l6794_9d541281ad_176, local_t2p_l6795_df4334e230_183, local_t2p_l6802_53e280e717_428
                                                                                                try:
                                                                                                    value_435 = None
                                                                                                    try:
                                                                                                        value_437 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                                        if value_437 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_438 = value_437.get()
                                                                                                        value_436 = value_438
                                                                                                    except PortableFault as value_439:
                                                                                                        value_435 = value_439
                                                                                                        value_436 = None
                                                                                                    if value_435 is not None:
                                                                                                        raise value_435
                                                                                                    value_436._cell(0).value = False
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_440 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                                    _stmt_stack[-1].append(value_440)
                                                                                                    raise _Return(value_440)
                                                                                            value_434()
                                                                                        else:
                                                                                            pass
                                                                                    try:
                                                                                        value_441 = None
                                                                                        try:
                                                                                            value_443 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                            if value_443 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_444 = value_443.get()
                                                                                            value_442 = value_444
                                                                                        except PortableFault as value_445:
                                                                                            value_441 = value_445
                                                                                            value_442 = None
                                                                                        value_446 = local_t2p_l6802_53e280e717_428
                                                                                        if value_441 is not None:
                                                                                            raise value_441
                                                                                        value_442._cell(1).value = value_446
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                else:
                                                                                    try:
                                                                                        value_447 = None
                                                                                        try:
                                                                                            value_449 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                            if value_449 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_450 = value_449.get()
                                                                                            value_448 = value_450
                                                                                        except PortableFault as value_451:
                                                                                            value_447 = value_451
                                                                                            value_448 = None
                                                                                        value_452 = local_t2p_l6802_53e280e717_428
                                                                                        if value_447 is not None:
                                                                                            raise value_447
                                                                                        value_448._cell(2).value = value_452
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_453 = local_t2p_l6777_3badb8e59a_10
                                                                                value_454 = value_453 == "animation-iteration-count"
                                                                                if value_454:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_455 = local_t2p_l6795_df4334e230_183
                                                                                        value_456 = value_455 == "Identifier"
                                                                                        value_457 = value_456
                                                                                        if value_456:
                                                                                            value_458 = local_t2p_l6775_eb6e064cd6_0.get()
                                                                                            _stmt_stack[-1].append(value_458)
                                                                                            value_459 = _Cell(value_458)
                                                                                            _stmt_stack[-1].append(value_459)
                                                                                            value_460 = local_t2p_l6794_9d541281ad_176
                                                                                            value_461 = _Cell(value_460)
                                                                                            _stmt_stack[-1].append(value_461)
                                                                                            value_462 = _Cell("name")
                                                                                            _stmt_stack[-1].append(value_462)
                                                                                            value_463 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_459, value_461, value_462)
                                                                                            value_464 = _Cell(value_463)
                                                                                            _stmt_stack[-1].append(value_464)
                                                                                            value_465 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_464)
                                                                                            value_466 = value_465 == "infinite"
                                                                                            value_457 = value_466
                                                                                        if value_457:
                                                                                            def value_467():
                                                                                                nonlocal local_t2p_l6777_3badb8e59a_10, local_t2p_l6783_b335603ffc_104, local_t2p_l6786_37456cbd10_137, local_t2p_l6787_aa661f5638_138, local_t2p_l6788_8d1a899eb0_139, local_t2p_l6789_c6459b6493_140, local_t2p_l6790_b871c60107_141, local_t2p_l6791_26c51cb836_142, local_t2p_l6792_0ed0ad922a_143, local_t2p_l6793_1c0e22e31b_160, local_t2p_l6794_9d541281ad_176, local_t2p_l6795_df4334e230_183
                                                                                                try:
                                                                                                    value_468 = None
                                                                                                    try:
                                                                                                        value_470 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                                        if value_470 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_471 = value_470.get()
                                                                                                        value_469 = value_471
                                                                                                    except PortableFault as value_472:
                                                                                                        value_468 = value_472
                                                                                                        value_469 = None
                                                                                                    if 0.0 == 0.0:
                                                                                                        value_473 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                                                                                                    else:
                                                                                                        value_473 = 1.0 / 0.0
                                                                                                    if value_468 is not None:
                                                                                                        raise value_468
                                                                                                    value_469._cell(3).value = value_473
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                            value_467()
                                                                                        else:
                                                                                            def value_474():
                                                                                                nonlocal local_t2p_l6777_3badb8e59a_10, local_t2p_l6783_b335603ffc_104, local_t2p_l6786_37456cbd10_137, local_t2p_l6787_aa661f5638_138, local_t2p_l6788_8d1a899eb0_139, local_t2p_l6789_c6459b6493_140, local_t2p_l6790_b871c60107_141, local_t2p_l6791_26c51cb836_142, local_t2p_l6792_0ed0ad922a_143, local_t2p_l6793_1c0e22e31b_160, local_t2p_l6794_9d541281ad_176, local_t2p_l6795_df4334e230_183
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_475 = local_t2p_l6795_df4334e230_183
                                                                                                    value_476 = value_475 == "Number"
                                                                                                    if value_476:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_477 = local_t2p_l6775_eb6e064cd6_0.get()
                                                                                                            _stmt_stack[-1].append(value_477)
                                                                                                            value_478 = _Cell(value_477)
                                                                                                            _stmt_stack[-1].append(value_478)
                                                                                                            value_479 = local_t2p_l6794_9d541281ad_176
                                                                                                            value_480 = _Cell(value_479)
                                                                                                            _stmt_stack[-1].append(value_480)
                                                                                                            value_481 = fn_t2p_rt_css_animation_values_ts_number_10_65e1e9e29a(state, value_478, value_480)
                                                                                                            local_t2p_l6803_f693a8db24_481 = value_481
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_483 = local_t2p_l6803_f693a8db24_481
                                                                                                            value_484 = value_483 < 0.0
                                                                                                            if value_484:
                                                                                                                try:
                                                                                                                    value_485 = None
                                                                                                                    try:
                                                                                                                        value_487 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                                                        if value_487 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_488 = value_487.get()
                                                                                                                        value_486 = value_488
                                                                                                                    except PortableFault as value_489:
                                                                                                                        value_485 = value_489
                                                                                                                        value_486 = None
                                                                                                                    if value_485 is not None:
                                                                                                                        raise value_485
                                                                                                                    value_486._cell(0).value = False
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_490 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                                                    _stmt_stack[-1].append(value_490)
                                                                                                                    raise _Return(value_490)
                                                                                                            else:
                                                                                                                pass
                                                                                                        try:
                                                                                                            value_491 = None
                                                                                                            try:
                                                                                                                value_493 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                                                if value_493 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_494 = value_493.get()
                                                                                                                value_492 = value_494
                                                                                                            except PortableFault as value_495:
                                                                                                                value_491 = value_495
                                                                                                                value_492 = None
                                                                                                            value_496 = local_t2p_l6803_f693a8db24_481
                                                                                                            if value_491 is not None:
                                                                                                                raise value_491
                                                                                                            value_492._cell(3).value = value_496
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                    else:
                                                                                                        try:
                                                                                                            value_497 = None
                                                                                                            try:
                                                                                                                value_499 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                                                if value_499 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_500 = value_499.get()
                                                                                                                value_498 = value_500
                                                                                                            except PortableFault as value_501:
                                                                                                                value_497 = value_501
                                                                                                                value_498 = None
                                                                                                            if value_497 is not None:
                                                                                                                raise value_497
                                                                                                            value_498._cell(0).value = False
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_502 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                                            _stmt_stack[-1].append(value_502)
                                                                                                            raise _Return(value_502)
                                                                                            value_474()
                                                                                else:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_503 = local_t2p_l6795_df4334e230_183
                                                                                        value_504 = value_503 == "Identifier"
                                                                                        if value_504:
                                                                                            def value_505():
                                                                                                nonlocal local_t2p_l6777_3badb8e59a_10, local_t2p_l6783_b335603ffc_104, local_t2p_l6786_37456cbd10_137, local_t2p_l6787_aa661f5638_138, local_t2p_l6788_8d1a899eb0_139, local_t2p_l6789_c6459b6493_140, local_t2p_l6790_b871c60107_141, local_t2p_l6791_26c51cb836_142, local_t2p_l6792_0ed0ad922a_143, local_t2p_l6793_1c0e22e31b_160, local_t2p_l6794_9d541281ad_176, local_t2p_l6795_df4334e230_183
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_506 = local_t2p_l6775_eb6e064cd6_0.get()
                                                                                                    _stmt_stack[-1].append(value_506)
                                                                                                    value_507 = _Cell(value_506)
                                                                                                    _stmt_stack[-1].append(value_507)
                                                                                                    value_508 = local_t2p_l6794_9d541281ad_176
                                                                                                    value_509 = _Cell(value_508)
                                                                                                    _stmt_stack[-1].append(value_509)
                                                                                                    value_510 = _Cell("name")
                                                                                                    _stmt_stack[-1].append(value_510)
                                                                                                    value_511 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_507, value_509, value_510)
                                                                                                    value_512 = _Cell(value_511)
                                                                                                    _stmt_stack[-1].append(value_512)
                                                                                                    value_513 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_512)
                                                                                                    local_t2p_l6804_82fd8cc327_513 = value_513
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_515 = local_t2p_l6777_3badb8e59a_10
                                                                                                    value_516 = value_515 == "animation-direction"
                                                                                                    value_517 = value_516
                                                                                                    if value_516:
                                                                                                        value_518 = local_t2p_l6804_82fd8cc327_513
                                                                                                        value_519 = _Cell(value_518)
                                                                                                        _stmt_stack[-1].append(value_519)
                                                                                                        value_520 = fn_t2p_rt_css_animation_values_ts_direction_c0c4a8f644(state, value_519)
                                                                                                        value_517 = value_520
                                                                                                    if value_517:
                                                                                                        try:
                                                                                                            value_521 = None
                                                                                                            try:
                                                                                                                value_523 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                                                if value_523 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_524 = value_523.get()
                                                                                                                value_522 = value_524
                                                                                                            except PortableFault as value_525:
                                                                                                                value_521 = value_525
                                                                                                                value_522 = None
                                                                                                            value_526 = local_t2p_l6804_82fd8cc327_513
                                                                                                            if value_521 is not None:
                                                                                                                raise value_521
                                                                                                            value_522._cell(4).value = value_526
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                    else:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_527 = local_t2p_l6777_3badb8e59a_10
                                                                                                            value_528 = value_527 == "animation-fill-mode"
                                                                                                            value_529 = value_528
                                                                                                            if value_528:
                                                                                                                value_530 = local_t2p_l6804_82fd8cc327_513
                                                                                                                value_531 = _Cell(value_530)
                                                                                                                _stmt_stack[-1].append(value_531)
                                                                                                                value_532 = fn_t2p_rt_css_animation_values_ts_fill_1715_e0580cbd30(state, value_531)
                                                                                                                value_529 = value_532
                                                                                                            if value_529:
                                                                                                                try:
                                                                                                                    value_533 = None
                                                                                                                    try:
                                                                                                                        value_535 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                                                        if value_535 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_536 = value_535.get()
                                                                                                                        value_534 = value_536
                                                                                                                    except PortableFault as value_537:
                                                                                                                        value_533 = value_537
                                                                                                                        value_534 = None
                                                                                                                    value_538 = local_t2p_l6804_82fd8cc327_513
                                                                                                                    if value_533 is not None:
                                                                                                                        raise value_533
                                                                                                                    value_534._cell(5).value = value_538
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                            else:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_539 = local_t2p_l6777_3badb8e59a_10
                                                                                                                    value_540 = value_539 == "animation-play-state"
                                                                                                                    value_541 = value_540
                                                                                                                    if value_540:
                                                                                                                        value_542 = local_t2p_l6804_82fd8cc327_513
                                                                                                                        value_543 = value_542 == "paused"
                                                                                                                        value_544 = value_543
                                                                                                                        if not value_543:
                                                                                                                            value_545 = local_t2p_l6804_82fd8cc327_513
                                                                                                                            value_546 = value_545 == "running"
                                                                                                                            value_544 = value_546
                                                                                                                        value_541 = value_544
                                                                                                                    if value_541:
                                                                                                                        try:
                                                                                                                            value_547 = None
                                                                                                                            try:
                                                                                                                                value_549 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                                                                if value_549 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_550 = value_549.get()
                                                                                                                                value_548 = value_550
                                                                                                                            except PortableFault as value_551:
                                                                                                                                value_547 = value_551
                                                                                                                                value_548 = None
                                                                                                                            value_552 = local_t2p_l6804_82fd8cc327_513
                                                                                                                            value_553 = value_552 == "paused"
                                                                                                                            if value_547 is not None:
                                                                                                                                raise value_547
                                                                                                                            value_548._cell(7).value = value_553
                                                                                                                        finally:
                                                                                                                            if _stmt_heap.tables:
                                                                                                                                _stmt_heap.work += 1
                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                    _stmt_heap.collect()
                                                                                                                    else:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_554 = local_t2p_l6777_3badb8e59a_10
                                                                                                                            value_555 = value_554 == "animation-timing-function"
                                                                                                                            value_556 = value_555
                                                                                                                            if value_555:
                                                                                                                                value_557 = local_t2p_l6804_82fd8cc327_513
                                                                                                                                value_558 = _Cell(value_557)
                                                                                                                                _stmt_stack[-1].append(value_558)
                                                                                                                                value_559 = fn_t2p_rt_css_animation_values_ts_easing_18_ec876df60c(state, value_558)
                                                                                                                                value_556 = value_559
                                                                                                                            if value_556:
                                                                                                                                try:
                                                                                                                                    value_560 = None
                                                                                                                                    try:
                                                                                                                                        value_562 = local_t2p_l6784_8d8cc91eef_114.get()
                                                                                                                                        if value_562 is None:
                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                        value_563 = value_562.get()
                                                                                                                                        value_561 = value_563
                                                                                                                                    except PortableFault as value_564:
                                                                                                                                        value_560 = value_564
                                                                                                                                        value_561 = None
                                                                                                                                    value_565 = local_t2p_l6804_82fd8cc327_513
                                                                                                                                    if value_560 is not None:
                                                                                                                                        raise value_560
                                                                                                                                    value_561._cell(6).value = value_565
                                                                                                                                finally:
                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                            _stmt_heap.collect()
                                                                                                                            else:
                                                                                                                                try:
                                                                                                                                    value_566 = None
                                                                                                                                    try:
                                                                                                                                        value_568 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                                                                        if value_568 is None:
                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                        value_569 = value_568.get()
                                                                                                                                        value_567 = value_569
                                                                                                                                    except PortableFault as value_570:
                                                                                                                                        value_566 = value_570
                                                                                                                                        value_567 = None
                                                                                                                                    if value_566 is not None:
                                                                                                                                        raise value_566
                                                                                                                                    value_567._cell(0).value = False
                                                                                                                                finally:
                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                            _stmt_heap.collect()
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_571 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                                                                    _stmt_stack[-1].append(value_571)
                                                                                                                                    raise _Return(value_571)
                                                                                            value_505()
                                                                                        else:
                                                                                            def value_572():
                                                                                                nonlocal local_t2p_l6777_3badb8e59a_10, local_t2p_l6783_b335603ffc_104, local_t2p_l6786_37456cbd10_137, local_t2p_l6787_aa661f5638_138, local_t2p_l6788_8d1a899eb0_139, local_t2p_l6789_c6459b6493_140, local_t2p_l6790_b871c60107_141, local_t2p_l6791_26c51cb836_142, local_t2p_l6792_0ed0ad922a_143, local_t2p_l6793_1c0e22e31b_160, local_t2p_l6794_9d541281ad_176, local_t2p_l6795_df4334e230_183
                                                                                                try:
                                                                                                    value_573 = None
                                                                                                    try:
                                                                                                        value_575 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                                        if value_575 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_576 = value_575.get()
                                                                                                        value_574 = value_576
                                                                                                    except PortableFault as value_577:
                                                                                                        value_573 = value_577
                                                                                                        value_574 = None
                                                                                                    if value_573 is not None:
                                                                                                        raise value_573
                                                                                                    value_574._cell(0).value = False
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_578 = local_t2p_l6781_354a4ac9a3_25.get()
                                                                                                    _stmt_stack[-1].append(value_578)
                                                                                                    raise _Return(value_578)
                                                                                            value_572()
                                                value_170()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_579():
                                                    nonlocal local_t2p_l6777_3badb8e59a_10, local_t2p_l6783_b335603ffc_104, local_t2p_l6786_37456cbd10_137, local_t2p_l6787_aa661f5638_138, local_t2p_l6788_8d1a899eb0_139, local_t2p_l6789_c6459b6493_140, local_t2p_l6790_b871c60107_141, local_t2p_l6791_26c51cb836_142, local_t2p_l6792_0ed0ad922a_143, local_t2p_l6793_1c0e22e31b_160
                                                    try:
                                                        value_580 = local_t2p_l6793_1c0e22e31b_160
                                                        value_581 = value_580 + 1.0
                                                        local_t2p_l6793_1c0e22e31b_160 = value_581
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_579()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_582 = local_t2p_l6781_354a4ac9a3_25.get()
                                    _stmt_stack[-1].append(value_582)
                                    if value_582 is None:
                                        raise PortableFault(1, None)
                                    value_583 = value_582.get()
                                    _stmt_stack[-1].append(value_583)
                                    value_584 = (value_583._fields[2].get() if value_583._addressed & (1 << 2) else value_583._fields[2])
                                    _stmt_stack[-1].append(value_584)
                                    if value_584 is None:
                                        raise PortableFault(1, None)
                                    value_585 = value_584.get()
                                    _stmt_stack[-1].append(value_585)
                                    value_586 = local_t2p_l6784_8d8cc91eef_114.get()
                                    _stmt_stack[-1].append(value_586)
                                    value_587 = value_585.capacity
                                    try:
                                        value_585.cells.append(_Cell(value_586))
                                        value_588 = len(value_585.cells)
                                        value_585.capacity = value_587 if value_588 <= value_587 else max(value_588, max(1, value_587 * 2))
                                        if value_585.capacity != value_587:
                                            value_585.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_589 = local_t2p_l6783_b335603ffc_104
                                value_590 = value_589 + 1.0
                                local_t2p_l6783_b335603ffc_104 = value_590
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
                value_591 = local_t2p_l6781_354a4ac9a3_25.get()
                _roots.operands[0].append(value_591)
                return value_591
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

def fn_t2p_rt_css_animation_values_ts_cssAnimat_c6592efd69(state, local_t2p_l6805_a99046025e_0) -> bool:
    "Generated function: fn_t2p_rt_css_animation_values_ts_cssAnimat_c6592efd69"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l6805_a99046025e_0.get()
            value_3 = value_2 == "animation"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l6805_a99046025e_0.get()
                value_6 = value_5 == "animation-name"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l6805_a99046025e_0.get()
                value_9 = value_8 == "animation-duration"
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l6805_a99046025e_0.get()
                value_12 = value_11 == "animation-delay"
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l6805_a99046025e_0.get()
                value_15 = value_14 == "animation-iteration-count"
                value_13 = value_15
            value_16 = value_13
            if not value_13:
                value_17 = local_t2p_l6805_a99046025e_0.get()
                value_18 = value_17 == "animation-direction"
                value_16 = value_18
            value_19 = value_16
            if not value_16:
                value_20 = local_t2p_l6805_a99046025e_0.get()
                value_21 = value_20 == "animation-fill-mode"
                value_19 = value_21
            value_22 = value_19
            if not value_19:
                value_23 = local_t2p_l6805_a99046025e_0.get()
                value_24 = value_23 == "animation-play-state"
                value_22 = value_24
            value_25 = value_22
            if not value_22:
                value_26 = local_t2p_l6805_a99046025e_0.get()
                value_27 = value_26 == "animation-timing-function"
                value_25 = value_27
            _leaf_result = value_25
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l6805_a99046025e_0, _leaf_result))
