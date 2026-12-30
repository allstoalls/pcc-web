# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_css_selectors_ts_CssWeight_545____3f1cab3f5e(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f73656c6563746f72735f7473_s4373735765696768745f353435"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_ids_23466067f6(self):
        return self._cell(0)

    @property
    def _slot_classes_7b3bb6b022(self):
        return self._cell(1)

    @property
    def _slot_types_8d8460221b(self):
        return self._cell(2)

class Type_t2p_rt_css_selectors_ts_CssSelectorObser_0aadd1d6ee(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f73656c6563746f72735f7473_s43737353656c6563746f724f62736572766174696f6e5f363133"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_known_7117fff2d0(self):
        return self._cell(0)

    @property
    def _slot_hover_7c8b29e7dc(self):
        return self._cell(1)

    @property
    def _slot_focus_c51faa1485(self):
        return self._cell(2)

    @property
    def _slot_focusVisible_87d80ce457(self):
        return self._cell(3)

    @property
    def _slot_active_9687961165(self):
        return self._cell(4)

class Type_t2p_rt_css_selectors_ts_CssAttributeRead_5c93ae61dd(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f73656c6563746f72735f7473_s437373417474726962757465526561645f32383233"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(1)

    @property
    def _slot_revision_2b214ddf33(self):
        return self._cell(2)

class Type_t2p_rt_css_selectors_ts_CssSelectorReads_a92d504744(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f73656c6563746f72735f7473_s43737353656c6563746f7252656164735f32383938"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_subject_a9491f4c1b(self):
        return self._cell(0)

    @property
    def _slot_attributes_f1b4db36f9(self):
        return self._cell(1)

def fn_t2p_rt_css_selectors_ts_cssMatchesObserv_1032a649bf(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, local_t2p_l5_b0cb50bf84_2, local_t2p_l6_67104717c4_3, local_t2p_l7_cf2c831fd4_4) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssMatchesObserv_1032a649bf"
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, local_t2p_l5_b0cb50bf84_2, local_t2p_l6_67104717c4_3, local_t2p_l7_cf2c831fd4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                local_t2p_l8_73d7c64049_6 = value_6
                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = local_t2p_l7_cf2c831fd4_4.get()
                state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.value = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l3_4724bf89c3_0.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = local_t2p_l4_683efe3e44_1.get()
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l5_b0cb50bf84_2.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l6_67104717c4_3.get()
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = fn_t2p_rt_css_selectors_ts_cssMatches_9531__b9b48cc5cf(state, value_12, value_14, value_16, value_18)
                            raise _Return(value_19)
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
                    except _Thrown as value_10:
                        raise
                except BaseException as value_10:
                    value_9 = value_10
                if not isinstance(value_9, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_9):
                            try:
                                value_20 = local_t2p_l8_73d7c64049_6
                                state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.value = value_20
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_10:
                        value_9 = value_10
                if value_9 is not None:
                    raise value_9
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

def fn_t2p_rt_css_selectors_ts_cssWeightGreater_b7b2f6e7b5(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssWeightGreater_b7b2f6e7b5"
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = local_t2p_l10_bfb1783f2d_1.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                value_9 = value_5 != value_8
                if value_9:
                    value_11 = local_t2p_l9_48b1474cb7_0.get()
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                    value_14 = local_t2p_l10_bfb1783f2d_1.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    value_17 = value_13 > value_16
                    value_10 = value_17
                else:
                    value_18 = local_t2p_l9_48b1474cb7_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                    value_21 = local_t2p_l10_bfb1783f2d_1.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                    value_24 = value_20 != value_23
                    if value_24:
                        value_26 = local_t2p_l9_48b1474cb7_0.get()
                        _stmt_stack[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                        value_29 = local_t2p_l10_bfb1783f2d_1.get()
                        _stmt_stack[-1].append(value_29)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                        value_32 = value_28 > value_31
                        value_25 = value_32
                    else:
                        value_33 = local_t2p_l9_48b1474cb7_0.get()
                        _stmt_stack[-1].append(value_33)
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                        value_36 = local_t2p_l10_bfb1783f2d_1.get()
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
                        value_39 = value_35 > value_38
                        value_25 = value_39
                    value_10 = value_25
                return value_10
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

_linked_fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53 = False
def fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53(state, local_t2p_l11_3de17e38ad_0) -> str:
    "Generated function: fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53"
    global _linked_fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53 = True
    with state._heap.frame(state, (local_t2p_l11_3de17e38ad_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l11_3de17e38ad_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l12_ce5cecb714_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l12_ce5cecb714_5)
                    value_8 = value_7
                local_t2p_l13_7c5e0b83ce_8 = value_8
                _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_8)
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
                    local_t2p_l14_1e0578a88a_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l14_1e0578a88a_9
                            value_12 = local_t2p_l13_7c5e0b83ce_8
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
                                value_19 = local_t2p_l13_7c5e0b83ce_8
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l14_1e0578a88a_9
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
                                value_26 = value_25
                                if not value_25:
                                    value_27 = local_t2p_l13_7c5e0b83ce_8
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l14_1e0578a88a_9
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
                                    value_32 = value_28.cells[value_31].get()
                                    value_33 = value_32 == 124.0
                                    value_26 = value_33
                                if value_26:
                                    with _roots.heap.statement_context:
                                        value_34 = _Cell("t2p: escaped or namespace CSS selectors require their original matching profile")
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_34)
                                        _stmt_stack[-1].append(value_35)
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
                                value_36 = local_t2p_l14_1e0578a88a_9
                                value_37 = value_36 + 1.0
                                local_t2p_l14_1e0578a88a_9 = value_37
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
                value_38 = local_t2p_l11_3de17e38ad_0.get()
                return value_38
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

def fn_t2p_rt_css_selectors_ts_whitespace_1664__67d4cf7a6b(state, local_t2p_l15_c11a0aeb31_0) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_whitespace_1664__67d4cf7a6b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l15_c11a0aeb31_0.get()
            value_3 = value_2 == 9.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l15_c11a0aeb31_0.get()
                value_6 = value_5 == 10.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l15_c11a0aeb31_0.get()
                value_9 = value_8 == 12.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l15_c11a0aeb31_0.get()
                value_12 = value_11 == 13.0
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l15_c11a0aeb31_0.get()
                value_15 = value_14 == 32.0
                value_13 = value_15
            _leaf_result = value_13
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l15_c11a0aeb31_0, _leaf_result))

def fn_t2p_rt_css_selectors_ts_word_1773____ba2cdd4f93(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_word_1773____ba2cdd4f93"
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l16_0ee134e0ea_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l18_8601e4b9fd_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l18_8601e4b9fd_6)
                    value_9 = value_8
                local_t2p_l19_4c1a73dcb3_9 = value_9
                _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_9)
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
                local_t2p_l20_414de710bd_10 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l21_5df930dc86_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l21_5df930dc86_11
                            value_14 = local_t2p_l19_4c1a73dcb3_9
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 <= value_18
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l21_5df930dc86_11
                                value_22 = local_t2p_l19_4c1a73dcb3_9
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = len(value_23.cells)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                value_26 = float(value_25)
                                value_27 = value_21 == value_26
                                value_28 = value_27
                                if not value_27:
                                    value_29 = local_t2p_l19_4c1a73dcb3_9
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l21_5df930dc86_11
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
                                    value_34 = value_30.cells[value_33].get()
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = fn_t2p_rt_css_selectors_ts_whitespace_1664__67d4cf7a6b(state, value_35)
                                    value_28 = value_36
                                if value_28:
                                    with _roots.heap.statement_context:
                                        value_37 = local_t2p_l21_5df930dc86_11
                                        value_38 = local_t2p_l20_414de710bd_10
                                        value_39 = value_37 > value_38
                                        value_40 = value_39
                                        if value_39:
                                            value_41 = local_t2p_l19_4c1a73dcb3_9
                                            if value_41 is None:
                                                raise PortableFault(1, None)
                                            value_42 = value_41.get()
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = local_t2p_l20_414de710bd_10
                                            value_44 = value_43
                                            if math.isnan(value_44):
                                                value_44 = 0
                                            elif math.isinf(value_44):
                                                value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                            else:
                                                value_44 = int(value_44)
                                            value_45 = int(value_44) & ((1 << 64) - 1)
                                            value_46 = local_t2p_l21_5df930dc86_11
                                            value_47 = value_46
                                            if math.isnan(value_47):
                                                value_47 = 0
                                            elif math.isinf(value_47):
                                                value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                            else:
                                                value_47 = int(value_47)
                                            value_48 = int(value_47) & ((1 << 64) - 1)
                                            if value_45 < 0 or value_48 < value_45 or value_48 > len(value_42.cells):
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_49 = _roots.keep(bytearray())
                                            for value_50 in range(value_45, value_48):
                                                value_51 = _roots.keep(value_42.cells[value_50].get())
                                                if not (0 <= value_51 <= 65535) or int(value_51) != value_51:
                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                value_52 = int(value_51)
                                                value_49.append(value_52 & 255)
                                                value_49.append(value_52 >> 8)
                                            try:
                                                value_53 = value_49.decode('utf-16-le')
                                            except UnicodeDecodeError:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_54 = local_t2p_l17_abcbcd630c_1.get()
                                            value_55 = value_53 == value_54
                                            value_40 = value_55
                                        if value_40:
                                            def value_56():
                                                nonlocal local_t2p_l20_414de710bd_10, local_t2p_l21_5df930dc86_11
                                                with _roots.heap.statement_context:
                                                    raise _Return(True)
                                            value_56()
                                        else:
                                            pass
                                    try:
                                        value_57 = local_t2p_l21_5df930dc86_11
                                        value_58 = value_57 + 1.0
                                        local_t2p_l20_414de710bd_10 = value_58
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
                                value_59 = local_t2p_l21_5df930dc86_11
                                value_60 = value_59 + 1.0
                                local_t2p_l21_5df930dc86_11 = value_60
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
                return False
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

def fn_t2p_rt_css_selectors_ts_part_2049____af0c2ce5ea(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_part_2049____af0c2ce5ea"
    with state._heap.frame(state, (local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24_80c640f929_2.get()
                value_5 = value_4 == "="
                if value_5:
                    try:
                        value_6 = local_t2p_l22_ac72df1520_0.get()
                        value_7 = local_t2p_l23_70c7383ef8_1.get()
                        value_8 = value_6 == value_7
                        return value_8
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
                value_9 = local_t2p_l24_80c640f929_2.get()
                value_10 = value_9 == "~="
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l23_70c7383ef8_1.get()
                        value_12 = value_11 != ""
                        value_13 = value_12
                        if value_12:
                            value_14 = local_t2p_l22_ac72df1520_0.get()
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l23_70c7383ef8_1.get()
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = fn_t2p_rt_css_selectors_ts_word_1773____ba2cdd4f93(state, value_15, value_17)
                            value_13 = value_18
                        return value_13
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
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l22_ac72df1520_0.get()
                        value_20 = value_19.encode('utf-16-le')
                        def value_21(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_22 = value_21(value_20)
                        local_t2p_l25_e68f9c066f_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l25_e68f9c066f_22)
                    value_25 = value_24
                local_t2p_l26_3953cfda15_25 = _roots.bind(_Cell(value_25))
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
                        value_27 = local_t2p_l23_70c7383ef8_1.get()
                        value_28 = value_27.encode('utf-16-le')
                        def value_29(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_30 = value_29(value_28)
                        local_t2p_l27_bbe1d21ecf_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l27_bbe1d21ecf_30)
                    value_33 = value_32
                local_t2p_l28_fa5f01525c_33 = _roots.bind(_Cell(value_33))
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
                value_35 = local_t2p_l28_fa5f01525c_33.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = len(value_36.cells)
                value_38 = int(value_37) & ((1 << 64) - 1)
                value_39 = float(value_38)
                value_40 = value_39 == 0.0
                if value_40:
                    try:
                        value_41 = local_t2p_l24_80c640f929_2.get()
                        value_42 = value_41 == "|="
                        value_43 = value_42
                        if value_42:
                            value_44 = local_t2p_l26_3953cfda15_25.get()
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.get()
                            value_46 = len(value_45.cells)
                            value_47 = int(value_46) & ((1 << 64) - 1)
                            value_48 = float(value_47)
                            value_49 = value_48 == 0.0
                            value_50 = value_49
                            if not value_49:
                                value_51 = local_t2p_l26_3953cfda15_25.get()
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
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
                                value_56 = value_55 == 45.0
                                value_50 = value_56
                            value_43 = value_50
                        return value_43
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
                value_57 = local_t2p_l28_fa5f01525c_33.get()
                _stmt_stack[-1].append(value_57)
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                _stmt_stack[-1].append(value_58)
                value_59 = len(value_58.cells)
                value_60 = int(value_59) & ((1 << 64) - 1)
                value_61 = float(value_60)
                value_62 = local_t2p_l26_3953cfda15_25.get()
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = len(value_63.cells)
                value_65 = int(value_64) & ((1 << 64) - 1)
                value_66 = float(value_65)
                value_67 = value_61 > value_66
                if value_67:
                    try:
                        return False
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
                local_t2p_l29_4c5d1997b2_67 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_69 = local_t2p_l26_3953cfda15_25.get()
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                value_71 = len(value_70.cells)
                value_72 = int(value_71) & ((1 << 64) - 1)
                value_73 = float(value_72)
                value_74 = local_t2p_l28_fa5f01525c_33.get()
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                value_76 = len(value_75.cells)
                value_77 = int(value_76) & ((1 << 64) - 1)
                value_78 = float(value_77)
                value_79 = value_73 - value_78
                local_t2p_l30_f4b3324412_79 = value_79
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l24_80c640f929_2.get()
                value_82 = value_81 == "^="
                value_83 = value_82
                if not value_82:
                    value_84 = local_t2p_l24_80c640f929_2.get()
                    value_85 = value_84 == "|="
                    value_83 = value_85
                if value_83:
                    try:
                        local_t2p_l30_f4b3324412_79 = 0.0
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
                value_86 = local_t2p_l24_80c640f929_2.get()
                value_87 = value_86 == "$="
                if value_87:
                    try:
                        value_88 = local_t2p_l30_f4b3324412_79
                        local_t2p_l29_4c5d1997b2_67 = value_88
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
                value_89 = local_t2p_l30_f4b3324412_79
                value_90 = value_89 < 0.0
                if value_90:
                    try:
                        return False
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
                try:
                    value_91 = local_t2p_l29_4c5d1997b2_67
                    local_t2p_l31_c45a39a612_91 = value_91
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_93 = local_t2p_l31_c45a39a612_91
                            value_94 = local_t2p_l30_f4b3324412_79
                            value_95 = value_93 <= value_94
                            value_96 = value_95
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_96:
                            break
                        try:
                            try:
                                local_t2p_l32_adacdc6612_96 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l33_2273933e52_97 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_99 = local_t2p_l33_2273933e52_97
                                            value_100 = local_t2p_l28_fa5f01525c_33.get()
                                            if value_100 is None:
                                                raise PortableFault(1, None)
                                            value_101 = value_100.get()
                                            value_102 = len(value_101.cells)
                                            value_103 = int(value_102) & ((1 << 64) - 1)
                                            value_104 = float(value_103)
                                            value_105 = value_99 < value_104
                                            value_106 = value_105
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_106:
                                            break
                                        try:
                                            def value_107():
                                                nonlocal local_t2p_l29_4c5d1997b2_67, local_t2p_l30_f4b3324412_79, local_t2p_l31_c45a39a612_91, local_t2p_l32_adacdc6612_96, local_t2p_l33_2273933e52_97
                                                with _roots.heap.statement_context:
                                                    value_108 = local_t2p_l26_3953cfda15_25.get()
                                                    _stmt_stack[-1].append(value_108)
                                                    if value_108 is None:
                                                        raise PortableFault(1, None)
                                                    value_109 = value_108.get()
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = local_t2p_l31_c45a39a612_91
                                                    value_111 = local_t2p_l33_2273933e52_97
                                                    value_112 = value_110 + value_111
                                                    value_113 = value_112
                                                    if math.isnan(value_113):
                                                        value_113 = 0
                                                    elif math.isinf(value_113):
                                                        value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                                                    else:
                                                        value_113 = int(value_113)
                                                    value_114 = int(value_113) & ((1 << 64) - 1)
                                                    if value_114 < 0 or value_114 >= len(value_109.cells):
                                                        raise PortableFault(1, None)
                                                    value_115 = value_109.cells[value_114].get()
                                                    value_116 = local_t2p_l28_fa5f01525c_33.get()
                                                    _stmt_stack[-1].append(value_116)
                                                    if value_116 is None:
                                                        raise PortableFault(1, None)
                                                    value_117 = value_116.get()
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = local_t2p_l33_2273933e52_97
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
                                                    value_122 = value_115 != value_121
                                                    if value_122:
                                                        try:
                                                            local_t2p_l32_adacdc6612_96 = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_107()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_123():
                                                nonlocal local_t2p_l29_4c5d1997b2_67, local_t2p_l30_f4b3324412_79, local_t2p_l31_c45a39a612_91, local_t2p_l32_adacdc6612_96, local_t2p_l33_2273933e52_97
                                                try:
                                                    value_124 = local_t2p_l33_2273933e52_97
                                                    value_125 = value_124 + 1.0
                                                    local_t2p_l33_2273933e52_97 = value_125
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_123()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_126 = local_t2p_l32_adacdc6612_96
                                value_127 = value_126
                                if value_126:
                                    value_128 = local_t2p_l24_80c640f929_2.get()
                                    value_129 = value_128 != "|="
                                    value_130 = value_129
                                    if not value_129:
                                        value_131 = local_t2p_l26_3953cfda15_25.get()
                                        _stmt_stack[-1].append(value_131)
                                        if value_131 is None:
                                            raise PortableFault(1, None)
                                        value_132 = value_131.get()
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = len(value_132.cells)
                                        value_134 = int(value_133) & ((1 << 64) - 1)
                                        value_135 = float(value_134)
                                        value_136 = local_t2p_l28_fa5f01525c_33.get()
                                        _stmt_stack[-1].append(value_136)
                                        if value_136 is None:
                                            raise PortableFault(1, None)
                                        value_137 = value_136.get()
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = len(value_137.cells)
                                        value_139 = int(value_138) & ((1 << 64) - 1)
                                        value_140 = float(value_139)
                                        value_141 = value_135 == value_140
                                        value_130 = value_141
                                    value_142 = value_130
                                    if not value_130:
                                        value_143 = local_t2p_l26_3953cfda15_25.get()
                                        _stmt_stack[-1].append(value_143)
                                        if value_143 is None:
                                            raise PortableFault(1, None)
                                        value_144 = value_143.get()
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = local_t2p_l28_fa5f01525c_33.get()
                                        _stmt_stack[-1].append(value_145)
                                        if value_145 is None:
                                            raise PortableFault(1, None)
                                        value_146 = value_145.get()
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = len(value_146.cells)
                                        value_148 = int(value_147) & ((1 << 64) - 1)
                                        value_149 = float(value_148)
                                        value_150 = value_149
                                        if math.isnan(value_150):
                                            value_150 = 0
                                        elif math.isinf(value_150):
                                            value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                                        else:
                                            value_150 = int(value_150)
                                        value_151 = int(value_150) & ((1 << 64) - 1)
                                        if value_151 < 0 or value_151 >= len(value_144.cells):
                                            raise PortableFault(1, None)
                                        value_152 = value_144.cells[value_151].get()
                                        value_153 = value_152 == 45.0
                                        value_142 = value_153
                                    value_127 = value_142
                                if value_127:
                                    try:
                                        return True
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
                                value_154 = local_t2p_l31_c45a39a612_91
                                value_155 = value_154 + 1.0
                                local_t2p_l31_c45a39a612_91 = value_155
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
                return False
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

_linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b = False
def fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1) -> str:
    "Generated function: fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b"
    global _linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b, unit_0e067794d24b
    if not _linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        _linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b = True
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l35_b2aa569bbd_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l34_ff37ecc8ca_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l35_b2aa569bbd_1.get()
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_7, value_9)
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                    value_13 = value_12 == "null"
                    value_5 = value_13
                if value_5:
                    value_14 = ""
                else:
                    value_15 = local_t2p_l34_ff37ecc8ca_0.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l35_b2aa569bbd_1.get()
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35(state, value_16, value_18)
                    value_14 = value_19
                return value_14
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

def fn_t2p_rt_css_selectors_ts_cssWithSelectorR_e9258ff9f3(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1) -> str:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssWithSelectorR_e9258ff9f3"
    with state._heap.frame(state, (local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.get()
                local_t2p_l38_1ba6fabe56_3 = value_3
                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_3)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l36_817f2a98e4_0.get()
                state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.value = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_8 = local_t2p_l37_91a9f6584d_1.get()
                            _stmt_stack[-1].append(value_8)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.invoke()
                            raise _Return(value_9)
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
                    except _Thrown as value_7:
                        raise
                except BaseException as value_7:
                    value_6 = value_7
                if not isinstance(value_6, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_6):
                            try:
                                value_10 = local_t2p_l38_1ba6fabe56_3
                                state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.value = value_10
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_7:
                        value_6 = value_7
                if value_6 is not None:
                    raise value_6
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

_linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4 = False
def fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2):
    "Generated function: fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4"
    global _linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4 = True
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                value_7 = value_6 >= 0.0
                value_8 = value_7
                if value_7:
                    value_9 = local_t2p_l40_8779ef86a9_1.get()
                    value_10 = state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                    value_13 = value_9 != value_12
                    value_8 = value_13
                if value_8:
                    try:
                        local_t2p_l42_cf6373f4d7_13 = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l43_afdf41e8b9_14 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_16 = local_t2p_l43_afdf41e8b9_14
                                    value_17 = state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = len(value_20.cells)
                                    value_22 = int(value_21) & ((1 << 64) - 1)
                                    value_23 = float(value_22)
                                    value_24 = value_16 < value_23
                                    value_25 = value_24
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_25:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_26 = state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.get()
                                            if value_26 is None:
                                                raise PortableFault(1, None)
                                            value_27 = value_26.get()
                                            value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                                            if value_28 is None:
                                                raise PortableFault(1, None)
                                            value_29 = value_28.get()
                                            value_30 = local_t2p_l43_afdf41e8b9_14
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
                                            value_33 = value_29.cells[value_32].get()
                                            local_t2p_l44_98e87f3811_33 = value_33
                                            _roots.scopes[-1].append(local_t2p_l44_98e87f3811_33)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_35 = local_t2p_l44_98e87f3811_33
                                            if value_35 is None:
                                                raise PortableFault(1, None)
                                            value_36 = value_35.get()
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                            value_38 = local_t2p_l40_8779ef86a9_1.get()
                                            value_39 = value_37 == value_38
                                            value_40 = value_39
                                            if value_39:
                                                value_41 = local_t2p_l44_98e87f3811_33
                                                if value_41 is None:
                                                    raise PortableFault(1, None)
                                                value_42 = value_41.get()
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                                                value_44 = local_t2p_l41_2e65edf862_2.get()
                                                value_45 = value_43 == value_44
                                                value_40 = value_45
                                            if value_40:
                                                def value_46():
                                                    nonlocal local_t2p_l42_cf6373f4d7_13, local_t2p_l43_afdf41e8b9_14
                                                    try:
                                                        local_t2p_l42_cf6373f4d7_13 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                value_46()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_47 = local_t2p_l43_afdf41e8b9_14
                                        value_48 = value_47 + 1.0
                                        local_t2p_l43_afdf41e8b9_14 = value_48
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
                        value_49 = local_t2p_l42_cf6373f4d7_13
                        value_50 = not (value_49)
                        if value_50:
                            _stmt_stack.append([])
                            try:
                                value_51 = state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.get()
                                _stmt_stack[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                                _stmt_stack[-1].append(value_53)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _stmt_stack[-1].append(value_54)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_55 = local_t2p_l40_8779ef86a9_1.get()
                                        value_56 = local_t2p_l41_2e65edf862_2.get()
                                        value_57 = local_t2p_l39_f5e4bdac94_0.get()
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = local_t2p_l40_8779ef86a9_1.get()
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = local_t2p_l41_2e65edf862_2.get()
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomAttributeRev_3abf667d6b(state, value_58, value_60, value_62)
                                        value_64 = _roots.keep(Type_t2p_rt_css_selectors_ts_CssAttributeRead_5c93ae61dd(value_55, value_56, value_63))
                                        local_t2p_l45_43479e4ff3_64 = _roots.bind(_Cell(value_64))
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
                                    value_66 = _roots.keep(local_t2p_l45_43479e4ff3_64)
                                    value_67 = value_66
                                value_68 = value_54.capacity
                                try:
                                    value_54.cells.append(_Cell(value_67))
                                    value_69 = len(value_54.cells)
                                    value_54.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                                    if value_54.capacity != value_68:
                                        value_54.owner = object()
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
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l40_8779ef86a9_1.get()
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l41_2e65edf862_2.get()
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_71, value_73, value_75)
                _stmt_stack[-1].append(value_76)
                _roots.operands[0].append(value_76)
                return value_76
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

_linked_fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d = False
def fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d"
    global _linked_fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d, unit_0e067794d24b, unit_ac73ed8aef22, unit_bc6bfd611a40, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d = True
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l47_e24738c294_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("name")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_8, value_10, value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("name")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_6, value_13, value_14)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53(state, value_16)
                local_t2p_l50_a93244f920_17 = value_17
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
                value_19 = local_t2p_l48_6e13c3f6c3_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l49_dfa465f779_3.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l48_6e13c3f6c3_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l49_dfa465f779_3.get()
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_24, value_26)
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[3].get() if value_28._addressed & (1 << 3) else value_28._fields[3])
                value_30 = value_29 == "http://www.w3.org/1999/xhtml"
                if value_30:
                    value_32 = local_t2p_l50_a93244f920_17
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_33)
                    value_31 = value_34
                else:
                    value_35 = local_t2p_l50_a93244f920_17
                    value_31 = value_35
                value_36 = _Cell(value_31)
                _stmt_stack[-1].append(value_36)
                value_37 = fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4(state, value_20, value_22, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l51_495981ac44_37 = value_37
                _roots.scopes[-1].append(local_t2p_l51_495981ac44_37)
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
                value_39 = local_t2p_l51_495981ac44_37
                value_40 = value_39.tag
                value_41 = value_40 != 4
                if value_41:
                    try:
                        return False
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
                value_42 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l47_e24738c294_1.get()
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("matcher")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_45, value_47, value_48)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b(state, value_43, value_50)
                local_t2p_l52_4223434bf1_51 = value_51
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
                value_53 = local_t2p_l52_4223434bf1_51
                value_54 = value_53 == ""
                if value_54:
                    try:
                        return True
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
                value_55 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l47_e24738c294_1.get()
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("value")
                _stmt_stack[-1].append(value_59)
                value_60 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_56, value_58, value_59)
                local_t2p_l53_5fc9cb59f5_60 = value_60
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
                value_62 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l53_5fc9cb59f5_60
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("type")
                _stmt_stack[-1].append(value_66)
                value_67 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_63, value_65, value_66)
                local_t2p_l54_0591951947_67 = value_67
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
                value_69 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l53_5fc9cb59f5_60
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l54_0591951947_67
                value_74 = value_73 == "String"
                if value_74:
                    value_75 = "value"
                else:
                    value_75 = "name"
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_70, value_72, value_76)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53(state, value_78)
                local_t2p_l55_88de113ff7_79 = value_79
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
                value_81 = local_t2p_l51_495981ac44_37
                if value_81.tag != 4:
                    raise PortableFault(1, None)
                value_82 = value_81._read(0)
                local_t2p_l56_3eec12e389_82 = value_82
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l47_e24738c294_1.get()
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("flags")
                _stmt_stack[-1].append(value_90)
                value_91 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_87, value_89, value_90)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b(state, value_85, value_92)
                local_t2p_l57_b6d032597d_93 = value_93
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
                value_95 = local_t2p_l57_b6d032597d_93
                value_96 = value_95 == "i"
                value_97 = value_96
                if not value_96:
                    value_98 = local_t2p_l57_b6d032597d_93
                    value_99 = value_98 == "I"
                    value_97 = value_99
                if value_97:
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l56_3eec12e389_82
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_101)
                        local_t2p_l56_3eec12e389_82 = value_102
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
                        value_103 = local_t2p_l55_88de113ff7_79
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_104)
                        local_t2p_l55_88de113ff7_79 = value_105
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
                        value_106 = local_t2p_l57_b6d032597d_93
                        value_107 = value_106 != ""
                        value_108 = value_107
                        if value_107:
                            value_109 = local_t2p_l57_b6d032597d_93
                            value_110 = value_109 != "s"
                            value_108 = value_110
                        value_111 = value_108
                        if value_108:
                            value_112 = local_t2p_l57_b6d032597d_93
                            value_113 = value_112 != "S"
                            value_111 = value_113
                        if value_111:
                            _stmt_stack.append([])
                            try:
                                value_114 = _Cell("t2p: CSS attribute comparison flags require their native profile")
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_114)
                                _stmt_stack[-1].append(value_115)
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
                value_116 = local_t2p_l52_4223434bf1_51
                value_117 = value_116 != "="
                value_118 = value_117
                if value_117:
                    value_119 = local_t2p_l52_4223434bf1_51
                    value_120 = value_119 != "~="
                    value_118 = value_120
                value_121 = value_118
                if value_118:
                    value_122 = local_t2p_l52_4223434bf1_51
                    value_123 = value_122 != "|="
                    value_121 = value_123
                value_124 = value_121
                if value_121:
                    value_125 = local_t2p_l52_4223434bf1_51
                    value_126 = value_125 != "^="
                    value_124 = value_126
                value_127 = value_124
                if value_124:
                    value_128 = local_t2p_l52_4223434bf1_51
                    value_129 = value_128 != "$="
                    value_127 = value_129
                value_130 = value_127
                if value_127:
                    value_131 = local_t2p_l52_4223434bf1_51
                    value_132 = value_131 != "*="
                    value_130 = value_132
                if value_130:
                    _stmt_stack.append([])
                    try:
                        value_133 = _Cell("t2p: unknown native CSS attribute matcher")
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_133)
                        _stmt_stack[-1].append(value_134)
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
                value_135 = local_t2p_l56_3eec12e389_82
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = local_t2p_l55_88de113ff7_79
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l52_4223434bf1_51
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = fn_t2p_rt_css_selectors_ts_part_2049____af0c2ce5ea(state, value_136, value_138, value_140)
                return value_141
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

_linked_fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f = False
def fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f(state, local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1, local_t2p_l60_9f8a8b22eb_2, local_t2p_l61_2f58a2b6a6_3) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f"
    global _linked_fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f, unit_0e067794d24b, unit_ac73ed8aef22, unit_bc6bfd611a40, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f = True
    with state._heap.frame(state, (local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1, local_t2p_l60_9f8a8b22eb_2, local_t2p_l61_2f58a2b6a6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l60_9f8a8b22eb_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l61_2f58a2b6a6_3.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l62_b3013a9588_9 = _roots.bind(_Cell(value_9))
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
                value_11 = local_t2p_l58_6c79e4146d_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l59_1390630493_1.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("type")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_12, value_14, value_15)
                local_t2p_l63_db453540ac_16 = value_16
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
                value_18 = local_t2p_l63_db453540ac_16
                value_19 = value_18 == "TypeSelector"
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l58_6c79e4146d_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l59_1390630493_1.get()
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("name")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_21, value_23, value_24)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53(state, value_26)
                        local_t2p_l64_adcd6ff785_27 = value_27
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
                        value_29 = local_t2p_l64_adcd6ff785_27
                        value_30 = value_29 == "*"
                        value_31 = value_30
                        if not value_30:
                            value_32 = local_t2p_l62_b3013a9588_9.get()
                            _stmt_stack[-1].append(value_32)
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                            value_35 = local_t2p_l62_b3013a9588_9.get()
                            _stmt_stack[-1].append(value_35)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
                            value_38 = value_37 == "http://www.w3.org/1999/xhtml"
                            if value_38:
                                value_40 = local_t2p_l64_adcd6ff785_27
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_41)
                                value_39 = value_42
                            else:
                                value_43 = local_t2p_l64_adcd6ff785_27
                                value_39 = value_43
                            value_44 = value_34 == value_39
                            value_31 = value_44
                        return value_31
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
                value_45 = local_t2p_l63_db453540ac_16
                value_46 = value_45 == "ClassSelector"
                value_47 = value_46
                if not value_46:
                    value_48 = local_t2p_l63_db453540ac_16
                    value_49 = value_48 == "IdSelector"
                    value_47 = value_49
                if value_47:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_50 = local_t2p_l60_9f8a8b22eb_2.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l61_2f58a2b6a6_3.get()
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l63_db453540ac_16
                            value_55 = value_54 == "ClassSelector"
                            if value_55:
                                value_56 = "class"
                            else:
                                value_56 = "id"
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4(state, value_51, value_53, value_57)
                            _stmt_stack[-1].append(value_58)
                            local_t2p_l65_f9c133897b_58 = value_58
                            _roots.scopes[-1].append(local_t2p_l65_f9c133897b_58)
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
                            value_60 = local_t2p_l58_6c79e4146d_0.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l59_1390630493_1.get()
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("name")
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_61, value_63, value_64)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53(state, value_66)
                            local_t2p_l66_5e235f308e_67 = value_67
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
                            value_69 = local_t2p_l65_f9c133897b_58
                            value_70 = value_69.tag
                            value_71 = value_70 == 4
                            value_72 = value_71
                            if value_71:
                                value_73 = local_t2p_l63_db453540ac_16
                                value_74 = value_73 == "ClassSelector"
                                if value_74:
                                    value_76 = local_t2p_l65_f9c133897b_58
                                    if value_76.tag != 4:
                                        raise PortableFault(1, None)
                                    value_77 = value_76._read(0)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l66_5e235f308e_67
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = fn_t2p_rt_css_selectors_ts_word_1773____ba2cdd4f93(state, value_78, value_80)
                                    value_75 = value_81
                                else:
                                    value_82 = local_t2p_l65_f9c133897b_58
                                    if value_82.tag != 4:
                                        raise PortableFault(1, None)
                                    value_83 = value_82._read(0)
                                    value_84 = local_t2p_l66_5e235f308e_67
                                    value_85 = value_83 == value_84
                                    value_75 = value_85
                                value_72 = value_75
                            return value_72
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
                value_86 = local_t2p_l63_db453540ac_16
                value_87 = value_86 == "AttributeSelector"
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l58_6c79e4146d_0.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l59_1390630493_1.get()
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l60_9f8a8b22eb_2.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = local_t2p_l61_2f58a2b6a6_3.get()
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d(state, value_89, value_91, value_93, value_95)
                        return value_96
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
                value_97 = local_t2p_l63_db453540ac_16
                value_98 = value_97 == "PseudoElementSelector"
                if value_98:
                    _stmt_stack.append([])
                    try:
                        value_99 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                        _stmt_stack[-1].append(value_99)
                        if value_99 is None:
                            raise PortableFault(1, None)
                        value_100 = value_99.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                        if value_101:
                            try:
                                return False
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
                        value_102 = _Cell("t2p: CSS pseudo-element selection requires its generated element owner")
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_102)
                        _stmt_stack[-1].append(value_103)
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
                value_104 = local_t2p_l63_db453540ac_16
                value_105 = value_104 == "PseudoClassSelector"
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_106 = local_t2p_l58_6c79e4146d_0.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l59_1390630493_1.get()
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("name")
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_107, value_109, value_110)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_112)
                        local_t2p_l67_c324e1f797_113 = value_113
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
                        value_115 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                        _stmt_stack[-1].append(value_115)
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_116 = value_115.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = (value_116._fields[0].get() if value_116._addressed & (1 << 0) else value_116._fields[0])
                        if value_117:
                            _stmt_stack.append([])
                            try:
                                value_118 = local_t2p_l67_c324e1f797_113
                                value_119 = value_118 == "before"
                                value_120 = value_119
                                if not value_119:
                                    value_121 = local_t2p_l67_c324e1f797_113
                                    value_122 = value_121 == "after"
                                    value_120 = value_122
                                value_123 = value_120
                                if not value_120:
                                    value_124 = local_t2p_l67_c324e1f797_113
                                    value_125 = value_124 == "first-line"
                                    value_123 = value_125
                                value_126 = value_123
                                if not value_123:
                                    value_127 = local_t2p_l67_c324e1f797_113
                                    value_128 = value_127 == "first-letter"
                                    value_126 = value_128
                                if value_126:
                                    try:
                                        return False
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
                                value_129 = local_t2p_l67_c324e1f797_113
                                value_130 = value_129 == "hover"
                                if value_130:
                                    try:
                                        value_131 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                                        if value_131 is None:
                                            raise PortableFault(1, None)
                                        value_132 = value_131.get()
                                        value_133 = (value_132._fields[1].get() if value_132._addressed & (1 << 1) else value_132._fields[1])
                                        local_t2p_l68_7c1e8a52bd_133 = value_133
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_135 = local_t2p_l68_7c1e8a52bd_133
                                                value_136 = value_135 >= 0.0
                                                value_137 = value_136
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_137:
                                                break
                                            try:
                                                def value_138():
                                                    nonlocal local_t2p_l63_db453540ac_16, local_t2p_l67_c324e1f797_113, local_t2p_l68_7c1e8a52bd_133
                                                    with _roots.heap.statement_context:
                                                        value_139 = local_t2p_l68_7c1e8a52bd_133
                                                        value_140 = local_t2p_l61_2f58a2b6a6_3.get()
                                                        value_141 = value_139 == value_140
                                                        if value_141:
                                                            with _roots.heap.statement_context:
                                                                return (True,)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_142 = local_t2p_l60_9f8a8b22eb_2.get()
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell(value_142)
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = local_t2p_l68_7c1e8a52bd_133
                                                        value_145 = _Cell(value_144)
                                                        _stmt_stack[-1].append(value_145)
                                                        value_146 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_143, value_145)
                                                        _stmt_stack[-1].append(value_146)
                                                        if value_146 is None:
                                                            raise PortableFault(1, None)
                                                        value_147 = value_146.get()
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = (value_147._fields[5].get() if value_147._addressed & (1 << 5) else value_147._fields[5])
                                                        local_t2p_l68_7c1e8a52bd_133 = value_148
                                                _forwarded = value_138()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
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
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_149 = local_t2p_l67_c324e1f797_113
                                value_150 = value_149 == "active"
                                if value_150:
                                    try:
                                        value_151 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                                        if value_151 is None:
                                            raise PortableFault(1, None)
                                        value_152 = value_151.get()
                                        value_153 = (value_152._fields[4].get() if value_152._addressed & (1 << 4) else value_152._fields[4])
                                        value_154 = local_t2p_l61_2f58a2b6a6_3.get()
                                        value_155 = value_153 == value_154
                                        return value_155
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
                                value_156 = local_t2p_l67_c324e1f797_113
                                value_157 = value_156 == "focus"
                                if value_157:
                                    try:
                                        value_158 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                                        if value_158 is None:
                                            raise PortableFault(1, None)
                                        value_159 = value_158.get()
                                        value_160 = (value_159._fields[2].get() if value_159._addressed & (1 << 2) else value_159._fields[2])
                                        value_161 = local_t2p_l61_2f58a2b6a6_3.get()
                                        value_162 = value_160 == value_161
                                        return value_162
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
                                value_163 = local_t2p_l67_c324e1f797_113
                                value_164 = value_163 == "focus-visible"
                                if value_164:
                                    try:
                                        value_165 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                                        if value_165 is None:
                                            raise PortableFault(1, None)
                                        value_166 = value_165.get()
                                        value_167 = (value_166._fields[2].get() if value_166._addressed & (1 << 2) else value_166._fields[2])
                                        value_168 = local_t2p_l61_2f58a2b6a6_3.get()
                                        value_169 = value_167 == value_168
                                        value_170 = value_169
                                        if value_169:
                                            value_171 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                                            if value_171 is None:
                                                raise PortableFault(1, None)
                                            value_172 = value_171.get()
                                            value_173 = (value_172._fields[3].get() if value_172._addressed & (1 << 3) else value_172._fields[3])
                                            value_170 = value_173
                                        return value_170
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
                                value_174 = local_t2p_l67_c324e1f797_113
                                value_175 = value_174 == "disabled"
                                value_176 = value_175
                                if not value_175:
                                    value_177 = local_t2p_l67_c324e1f797_113
                                    value_178 = value_177 == "enabled"
                                    value_176 = value_178
                                if value_176:
                                    try:
                                        value_179 = local_t2p_l62_b3013a9588_9.get()
                                        if value_179 is None:
                                            raise PortableFault(1, None)
                                        value_180 = value_179.get()
                                        value_181 = (value_180._fields[2].get() if value_180._addressed & (1 << 2) else value_180._fields[2])
                                        value_182 = value_181 == "button"
                                        value_183 = value_182
                                        if not value_182:
                                            value_184 = local_t2p_l62_b3013a9588_9.get()
                                            if value_184 is None:
                                                raise PortableFault(1, None)
                                            value_185 = value_184.get()
                                            value_186 = (value_185._fields[2].get() if value_185._addressed & (1 << 2) else value_185._fields[2])
                                            value_187 = value_186 == "input"
                                            value_183 = value_187
                                        value_188 = value_183
                                        if not value_183:
                                            value_189 = local_t2p_l62_b3013a9588_9.get()
                                            if value_189 is None:
                                                raise PortableFault(1, None)
                                            value_190 = value_189.get()
                                            value_191 = (value_190._fields[2].get() if value_190._addressed & (1 << 2) else value_190._fields[2])
                                            value_192 = value_191 == "select"
                                            value_188 = value_192
                                        value_193 = value_188
                                        if not value_188:
                                            value_194 = local_t2p_l62_b3013a9588_9.get()
                                            if value_194 is None:
                                                raise PortableFault(1, None)
                                            value_195 = value_194.get()
                                            value_196 = (value_195._fields[2].get() if value_195._addressed & (1 << 2) else value_195._fields[2])
                                            value_197 = value_196 == "textarea"
                                            value_193 = value_197
                                        value_198 = value_193
                                        if not value_193:
                                            value_199 = local_t2p_l62_b3013a9588_9.get()
                                            if value_199 is None:
                                                raise PortableFault(1, None)
                                            value_200 = value_199.get()
                                            value_201 = (value_200._fields[2].get() if value_200._addressed & (1 << 2) else value_200._fields[2])
                                            value_202 = value_201 == "option"
                                            value_198 = value_202
                                        value_203 = value_198
                                        if not value_198:
                                            value_204 = local_t2p_l62_b3013a9588_9.get()
                                            if value_204 is None:
                                                raise PortableFault(1, None)
                                            value_205 = value_204.get()
                                            value_206 = (value_205._fields[2].get() if value_205._addressed & (1 << 2) else value_205._fields[2])
                                            value_207 = value_206 == "optgroup"
                                            value_203 = value_207
                                        value_208 = value_203
                                        if not value_203:
                                            value_209 = local_t2p_l62_b3013a9588_9.get()
                                            if value_209 is None:
                                                raise PortableFault(1, None)
                                            value_210 = value_209.get()
                                            value_211 = (value_210._fields[2].get() if value_210._addressed & (1 << 2) else value_210._fields[2])
                                            value_212 = value_211 == "fieldset"
                                            value_208 = value_212
                                        local_t2p_l69_b7c6e616fa_212 = value_208
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_214 = local_t2p_l69_b7c6e616fa_212
                                        value_215 = not (value_214)
                                        if value_215:
                                            def value_216():
                                                nonlocal local_t2p_l63_db453540ac_16, local_t2p_l67_c324e1f797_113, local_t2p_l69_b7c6e616fa_212
                                                _stmt_stack.append([])
                                                try:
                                                    return (False,)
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
                                            _forwarded = value_216()
                                            if _forwarded is not None:
                                                return _forwarded[0]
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
                                        value_217 = local_t2p_l60_9f8a8b22eb_2.get()
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = _Cell(value_217)
                                        _stmt_stack[-1].append(value_218)
                                        value_219 = local_t2p_l61_2f58a2b6a6_3.get()
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = _Cell("disabled")
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4(state, value_218, value_220, value_221)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = value_222.tag
                                        value_224 = value_223 == 4
                                        local_t2p_l70_df915044d4_224 = value_224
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
                                        value_226 = local_t2p_l62_b3013a9588_9.get()
                                        if value_226 is None:
                                            raise PortableFault(1, None)
                                        value_227 = value_226.get()
                                        value_228 = (value_227._fields[5].get() if value_227._addressed & (1 << 5) else value_227._fields[5])
                                        local_t2p_l71_410ee583b3_228 = value_228
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_230 = local_t2p_l71_410ee583b3_228
                                                value_231 = value_230 >= 0.0
                                                value_232 = value_231
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_232:
                                                break
                                            try:
                                                def value_233():
                                                    nonlocal local_t2p_l63_db453540ac_16, local_t2p_l67_c324e1f797_113, local_t2p_l69_b7c6e616fa_212, local_t2p_l70_df915044d4_224, local_t2p_l71_410ee583b3_228
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_234 = local_t2p_l60_9f8a8b22eb_2.get()
                                                            _stmt_stack[-1].append(value_234)
                                                            value_235 = _Cell(value_234)
                                                            _stmt_stack[-1].append(value_235)
                                                            value_236 = local_t2p_l71_410ee583b3_228
                                                            value_237 = _Cell(value_236)
                                                            _stmt_stack[-1].append(value_237)
                                                            value_238 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_235, value_237)
                                                            _stmt_stack[-1].append(value_238)
                                                            local_t2p_l72_8a8b358134_238 = value_238
                                                            _roots.scopes[-1].append(local_t2p_l72_8a8b358134_238)
                                                        with _roots.heap.statement_context:
                                                            value_240 = local_t2p_l72_8a8b358134_238
                                                            if value_240 is None:
                                                                raise PortableFault(1, None)
                                                            value_241 = value_240.get()
                                                            _stmt_stack[-1].append(value_241)
                                                            value_242 = (value_241._fields[2].get() if value_241._addressed & (1 << 2) else value_241._fields[2])
                                                            value_243 = value_242 == "fieldset"
                                                            value_244 = value_243
                                                            if value_243:
                                                                value_245 = local_t2p_l60_9f8a8b22eb_2.get()
                                                                _stmt_stack[-1].append(value_245)
                                                                value_246 = _Cell(value_245)
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = local_t2p_l71_410ee583b3_228
                                                                value_248 = _Cell(value_247)
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = _Cell("disabled")
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4(state, value_246, value_248, value_249)
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = value_250.tag
                                                                value_252 = value_251 == 4
                                                                value_244 = value_252
                                                            if value_244:
                                                                with _roots.heap.statement_context:
                                                                    value_253 = _Cell("t2p: inherited fieldset disabled state requires its first-legend rule")
                                                                    _stmt_stack[-1].append(value_253)
                                                                    value_254 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_253)
                                                                    _stmt_stack[-1].append(value_254)
                                                            else:
                                                                pass
                                                        try:
                                                            value_255 = local_t2p_l72_8a8b358134_238
                                                            if value_255 is None:
                                                                raise PortableFault(1, None)
                                                            value_256 = value_255.get()
                                                            value_257 = (value_256._fields[5].get() if value_256._addressed & (1 << 5) else value_256._fields[5])
                                                            local_t2p_l71_410ee583b3_228 = value_257
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                value_233()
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
                                    _stmt_stack.append([])
                                    try:
                                        value_258 = local_t2p_l67_c324e1f797_113
                                        value_259 = value_258 == "disabled"
                                        if value_259:
                                            value_261 = local_t2p_l70_df915044d4_224
                                            value_260 = value_261
                                        else:
                                            value_262 = local_t2p_l70_df915044d4_224
                                            value_263 = not (value_262)
                                            value_260 = value_263
                                        return value_260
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
                            with _roots.heap.statement_context:
                                value_264 = local_t2p_l67_c324e1f797_113
                                value_265 = value_264 == "lang"
                                if value_265:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_266 = local_t2p_l58_6c79e4146d_0.get()
                                            _stmt_stack[-1].append(value_266)
                                            value_267 = _Cell(value_266)
                                            _stmt_stack[-1].append(value_267)
                                            value_268 = local_t2p_l58_6c79e4146d_0.get()
                                            _stmt_stack[-1].append(value_268)
                                            value_269 = _Cell(value_268)
                                            _stmt_stack[-1].append(value_269)
                                            value_270 = local_t2p_l59_1390630493_1.get()
                                            value_271 = _Cell(value_270)
                                            _stmt_stack[-1].append(value_271)
                                            value_272 = _Cell("children")
                                            _stmt_stack[-1].append(value_272)
                                            value_273 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_269, value_271, value_272)
                                            value_274 = _Cell(value_273)
                                            _stmt_stack[-1].append(value_274)
                                            value_275 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_267, value_274)
                                            _stmt_stack[-1].append(value_275)
                                            local_t2p_l73_0c46b7f83c_275 = value_275
                                            _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_275)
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
                                            value_277 = local_t2p_l73_0c46b7f83c_275
                                            if value_277 is None:
                                                raise PortableFault(1, None)
                                            value_278 = value_277.get()
                                            _stmt_stack[-1].append(value_278)
                                            value_279 = len(value_278.cells)
                                            value_280 = int(value_279) & ((1 << 64) - 1)
                                            value_281 = float(value_280)
                                            value_282 = value_281 != 1.0
                                            if value_282:
                                                def value_283():
                                                    nonlocal local_t2p_l63_db453540ac_16, local_t2p_l67_c324e1f797_113
                                                    with _roots.heap.statement_context:
                                                        value_284 = _Cell("t2p: language selector lists require their native matching profile")
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_284)
                                                        _stmt_stack[-1].append(value_285)
                                                value_283()
                                            else:
                                                pass
                                        try:
                                            value_286 = local_t2p_l73_0c46b7f83c_275
                                            if value_286 is None:
                                                raise PortableFault(1, None)
                                            value_287 = value_286.get()
                                            value_288 = 0.0
                                            if math.isnan(value_288):
                                                value_288 = 0
                                            elif math.isinf(value_288):
                                                value_288 = ((1 << 64) - 1) if value_288 > 0 else 0
                                            else:
                                                value_288 = int(value_288)
                                            value_289 = int(value_288) & ((1 << 64) - 1)
                                            if value_289 < 0 or value_289 >= len(value_287.cells):
                                                raise PortableFault(1, None)
                                            value_290 = value_287.cells[value_289].get()
                                            local_t2p_l74_dfd2936577_290 = value_290
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_292 = local_t2p_l58_6c79e4146d_0.get()
                                            _stmt_stack[-1].append(value_292)
                                            value_293 = _Cell(value_292)
                                            _stmt_stack[-1].append(value_293)
                                            value_294 = local_t2p_l74_dfd2936577_290
                                            value_295 = _Cell(value_294)
                                            _stmt_stack[-1].append(value_295)
                                            value_296 = _Cell("type")
                                            _stmt_stack[-1].append(value_296)
                                            value_297 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_293, value_295, value_296)
                                            local_t2p_l75_8904cfc5f1_297 = value_297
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
                                            value_299 = local_t2p_l58_6c79e4146d_0.get()
                                            _stmt_stack[-1].append(value_299)
                                            value_300 = _Cell(value_299)
                                            _stmt_stack[-1].append(value_300)
                                            value_301 = local_t2p_l74_dfd2936577_290
                                            value_302 = _Cell(value_301)
                                            _stmt_stack[-1].append(value_302)
                                            value_303 = local_t2p_l75_8904cfc5f1_297
                                            value_304 = value_303 == "String"
                                            if value_304:
                                                value_305 = "value"
                                            else:
                                                value_305 = "name"
                                            value_306 = _Cell(value_305)
                                            _stmt_stack[-1].append(value_306)
                                            value_307 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_300, value_302, value_306)
                                            value_308 = _Cell(value_307)
                                            _stmt_stack[-1].append(value_308)
                                            value_309 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_308)
                                            local_t2p_l76_7abea40ec6_309 = value_309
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
                                            value_311 = local_t2p_l61_2f58a2b6a6_3.get()
                                            local_t2p_l77_93acd82ba8_311 = value_311
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            while True:
                                                try:
                                                    value_313 = local_t2p_l77_93acd82ba8_311
                                                    value_314 = value_313 >= 0.0
                                                    value_315 = value_314
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                if not value_315:
                                                    break
                                                try:
                                                    def value_316():
                                                        nonlocal local_t2p_l63_db453540ac_16, local_t2p_l67_c324e1f797_113, local_t2p_l74_dfd2936577_290, local_t2p_l75_8904cfc5f1_297, local_t2p_l76_7abea40ec6_309, local_t2p_l77_93acd82ba8_311
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_317 = local_t2p_l60_9f8a8b22eb_2.get()
                                                                _stmt_stack[-1].append(value_317)
                                                                value_318 = _Cell(value_317)
                                                                _stmt_stack[-1].append(value_318)
                                                                value_319 = local_t2p_l77_93acd82ba8_311
                                                                value_320 = _Cell(value_319)
                                                                _stmt_stack[-1].append(value_320)
                                                                value_321 = _Cell("lang")
                                                                _stmt_stack[-1].append(value_321)
                                                                value_322 = fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4(state, value_318, value_320, value_321)
                                                                _stmt_stack[-1].append(value_322)
                                                                local_t2p_l78_74f2c69a00_322 = value_322
                                                                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_322)
                                                            with _roots.heap.statement_context:
                                                                value_324 = local_t2p_l78_74f2c69a00_322
                                                                value_325 = value_324.tag
                                                                value_326 = value_325 == 4
                                                                if value_326:
                                                                    with _roots.heap.statement_context:
                                                                        value_327 = local_t2p_l78_74f2c69a00_322
                                                                        if value_327.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_328 = value_327._read(0)
                                                                        value_329 = _Cell(value_328)
                                                                        _stmt_stack[-1].append(value_329)
                                                                        value_330 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_329)
                                                                        value_331 = _Cell(value_330)
                                                                        _stmt_stack[-1].append(value_331)
                                                                        value_332 = local_t2p_l76_7abea40ec6_309
                                                                        value_333 = _Cell(value_332)
                                                                        _stmt_stack[-1].append(value_333)
                                                                        value_334 = _Cell("|=")
                                                                        _stmt_stack[-1].append(value_334)
                                                                        value_335 = fn_t2p_rt_css_selectors_ts_part_2049____af0c2ce5ea(state, value_331, value_333, value_334)
                                                                        return (value_335,)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_336 = local_t2p_l60_9f8a8b22eb_2.get()
                                                                _stmt_stack[-1].append(value_336)
                                                                value_337 = _Cell(value_336)
                                                                _stmt_stack[-1].append(value_337)
                                                                value_338 = local_t2p_l77_93acd82ba8_311
                                                                value_339 = _Cell(value_338)
                                                                _stmt_stack[-1].append(value_339)
                                                                value_340 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_337, value_339)
                                                                _stmt_stack[-1].append(value_340)
                                                                if value_340 is None:
                                                                    raise PortableFault(1, None)
                                                                value_341 = value_340.get()
                                                                _stmt_stack[-1].append(value_341)
                                                                value_342 = (value_341._fields[5].get() if value_341._addressed & (1 << 5) else value_341._fields[5])
                                                                local_t2p_l77_93acd82ba8_311 = value_342
                                                    _forwarded = value_316()
                                                    if _forwarded is not None:
                                                        return _forwarded[0]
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
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    pass
                        else:
                            pass
                    _stmt_stack.append([])
                    try:
                        value_343 = local_t2p_l67_c324e1f797_113
                        value_344 = value_343 == "root"
                        if value_344:
                            try:
                                value_345 = local_t2p_l62_b3013a9588_9.get()
                                if value_345 is None:
                                    raise PortableFault(1, None)
                                value_346 = value_345.get()
                                value_347 = (value_346._fields[5].get() if value_346._addressed & (1 << 5) else value_346._fields[5])
                                value_348 = value_347 == 0.0
                                return value_348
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
                        value_349 = local_t2p_l67_c324e1f797_113
                        value_350 = value_349 == "empty"
                        if value_350:
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l79_e582939d8a_350 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_352 = local_t2p_l79_e582939d8a_350
                                            value_353 = local_t2p_l62_b3013a9588_9.get()
                                            if value_353 is None:
                                                raise PortableFault(1, None)
                                            value_354 = value_353.get()
                                            value_355 = (value_354._fields[6].get() if value_354._addressed & (1 << 6) else value_354._fields[6])
                                            if value_355 is None:
                                                raise PortableFault(1, None)
                                            value_356 = value_355.get()
                                            value_357 = len(value_356.cells)
                                            value_358 = int(value_357) & ((1 << 64) - 1)
                                            value_359 = float(value_358)
                                            value_360 = value_352 < value_359
                                            value_361 = value_360
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_361:
                                            break
                                        try:
                                            def value_362():
                                                nonlocal local_t2p_l63_db453540ac_16, local_t2p_l67_c324e1f797_113, local_t2p_l79_e582939d8a_350
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_363 = local_t2p_l60_9f8a8b22eb_2.get()
                                                        _stmt_stack[-1].append(value_363)
                                                        value_364 = _Cell(value_363)
                                                        _stmt_stack[-1].append(value_364)
                                                        value_365 = local_t2p_l62_b3013a9588_9.get()
                                                        _stmt_stack[-1].append(value_365)
                                                        if value_365 is None:
                                                            raise PortableFault(1, None)
                                                        value_366 = value_365.get()
                                                        _stmt_stack[-1].append(value_366)
                                                        value_367 = (value_366._fields[6].get() if value_366._addressed & (1 << 6) else value_366._fields[6])
                                                        _stmt_stack[-1].append(value_367)
                                                        if value_367 is None:
                                                            raise PortableFault(1, None)
                                                        value_368 = value_367.get()
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = local_t2p_l79_e582939d8a_350
                                                        value_370 = value_369
                                                        if math.isnan(value_370):
                                                            value_370 = 0
                                                        elif math.isinf(value_370):
                                                            value_370 = ((1 << 64) - 1) if value_370 > 0 else 0
                                                        else:
                                                            value_370 = int(value_370)
                                                        value_371 = int(value_370) & ((1 << 64) - 1)
                                                        if value_371 < 0 or value_371 >= len(value_368.cells):
                                                            raise PortableFault(1, None)
                                                        value_372 = value_368.cells[value_371].get()
                                                        value_373 = _Cell(value_372)
                                                        _stmt_stack[-1].append(value_373)
                                                        value_374 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_364, value_373)
                                                        _stmt_stack[-1].append(value_374)
                                                        local_t2p_l80_57d75c6e32_374 = value_374
                                                        _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_374)
                                                    with _roots.heap.statement_context:
                                                        value_376 = local_t2p_l80_57d75c6e32_374
                                                        if value_376 is None:
                                                            raise PortableFault(1, None)
                                                        value_377 = value_376.get()
                                                        _stmt_stack[-1].append(value_377)
                                                        value_378 = (value_377._fields[2].get() if value_377._addressed & (1 << 2) else value_377._fields[2])
                                                        value_379 = value_378 != ""
                                                        value_380 = value_379
                                                        if not value_379:
                                                            value_381 = local_t2p_l80_57d75c6e32_374
                                                            if value_381 is None:
                                                                raise PortableFault(1, None)
                                                            value_382 = value_381.get()
                                                            _stmt_stack[-1].append(value_382)
                                                            value_383 = (value_382._fields[1].get() if value_382._addressed & (1 << 1) else value_382._fields[1])
                                                            value_384 = value_383 == "#text"
                                                            value_385 = value_384
                                                            if value_384:
                                                                value_386 = local_t2p_l80_57d75c6e32_374
                                                                if value_386 is None:
                                                                    raise PortableFault(1, None)
                                                                value_387 = value_386.get()
                                                                _stmt_stack[-1].append(value_387)
                                                                value_388 = (value_387._fields[4].get() if value_387._addressed & (1 << 4) else value_387._fields[4])
                                                                value_389 = value_388 != ""
                                                                value_385 = value_389
                                                            value_380 = value_385
                                                        if value_380:
                                                            with _roots.heap.statement_context:
                                                                return (False,)
                                                        else:
                                                            pass
                                            _forwarded = value_362()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_390():
                                                nonlocal local_t2p_l63_db453540ac_16, local_t2p_l67_c324e1f797_113, local_t2p_l79_e582939d8a_350
                                                try:
                                                    value_391 = local_t2p_l79_e582939d8a_350
                                                    value_392 = value_391 + 1.0
                                                    local_t2p_l79_e582939d8a_350 = value_392
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_390()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            try:
                                return True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    _stmt_stack.append([])
                    try:
                        value_393 = local_t2p_l67_c324e1f797_113
                        value_394 = value_393 == "not"
                        value_395 = value_394
                        if not value_394:
                            value_396 = local_t2p_l67_c324e1f797_113
                            value_397 = value_396 == "is"
                            value_395 = value_397
                        value_398 = value_395
                        if not value_395:
                            value_399 = local_t2p_l67_c324e1f797_113
                            value_400 = value_399 == "where"
                            value_398 = value_400
                        if value_398:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_401 = local_t2p_l58_6c79e4146d_0.get()
                                    _stmt_stack[-1].append(value_401)
                                    value_402 = _Cell(value_401)
                                    _stmt_stack[-1].append(value_402)
                                    value_403 = local_t2p_l58_6c79e4146d_0.get()
                                    _stmt_stack[-1].append(value_403)
                                    value_404 = _Cell(value_403)
                                    _stmt_stack[-1].append(value_404)
                                    value_405 = local_t2p_l59_1390630493_1.get()
                                    value_406 = _Cell(value_405)
                                    _stmt_stack[-1].append(value_406)
                                    value_407 = _Cell("children")
                                    _stmt_stack[-1].append(value_407)
                                    value_408 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_404, value_406, value_407)
                                    value_409 = _Cell(value_408)
                                    _stmt_stack[-1].append(value_409)
                                    value_410 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_402, value_409)
                                    _stmt_stack[-1].append(value_410)
                                    local_t2p_l81_ac80d6242e_410 = value_410
                                    _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_410)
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
                                    value_412 = local_t2p_l81_ac80d6242e_410
                                    if value_412 is None:
                                        raise PortableFault(1, None)
                                    value_413 = value_412.get()
                                    _stmt_stack[-1].append(value_413)
                                    value_414 = len(value_413.cells)
                                    value_415 = int(value_414) & ((1 << 64) - 1)
                                    value_416 = float(value_415)
                                    value_417 = value_416 != 1.0
                                    value_418 = value_417
                                    if not value_417:
                                        value_419 = local_t2p_l58_6c79e4146d_0.get()
                                        _stmt_stack[-1].append(value_419)
                                        value_420 = _Cell(value_419)
                                        _stmt_stack[-1].append(value_420)
                                        value_421 = local_t2p_l81_ac80d6242e_410
                                        if value_421 is None:
                                            raise PortableFault(1, None)
                                        value_422 = value_421.get()
                                        _stmt_stack[-1].append(value_422)
                                        value_423 = 0.0
                                        if math.isnan(value_423):
                                            value_423 = 0
                                        elif math.isinf(value_423):
                                            value_423 = ((1 << 64) - 1) if value_423 > 0 else 0
                                        else:
                                            value_423 = int(value_423)
                                        value_424 = int(value_423) & ((1 << 64) - 1)
                                        if value_424 < 0 or value_424 >= len(value_422.cells):
                                            raise PortableFault(1, None)
                                        value_425 = value_422.cells[value_424].get()
                                        value_426 = _Cell(value_425)
                                        _stmt_stack[-1].append(value_426)
                                        value_427 = _Cell("type")
                                        _stmt_stack[-1].append(value_427)
                                        value_428 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_420, value_426, value_427)
                                        value_429 = value_428 != "SelectorList"
                                        value_418 = value_429
                                    if value_418:
                                        def value_430():
                                            nonlocal local_t2p_l63_db453540ac_16, local_t2p_l67_c324e1f797_113
                                            _stmt_stack.append([])
                                            try:
                                                value_431 = _Cell("t2p: CSS selector function requires its original list")
                                                _stmt_stack[-1].append(value_431)
                                                value_432 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_431)
                                                _stmt_stack[-1].append(value_432)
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
                                        value_430()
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
                                    value_433 = local_t2p_l58_6c79e4146d_0.get()
                                    _stmt_stack[-1].append(value_433)
                                    value_434 = _Cell(value_433)
                                    _stmt_stack[-1].append(value_434)
                                    value_435 = local_t2p_l81_ac80d6242e_410
                                    if value_435 is None:
                                        raise PortableFault(1, None)
                                    value_436 = value_435.get()
                                    _stmt_stack[-1].append(value_436)
                                    value_437 = 0.0
                                    if math.isnan(value_437):
                                        value_437 = 0
                                    elif math.isinf(value_437):
                                        value_437 = ((1 << 64) - 1) if value_437 > 0 else 0
                                    else:
                                        value_437 = int(value_437)
                                    value_438 = int(value_437) & ((1 << 64) - 1)
                                    if value_438 < 0 or value_438 >= len(value_436.cells):
                                        raise PortableFault(1, None)
                                    value_439 = value_436.cells[value_438].get()
                                    value_440 = _Cell(value_439)
                                    _stmt_stack[-1].append(value_440)
                                    value_441 = local_t2p_l60_9f8a8b22eb_2.get()
                                    _stmt_stack[-1].append(value_441)
                                    value_442 = _Cell(value_441)
                                    _stmt_stack[-1].append(value_442)
                                    value_443 = local_t2p_l61_2f58a2b6a6_3.get()
                                    value_444 = _Cell(value_443)
                                    _stmt_stack[-1].append(value_444)
                                    value_445 = fn_t2p_rt_css_selectors_ts_cssMatchesList_9_b1eef693d5(state, value_434, value_440, value_442, value_444)
                                    local_t2p_l82_620cd159b2_445 = value_445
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
                                    value_447 = local_t2p_l67_c324e1f797_113
                                    value_448 = value_447 == "not"
                                    if value_448:
                                        value_450 = local_t2p_l82_620cd159b2_445
                                        value_451 = not (value_450)
                                        value_449 = value_451
                                    else:
                                        value_452 = local_t2p_l82_620cd159b2_445
                                        value_449 = value_452
                                    return value_449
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
                        value_453 = local_t2p_l67_c324e1f797_113
                        value_454 = "t2p: CSS dynamic selector requires its original state: " + value_453
                        value_455 = _Cell(value_454)
                        _stmt_stack[-1].append(value_455)
                        value_456 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_455)
                        _stmt_stack[-1].append(value_456)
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
            _stmt_stack.append([])
            try:
                value_457 = local_t2p_l63_db453540ac_16
                value_458 = "t2p: CSS selector syntax is not admitted: " + value_457
                value_459 = _Cell(value_458)
                _stmt_stack[-1].append(value_459)
                value_460 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_459)
                _stmt_stack[-1].append(value_460)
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
                return False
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

_linked_fn_t2p_rt_css_selectors_ts_previous_8162____5f9d57e6f8 = False
def fn_t2p_rt_css_selectors_ts_previous_8162____5f9d57e6f8(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1) -> float:
    "Generated function: fn_t2p_rt_css_selectors_ts_previous_8162____5f9d57e6f8"
    global _linked_fn_t2p_rt_css_selectors_ts_previous_8162____5f9d57e6f8, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_selectors_ts_previous_8162____5f9d57e6f8:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_selectors_ts_previous_8162____5f9d57e6f8 = True
    with state._heap.frame(state, (local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l83_8862fa430a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l84_b80febd6a6_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l85_d19e62c43f_7 = value_7
                _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_7)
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
                value_9 = local_t2p_l85_d19e62c43f_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                value_12 = value_11 < 0.0
                if value_12:
                    try:
                        value_13 = -(1.0)
                        return value_13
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
                value_14 = local_t2p_l83_8862fa430a_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l85_d19e62c43f_7
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_15, value_19)
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
                _stmt_stack[-1].append(value_22)
                local_t2p_l86_e42fdd540d_22 = value_22
                _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_22)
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
                value_24 = -(1.0)
                local_t2p_l87_b8501ed3b0_24 = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l88_53a4f681e3_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_27 = local_t2p_l88_53a4f681e3_25
                            value_28 = local_t2p_l86_e42fdd540d_22
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_27 < value_32
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l86_e42fdd540d_22
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l88_53a4f681e3_25
                                value_38 = value_37
                                if math.isnan(value_38):
                                    value_38 = 0
                                elif math.isinf(value_38):
                                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                else:
                                    value_38 = int(value_38)
                                value_39 = int(value_38) & ((1 << 64) - 1)
                                if value_39 < 0 or value_39 >= len(value_36.cells):
                                    raise PortableFault(1, None)
                                value_40 = value_36.cells[value_39].get()
                                value_41 = local_t2p_l84_b80febd6a6_1.get()
                                value_42 = value_40 == value_41
                                if value_42:
                                    try:
                                        value_43 = local_t2p_l87_b8501ed3b0_24
                                        return value_43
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
                                value_44 = local_t2p_l83_8862fa430a_0.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l86_e42fdd540d_22
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l88_53a4f681e3_25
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
                                value_51 = value_47.cells[value_50].get()
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_45, value_52)
                                _stmt_stack[-1].append(value_53)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                                value_56 = value_55 != ""
                                if value_56:
                                    try:
                                        value_57 = local_t2p_l86_e42fdd540d_22
                                        if value_57 is None:
                                            raise PortableFault(1, None)
                                        value_58 = value_57.get()
                                        value_59 = local_t2p_l88_53a4f681e3_25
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
                                        value_62 = value_58.cells[value_61].get()
                                        local_t2p_l87_b8501ed3b0_24 = value_62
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
                                value_63 = local_t2p_l88_53a4f681e3_25
                                value_64 = value_63 + 1.0
                                local_t2p_l88_53a4f681e3_25 = value_64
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
                value_65 = -(1.0)
                return value_65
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

_linked_fn_t2p_rt_css_selectors_ts_matchAt_8492____5cc4cfcd2f = False
def fn_t2p_rt_css_selectors_ts_matchAt_8492____5cc4cfcd2f(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, local_t2p_l91_73f9084c56_2, local_t2p_l92_887e886a3b_3, local_t2p_l93_bae8f70828_4) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_matchAt_8492____5cc4cfcd2f"
    global _linked_fn_t2p_rt_css_selectors_ts_matchAt_8492____5cc4cfcd2f, unit_0e067794d24b, unit_ac73ed8aef22, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_selectors_ts_matchAt_8492____5cc4cfcd2f:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_selectors_ts_matchAt_8492____5cc4cfcd2f = True
    with state._heap.frame(state, (local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, local_t2p_l91_73f9084c56_2, local_t2p_l92_887e886a3b_3, local_t2p_l93_bae8f70828_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l93_bae8f70828_4.get()
                value_7 = value_6 < 0.0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l92_887e886a3b_3.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = local_t2p_l93_bae8f70828_4.get()
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_10, value_12)
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                    value_16 = value_15 == ""
                    value_8 = value_16
                if value_8:
                    try:
                        return False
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
                value_17 = local_t2p_l91_73f9084c56_2.get()
                local_t2p_l94_457d2acd90_17 = value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l94_457d2acd90_17
                        value_20 = value_19 > 0.0
                        value_21 = value_20
                        if value_20:
                            value_22 = local_t2p_l89_8ab40717a2_0.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l90_7eadb0def4_1.get()
                            _stmt_stack[-1].append(value_24)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l94_457d2acd90_17
                            value_27 = value_26 - 1.0
                            value_28 = value_27
                            if math.isnan(value_28):
                                value_28 = 0
                            elif math.isinf(value_28):
                                value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                            else:
                                value_28 = int(value_28)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            if value_29 < 0 or value_29 >= len(value_25.cells):
                                raise PortableFault(1, None)
                            value_30 = value_25.cells[value_29].get()
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("type")
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_23, value_31, value_32)
                            value_34 = value_33 != "Combinator"
                            value_21 = value_34
                        value_35 = value_21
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
                    if not value_35:
                        break
                    try:
                        try:
                            value_36 = local_t2p_l94_457d2acd90_17
                            value_37 = value_36 - 1.0
                            local_t2p_l94_457d2acd90_17 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
                    value_38 = local_t2p_l94_457d2acd90_17
                    local_t2p_l95_83189293b8_38 = value_38
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_40 = local_t2p_l95_83189293b8_38
                            value_41 = local_t2p_l91_73f9084c56_2.get()
                            value_42 = value_40 < value_41
                            value_43 = value_42
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_43:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l89_8ab40717a2_0.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l90_7eadb0def4_1.get()
                                _stmt_stack[-1].append(value_46)
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l95_83189293b8_38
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
                                value_51 = value_47.cells[value_50].get()
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l92_887e886a3b_3.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l93_bae8f70828_4.get()
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f(state, value_45, value_52, value_54, value_56)
                                value_58 = not (value_57)
                                if value_58:
                                    try:
                                        return False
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
                                value_59 = local_t2p_l95_83189293b8_38
                                value_60 = value_59 + 1.0
                                local_t2p_l95_83189293b8_38 = value_60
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
                value_61 = local_t2p_l94_457d2acd90_17
                value_62 = value_61 == 0.0
                if value_62:
                    try:
                        return True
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
                value_63 = local_t2p_l89_8ab40717a2_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l90_7eadb0def4_1.get()
                _stmt_stack[-1].append(value_65)
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l94_457d2acd90_17
                value_68 = value_67 - 1.0
                value_69 = value_68
                if math.isnan(value_69):
                    value_69 = 0
                elif math.isinf(value_69):
                    value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                else:
                    value_69 = int(value_69)
                value_70 = int(value_69) & ((1 << 64) - 1)
                if value_70 < 0 or value_70 >= len(value_66.cells):
                    raise PortableFault(1, None)
                value_71 = value_66.cells[value_70].get()
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("name")
                _stmt_stack[-1].append(value_73)
                value_74 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_64, value_72, value_73)
                local_t2p_l96_15cb31a92e_74 = value_74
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
                value_76 = local_t2p_l94_457d2acd90_17
                value_77 = value_76 - 1.0
                local_t2p_l97_710aa6b62f_77 = value_77
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l96_15cb31a92e_74
                value_80 = value_79 == ">"
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l89_8ab40717a2_0.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l90_7eadb0def4_1.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l97_710aa6b62f_77
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l92_887e886a3b_3.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l92_887e886a3b_3.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l93_bae8f70828_4.get()
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_90, value_92)
                        _stmt_stack[-1].append(value_93)
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = (value_94._fields[5].get() if value_94._addressed & (1 << 5) else value_94._fields[5])
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = fn_t2p_rt_css_selectors_ts_matchAt_8492____5cc4cfcd2f(state, value_82, value_84, value_86, value_88, value_96)
                        return value_97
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
                value_98 = local_t2p_l96_15cb31a92e_74
                value_99 = value_98 == " "
                if value_99:
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l92_887e886a3b_3.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l93_bae8f70828_4.get()
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_101, value_103)
                        _stmt_stack[-1].append(value_104)
                        if value_104 is None:
                            raise PortableFault(1, None)
                        value_105 = value_104.get()
                        _stmt_stack[-1].append(value_105)
                        value_106 = (value_105._fields[5].get() if value_105._addressed & (1 << 5) else value_105._fields[5])
                        local_t2p_l98_fb80d8a83a_106 = value_106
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
                        while True:
                            try:
                                value_108 = local_t2p_l98_fb80d8a83a_106
                                value_109 = value_108 >= 0.0
                                value_110 = value_109
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_110:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l89_8ab40717a2_0.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l90_7eadb0def4_1.get()
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = local_t2p_l97_710aa6b62f_77
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = local_t2p_l92_887e886a3b_3.get()
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l98_fb80d8a83a_106
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = fn_t2p_rt_css_selectors_ts_matchAt_8492____5cc4cfcd2f(state, value_112, value_114, value_116, value_118, value_120)
                                    if value_121:
                                        def value_122():
                                            nonlocal local_t2p_l94_457d2acd90_17, local_t2p_l96_15cb31a92e_74, local_t2p_l97_710aa6b62f_77, local_t2p_l98_fb80d8a83a_106
                                            with _roots.heap.statement_context:
                                                return (True,)
                                        _forwarded = value_122()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                    value_123 = local_t2p_l92_887e886a3b_3.get()
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l98_fb80d8a83a_106
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_124, value_126)
                                    _stmt_stack[-1].append(value_127)
                                    if value_127 is None:
                                        raise PortableFault(1, None)
                                    value_128 = value_127.get()
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = (value_128._fields[5].get() if value_128._addressed & (1 << 5) else value_128._fields[5])
                                    local_t2p_l98_fb80d8a83a_106 = value_129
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
                                pass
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
                    try:
                        return False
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
                value_130 = local_t2p_l96_15cb31a92e_74
                value_131 = value_130 == "+"
                if value_131:
                    _stmt_stack.append([])
                    try:
                        value_132 = local_t2p_l89_8ab40717a2_0.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = local_t2p_l90_7eadb0def4_1.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l97_710aa6b62f_77
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l92_887e886a3b_3.get()
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = local_t2p_l92_887e886a3b_3.get()
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = local_t2p_l93_bae8f70828_4.get()
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = fn_t2p_rt_css_selectors_ts_previous_8162____5f9d57e6f8(state, value_141, value_143)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = fn_t2p_rt_css_selectors_ts_matchAt_8492____5cc4cfcd2f(state, value_133, value_135, value_137, value_139, value_145)
                        return value_146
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
                value_147 = local_t2p_l96_15cb31a92e_74
                value_148 = value_147 == "~"
                if value_148:
                    _stmt_stack.append([])
                    try:
                        value_149 = local_t2p_l92_887e886a3b_3.get()
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = local_t2p_l93_bae8f70828_4.get()
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = fn_t2p_rt_css_selectors_ts_previous_8162____5f9d57e6f8(state, value_150, value_152)
                        local_t2p_l99_92f082e013_153 = value_153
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
                        while True:
                            try:
                                value_155 = local_t2p_l99_92f082e013_153
                                value_156 = value_155 >= 0.0
                                value_157 = value_156
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_157:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_158 = local_t2p_l89_8ab40717a2_0.get()
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = local_t2p_l90_7eadb0def4_1.get()
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = local_t2p_l97_710aa6b62f_77
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = local_t2p_l92_887e886a3b_3.get()
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = local_t2p_l99_92f082e013_153
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = fn_t2p_rt_css_selectors_ts_matchAt_8492____5cc4cfcd2f(state, value_159, value_161, value_163, value_165, value_167)
                                    if value_168:
                                        def value_169():
                                            nonlocal local_t2p_l94_457d2acd90_17, local_t2p_l96_15cb31a92e_74, local_t2p_l97_710aa6b62f_77, local_t2p_l99_92f082e013_153
                                            with _roots.heap.statement_context:
                                                return (True,)
                                        _forwarded = value_169()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                    value_170 = local_t2p_l92_887e886a3b_3.get()
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = local_t2p_l99_92f082e013_153
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = fn_t2p_rt_css_selectors_ts_previous_8162____5f9d57e6f8(state, value_171, value_173)
                                    local_t2p_l99_92f082e013_153 = value_174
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
                                pass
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
                    try:
                        return False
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
                value_175 = _Cell("t2p: CSS combinator requires its original protocol")
                _stmt_stack[-1].append(value_175)
                value_176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_175)
                _stmt_stack[-1].append(value_176)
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
                return False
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

_linked_fn_t2p_rt_css_selectors_ts_cssMatches_9531__b9b48cc5cf = False
def fn_t2p_rt_css_selectors_ts_cssMatches_9531__b9b48cc5cf(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, local_t2p_l103_c6600a5705_3) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssMatches_9531__b9b48cc5cf"
    global _linked_fn_t2p_rt_css_selectors_ts_cssMatches_9531__b9b48cc5cf, unit_0e067794d24b, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_css_selectors_ts_cssMatches_9531__b9b48cc5cf:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_css_selectors_ts_cssMatches_9531__b9b48cc5cf = True
    with state._heap.frame(state, (local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, local_t2p_l103_c6600a5705_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l102_cfdbf1cea5_2.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                value_8 = value_7 != "no-quirks"
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: CSS selector matching requires the admitted document mode")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_9)
                        _stmt_stack[-1].append(value_10)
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
                value_11 = local_t2p_l100_b145b592de_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l101_11840e347f_1.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("type")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_12, value_14, value_15)
                value_17 = value_16 != "Selector"
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: native CSS selector node missing")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_18)
                        _stmt_stack[-1].append(value_19)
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
                value_20 = local_t2p_l100_b145b592de_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l100_b145b592de_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l101_11840e347f_1.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("children")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_23, value_25, value_26)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_21, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l104_7e36effbcb_29 = value_29
                _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_29)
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
                value_31 = local_t2p_l104_7e36effbcb_29
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_35 != 0.0
                value_37 = value_36
                if value_36:
                    value_38 = local_t2p_l100_b145b592de_0.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l104_7e36effbcb_29
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l104_7e36effbcb_29
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = len(value_43.cells)
                    value_45 = int(value_44) & ((1 << 64) - 1)
                    value_46 = float(value_45)
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = local_t2p_l102_cfdbf1cea5_2.get()
                    _stmt_stack[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = local_t2p_l103_c6600a5705_3.get()
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = fn_t2p_rt_css_selectors_ts_matchAt_8492____5cc4cfcd2f(state, value_39, value_41, value_47, value_49, value_51)
                    value_37 = value_52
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

_linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_9_b1eef693d5 = False
def fn_t2p_rt_css_selectors_ts_cssMatchesList_9_b1eef693d5(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssMatchesList_9_b1eef693d5"
    global _linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_9_b1eef693d5, unit_0e067794d24b
    if not _linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_9_b1eef693d5:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        _linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_9_b1eef693d5 = True
    with state._heap.frame(state, (local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l105_94afa48e74_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l105_94afa48e74_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l106_ce297db04e_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("children")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_8, value_10, value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_6, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l109_9cb708f1bd_14 = value_14
                _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_14)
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
                    local_t2p_l110_ea352cdc7a_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l110_ea352cdc7a_15
                            value_18 = local_t2p_l109_9cb708f1bd_14
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l105_94afa48e74_0.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l109_9cb708f1bd_14
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l110_ea352cdc7a_15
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
                                value_32 = value_28.cells[value_31].get()
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l107_4e12ac27c8_2.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l108_d9cd7b3475_3.get()
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = fn_t2p_rt_css_selectors_ts_cssMatches_9531__b9b48cc5cf(state, value_26, value_33, value_35, value_37)
                                if value_38:
                                    try:
                                        return True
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
                                value_39 = local_t2p_l110_ea352cdc7a_15
                                value_40 = value_39 + 1.0
                                local_t2p_l110_ea352cdc7a_15 = value_40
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
                return False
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

_linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_e54a1bee05 = False
def fn_t2p_rt_css_selectors_ts_cssSpecificity_1_e54a1bee05(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1):
    "Generated function: fn_t2p_rt_css_selectors_ts_cssSpecificity_1_e54a1bee05"
    global _linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_e54a1bee05, unit_0e067794d24b, unit_ac73ed8aef22, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_e54a1bee05:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_e54a1bee05 = True
    with state._heap.frame(state, (local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = Type_t2p_rt_css_selectors_ts_CssWeight_545____3f1cab3f5e(0.0, 0.0, 0.0)
                        local_t2p_l113_2af19f2002_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l113_2af19f2002_3)
                    value_6 = value_5
                local_t2p_l114_c1b047f1d0_6 = _roots.bind(_Cell(value_6))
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
                value_8 = local_t2p_l111_90fcc95819_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l111_90fcc95819_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l112_d2555c70f0_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("children")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_11, value_13, value_14)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_9, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l115_7d3eede67d_17 = value_17
                _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_17)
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
                    local_t2p_l116_1b5eaeac14_18 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_20 = local_t2p_l116_1b5eaeac14_18
                            value_21 = local_t2p_l115_7d3eede67d_17
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            try:
                                value_28 = local_t2p_l115_7d3eede67d_17
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                value_30 = local_t2p_l116_1b5eaeac14_18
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
                                value_33 = value_29.cells[value_32].get()
                                local_t2p_l117_eddef7ff3e_33 = value_33
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l111_90fcc95819_0.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l117_eddef7ff3e_33
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell("type")
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_36, value_38, value_39)
                                local_t2p_l118_0f6ac37989_40 = value_40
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
                                value_42 = local_t2p_l118_0f6ac37989_40
                                value_43 = value_42 == "IdSelector"
                                if value_43:
                                    try:
                                        value_44 = None
                                        try:
                                            value_46 = local_t2p_l114_c1b047f1d0_6.get()
                                            if value_46 is None:
                                                raise PortableFault(1, None)
                                            value_47 = value_46.get()
                                            value_45 = value_47
                                        except PortableFault as value_48:
                                            value_44 = value_48
                                            value_45 = None
                                        value_49 = local_t2p_l114_c1b047f1d0_6.get()
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                        value_52 = value_51 + 1.0
                                        if value_44 is not None:
                                            raise value_44
                                        value_45._cell(0).value = value_52
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l118_0f6ac37989_40
                                        value_54 = value_53 == "ClassSelector"
                                        value_55 = value_54
                                        if not value_54:
                                            value_56 = local_t2p_l118_0f6ac37989_40
                                            value_57 = value_56 == "AttributeSelector"
                                            value_55 = value_57
                                        if value_55:
                                            def value_58():
                                                nonlocal local_t2p_l116_1b5eaeac14_18, local_t2p_l117_eddef7ff3e_33, local_t2p_l118_0f6ac37989_40
                                                try:
                                                    value_59 = None
                                                    try:
                                                        value_61 = local_t2p_l114_c1b047f1d0_6.get()
                                                        if value_61 is None:
                                                            raise PortableFault(1, None)
                                                        value_62 = value_61.get()
                                                        value_60 = value_62
                                                    except PortableFault as value_63:
                                                        value_59 = value_63
                                                        value_60 = None
                                                    value_64 = local_t2p_l114_c1b047f1d0_6.get()
                                                    if value_64 is None:
                                                        raise PortableFault(1, None)
                                                    value_65 = value_64.get()
                                                    value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                                                    value_67 = value_66 + 1.0
                                                    if value_59 is not None:
                                                        raise value_59
                                                    value_60._cell(1).value = value_67
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_58()
                                        else:
                                            def value_68():
                                                nonlocal local_t2p_l116_1b5eaeac14_18, local_t2p_l117_eddef7ff3e_33, local_t2p_l118_0f6ac37989_40
                                                with _roots.heap.statement_context:
                                                    value_69 = local_t2p_l118_0f6ac37989_40
                                                    value_70 = value_69 == "TypeSelector"
                                                    if value_70:
                                                        with _roots.heap.statement_context:
                                                            value_71 = local_t2p_l111_90fcc95819_0.get()
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = _Cell(value_71)
                                                            _stmt_stack[-1].append(value_72)
                                                            value_73 = local_t2p_l117_eddef7ff3e_33
                                                            value_74 = _Cell(value_73)
                                                            _stmt_stack[-1].append(value_74)
                                                            value_75 = _Cell("name")
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_72, value_74, value_75)
                                                            value_77 = value_76 != "*"
                                                            if value_77:
                                                                try:
                                                                    value_78 = None
                                                                    try:
                                                                        value_80 = local_t2p_l114_c1b047f1d0_6.get()
                                                                        if value_80 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_81 = value_80.get()
                                                                        value_79 = value_81
                                                                    except PortableFault as value_82:
                                                                        value_78 = value_82
                                                                        value_79 = None
                                                                    value_83 = local_t2p_l114_c1b047f1d0_6.get()
                                                                    if value_83 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_84 = value_83.get()
                                                                    value_85 = (value_84._fields[2].get() if value_84._addressed & (1 << 2) else value_84._fields[2])
                                                                    value_86 = value_85 + 1.0
                                                                    if value_78 is not None:
                                                                        raise value_78
                                                                    value_79._cell(2).value = value_86
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_87 = local_t2p_l118_0f6ac37989_40
                                                            value_88 = value_87 == "PseudoElementSelector"
                                                            if value_88:
                                                                try:
                                                                    value_89 = None
                                                                    try:
                                                                        value_91 = local_t2p_l114_c1b047f1d0_6.get()
                                                                        if value_91 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_92 = value_91.get()
                                                                        value_90 = value_92
                                                                    except PortableFault as value_93:
                                                                        value_89 = value_93
                                                                        value_90 = None
                                                                    value_94 = local_t2p_l114_c1b047f1d0_6.get()
                                                                    if value_94 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_95 = value_94.get()
                                                                    value_96 = (value_95._fields[2].get() if value_95._addressed & (1 << 2) else value_95._fields[2])
                                                                    value_97 = value_96 + 1.0
                                                                    if value_89 is not None:
                                                                        raise value_89
                                                                    value_90._cell(2).value = value_97
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_98 = local_t2p_l118_0f6ac37989_40
                                                                    value_99 = value_98 == "PseudoClassSelector"
                                                                    if value_99:
                                                                        with _roots.heap.statement_context:
                                                                            value_100 = local_t2p_l111_90fcc95819_0.get()
                                                                            _stmt_stack[-1].append(value_100)
                                                                            value_101 = _Cell(value_100)
                                                                            _stmt_stack[-1].append(value_101)
                                                                            value_102 = local_t2p_l117_eddef7ff3e_33
                                                                            value_103 = _Cell(value_102)
                                                                            _stmt_stack[-1].append(value_103)
                                                                            value_104 = _Cell("name")
                                                                            _stmt_stack[-1].append(value_104)
                                                                            value_105 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_101, value_103, value_104)
                                                                            value_106 = _Cell(value_105)
                                                                            _stmt_stack[-1].append(value_106)
                                                                            value_107 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_106)
                                                                            local_t2p_l119_ee62bc8e3f_107 = value_107
                                                                        with _roots.heap.statement_context:
                                                                            value_109 = local_t2p_l119_ee62bc8e3f_107
                                                                            value_110 = value_109 == "where"
                                                                            if value_110:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Continue()
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_111 = local_t2p_l119_ee62bc8e3f_107
                                                                            value_112 = value_111 == "is"
                                                                            value_113 = value_112
                                                                            if not value_112:
                                                                                value_114 = local_t2p_l119_ee62bc8e3f_107
                                                                                value_115 = value_114 == "not"
                                                                                value_113 = value_115
                                                                            if value_113:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_116 = local_t2p_l111_90fcc95819_0.get()
                                                                                        _stmt_stack[-1].append(value_116)
                                                                                        value_117 = _Cell(value_116)
                                                                                        _stmt_stack[-1].append(value_117)
                                                                                        value_118 = local_t2p_l111_90fcc95819_0.get()
                                                                                        _stmt_stack[-1].append(value_118)
                                                                                        value_119 = _Cell(value_118)
                                                                                        _stmt_stack[-1].append(value_119)
                                                                                        value_120 = local_t2p_l117_eddef7ff3e_33
                                                                                        value_121 = _Cell(value_120)
                                                                                        _stmt_stack[-1].append(value_121)
                                                                                        value_122 = _Cell("children")
                                                                                        _stmt_stack[-1].append(value_122)
                                                                                        value_123 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_119, value_121, value_122)
                                                                                        value_124 = _Cell(value_123)
                                                                                        _stmt_stack[-1].append(value_124)
                                                                                        value_125 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_117, value_124)
                                                                                        _stmt_stack[-1].append(value_125)
                                                                                        local_t2p_l120_83e9545801_125 = value_125
                                                                                        _roots.scopes[-1].append(local_t2p_l120_83e9545801_125)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_127 = local_t2p_l111_90fcc95819_0.get()
                                                                                        _stmt_stack[-1].append(value_127)
                                                                                        value_128 = _Cell(value_127)
                                                                                        _stmt_stack[-1].append(value_128)
                                                                                        value_129 = local_t2p_l111_90fcc95819_0.get()
                                                                                        _stmt_stack[-1].append(value_129)
                                                                                        value_130 = _Cell(value_129)
                                                                                        _stmt_stack[-1].append(value_130)
                                                                                        value_131 = local_t2p_l120_83e9545801_125
                                                                                        if value_131 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_132 = value_131.get()
                                                                                        _stmt_stack[-1].append(value_132)
                                                                                        value_133 = 0.0
                                                                                        if math.isnan(value_133):
                                                                                            value_133 = 0
                                                                                        elif math.isinf(value_133):
                                                                                            value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                                                                                        else:
                                                                                            value_133 = int(value_133)
                                                                                        value_134 = int(value_133) & ((1 << 64) - 1)
                                                                                        if value_134 < 0 or value_134 >= len(value_132.cells):
                                                                                            raise PortableFault(1, None)
                                                                                        value_135 = value_132.cells[value_134].get()
                                                                                        value_136 = _Cell(value_135)
                                                                                        _stmt_stack[-1].append(value_136)
                                                                                        value_137 = _Cell("children")
                                                                                        _stmt_stack[-1].append(value_137)
                                                                                        value_138 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_130, value_136, value_137)
                                                                                        value_139 = _Cell(value_138)
                                                                                        _stmt_stack[-1].append(value_139)
                                                                                        value_140 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_128, value_139)
                                                                                        _stmt_stack[-1].append(value_140)
                                                                                        local_t2p_l121_e79894b9e9_140 = _roots.bind(_Cell(value_140))
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_142():
                                                                                            nonlocal local_t2p_l116_1b5eaeac14_18, local_t2p_l117_eddef7ff3e_33, local_t2p_l118_0f6ac37989_40, local_t2p_l119_ee62bc8e3f_107
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_143 = Type_t2p_rt_css_selectors_ts_CssWeight_545____3f1cab3f5e(0.0, 0.0, 0.0)
                                                                                                    local_t2p_l122_6062ad4e09_143 = _roots.bind(_Cell(value_143))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_145 = _roots.keep(local_t2p_l122_6062ad4e09_143)
                                                                                                value_146 = value_145
                                                                                            return value_146
                                                                                        value_147 = _roots.keep(value_142())
                                                                                        local_t2p_l123_b768544202_147 = _roots.bind(_Cell(value_147))
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_149():
                                                                                            nonlocal local_t2p_l116_1b5eaeac14_18, local_t2p_l117_eddef7ff3e_33, local_t2p_l118_0f6ac37989_40, local_t2p_l119_ee62bc8e3f_107
                                                                                            try:
                                                                                                local_t2p_l124_90f030d837_149 = 0.0
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            with _roots.heap.statement_context:
                                                                                                while True:
                                                                                                    try:
                                                                                                        value_151 = local_t2p_l124_90f030d837_149
                                                                                                        value_152 = local_t2p_l121_e79894b9e9_140.get()
                                                                                                        if value_152 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_153 = value_152.get()
                                                                                                        value_154 = len(value_153.cells)
                                                                                                        value_155 = int(value_154) & ((1 << 64) - 1)
                                                                                                        value_156 = float(value_155)
                                                                                                        value_157 = value_151 < value_156
                                                                                                        value_158 = value_157
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    if not value_158:
                                                                                                        break
                                                                                                    try:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_159 = local_t2p_l111_90fcc95819_0.get()
                                                                                                                _stmt_stack[-1].append(value_159)
                                                                                                                value_160 = _Cell(value_159)
                                                                                                                _stmt_stack[-1].append(value_160)
                                                                                                                value_161 = local_t2p_l121_e79894b9e9_140.get()
                                                                                                                _stmt_stack[-1].append(value_161)
                                                                                                                if value_161 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_162 = value_161.get()
                                                                                                                _stmt_stack[-1].append(value_162)
                                                                                                                value_163 = local_t2p_l124_90f030d837_149
                                                                                                                value_164 = value_163
                                                                                                                if math.isnan(value_164):
                                                                                                                    value_164 = 0
                                                                                                                elif math.isinf(value_164):
                                                                                                                    value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                                                                                                                else:
                                                                                                                    value_164 = int(value_164)
                                                                                                                value_165 = int(value_164) & ((1 << 64) - 1)
                                                                                                                if value_165 < 0 or value_165 >= len(value_162.cells):
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_166 = value_162.cells[value_165].get()
                                                                                                                value_167 = _Cell(value_166)
                                                                                                                _stmt_stack[-1].append(value_167)
                                                                                                                value_168 = fn_t2p_rt_css_selectors_ts_cssSpecificity_1_e54a1bee05(state, value_160, value_167)
                                                                                                                _stmt_stack[-1].append(value_168)
                                                                                                                local_t2p_l125_dfc203f750_168 = value_168
                                                                                                                _roots.scopes[-1].append(local_t2p_l125_dfc203f750_168)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_170 = local_t2p_l125_dfc203f750_168
                                                                                                                value_171 = _Cell(value_170)
                                                                                                                _stmt_stack[-1].append(value_171)
                                                                                                                value_172 = local_t2p_l123_b768544202_147.get()
                                                                                                                _stmt_stack[-1].append(value_172)
                                                                                                                value_173 = _Cell(value_172)
                                                                                                                _stmt_stack[-1].append(value_173)
                                                                                                                value_174 = fn_t2p_rt_css_selectors_ts_cssWeightGreater_b7b2f6e7b5(state, value_171, value_173)
                                                                                                                if value_174:
                                                                                                                    try:
                                                                                                                        value_175 = local_t2p_l125_dfc203f750_168
                                                                                                                        local_t2p_l123_b768544202_147.value = value_175
                                                                                                                    finally:
                                                                                                                        if _stmt_heap.tables:
                                                                                                                            _stmt_heap.work += 1
                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                _stmt_heap.collect()
                                                                                                                else:
                                                                                                                    pass
                                                                                                    except _Continue:
                                                                                                        pass
                                                                                                    except _Break:
                                                                                                        break
                                                                                                    try:
                                                                                                        try:
                                                                                                            value_176 = local_t2p_l124_90f030d837_149
                                                                                                            value_177 = value_176 + 1.0
                                                                                                            local_t2p_l124_90f030d837_149 = value_177
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                    except _Continue:
                                                                                                        continue
                                                                                                    except _Break:
                                                                                                        break
                                                                                        value_149()
                                                                                    try:
                                                                                        value_178 = None
                                                                                        try:
                                                                                            value_180 = local_t2p_l114_c1b047f1d0_6.get()
                                                                                            if value_180 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_181 = value_180.get()
                                                                                            value_179 = value_181
                                                                                        except PortableFault as value_182:
                                                                                            value_178 = value_182
                                                                                            value_179 = None
                                                                                        value_183 = local_t2p_l114_c1b047f1d0_6.get()
                                                                                        if value_183 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_184 = value_183.get()
                                                                                        value_185 = (value_184._fields[0].get() if value_184._addressed & (1 << 0) else value_184._fields[0])
                                                                                        value_186 = local_t2p_l123_b768544202_147.get()
                                                                                        if value_186 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_187 = value_186.get()
                                                                                        value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                                                                                        value_189 = value_185 + value_188
                                                                                        if value_178 is not None:
                                                                                            raise value_178
                                                                                        value_179._cell(0).value = value_189
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    try:
                                                                                        value_190 = None
                                                                                        try:
                                                                                            value_192 = local_t2p_l114_c1b047f1d0_6.get()
                                                                                            if value_192 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_193 = value_192.get()
                                                                                            value_191 = value_193
                                                                                        except PortableFault as value_194:
                                                                                            value_190 = value_194
                                                                                            value_191 = None
                                                                                        value_195 = local_t2p_l114_c1b047f1d0_6.get()
                                                                                        if value_195 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_196 = value_195.get()
                                                                                        value_197 = (value_196._fields[1].get() if value_196._addressed & (1 << 1) else value_196._fields[1])
                                                                                        value_198 = local_t2p_l123_b768544202_147.get()
                                                                                        if value_198 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_199 = value_198.get()
                                                                                        value_200 = (value_199._fields[1].get() if value_199._addressed & (1 << 1) else value_199._fields[1])
                                                                                        value_201 = value_197 + value_200
                                                                                        if value_190 is not None:
                                                                                            raise value_190
                                                                                        value_191._cell(1).value = value_201
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    try:
                                                                                        value_202 = None
                                                                                        try:
                                                                                            value_204 = local_t2p_l114_c1b047f1d0_6.get()
                                                                                            if value_204 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_205 = value_204.get()
                                                                                            value_203 = value_205
                                                                                        except PortableFault as value_206:
                                                                                            value_202 = value_206
                                                                                            value_203 = None
                                                                                        value_207 = local_t2p_l114_c1b047f1d0_6.get()
                                                                                        if value_207 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_208 = value_207.get()
                                                                                        value_209 = (value_208._fields[2].get() if value_208._addressed & (1 << 2) else value_208._fields[2])
                                                                                        value_210 = local_t2p_l123_b768544202_147.get()
                                                                                        if value_210 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_211 = value_210.get()
                                                                                        value_212 = (value_211._fields[2].get() if value_211._addressed & (1 << 2) else value_211._fields[2])
                                                                                        value_213 = value_209 + value_212
                                                                                        if value_202 is not None:
                                                                                            raise value_202
                                                                                        value_203._cell(2).value = value_213
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                            else:
                                                                                try:
                                                                                    value_214 = None
                                                                                    try:
                                                                                        value_216 = local_t2p_l114_c1b047f1d0_6.get()
                                                                                        if value_216 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_217 = value_216.get()
                                                                                        value_215 = value_217
                                                                                    except PortableFault as value_218:
                                                                                        value_214 = value_218
                                                                                        value_215 = None
                                                                                    value_219 = local_t2p_l114_c1b047f1d0_6.get()
                                                                                    if value_219 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_220 = value_219.get()
                                                                                    value_221 = (value_220._fields[1].get() if value_220._addressed & (1 << 1) else value_220._fields[1])
                                                                                    value_222 = value_221 + 1.0
                                                                                    if value_214 is not None:
                                                                                        raise value_214
                                                                                    value_215._cell(1).value = value_222
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_223 = local_t2p_l118_0f6ac37989_40
                                                                            value_224 = value_223 != "Combinator"
                                                                            if value_224:
                                                                                with _roots.heap.statement_context:
                                                                                    value_225 = _Cell("t2p: CSS specificity syntax requires admission")
                                                                                    _stmt_stack[-1].append(value_225)
                                                                                    value_226 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_225)
                                                                                    _stmt_stack[-1].append(value_226)
                                                                            else:
                                                                                pass
                                            value_68()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_227 = local_t2p_l116_1b5eaeac14_18
                                value_228 = value_227 + 1.0
                                local_t2p_l116_1b5eaeac14_18 = value_228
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
                value_229 = local_t2p_l114_c1b047f1d0_6.get()
                _roots.operands[0].append(value_229)
                return value_229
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

def fn_t2p_rt_css_selectors_ts_observation_717__a75d63f533(state):
    "Generated function: fn_t2p_rt_css_selectors_ts_observation_717__a75d63f533"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = -(1.0)
                        value_2 = -(1.0)
                        value_3 = -(1.0)
                        value_4 = Type_t2p_rt_css_selectors_ts_CssSelectorObser_0aadd1d6ee(False, value_1, value_2, False, value_3)
                        local_t2p_l0_f2d30b3280_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l0_f2d30b3280_4)
                    value_7 = value_6
                _roots.operands[0].append(value_7)
                return value_7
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

def fn_t2p_rt_css_selectors_ts_reads_2966___ini_3e0c0a1b12(state):
    "Generated function: fn_t2p_rt_css_selectors_ts_reads_2966___ini_3e0c0a1b12"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = -(1.0)
                        with _roots.heap.scope_context:
                            try:
                                value_2 = _Vector([], 0)
                                local_t2p_l1_135d58562b_2 = _roots.bind(_Cell(value_2))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_4 = _roots.keep(local_t2p_l1_135d58562b_2)
                            value_5 = value_4
                        value_6 = _roots.keep(Type_t2p_rt_css_selectors_ts_CssSelectorReads_a92d504744(value_1, value_5))
                        local_t2p_l2_2f5406a576_6 = _roots.bind(_Cell(value_6))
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
                    value_8 = _roots.keep(local_t2p_l2_2f5406a576_6)
                    value_9 = value_8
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
            return None
        except _Return as returned:
            return returned.value
