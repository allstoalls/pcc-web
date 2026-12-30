# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_presentation_ts_RuleText__c88a7dc5c2(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726573656e746174696f6e5f7473_s52756c65546578745f33373737"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_weight_0844df8fee(self):
        return self._cell(0)

    @property
    def _slot_json_02bd175f32(self):
        return self._cell(1)

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(2)

    @property
    def _slot_conditionsKnown_4d06e87c8f(self):
        return self._cell(3)

    @property
    def _slot_enabled_fb9cf75606(self):
        return self._cell(4)

    @property
    def _slot_specificities_bfa22cc7a8(self):
        return self._cell(5)

class Type_t2p_rt_browser_presentation_ts_SheetFram_21f270dd03(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726573656e746174696f6e5f7473_s53686565744672616d655f33393037"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_program_1310ca2c89(self):
        return self._cell(0)

    @property
    def _slot_dark_e6bb5689be(self):
        return self._cell(1)

    @property
    def _slot_reduced_c454a45591(self):
        return self._cell(2)

    @property
    def _slot_rules_6c621d1a05(self):
        return self._cell(3)

class Type_t2p_rt_browser_presentation_ts_NodeFrame_daa545b29e(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726573656e746174696f6e5f7473_s4e6f64654672616d655f34313536"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_revision_2b214ddf33(self):
        return self._cell(0)

    @property
    def _slot_reads_3566cf23ec(self):
        return self._cell(1)

    @property
    def _slot_json_02bd175f32(self):
        return self._cell(2)

_linked_fn_t2p_rt_browser_presentation_ts_active_99_e8b313f641 = False
def fn_t2p_rt_browser_presentation_ts_active_99_e8b313f641(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_active_99_e8b313f641"
    global _linked_fn_t2p_rt_browser_presentation_ts_active_99_e8b313f641, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_browser_presentation_ts_active_99_e8b313f641:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_browser_presentation_ts_active_99_e8b313f641 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_browser_presentation_ts_checked_9_fc2f16a71e.get()
                value_2 = not (value_1)
                if value_2:
                    with _roots.heap.scope_context:
                        try:
                            state.global_t2p_rt_browser_presentation_ts_checked_9_fc2f16a71e.value = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_3 = _Cell("TAGC_PRESENTATION")
                            _stmt_stack[-1].append(value_3)
                            value_4 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_3)
                            _stmt_stack[-1].append(value_4)
                            local_t2p_l0_f2d30b3280_4 = value_4
                            _roots.scopes[-1].append(local_t2p_l0_f2d30b3280_4)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_6 = local_t2p_l0_f2d30b3280_4
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                            value_9 = value_8
                            if value_8:
                                value_10 = local_t2p_l0_f2d30b3280_4
                                if value_10 is None:
                                    raise PortableFault(1, None)
                                value_11 = value_10.get()
                                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                                value_13 = value_12 == "1"
                                value_9 = value_13
                            state.global_t2p_rt_browser_presentation_ts_enabled_9_6115d0d85f.value = value_9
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
                value_14 = state.global_t2p_rt_browser_presentation_ts_enabled_9_6115d0d85f.get()
                return value_14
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

_linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_b7981cc2f3 = False
def fn_t2p_rt_browser_presentation_ts_jsBrowser_b7981cc2f3(state, local_t2p_l1_135d58562b_0) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_b7981cc2f3"
    global _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_b7981cc2f3, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_b7981cc2f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_b7981cc2f3 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_browser_presentation_ts_active_99_e8b313f641(state)
                value_3 = not (value_2)
                if value_3:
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
                value_4 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("width")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2_2f5406a576_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2_2f5406a576_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("height")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l3_4724bf89c3_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("title")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l4_683efe3e44_17 = value_17
                _roots.scopes[-1].append(local_t2p_l4_683efe3e44_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l2_2f5406a576_7
                value_20 = value_19.tag
                value_21 = value_20 == 3
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l3_4724bf89c3_12
                    value_24 = value_23.tag
                    value_25 = value_24 == 3
                    value_22 = value_25
                value_26 = value_22
                if value_22:
                    value_27 = local_t2p_l2_2f5406a576_7
                    if value_27.tag != 3:
                        raise PortableFault(1, None)
                    value_28 = value_27._read(0)
                    value_29 = value_28 > 0.0
                    value_26 = value_29
                value_30 = value_26
                if value_26:
                    value_31 = local_t2p_l3_4724bf89c3_12
                    if value_31.tag != 3:
                        raise PortableFault(1, None)
                    value_32 = value_31._read(0)
                    value_33 = value_32 > 0.0
                    value_30 = value_33
                if value_30:
                    try:
                        value_34 = local_t2p_l2_2f5406a576_7
                        if value_34.tag != 3:
                            raise PortableFault(1, None)
                        value_35 = value_34._read(0)
                        state.global_t2p_rt_browser_presentation_ts_windowWid_c685a4ec1e.value = value_35
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_36 = local_t2p_l3_4724bf89c3_12
                        if value_36.tag != 3:
                            raise PortableFault(1, None)
                        value_37 = value_36._read(0)
                        state.global_t2p_rt_browser_presentation_ts_windowHei_473cd75fe7.value = value_37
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
                value_38 = local_t2p_l4_683efe3e44_17
                value_39 = value_38.tag
                value_40 = value_39 == 4
                if value_40:
                    try:
                        value_41 = local_t2p_l4_683efe3e44_17
                        if value_41.tag != 4:
                            raise PortableFault(1, None)
                        value_42 = value_41._read(0)
                        state.global_t2p_rt_browser_presentation_ts_title_972_9de80a1c50.value = value_42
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

_linked_fn_t2p_rt_browser_presentation_ts_text_1466_48f09d8b1c = False
def fn_t2p_rt_browser_presentation_ts_text_1466_48f09d8b1c(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_text_1466_48f09d8b1c"
    global _linked_fn_t2p_rt_browser_presentation_ts_text_1466_48f09d8b1c, unit_0e067794d24b, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_presentation_ts_text_1466_48f09d8b1c:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_presentation_ts_text_1466_48f09d8b1c = True
    with state._heap.frame(state, (local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6_67104717c4_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("type")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_4, value_6, value_7)
                local_t2p_l7_cf2c831fd4_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l7_cf2c831fd4_8
                value_11 = value_10 == "Raw"
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l7_cf2c831fd4_8
                    value_14 = value_13 == "Number"
                    value_12 = value_14
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l5_b0cb50bf84_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l6_67104717c4_1.get()
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("value")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_16, value_18, value_19)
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
                value_21 = local_t2p_l7_cf2c831fd4_8
                value_22 = value_21 == "Identifier"
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l5_b0cb50bf84_0.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l6_67104717c4_1.get()
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("name")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_24, value_26, value_27)
                        return value_28
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l7_cf2c831fd4_8
                value_30 = value_29 == "Dimension"
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l5_b0cb50bf84_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l6_67104717c4_1.get()
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("value")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_32, value_34, value_35)
                        value_37 = local_t2p_l5_b0cb50bf84_0.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l6_67104717c4_1.get()
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("unit")
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_38, value_40, value_41)
                        value_43 = value_36 + value_42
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
                value_44 = local_t2p_l7_cf2c831fd4_8
                value_45 = value_44 == "Percentage"
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l5_b0cb50bf84_0.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l6_67104717c4_1.get()
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("value")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_47, value_49, value_50)
                        value_52 = value_51 + "%"
                        return value_52
                    except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l7_cf2c831fd4_8
                value_54 = value_53 == "Hash"
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l5_b0cb50bf84_0.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l6_67104717c4_1.get()
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("value")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_56, value_58, value_59)
                        value_61 = "#" + value_60
                        return value_61
                    except (_Return, _Thrown) as _stmt_error:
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
                value_62 = local_t2p_l7_cf2c831fd4_8
                value_63 = value_62 == "Operator"
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l5_b0cb50bf84_0.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l6_67104717c4_1.get()
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("value")
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_65, value_67, value_68)
                        return value_69
                    except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l7_cf2c831fd4_8
                value_71 = value_70 == "String"
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l5_b0cb50bf84_0.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l6_67104717c4_1.get()
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("value")
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_73, value_75, value_76)
                        value_78 = "\"" + value_77
                        value_79 = value_78 + "\""
                        return value_79
                    except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l7_cf2c831fd4_8
                value_81 = value_80 == "Url"
                if value_81:
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l5_b0cb50bf84_0.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l6_67104717c4_1.get()
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("value")
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_83, value_85, value_86)
                        value_88 = "url(\"" + value_87
                        value_89 = value_88 + "\")"
                        return value_89
                    except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l7_cf2c831fd4_8
                value_91 = value_90 == "Value"
                value_92 = value_91
                if not value_91:
                    value_93 = local_t2p_l7_cf2c831fd4_8
                    value_94 = value_93 == "Function"
                    value_92 = value_94
                value_95 = value_92
                if not value_92:
                    value_96 = local_t2p_l7_cf2c831fd4_8
                    value_97 = value_96 == "Parentheses"
                    value_95 = value_97
                if value_95:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_98 = local_t2p_l5_b0cb50bf84_0.get()
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l5_b0cb50bf84_0.get()
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = local_t2p_l6_67104717c4_1.get()
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell("children")
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_101, value_103, value_104)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_99, value_106)
                            _stmt_stack[-1].append(value_107)
                            local_t2p_l8_73d7c64049_107 = _roots.bind(_Cell(value_107))
                        except (_Return, _Thrown) as _stmt_error:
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
                            local_t2p_l9_48b1474cb7_108 = ""
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l10_bfb1783f2d_109 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_111 = local_t2p_l10_bfb1783f2d_109
                                        value_112 = local_t2p_l8_73d7c64049_107.get()
                                        if value_112 is None:
                                            raise PortableFault(1, None)
                                        value_113 = value_112.get()
                                        value_114 = len(value_113.cells)
                                        value_115 = int(value_114) & ((1 << 64) - 1)
                                        value_116 = float(value_115)
                                        value_117 = value_111 < value_116
                                        value_118 = value_117
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_118:
                                        break
                                    try:
                                        def value_119():
                                            nonlocal local_t2p_l10_bfb1783f2d_109, local_t2p_l7_cf2c831fd4_8, local_t2p_l9_48b1474cb7_108
                                            with _roots.heap.statement_context:
                                                value_120 = local_t2p_l10_bfb1783f2d_109
                                                value_121 = value_120 != 0.0
                                                if value_121:
                                                    try:
                                                        value_122 = local_t2p_l9_48b1474cb7_108
                                                        value_123 = value_122 + " "
                                                        local_t2p_l9_48b1474cb7_108 = value_123
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_124 = local_t2p_l9_48b1474cb7_108
                                                value_125 = local_t2p_l5_b0cb50bf84_0.get()
                                                _stmt_stack[-1].append(value_125)
                                                value_126 = _Cell(value_125)
                                                _stmt_stack[-1].append(value_126)
                                                value_127 = local_t2p_l8_73d7c64049_107.get()
                                                _stmt_stack[-1].append(value_127)
                                                if value_127 is None:
                                                    raise PortableFault(1, None)
                                                value_128 = value_127.get()
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = local_t2p_l10_bfb1783f2d_109
                                                value_130 = value_129
                                                if math.isnan(value_130):
                                                    value_130 = 0
                                                elif math.isinf(value_130):
                                                    value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                                                else:
                                                    value_130 = int(value_130)
                                                value_131 = int(value_130) & ((1 << 64) - 1)
                                                if value_131 < 0 or value_131 >= len(value_128.cells):
                                                    raise PortableFault(1, None)
                                                value_132 = value_128.cells[value_131].get()
                                                value_133 = _Cell(value_132)
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = fn_t2p_rt_browser_presentation_ts_text_1466_48f09d8b1c(state, value_126, value_133)
                                                value_135 = value_124 + value_134
                                                local_t2p_l9_48b1474cb7_108 = value_135
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_119()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_136():
                                            nonlocal local_t2p_l10_bfb1783f2d_109, local_t2p_l7_cf2c831fd4_8, local_t2p_l9_48b1474cb7_108
                                            try:
                                                value_137 = local_t2p_l10_bfb1783f2d_109
                                                value_138 = value_137 + 1.0
                                                local_t2p_l10_bfb1783f2d_109 = value_138
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_136()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_139 = local_t2p_l7_cf2c831fd4_8
                            value_140 = value_139 == "Value"
                            if value_140:
                                value_142 = local_t2p_l9_48b1474cb7_108
                                value_141 = value_142
                            else:
                                value_143 = local_t2p_l7_cf2c831fd4_8
                                value_144 = value_143 == "Function"
                                if value_144:
                                    value_146 = local_t2p_l5_b0cb50bf84_0.get()
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell(value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = local_t2p_l6_67104717c4_1.get()
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell("name")
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_147, value_149, value_150)
                                    value_152 = value_151 + "("
                                    value_153 = local_t2p_l9_48b1474cb7_108
                                    value_154 = value_152 + value_153
                                    value_155 = value_154 + ")"
                                    value_145 = value_155
                                else:
                                    value_156 = local_t2p_l9_48b1474cb7_108
                                    value_157 = "(" + value_156
                                    value_158 = value_157 + ")"
                                    value_145 = value_158
                                value_141 = value_145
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_159 = local_t2p_l7_cf2c831fd4_8
                value_160 = "t2p: presentation CSS token requires admission: " + value_159
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_161)
                _stmt_stack[-1].append(value_162)
            except (_Return, _Thrown) as _stmt_error:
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
                return ""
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

def fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd(state, local_t2p_l11_3de17e38ad_0) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd"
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
            try:
                local_t2p_l14_1e0578a88a_9 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l15_c11a0aeb31_10 = "\""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l16_0ee134e0ea_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l16_0ee134e0ea_11
                            value_14 = local_t2p_l13_7c5e0b83ce_8
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            try:
                                value_21 = local_t2p_l13_7c5e0b83ce_8
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                value_23 = local_t2p_l16_0ee134e0ea_11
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
                                local_t2p_l17_abcbcd630c_26 = value_26
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l17_abcbcd630c_26
                                value_29 = value_28 >= 32.0
                                value_30 = value_29
                                if value_29:
                                    value_31 = local_t2p_l17_abcbcd630c_26
                                    value_32 = value_31 != 34.0
                                    value_30 = value_32
                                value_33 = value_30
                                if value_30:
                                    value_34 = local_t2p_l17_abcbcd630c_26
                                    value_35 = value_34 != 92.0
                                    value_33 = value_35
                                if value_33:
                                    _stmt_stack.append([])
                                    try:
                                        raise _Continue()
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_36 = local_t2p_l15_c11a0aeb31_10
                                value_37 = local_t2p_l13_7c5e0b83ce_8
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l14_1e0578a88a_9
                                value_40 = value_39
                                if math.isnan(value_40):
                                    value_40 = 0
                                elif math.isinf(value_40):
                                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                else:
                                    value_40 = int(value_40)
                                value_41 = int(value_40) & ((1 << 64) - 1)
                                value_42 = local_t2p_l16_0ee134e0ea_11
                                value_43 = value_42
                                if math.isnan(value_43):
                                    value_43 = 0
                                elif math.isinf(value_43):
                                    value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                else:
                                    value_43 = int(value_43)
                                value_44 = int(value_43) & ((1 << 64) - 1)
                                if value_41 < 0 or value_44 < value_41 or value_44 > len(value_38.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_45 = _roots.keep(bytearray())
                                for value_46 in range(value_41, value_44):
                                    value_47 = _roots.keep(value_38.cells[value_46].get())
                                    if not (0 <= value_47 <= 65535) or int(value_47) != value_47:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_48 = int(value_47)
                                    value_45.append(value_48 & 255)
                                    value_45.append(value_48 >> 8)
                                try:
                                    value_49 = value_45.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_50 = value_36 + value_49
                                local_t2p_l15_c11a0aeb31_10 = value_50
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_51 = local_t2p_l17_abcbcd630c_26
                                value_52 = value_51 == 34.0
                                if value_52:
                                    try:
                                        value_53 = local_t2p_l15_c11a0aeb31_10
                                        value_54 = value_53 + "\\\""
                                        local_t2p_l15_c11a0aeb31_10 = value_54
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l17_abcbcd630c_26
                                        value_56 = value_55 == 92.0
                                        if value_56:
                                            def value_57():
                                                nonlocal local_t2p_l14_1e0578a88a_9, local_t2p_l15_c11a0aeb31_10, local_t2p_l16_0ee134e0ea_11, local_t2p_l17_abcbcd630c_26
                                                try:
                                                    value_58 = local_t2p_l15_c11a0aeb31_10
                                                    value_59 = value_58 + "\\\\"
                                                    local_t2p_l15_c11a0aeb31_10 = value_59
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_57()
                                        else:
                                            def value_60():
                                                nonlocal local_t2p_l14_1e0578a88a_9, local_t2p_l15_c11a0aeb31_10, local_t2p_l16_0ee134e0ea_11, local_t2p_l17_abcbcd630c_26
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_61 = "0123456789abcdef".encode('utf-16-le')
                                                                def value_62(raw):
                                                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                value_63 = value_62(value_61)
                                                                local_t2p_l18_8601e4b9fd_63 = _roots.bind(_Cell(value_63))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_65 = _roots.keep(local_t2p_l18_8601e4b9fd_63)
                                                            value_66 = value_65
                                                        local_t2p_l19_4c1a73dcb3_66 = value_66
                                                        _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_66)
                                                    try:
                                                        value_68 = local_t2p_l17_abcbcd630c_26
                                                        value_69 = local_t2p_l17_abcbcd630c_26
                                                        if 16.0 == 0.0:
                                                            value_70 = float('nan')
                                                        else:
                                                            try:
                                                                value_70 = math.fmod(value_69, 16.0)
                                                            except ValueError:
                                                                value_70 = float('nan')
                                                        value_71 = value_68 - value_70
                                                        if 16.0 == 0.0:
                                                            value_72 = float('nan') if value_71 == 0.0 or math.isnan(value_71) else math.copysign(float('inf'), value_71 * math.copysign(1.0, 16.0))
                                                        else:
                                                            value_72 = value_71 / 16.0
                                                        local_t2p_l20_414de710bd_72 = value_72
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_74 = local_t2p_l17_abcbcd630c_26
                                                        if 16.0 == 0.0:
                                                            value_75 = float('nan')
                                                        else:
                                                            try:
                                                                value_75 = math.fmod(value_74, 16.0)
                                                            except ValueError:
                                                                value_75 = float('nan')
                                                        local_t2p_l21_5df930dc86_75 = value_75
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_77 = local_t2p_l15_c11a0aeb31_10
                                                        value_78 = local_t2p_l19_4c1a73dcb3_66
                                                        if value_78 is None:
                                                            raise PortableFault(1, None)
                                                        value_79 = value_78.get()
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = local_t2p_l20_414de710bd_72
                                                        value_81 = value_80
                                                        if math.isnan(value_81):
                                                            value_81 = 0
                                                        elif math.isinf(value_81):
                                                            value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                                                        else:
                                                            value_81 = int(value_81)
                                                        value_82 = int(value_81) & ((1 << 64) - 1)
                                                        value_83 = local_t2p_l20_414de710bd_72
                                                        value_84 = value_83 + 1.0
                                                        value_85 = value_84
                                                        if math.isnan(value_85):
                                                            value_85 = 0
                                                        elif math.isinf(value_85):
                                                            value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                                                        else:
                                                            value_85 = int(value_85)
                                                        value_86 = int(value_85) & ((1 << 64) - 1)
                                                        if value_82 < 0 or value_86 < value_82 or value_86 > len(value_79.cells):
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_87 = _roots.keep(bytearray())
                                                        for value_88 in range(value_82, value_86):
                                                            value_89 = _roots.keep(value_79.cells[value_88].get())
                                                            if not (0 <= value_89 <= 65535) or int(value_89) != value_89:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_90 = int(value_89)
                                                            value_87.append(value_90 & 255)
                                                            value_87.append(value_90 >> 8)
                                                        try:
                                                            value_91 = value_87.decode('utf-16-le')
                                                        except UnicodeDecodeError:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_92 = "\\u00" + value_91
                                                        value_93 = local_t2p_l19_4c1a73dcb3_66
                                                        if value_93 is None:
                                                            raise PortableFault(1, None)
                                                        value_94 = value_93.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = local_t2p_l21_5df930dc86_75
                                                        value_96 = value_95
                                                        if math.isnan(value_96):
                                                            value_96 = 0
                                                        elif math.isinf(value_96):
                                                            value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                                                        else:
                                                            value_96 = int(value_96)
                                                        value_97 = int(value_96) & ((1 << 64) - 1)
                                                        value_98 = local_t2p_l21_5df930dc86_75
                                                        value_99 = value_98 + 1.0
                                                        value_100 = value_99
                                                        if math.isnan(value_100):
                                                            value_100 = 0
                                                        elif math.isinf(value_100):
                                                            value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                                                        else:
                                                            value_100 = int(value_100)
                                                        value_101 = int(value_100) & ((1 << 64) - 1)
                                                        if value_97 < 0 or value_101 < value_97 or value_101 > len(value_94.cells):
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_102 = _roots.keep(bytearray())
                                                        for value_103 in range(value_97, value_101):
                                                            value_104 = _roots.keep(value_94.cells[value_103].get())
                                                            if not (0 <= value_104 <= 65535) or int(value_104) != value_104:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_105 = int(value_104)
                                                            value_102.append(value_105 & 255)
                                                            value_102.append(value_105 >> 8)
                                                        try:
                                                            value_106 = value_102.decode('utf-16-le')
                                                        except UnicodeDecodeError:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_107 = value_92 + value_106
                                                        value_108 = value_77 + value_107
                                                        local_t2p_l15_c11a0aeb31_10 = value_108
                                            value_60()
                            try:
                                value_109 = local_t2p_l16_0ee134e0ea_11
                                value_110 = value_109 + 1.0
                                local_t2p_l14_1e0578a88a_9 = value_110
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
                            try:
                                value_111 = local_t2p_l16_0ee134e0ea_11
                                value_112 = value_111 + 1.0
                                local_t2p_l16_0ee134e0ea_11 = value_112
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
                value_113 = local_t2p_l14_1e0578a88a_9
                value_114 = value_113 == 0.0
                if value_114:
                    try:
                        value_115 = local_t2p_l11_3de17e38ad_0.get()
                        value_116 = "\"" + value_115
                        value_117 = value_116 + "\""
                        return value_117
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
                value_118 = local_t2p_l15_c11a0aeb31_10
                value_119 = local_t2p_l13_7c5e0b83ce_8
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l14_1e0578a88a_9
                value_122 = value_121
                if math.isnan(value_122):
                    value_122 = 0
                elif math.isinf(value_122):
                    value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                else:
                    value_122 = int(value_122)
                value_123 = int(value_122) & ((1 << 64) - 1)
                value_124 = local_t2p_l13_7c5e0b83ce_8
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124.get()
                _stmt_stack[-1].append(value_125)
                value_126 = len(value_125.cells)
                value_127 = int(value_126) & ((1 << 64) - 1)
                value_128 = float(value_127)
                value_129 = value_128
                if math.isnan(value_129):
                    value_129 = 0
                elif math.isinf(value_129):
                    value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                else:
                    value_129 = int(value_129)
                value_130 = int(value_129) & ((1 << 64) - 1)
                if value_123 < 0 or value_130 < value_123 or value_130 > len(value_120.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_131 = _roots.keep(bytearray())
                for value_132 in range(value_123, value_130):
                    value_133 = _roots.keep(value_120.cells[value_132].get())
                    if not (0 <= value_133 <= 65535) or int(value_133) != value_133:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_134 = int(value_133)
                    value_131.append(value_134 & 255)
                    value_131.append(value_134 >> 8)
                try:
                    value_135 = value_131.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_136 = value_118 + value_135
                value_137 = value_136 + "\""
                return value_137
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_presentation_ts_imageRefe_d71fb7c3a7 = False
def fn_t2p_rt_browser_presentation_ts_imageRefe_d71fb7c3a7(state, local_t2p_l22_ac72df1520_0) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_imageRefe_d71fb7c3a7"
    global _linked_fn_t2p_rt_browser_presentation_ts_imageRefe_d71fb7c3a7, unit_3d0c4d3b503e, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_presentation_ts_imageRefe_d71fb7c3a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_presentation_ts_imageRefe_d71fb7c3a7 = True
    with state._heap.frame(state, (local_t2p_l22_ac72df1520_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l23_70c7383ef8_1 = "["
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l24_80c640f929_2 = 0.0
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
                            value_4 = local_t2p_l24_80c640f929_2
                            value_5 = local_t2p_l22_ac72df1520_0.get()
                            _stmt_stack[-1].append(value_5)
                            value_6 = _Cell(value_5)
                            _stmt_stack[-1].append(value_6)
                            value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_6)
                            value_8 = value_4 < value_7
                            value_9 = value_8
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_9:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_10 = local_t2p_l22_ac72df1520_0.get()
                                    _stmt_stack[-1].append(value_10)
                                    value_11 = _Cell(value_10)
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = local_t2p_l24_80c640f929_2
                                    value_13 = _Cell(value_12)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_11, value_13)
                                    _stmt_stack[-1].append(value_14)
                                    local_t2p_l25_e68f9c066f_14 = value_14
                                    _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_14)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_16 = local_t2p_l25_e68f9c066f_14
                                    value_17 = _Cell(value_16)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell("sha256")
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                                    _stmt_stack[-1].append(value_19)
                                    local_t2p_l26_3953cfda15_19 = value_19
                                    _roots.scopes[-1].append(local_t2p_l26_3953cfda15_19)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_21 = local_t2p_l25_e68f9c066f_14
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell("pixels_sha256")
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                                    _stmt_stack[-1].append(value_24)
                                    local_t2p_l27_bbe1d21ecf_24 = value_24
                                    _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_24)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_26 = local_t2p_l26_3953cfda15_19
                                    value_27 = value_26.tag
                                    value_28 = value_27 != 4
                                    value_29 = value_28
                                    if not value_28:
                                        value_30 = local_t2p_l27_bbe1d21ecf_24
                                        value_31 = value_30.tag
                                        value_32 = value_31 != 4
                                        value_29 = value_32
                                    if value_29:
                                        def value_33():
                                            nonlocal local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2
                                            with _roots.heap.statement_context:
                                                value_34 = _Cell("t2p: native image catalog requires verified image digests")
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_34)
                                                _stmt_stack[-1].append(value_35)
                                            with _roots.heap.statement_context:
                                                return ("",)
                                        _forwarded = value_33()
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
                                    value_36 = local_t2p_l24_80c640f929_2
                                    value_37 = value_36 != 0.0
                                    if value_37:
                                        def value_38():
                                            nonlocal local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2
                                            try:
                                                value_39 = local_t2p_l23_70c7383ef8_1
                                                value_40 = value_39 + ","
                                                local_t2p_l23_70c7383ef8_1 = value_40
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_38()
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
                                    value_41 = local_t2p_l23_70c7383ef8_1
                                    value_42 = local_t2p_l26_3953cfda15_19
                                    if value_42.tag != 4:
                                        raise PortableFault(1, None)
                                    value_43 = value_42._read(0)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd(state, value_44)
                                    value_46 = "[" + value_45
                                    value_47 = value_46 + ","
                                    value_48 = local_t2p_l27_bbe1d21ecf_24
                                    if value_48.tag != 4:
                                        raise PortableFault(1, None)
                                    value_49 = value_48._read(0)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd(state, value_50)
                                    value_52 = value_47 + value_51
                                    value_53 = value_52 + "]"
                                    value_54 = value_41 + value_53
                                    local_t2p_l23_70c7383ef8_1 = value_54
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_55 = local_t2p_l24_80c640f929_2
                                value_56 = value_55 + 1.0
                                local_t2p_l24_80c640f929_2 = value_56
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
                value_57 = local_t2p_l23_70c7383ef8_1
                value_58 = value_57 + "]"
                return value_58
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

_linked_fn_t2p_rt_browser_presentation_ts_renderNod_9336fc8a00 = False
def fn_t2p_rt_browser_presentation_ts_renderNod_9336fc8a00(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, local_t2p_l32_adacdc6612_4, local_t2p_l33_2273933e52_5, local_t2p_l34_ff37ecc8ca_6) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_renderNod_9336fc8a00"
    global _linked_fn_t2p_rt_browser_presentation_ts_renderNod_9336fc8a00, unit_0e067794d24b, unit_3aedb8bf3be5, unit_79b938eedb28
    if not _linked_fn_t2p_rt_browser_presentation_ts_renderNod_9336fc8a00:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        _linked_fn_t2p_rt_browser_presentation_ts_renderNod_9336fc8a00 = True
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, local_t2p_l32_adacdc6612_4, local_t2p_l33_2273933e52_5, local_t2p_l34_ff37ecc8ca_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_8 = local_t2p_l28_fa5f01525c_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                local_t2p_l35_b2aa569bbd_12 = _roots.bind(_Cell(value_12))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_14 = local_t2p_l35_b2aa569bbd_12.get()
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = local_t2p_l29_4c5d1997b2_1.get()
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
                value_21 = value_17.cells[value_20].get()
                local_t2p_l36_817f2a98e4_21 = value_21
                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_21)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l37_91a9f6584d_22 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l37_91a9f6584d_22
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l29_4c5d1997b2_1.get()
                        local_t2p_l38_1ba6fabe56_25 = value_25
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l38_1ba6fabe56_25
                    value_28 = value_27 == 0.0
                    if value_28:
                        value_29 = "0"
                    else:
                        value_30 = local_t2p_l38_1ba6fabe56_25
                        value_31 = _roots.keep(_t2p_float_text(value_30, 64, "Decimal"))
                        value_29 = value_31
                    value_32 = _roots.keep(value_29)
                value_33 = "{\"index\":" + value_32
                value_34 = value_33 + ",\"parent\":"
                with _roots.heap.scope_context:
                    try:
                        value_35 = local_t2p_l36_817f2a98e4_21
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        value_37 = (value_36._fields[5].get() if value_36._addressed & (1 << 5) else value_36._fields[5])
                        local_t2p_l39_f5e4bdac94_37 = value_37
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l39_f5e4bdac94_37
                    value_40 = value_39 == 0.0
                    if value_40:
                        value_41 = "0"
                    else:
                        value_42 = local_t2p_l39_f5e4bdac94_37
                        value_43 = _roots.keep(_t2p_float_text(value_42, 64, "Decimal"))
                        value_41 = value_43
                    value_44 = _roots.keep(value_41)
                value_45 = value_34 + value_44
                value_46 = value_45 + ",\"tag\":"
                value_47 = local_t2p_l36_817f2a98e4_21
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _stmt_stack[-1].append(value_48)
                value_49 = (value_48._fields[2].get() if value_48._addressed & (1 << 2) else value_48._fields[2])
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd(state, value_50)
                value_52 = value_46 + value_51
                value_53 = value_52 + ",\"name\":"
                value_54 = local_t2p_l36_817f2a98e4_21
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd(state, value_57)
                value_59 = value_53 + value_58
                value_60 = value_59 + ",\"text\":"
                value_61 = local_t2p_l36_817f2a98e4_21
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                _stmt_stack[-1].append(value_62)
                value_63 = (value_62._fields[4].get() if value_62._addressed & (1 << 4) else value_62._fields[4])
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd(state, value_64)
                value_66 = value_60 + value_65
                value_67 = value_66 + ",\"attributes\":{"
                value_68 = value_24 + value_67
                local_t2p_l37_91a9f6584d_22 = value_68
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l40_8779ef86a9_68 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l41_2e65edf862_69 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_71 = local_t2p_l41_2e65edf862_69
                            value_72 = local_t2p_l36_817f2a98e4_21
                            if value_72 is None:
                                raise PortableFault(1, None)
                            value_73 = value_72.get()
                            value_74 = (value_73._fields[8].get() if value_73._addressed & (1 << 8) else value_73._fields[8])
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            value_76 = len(value_75.cells)
                            value_77 = int(value_76) & ((1 << 64) - 1)
                            value_78 = float(value_77)
                            value_79 = value_71 < value_78
                            value_80 = value_79
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_80:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_81 = local_t2p_l36_817f2a98e4_21
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81.get()
                                _stmt_stack[-1].append(value_82)
                                value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
                                value_84 = value_83 == "input"
                                value_85 = value_84
                                if value_84:
                                    value_86 = local_t2p_l36_817f2a98e4_21
                                    if value_86 is None:
                                        raise PortableFault(1, None)
                                    value_87 = value_86.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = (value_87._fields[8].get() if value_87._addressed & (1 << 8) else value_87._fields[8])
                                    _stmt_stack[-1].append(value_88)
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l41_2e65edf862_69
                                    value_91 = value_90
                                    if math.isnan(value_91):
                                        value_91 = 0
                                    elif math.isinf(value_91):
                                        value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                    else:
                                        value_91 = int(value_91)
                                    value_92 = int(value_91) & ((1 << 64) - 1)
                                    if value_92 < 0 or value_92 >= len(value_89.cells):
                                        raise PortableFault(1, None)
                                    value_93 = value_89.cells[value_92].get()
                                    _stmt_stack[-1].append(value_93)
                                    if value_93 is None:
                                        raise PortableFault(1, None)
                                    value_94 = value_93.get()
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = (value_94._fields[0].get() if value_94._addressed & (1 << 0) else value_94._fields[0])
                                    value_96 = value_95 == "type"
                                    value_85 = value_96
                                value_97 = value_85
                                if value_85:
                                    value_98 = local_t2p_l36_817f2a98e4_21
                                    if value_98 is None:
                                        raise PortableFault(1, None)
                                    value_99 = value_98.get()
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = (value_99._fields[8].get() if value_99._addressed & (1 << 8) else value_99._fields[8])
                                    _stmt_stack[-1].append(value_100)
                                    if value_100 is None:
                                        raise PortableFault(1, None)
                                    value_101 = value_100.get()
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = local_t2p_l41_2e65edf862_69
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
                                    value_105 = value_101.cells[value_104].get()
                                    _stmt_stack[-1].append(value_105)
                                    if value_105 is None:
                                        raise PortableFault(1, None)
                                    value_106 = value_105.get()
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                                    value_108 = value_107 == "password"
                                    value_97 = value_108
                                if value_97:
                                    try:
                                        local_t2p_l40_8779ef86a9_68 = True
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
                                value_109 = local_t2p_l41_2e65edf862_69
                                value_110 = value_109 + 1.0
                                local_t2p_l41_2e65edf862_69 = value_110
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
                try:
                    local_t2p_l42_cf6373f4d7_110 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_112 = local_t2p_l42_cf6373f4d7_110
                            value_113 = local_t2p_l36_817f2a98e4_21
                            if value_113 is None:
                                raise PortableFault(1, None)
                            value_114 = value_113.get()
                            value_115 = (value_114._fields[8].get() if value_114._addressed & (1 << 8) else value_114._fields[8])
                            if value_115 is None:
                                raise PortableFault(1, None)
                            value_116 = value_115.get()
                            value_117 = len(value_116.cells)
                            value_118 = int(value_117) & ((1 << 64) - 1)
                            value_119 = float(value_118)
                            value_120 = value_112 < value_119
                            value_121 = value_120
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_121:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_122 = local_t2p_l36_817f2a98e4_21
                                    if value_122 is None:
                                        raise PortableFault(1, None)
                                    value_123 = value_122.get()
                                    value_124 = (value_123._fields[8].get() if value_123._addressed & (1 << 8) else value_123._fields[8])
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_125 = value_124.get()
                                    value_126 = local_t2p_l42_cf6373f4d7_110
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
                                    value_129 = value_125.cells[value_128].get()
                                    local_t2p_l43_afdf41e8b9_129 = value_129
                                    _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_129)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_131 = local_t2p_l42_cf6373f4d7_110
                                    value_132 = value_131 != 0.0
                                    if value_132:
                                        def value_133():
                                            nonlocal local_t2p_l37_91a9f6584d_22, local_t2p_l40_8779ef86a9_68, local_t2p_l42_cf6373f4d7_110
                                            try:
                                                value_134 = local_t2p_l37_91a9f6584d_22
                                                value_135 = value_134 + ","
                                                local_t2p_l37_91a9f6584d_22 = value_135
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_133()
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
                                    value_136 = local_t2p_l37_91a9f6584d_22
                                    value_137 = local_t2p_l43_afdf41e8b9_129
                                    if value_137 is None:
                                        raise PortableFault(1, None)
                                    value_138 = value_137.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = (value_138._fields[0].get() if value_138._addressed & (1 << 0) else value_138._fields[0])
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd(state, value_140)
                                    value_142 = value_141 + ":"
                                    value_143 = local_t2p_l40_8779ef86a9_68
                                    value_144 = value_143
                                    if value_143:
                                        value_145 = local_t2p_l43_afdf41e8b9_129
                                        if value_145 is None:
                                            raise PortableFault(1, None)
                                        value_146 = value_145.get()
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = (value_146._fields[0].get() if value_146._addressed & (1 << 0) else value_146._fields[0])
                                        value_148 = value_147 == "value"
                                        value_144 = value_148
                                    if value_144:
                                        value_149 = ""
                                    else:
                                        value_150 = local_t2p_l43_afdf41e8b9_129
                                        if value_150 is None:
                                            raise PortableFault(1, None)
                                        value_151 = value_150.get()
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = (value_151._fields[1].get() if value_151._addressed & (1 << 1) else value_151._fields[1])
                                        value_149 = value_152
                                    value_153 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd(state, value_153)
                                    value_155 = value_142 + value_154
                                    value_156 = value_136 + value_155
                                    local_t2p_l37_91a9f6584d_22 = value_156
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_157 = local_t2p_l42_cf6373f4d7_110
                                value_158 = value_157 + 1.0
                                local_t2p_l42_cf6373f4d7_110 = value_158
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
                value_159 = local_t2p_l37_91a9f6584d_22
                value_160 = value_159 + "},\"children\":["
                local_t2p_l37_91a9f6584d_22 = value_160
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l44_98e87f3811_160 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_162 = local_t2p_l44_98e87f3811_160
                            value_163 = local_t2p_l36_817f2a98e4_21
                            if value_163 is None:
                                raise PortableFault(1, None)
                            value_164 = value_163.get()
                            value_165 = (value_164._fields[6].get() if value_164._addressed & (1 << 6) else value_164._fields[6])
                            if value_165 is None:
                                raise PortableFault(1, None)
                            value_166 = value_165.get()
                            value_167 = len(value_166.cells)
                            value_168 = int(value_167) & ((1 << 64) - 1)
                            value_169 = float(value_168)
                            value_170 = value_162 < value_169
                            value_171 = value_170
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_171:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_172 = local_t2p_l44_98e87f3811_160
                                value_173 = value_172 != 0.0
                                if value_173:
                                    try:
                                        value_174 = local_t2p_l37_91a9f6584d_22
                                        value_175 = value_174 + ","
                                        local_t2p_l37_91a9f6584d_22 = value_175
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
                                value_176 = local_t2p_l37_91a9f6584d_22
                                with _roots.heap.scope_context:
                                    try:
                                        value_177 = local_t2p_l36_817f2a98e4_21
                                        if value_177 is None:
                                            raise PortableFault(1, None)
                                        value_178 = value_177.get()
                                        value_179 = (value_178._fields[6].get() if value_178._addressed & (1 << 6) else value_178._fields[6])
                                        if value_179 is None:
                                            raise PortableFault(1, None)
                                        value_180 = value_179.get()
                                        value_181 = local_t2p_l44_98e87f3811_160
                                        value_182 = value_181
                                        if math.isnan(value_182):
                                            value_182 = 0
                                        elif math.isinf(value_182):
                                            value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                                        else:
                                            value_182 = int(value_182)
                                        value_183 = int(value_182) & ((1 << 64) - 1)
                                        if value_183 < 0 or value_183 >= len(value_180.cells):
                                            raise PortableFault(1, None)
                                        value_184 = value_180.cells[value_183].get()
                                        local_t2p_l45_43479e4ff3_184 = value_184
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_186 = local_t2p_l45_43479e4ff3_184
                                    value_187 = value_186 == 0.0
                                    if value_187:
                                        value_188 = "0"
                                    else:
                                        value_189 = local_t2p_l45_43479e4ff3_184
                                        value_190 = _roots.keep(_t2p_float_text(value_189, 64, "Decimal"))
                                        value_188 = value_190
                                    value_191 = _roots.keep(value_188)
                                value_192 = value_176 + value_191
                                local_t2p_l37_91a9f6584d_22 = value_192
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_193 = local_t2p_l44_98e87f3811_160
                                value_194 = value_193 + 1.0
                                local_t2p_l44_98e87f3811_160 = value_194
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
                value_195 = local_t2p_l37_91a9f6584d_22
                value_196 = value_195 + "],\"styles\":["
                local_t2p_l37_91a9f6584d_22 = value_196
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l46_1d7e83e9bb_196 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_198 = local_t2p_l36_817f2a98e4_21
                if value_198 is None:
                    raise PortableFault(1, None)
                value_199 = value_198.get()
                _stmt_stack[-1].append(value_199)
                value_200 = (value_199._fields[2].get() if value_199._addressed & (1 << 2) else value_199._fields[2])
                value_201 = value_200 != ""
                if value_201:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l47_e24738c294_201 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_203 = local_t2p_l47_e24738c294_201
                                    value_204 = local_t2p_l28_fa5f01525c_0.get()
                                    if value_204 is None:
                                        raise PortableFault(1, None)
                                    value_205 = value_204.get()
                                    value_206 = (value_205._fields[12].get() if value_205._addressed & (1 << 12) else value_205._fields[12])
                                    if value_206 is None:
                                        raise PortableFault(1, None)
                                    value_207 = value_206.get()
                                    value_208 = len(value_207.cells)
                                    value_209 = int(value_208) & ((1 << 64) - 1)
                                    value_210 = float(value_209)
                                    value_211 = value_203 < value_210
                                    value_212 = value_211
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_212:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_213 = local_t2p_l28_fa5f01525c_0.get()
                                            if value_213 is None:
                                                raise PortableFault(1, None)
                                            value_214 = value_213.get()
                                            value_215 = (value_214._fields[12].get() if value_214._addressed & (1 << 12) else value_214._fields[12])
                                            if value_215 is None:
                                                raise PortableFault(1, None)
                                            value_216 = value_215.get()
                                            value_217 = local_t2p_l47_e24738c294_201
                                            value_218 = value_217
                                            if math.isnan(value_218):
                                                value_218 = 0
                                            elif math.isinf(value_218):
                                                value_218 = ((1 << 64) - 1) if value_218 > 0 else 0
                                            else:
                                                value_218 = int(value_218)
                                            value_219 = int(value_218) & ((1 << 64) - 1)
                                            if value_219 < 0 or value_219 >= len(value_216.cells):
                                                raise PortableFault(1, None)
                                            value_220 = value_216.cells[value_219].get()
                                            local_t2p_l48_6e13c3f6c3_220 = _roots.bind(_Cell(value_220))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            def value_222():
                                                nonlocal local_t2p_l37_91a9f6584d_22, local_t2p_l40_8779ef86a9_68, local_t2p_l46_1d7e83e9bb_196, local_t2p_l47_e24738c294_201
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_223 = local_t2p_l48_6e13c3f6c3_220.get()
                                                        if value_223 is None:
                                                            raise PortableFault(1, None)
                                                        value_224 = value_223.get()
                                                        value_225 = (value_224._fields[2].get() if value_224._addressed & (1 << 2) else value_224._fields[2])
                                                        if value_225 is None:
                                                            raise PortableFault(1, None)
                                                        value_226 = value_225.get()
                                                        value_227 = (value_226._fields[0].get() if value_226._addressed & (1 << 0) else value_226._fields[0])
                                                        value_228 = local_t2p_l48_6e13c3f6c3_220.get()
                                                        if value_228 is None:
                                                            raise PortableFault(1, None)
                                                        value_229 = value_228.get()
                                                        value_230 = (value_229._fields[2].get() if value_229._addressed & (1 << 2) else value_229._fields[2])
                                                        if value_230 is None:
                                                            raise PortableFault(1, None)
                                                        value_231 = value_230.get()
                                                        value_232 = (value_231._fields[1].get() if value_231._addressed & (1 << 1) else value_231._fields[1])
                                                        value_233 = local_t2p_l32_adacdc6612_4.get()
                                                        value_234 = local_t2p_l33_2273933e52_5.get()
                                                        value_235 = unit_79b938eedb28.Type_t2p_rt_css_cascade_ts_CssEnvironment_717_159bc6ba4f(value_227, value_232, value_233, value_234)
                                                        local_t2p_l49_dfa465f779_235 = _roots.bind(_Cell(value_235))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_237 = _roots.keep(local_t2p_l49_dfa465f779_235)
                                                    value_238 = value_237
                                                return value_238
                                            value_239 = _roots.keep(value_222())
                                            local_t2p_l50_a93244f920_239 = _roots.bind(_Cell(value_239))
                                        with _roots.heap.statement_context:
                                            def value_241():
                                                nonlocal local_t2p_l37_91a9f6584d_22, local_t2p_l40_8779ef86a9_68, local_t2p_l46_1d7e83e9bb_196, local_t2p_l47_e24738c294_201
                                                try:
                                                    local_t2p_l51_495981ac44_241 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_243 = local_t2p_l51_495981ac44_241
                                                            value_244 = local_t2p_l48_6e13c3f6c3_220.get()
                                                            if value_244 is None:
                                                                raise PortableFault(1, None)
                                                            value_245 = value_244.get()
                                                            value_246 = (value_245._fields[1].get() if value_245._addressed & (1 << 1) else value_245._fields[1])
                                                            if value_246 is None:
                                                                raise PortableFault(1, None)
                                                            value_247 = value_246.get()
                                                            value_248 = (value_247._fields[1].get() if value_247._addressed & (1 << 1) else value_247._fields[1])
                                                            if value_248 is None:
                                                                raise PortableFault(1, None)
                                                            value_249 = value_248.get()
                                                            value_250 = len(value_249.cells)
                                                            value_251 = int(value_250) & ((1 << 64) - 1)
                                                            value_252 = float(value_251)
                                                            value_253 = value_243 < value_252
                                                            value_254 = value_253
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_254:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_255 = local_t2p_l48_6e13c3f6c3_220.get()
                                                                    if value_255 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_256 = value_255.get()
                                                                    value_257 = (value_256._fields[1].get() if value_256._addressed & (1 << 1) else value_256._fields[1])
                                                                    if value_257 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_258 = value_257.get()
                                                                    value_259 = (value_258._fields[1].get() if value_258._addressed & (1 << 1) else value_258._fields[1])
                                                                    if value_259 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_260 = value_259.get()
                                                                    value_261 = local_t2p_l51_495981ac44_241
                                                                    value_262 = value_261
                                                                    if math.isnan(value_262):
                                                                        value_262 = 0
                                                                    elif math.isinf(value_262):
                                                                        value_262 = ((1 << 64) - 1) if value_262 > 0 else 0
                                                                    else:
                                                                        value_262 = int(value_262)
                                                                    value_263 = int(value_262) & ((1 << 64) - 1)
                                                                    if value_263 < 0 or value_263 >= len(value_260.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_264 = value_260.cells[value_263].get()
                                                                    local_t2p_l52_4223434bf1_264 = _roots.bind(_Cell(value_264))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                try:
                                                                    value_266 = local_t2p_l31_c45a39a612_3.get()
                                                                    if value_266 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_267 = value_266.get()
                                                                    value_268 = local_t2p_l47_e24738c294_201
                                                                    value_269 = value_268
                                                                    if math.isnan(value_269):
                                                                        value_269 = 0
                                                                    elif math.isinf(value_269):
                                                                        value_269 = ((1 << 64) - 1) if value_269 > 0 else 0
                                                                    else:
                                                                        value_269 = int(value_269)
                                                                    value_270 = int(value_269) & ((1 << 64) - 1)
                                                                    if value_270 < 0 or value_270 >= len(value_267.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_271 = value_267.cells[value_270].get()
                                                                    if value_271 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_272 = value_271.get()
                                                                    value_273 = (value_272._fields[3].get() if value_272._addressed & (1 << 3) else value_272._fields[3])
                                                                    if value_273 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_274 = value_273.get()
                                                                    value_275 = local_t2p_l51_495981ac44_241
                                                                    value_276 = value_275
                                                                    if math.isnan(value_276):
                                                                        value_276 = 0
                                                                    elif math.isinf(value_276):
                                                                        value_276 = ((1 << 64) - 1) if value_276 > 0 else 0
                                                                    else:
                                                                        value_276 = int(value_276)
                                                                    value_277 = int(value_276) & ((1 << 64) - 1)
                                                                    if value_277 < 0 or value_277 >= len(value_274.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_278 = value_274.cells[value_277].get()
                                                                    local_t2p_l53_5fc9cb59f5_278 = _roots.bind(_Cell(value_278))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_280 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                    _stmt_stack[-1].append(value_280)
                                                                    if value_280 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_281 = value_280.get()
                                                                    _stmt_stack[-1].append(value_281)
                                                                    value_282 = (value_281._fields[3].get() if value_281._addressed & (1 << 3) else value_281._fields[3])
                                                                    value_283 = not (value_282)
                                                                    if value_283:
                                                                        with _roots.heap.statement_context:
                                                                            value_284 = None
                                                                            try:
                                                                                value_286 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                                _stmt_stack[-1].append(value_286)
                                                                                if value_286 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_287 = value_286.get()
                                                                                _stmt_stack[-1].append(value_287)
                                                                                value_285 = value_287
                                                                            except PortableFault as value_288:
                                                                                value_284 = value_288
                                                                                value_285 = None
                                                                            value_289 = local_t2p_l52_4223434bf1_264.get()
                                                                            _stmt_stack[-1].append(value_289)
                                                                            if value_289 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_290 = value_289.get()
                                                                            _stmt_stack[-1].append(value_290)
                                                                            value_291 = (value_290._fields[3].get() if value_290._addressed & (1 << 3) else value_290._fields[3])
                                                                            _stmt_stack[-1].append(value_291)
                                                                            value_292 = _Cell(value_291)
                                                                            _stmt_stack[-1].append(value_292)
                                                                            value_293 = local_t2p_l50_a93244f920_239.get()
                                                                            _stmt_stack[-1].append(value_293)
                                                                            value_294 = _Cell(value_293)
                                                                            _stmt_stack[-1].append(value_294)
                                                                            value_295 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssConditions_4180_f1305076e7(state, value_292, value_294)
                                                                            if value_284 is not None:
                                                                                raise value_284
                                                                            value_285._cell(4).value = value_295
                                                                        try:
                                                                            value_296 = None
                                                                            try:
                                                                                value_298 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                                if value_298 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_299 = value_298.get()
                                                                                value_297 = value_299
                                                                            except PortableFault as value_300:
                                                                                value_296 = value_300
                                                                                value_297 = None
                                                                            if value_296 is not None:
                                                                                raise value_296
                                                                            value_297._cell(3).value = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_301 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                    _stmt_stack[-1].append(value_301)
                                                                    if value_301 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_302 = value_301.get()
                                                                    _stmt_stack[-1].append(value_302)
                                                                    value_303 = (value_302._fields[4].get() if value_302._addressed & (1 << 4) else value_302._fields[4])
                                                                    value_304 = not (value_303)
                                                                    if value_304:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                                try:
                                                                    local_t2p_l54_0591951947_304 = False
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_306 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_545____3f1cab3f5e(0.0, 0.0, 0.0)
                                                                            local_t2p_l55_88de113ff7_306 = _roots.bind(_Cell(value_306))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_308 = _roots.keep(local_t2p_l55_88de113ff7_306)
                                                                        value_309 = value_308
                                                                    local_t2p_l56_3eec12e389_309 = _roots.bind(_Cell(value_309))
                                                                with _roots.heap.statement_context:
                                                                    try:
                                                                        local_t2p_l57_b6d032597d_310 = 0.0
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_312 = local_t2p_l57_b6d032597d_310
                                                                                value_313 = local_t2p_l52_4223434bf1_264.get()
                                                                                if value_313 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_314 = value_313.get()
                                                                                value_315 = (value_314._fields[1].get() if value_314._addressed & (1 << 1) else value_314._fields[1])
                                                                                if value_315 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_316 = value_315.get()
                                                                                value_317 = len(value_316.cells)
                                                                                value_318 = int(value_317) & ((1 << 64) - 1)
                                                                                value_319 = float(value_318)
                                                                                value_320 = value_312 < value_319
                                                                                value_321 = value_320
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            if not value_321:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_322 = local_t2p_l52_4223434bf1_264.get()
                                                                                    _stmt_stack[-1].append(value_322)
                                                                                    if value_322 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_323 = value_322.get()
                                                                                    _stmt_stack[-1].append(value_323)
                                                                                    value_324 = (value_323._fields[0].get() if value_323._addressed & (1 << 0) else value_323._fields[0])
                                                                                    _stmt_stack[-1].append(value_324)
                                                                                    value_325 = _Cell(value_324)
                                                                                    _stmt_stack[-1].append(value_325)
                                                                                    value_326 = local_t2p_l52_4223434bf1_264.get()
                                                                                    _stmt_stack[-1].append(value_326)
                                                                                    if value_326 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_327 = value_326.get()
                                                                                    _stmt_stack[-1].append(value_327)
                                                                                    value_328 = (value_327._fields[1].get() if value_327._addressed & (1 << 1) else value_327._fields[1])
                                                                                    _stmt_stack[-1].append(value_328)
                                                                                    if value_328 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_329 = value_328.get()
                                                                                    _stmt_stack[-1].append(value_329)
                                                                                    value_330 = local_t2p_l57_b6d032597d_310
                                                                                    value_331 = value_330
                                                                                    if math.isnan(value_331):
                                                                                        value_331 = 0
                                                                                    elif math.isinf(value_331):
                                                                                        value_331 = ((1 << 64) - 1) if value_331 > 0 else 0
                                                                                    else:
                                                                                        value_331 = int(value_331)
                                                                                    value_332 = int(value_331) & ((1 << 64) - 1)
                                                                                    if value_332 < 0 or value_332 >= len(value_329.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_333 = value_329.cells[value_332].get()
                                                                                    value_334 = _Cell(value_333)
                                                                                    _stmt_stack[-1].append(value_334)
                                                                                    value_335 = local_t2p_l35_b2aa569bbd_12.get()
                                                                                    _stmt_stack[-1].append(value_335)
                                                                                    value_336 = _Cell(value_335)
                                                                                    _stmt_stack[-1].append(value_336)
                                                                                    value_337 = local_t2p_l29_4c5d1997b2_1.get()
                                                                                    value_338 = _Cell(value_337)
                                                                                    _stmt_stack[-1].append(value_338)
                                                                                    value_339 = local_t2p_l30_f4b3324412_2.get()
                                                                                    _stmt_stack[-1].append(value_339)
                                                                                    value_340 = _Cell(value_339)
                                                                                    _stmt_stack[-1].append(value_340)
                                                                                    value_341 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssMatchesObserv_1032a649bf(state, value_325, value_334, value_336, value_338, value_340)
                                                                                    if value_341:
                                                                                        def value_342():
                                                                                            nonlocal local_t2p_l37_91a9f6584d_22, local_t2p_l40_8779ef86a9_68, local_t2p_l46_1d7e83e9bb_196, local_t2p_l47_e24738c294_201, local_t2p_l51_495981ac44_241, local_t2p_l54_0591951947_304, local_t2p_l57_b6d032597d_310
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    while True:
                                                                                                        try:
                                                                                                            value_343 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                                                            if value_343 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_344 = value_343.get()
                                                                                                            value_345 = (value_344._fields[5].get() if value_344._addressed & (1 << 5) else value_344._fields[5])
                                                                                                            if value_345 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_346 = value_345.get()
                                                                                                            value_347 = len(value_346.cells)
                                                                                                            value_348 = int(value_347) & ((1 << 64) - 1)
                                                                                                            value_349 = float(value_348)
                                                                                                            value_350 = local_t2p_l57_b6d032597d_310
                                                                                                            value_351 = value_349 <= value_350
                                                                                                            value_352 = value_351
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        if not value_352:
                                                                                                            break
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_353 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                                                                _stmt_stack[-1].append(value_353)
                                                                                                                if value_353 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_354 = value_353.get()
                                                                                                                _stmt_stack[-1].append(value_354)
                                                                                                                value_355 = (value_354._fields[5].get() if value_354._addressed & (1 << 5) else value_354._fields[5])
                                                                                                                _stmt_stack[-1].append(value_355)
                                                                                                                if value_355 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_356 = value_355.get()
                                                                                                                _stmt_stack[-1].append(value_356)
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    try:
                                                                                                                        value_357 = -(1.0)
                                                                                                                        value_358 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_545____3f1cab3f5e(value_357, 0.0, 0.0)
                                                                                                                        local_t2p_l58_6c79e4146d_358 = _roots.bind(_Cell(value_358))
                                                                                                                    finally:
                                                                                                                        if _stmt_heap.tables:
                                                                                                                            _stmt_heap.work += 1
                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                _stmt_heap.collect()
                                                                                                                    value_360 = _roots.keep(local_t2p_l58_6c79e4146d_358)
                                                                                                                    value_361 = value_360
                                                                                                                value_362 = value_356.capacity
                                                                                                                try:
                                                                                                                    value_356.cells.append(_Cell(value_361))
                                                                                                                    value_363 = len(value_356.cells)
                                                                                                                    value_356.capacity = value_362 if value_363 <= value_362 else max(value_363, max(1, value_362 * 2))
                                                                                                                    if value_356.capacity != value_362:
                                                                                                                        value_356.owner = object()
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
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_364 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                                                    _stmt_stack[-1].append(value_364)
                                                                                                    if value_364 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_365 = value_364.get()
                                                                                                    _stmt_stack[-1].append(value_365)
                                                                                                    value_366 = (value_365._fields[5].get() if value_365._addressed & (1 << 5) else value_365._fields[5])
                                                                                                    _stmt_stack[-1].append(value_366)
                                                                                                    if value_366 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_367 = value_366.get()
                                                                                                    _stmt_stack[-1].append(value_367)
                                                                                                    value_368 = local_t2p_l57_b6d032597d_310
                                                                                                    value_369 = value_368
                                                                                                    if math.isnan(value_369):
                                                                                                        value_369 = 0
                                                                                                    elif math.isinf(value_369):
                                                                                                        value_369 = ((1 << 64) - 1) if value_369 > 0 else 0
                                                                                                    else:
                                                                                                        value_369 = int(value_369)
                                                                                                    value_370 = int(value_369) & ((1 << 64) - 1)
                                                                                                    if value_370 < 0 or value_370 >= len(value_367.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_371 = value_367.cells[value_370].get()
                                                                                                    _stmt_stack[-1].append(value_371)
                                                                                                    if value_371 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_372 = value_371.get()
                                                                                                    _stmt_stack[-1].append(value_372)
                                                                                                    value_373 = (value_372._fields[0].get() if value_372._addressed & (1 << 0) else value_372._fields[0])
                                                                                                    value_374 = value_373 < 0.0
                                                                                                    if value_374:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_375 = None
                                                                                                            try:
                                                                                                                value_377 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                                                                _stmt_stack[-1].append(value_377)
                                                                                                                if value_377 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_378 = value_377.get()
                                                                                                                _stmt_stack[-1].append(value_378)
                                                                                                                value_379 = (value_378._fields[5].get() if value_378._addressed & (1 << 5) else value_378._fields[5])
                                                                                                                _stmt_stack[-1].append(value_379)
                                                                                                                if value_379 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_380 = value_379.get()
                                                                                                                _stmt_stack[-1].append(value_380)
                                                                                                                value_376 = value_380
                                                                                                            except PortableFault as value_381:
                                                                                                                value_375 = value_381
                                                                                                                value_376 = None
                                                                                                            value_382 = local_t2p_l57_b6d032597d_310
                                                                                                            value_383 = value_382
                                                                                                            if math.isnan(value_383):
                                                                                                                value_383 = 0
                                                                                                            elif math.isinf(value_383):
                                                                                                                value_383 = ((1 << 64) - 1) if value_383 > 0 else 0
                                                                                                            else:
                                                                                                                value_383 = int(value_383)
                                                                                                            value_384 = int(value_383) & ((1 << 64) - 1)
                                                                                                            value_385 = local_t2p_l52_4223434bf1_264.get()
                                                                                                            _stmt_stack[-1].append(value_385)
                                                                                                            if value_385 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_386 = value_385.get()
                                                                                                            _stmt_stack[-1].append(value_386)
                                                                                                            value_387 = (value_386._fields[0].get() if value_386._addressed & (1 << 0) else value_386._fields[0])
                                                                                                            _stmt_stack[-1].append(value_387)
                                                                                                            value_388 = _Cell(value_387)
                                                                                                            _stmt_stack[-1].append(value_388)
                                                                                                            value_389 = local_t2p_l52_4223434bf1_264.get()
                                                                                                            _stmt_stack[-1].append(value_389)
                                                                                                            if value_389 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_390 = value_389.get()
                                                                                                            _stmt_stack[-1].append(value_390)
                                                                                                            value_391 = (value_390._fields[1].get() if value_390._addressed & (1 << 1) else value_390._fields[1])
                                                                                                            _stmt_stack[-1].append(value_391)
                                                                                                            if value_391 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_392 = value_391.get()
                                                                                                            _stmt_stack[-1].append(value_392)
                                                                                                            value_393 = local_t2p_l57_b6d032597d_310
                                                                                                            value_394 = value_393
                                                                                                            if math.isnan(value_394):
                                                                                                                value_394 = 0
                                                                                                            elif math.isinf(value_394):
                                                                                                                value_394 = ((1 << 64) - 1) if value_394 > 0 else 0
                                                                                                            else:
                                                                                                                value_394 = int(value_394)
                                                                                                            value_395 = int(value_394) & ((1 << 64) - 1)
                                                                                                            if value_395 < 0 or value_395 >= len(value_392.cells):
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_396 = value_392.cells[value_395].get()
                                                                                                            value_397 = _Cell(value_396)
                                                                                                            _stmt_stack[-1].append(value_397)
                                                                                                            value_398 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssSpecificity_1_e54a1bee05(state, value_388, value_397)
                                                                                                            _stmt_stack[-1].append(value_398)
                                                                                                            if value_375 is not None:
                                                                                                                raise value_375
                                                                                                            if value_384 < 0 or value_384 >= len(value_376.cells):
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_376.cells[value_384].value = value_398
                                                                                                    else:
                                                                                                        pass
                                                                                                try:
                                                                                                    value_399 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                                                    if value_399 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_400 = value_399.get()
                                                                                                    value_401 = (value_400._fields[5].get() if value_400._addressed & (1 << 5) else value_400._fields[5])
                                                                                                    if value_401 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_402 = value_401.get()
                                                                                                    value_403 = local_t2p_l57_b6d032597d_310
                                                                                                    value_404 = value_403
                                                                                                    if math.isnan(value_404):
                                                                                                        value_404 = 0
                                                                                                    elif math.isinf(value_404):
                                                                                                        value_404 = ((1 << 64) - 1) if value_404 > 0 else 0
                                                                                                    else:
                                                                                                        value_404 = int(value_404)
                                                                                                    value_405 = int(value_404) & ((1 << 64) - 1)
                                                                                                    if value_405 < 0 or value_405 >= len(value_402.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_406 = value_402.cells[value_405].get()
                                                                                                    local_t2p_l59_1390630493_406 = value_406
                                                                                                    _roots.scopes[-1].append(local_t2p_l59_1390630493_406)
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_408 = local_t2p_l54_0591951947_304
                                                                                                    value_409 = not (value_408)
                                                                                                    value_410 = value_409
                                                                                                    if not value_409:
                                                                                                        value_411 = local_t2p_l59_1390630493_406
                                                                                                        value_412 = _Cell(value_411)
                                                                                                        _stmt_stack[-1].append(value_412)
                                                                                                        value_413 = local_t2p_l56_3eec12e389_309.get()
                                                                                                        _stmt_stack[-1].append(value_413)
                                                                                                        value_414 = _Cell(value_413)
                                                                                                        _stmt_stack[-1].append(value_414)
                                                                                                        value_415 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssWeightGreater_b7b2f6e7b5(state, value_412, value_414)
                                                                                                        value_410 = value_415
                                                                                                    if value_410:
                                                                                                        try:
                                                                                                            value_416 = local_t2p_l59_1390630493_406
                                                                                                            local_t2p_l56_3eec12e389_309.value = value_416
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                    else:
                                                                                                        pass
                                                                                                try:
                                                                                                    local_t2p_l54_0591951947_304 = True
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                        value_342()
                                                                                    else:
                                                                                        pass
                                                                            except _Continue:
                                                                                pass
                                                                            except _Break:
                                                                                break
                                                                            try:
                                                                                try:
                                                                                    value_417 = local_t2p_l57_b6d032597d_310
                                                                                    value_418 = value_417 + 1.0
                                                                                    local_t2p_l57_b6d032597d_310 = value_418
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            except _Continue:
                                                                                continue
                                                                            except _Break:
                                                                                break
                                                                with _roots.heap.statement_context:
                                                                    value_419 = local_t2p_l54_0591951947_304
                                                                    value_420 = not (value_419)
                                                                    if value_420:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_421 = local_t2p_l52_4223434bf1_264.get()
                                                                    _stmt_stack[-1].append(value_421)
                                                                    if value_421 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_422 = value_421.get()
                                                                    _stmt_stack[-1].append(value_422)
                                                                    value_423 = (value_422._fields[2].get() if value_422._addressed & (1 << 2) else value_422._fields[2])
                                                                    _stmt_stack[-1].append(value_423)
                                                                    if value_423 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_424 = value_423.get()
                                                                    _stmt_stack[-1].append(value_424)
                                                                    value_425 = len(value_424.cells)
                                                                    value_426 = int(value_425) & ((1 << 64) - 1)
                                                                    value_427 = float(value_426)
                                                                    value_428 = value_427 == 0.0
                                                                    if value_428:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_429 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                    _stmt_stack[-1].append(value_429)
                                                                    if value_429 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_430 = value_429.get()
                                                                    _stmt_stack[-1].append(value_430)
                                                                    value_431 = (value_430._fields[2].get() if value_430._addressed & (1 << 2) else value_430._fields[2])
                                                                    value_432 = not (value_431)
                                                                    value_433 = value_432
                                                                    if not value_432:
                                                                        value_434 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                        _stmt_stack[-1].append(value_434)
                                                                        if value_434 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_435 = value_434.get()
                                                                        _stmt_stack[-1].append(value_435)
                                                                        value_436 = (value_435._fields[0].get() if value_435._addressed & (1 << 0) else value_435._fields[0])
                                                                        _stmt_stack[-1].append(value_436)
                                                                        if value_436 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_437 = value_436.get()
                                                                        _stmt_stack[-1].append(value_437)
                                                                        value_438 = (value_437._fields[0].get() if value_437._addressed & (1 << 0) else value_437._fields[0])
                                                                        value_439 = local_t2p_l56_3eec12e389_309.get()
                                                                        _stmt_stack[-1].append(value_439)
                                                                        if value_439 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_440 = value_439.get()
                                                                        _stmt_stack[-1].append(value_440)
                                                                        value_441 = (value_440._fields[0].get() if value_440._addressed & (1 << 0) else value_440._fields[0])
                                                                        value_442 = value_438 != value_441
                                                                        value_433 = value_442
                                                                    value_443 = value_433
                                                                    if not value_433:
                                                                        value_444 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                        _stmt_stack[-1].append(value_444)
                                                                        if value_444 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_445 = value_444.get()
                                                                        _stmt_stack[-1].append(value_445)
                                                                        value_446 = (value_445._fields[0].get() if value_445._addressed & (1 << 0) else value_445._fields[0])
                                                                        _stmt_stack[-1].append(value_446)
                                                                        if value_446 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_447 = value_446.get()
                                                                        _stmt_stack[-1].append(value_447)
                                                                        value_448 = (value_447._fields[1].get() if value_447._addressed & (1 << 1) else value_447._fields[1])
                                                                        value_449 = local_t2p_l56_3eec12e389_309.get()
                                                                        _stmt_stack[-1].append(value_449)
                                                                        if value_449 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_450 = value_449.get()
                                                                        _stmt_stack[-1].append(value_450)
                                                                        value_451 = (value_450._fields[1].get() if value_450._addressed & (1 << 1) else value_450._fields[1])
                                                                        value_452 = value_448 != value_451
                                                                        value_443 = value_452
                                                                    value_453 = value_443
                                                                    if not value_443:
                                                                        value_454 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                        _stmt_stack[-1].append(value_454)
                                                                        if value_454 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_455 = value_454.get()
                                                                        _stmt_stack[-1].append(value_455)
                                                                        value_456 = (value_455._fields[0].get() if value_455._addressed & (1 << 0) else value_455._fields[0])
                                                                        _stmt_stack[-1].append(value_456)
                                                                        if value_456 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_457 = value_456.get()
                                                                        _stmt_stack[-1].append(value_457)
                                                                        value_458 = (value_457._fields[2].get() if value_457._addressed & (1 << 2) else value_457._fields[2])
                                                                        value_459 = local_t2p_l56_3eec12e389_309.get()
                                                                        _stmt_stack[-1].append(value_459)
                                                                        if value_459 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_460 = value_459.get()
                                                                        _stmt_stack[-1].append(value_460)
                                                                        value_461 = (value_460._fields[2].get() if value_460._addressed & (1 << 2) else value_460._fields[2])
                                                                        value_462 = value_458 != value_461
                                                                        value_453 = value_462
                                                                    if value_453:
                                                                        try:
                                                                            local_t2p_l60_9f8a8b22eb_462 = ""
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            try:
                                                                                local_t2p_l61_2f58a2b6a6_463 = 0.0
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                while True:
                                                                                    try:
                                                                                        value_465 = local_t2p_l61_2f58a2b6a6_463
                                                                                        value_466 = local_t2p_l52_4223434bf1_264.get()
                                                                                        if value_466 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_467 = value_466.get()
                                                                                        value_468 = (value_467._fields[2].get() if value_467._addressed & (1 << 2) else value_467._fields[2])
                                                                                        if value_468 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_469 = value_468.get()
                                                                                        value_470 = len(value_469.cells)
                                                                                        value_471 = int(value_470) & ((1 << 64) - 1)
                                                                                        value_472 = float(value_471)
                                                                                        value_473 = value_465 < value_472
                                                                                        value_474 = value_473
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    if not value_474:
                                                                                        break
                                                                                    try:
                                                                                        def value_475():
                                                                                            nonlocal local_t2p_l37_91a9f6584d_22, local_t2p_l40_8779ef86a9_68, local_t2p_l46_1d7e83e9bb_196, local_t2p_l47_e24738c294_201, local_t2p_l51_495981ac44_241, local_t2p_l54_0591951947_304, local_t2p_l60_9f8a8b22eb_462, local_t2p_l61_2f58a2b6a6_463
                                                                                            try:
                                                                                                value_476 = local_t2p_l52_4223434bf1_264.get()
                                                                                                if value_476 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_477 = value_476.get()
                                                                                                value_478 = (value_477._fields[2].get() if value_477._addressed & (1 << 2) else value_477._fields[2])
                                                                                                if value_478 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_479 = value_478.get()
                                                                                                value_480 = local_t2p_l61_2f58a2b6a6_463
                                                                                                value_481 = value_480
                                                                                                if math.isnan(value_481):
                                                                                                    value_481 = 0
                                                                                                elif math.isinf(value_481):
                                                                                                    value_481 = ((1 << 64) - 1) if value_481 > 0 else 0
                                                                                                else:
                                                                                                    value_481 = int(value_481)
                                                                                                value_482 = int(value_481) & ((1 << 64) - 1)
                                                                                                if value_482 < 0 or value_482 >= len(value_479.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_483 = value_479.cells[value_482].get()
                                                                                                local_t2p_l62_b3013a9588_483 = value_483
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            with _roots.heap.statement_context:
                                                                                                value_485 = local_t2p_l61_2f58a2b6a6_463
                                                                                                value_486 = value_485 != 0.0
                                                                                                if value_486:
                                                                                                    try:
                                                                                                        value_487 = local_t2p_l60_9f8a8b22eb_462
                                                                                                        value_488 = value_487 + ","
                                                                                                        local_t2p_l60_9f8a8b22eb_462 = value_488
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                else:
                                                                                                    pass
                                                                                            with _roots.heap.statement_context:
                                                                                                value_489 = local_t2p_l60_9f8a8b22eb_462
                                                                                                value_490 = local_t2p_l52_4223434bf1_264.get()
                                                                                                _stmt_stack[-1].append(value_490)
                                                                                                if value_490 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_491 = value_490.get()
                                                                                                _stmt_stack[-1].append(value_491)
                                                                                                value_492 = (value_491._fields[0].get() if value_491._addressed & (1 << 0) else value_491._fields[0])
                                                                                                _stmt_stack[-1].append(value_492)
                                                                                                value_493 = _Cell(value_492)
                                                                                                _stmt_stack[-1].append(value_493)
                                                                                                value_494 = local_t2p_l62_b3013a9588_483
                                                                                                value_495 = _Cell(value_494)
                                                                                                _stmt_stack[-1].append(value_495)
                                                                                                value_496 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssProperty_8550___58f050dbe6(state, value_493, value_495)
                                                                                                value_497 = _Cell(value_496)
                                                                                                _stmt_stack[-1].append(value_497)
                                                                                                value_498 = fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd(state, value_497)
                                                                                                value_499 = "{\"name\":" + value_498
                                                                                                value_500 = value_499 + ",\"value\":"
                                                                                                value_501 = local_t2p_l52_4223434bf1_264.get()
                                                                                                _stmt_stack[-1].append(value_501)
                                                                                                if value_501 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_502 = value_501.get()
                                                                                                _stmt_stack[-1].append(value_502)
                                                                                                value_503 = (value_502._fields[0].get() if value_502._addressed & (1 << 0) else value_502._fields[0])
                                                                                                _stmt_stack[-1].append(value_503)
                                                                                                value_504 = _Cell(value_503)
                                                                                                _stmt_stack[-1].append(value_504)
                                                                                                value_505 = local_t2p_l52_4223434bf1_264.get()
                                                                                                _stmt_stack[-1].append(value_505)
                                                                                                if value_505 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_506 = value_505.get()
                                                                                                _stmt_stack[-1].append(value_506)
                                                                                                value_507 = (value_506._fields[0].get() if value_506._addressed & (1 << 0) else value_506._fields[0])
                                                                                                _stmt_stack[-1].append(value_507)
                                                                                                value_508 = _Cell(value_507)
                                                                                                _stmt_stack[-1].append(value_508)
                                                                                                value_509 = local_t2p_l62_b3013a9588_483
                                                                                                value_510 = _Cell(value_509)
                                                                                                _stmt_stack[-1].append(value_510)
                                                                                                value_511 = _Cell("value")
                                                                                                _stmt_stack[-1].append(value_511)
                                                                                                value_512 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_508, value_510, value_511)
                                                                                                value_513 = _Cell(value_512)
                                                                                                _stmt_stack[-1].append(value_513)
                                                                                                value_514 = fn_t2p_rt_browser_presentation_ts_text_1466_48f09d8b1c(state, value_504, value_513)
                                                                                                value_515 = _Cell(value_514)
                                                                                                _stmt_stack[-1].append(value_515)
                                                                                                value_516 = fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd(state, value_515)
                                                                                                value_517 = value_500 + value_516
                                                                                                value_518 = value_517 + ",\"important\":"
                                                                                                value_519 = local_t2p_l52_4223434bf1_264.get()
                                                                                                _stmt_stack[-1].append(value_519)
                                                                                                if value_519 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_520 = value_519.get()
                                                                                                _stmt_stack[-1].append(value_520)
                                                                                                value_521 = (value_520._fields[0].get() if value_520._addressed & (1 << 0) else value_520._fields[0])
                                                                                                _stmt_stack[-1].append(value_521)
                                                                                                value_522 = _Cell(value_521)
                                                                                                _stmt_stack[-1].append(value_522)
                                                                                                value_523 = local_t2p_l52_4223434bf1_264.get()
                                                                                                _stmt_stack[-1].append(value_523)
                                                                                                if value_523 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_524 = value_523.get()
                                                                                                _stmt_stack[-1].append(value_524)
                                                                                                value_525 = (value_524._fields[0].get() if value_524._addressed & (1 << 0) else value_524._fields[0])
                                                                                                _stmt_stack[-1].append(value_525)
                                                                                                value_526 = _Cell(value_525)
                                                                                                _stmt_stack[-1].append(value_526)
                                                                                                value_527 = local_t2p_l62_b3013a9588_483
                                                                                                value_528 = _Cell(value_527)
                                                                                                _stmt_stack[-1].append(value_528)
                                                                                                value_529 = _Cell("important")
                                                                                                _stmt_stack[-1].append(value_529)
                                                                                                value_530 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_526, value_528, value_529)
                                                                                                value_531 = _Cell(value_530)
                                                                                                _stmt_stack[-1].append(value_531)
                                                                                                value_532 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_522, value_531)
                                                                                                _stmt_stack[-1].append(value_532)
                                                                                                if value_532 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_533 = value_532.get()
                                                                                                _stmt_stack[-1].append(value_533)
                                                                                                value_534 = (value_533._fields[1].get() if value_533._addressed & (1 << 1) else value_533._fields[1])
                                                                                                value_535 = value_534 == "true"
                                                                                                if value_535:
                                                                                                    value_536 = "true"
                                                                                                else:
                                                                                                    value_536 = "false"
                                                                                                value_537 = value_518 + value_536
                                                                                                value_538 = value_537 + ",\"ids\":"
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_539 = local_t2p_l56_3eec12e389_309.get()
                                                                                                        if value_539 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_540 = value_539.get()
                                                                                                        value_541 = (value_540._fields[0].get() if value_540._addressed & (1 << 0) else value_540._fields[0])
                                                                                                        local_t2p_l63_db453540ac_541 = value_541
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_543 = local_t2p_l63_db453540ac_541
                                                                                                    value_544 = value_543 == 0.0
                                                                                                    if value_544:
                                                                                                        value_545 = "0"
                                                                                                    else:
                                                                                                        value_546 = local_t2p_l63_db453540ac_541
                                                                                                        value_547 = _roots.keep(_t2p_float_text(value_546, 64, "Decimal"))
                                                                                                        value_545 = value_547
                                                                                                    value_548 = _roots.keep(value_545)
                                                                                                value_549 = value_538 + value_548
                                                                                                value_550 = value_549 + ",\"classes\":"
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_551 = local_t2p_l56_3eec12e389_309.get()
                                                                                                        if value_551 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_552 = value_551.get()
                                                                                                        value_553 = (value_552._fields[1].get() if value_552._addressed & (1 << 1) else value_552._fields[1])
                                                                                                        local_t2p_l64_adcd6ff785_553 = value_553
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_555 = local_t2p_l64_adcd6ff785_553
                                                                                                    value_556 = value_555 == 0.0
                                                                                                    if value_556:
                                                                                                        value_557 = "0"
                                                                                                    else:
                                                                                                        value_558 = local_t2p_l64_adcd6ff785_553
                                                                                                        value_559 = _roots.keep(_t2p_float_text(value_558, 64, "Decimal"))
                                                                                                        value_557 = value_559
                                                                                                    value_560 = _roots.keep(value_557)
                                                                                                value_561 = value_550 + value_560
                                                                                                value_562 = value_561 + ",\"types\":"
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_563 = local_t2p_l56_3eec12e389_309.get()
                                                                                                        if value_563 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_564 = value_563.get()
                                                                                                        value_565 = (value_564._fields[2].get() if value_564._addressed & (1 << 2) else value_564._fields[2])
                                                                                                        local_t2p_l65_f9c133897b_565 = value_565
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_567 = local_t2p_l65_f9c133897b_565
                                                                                                    value_568 = value_567 == 0.0
                                                                                                    if value_568:
                                                                                                        value_569 = "0"
                                                                                                    else:
                                                                                                        value_570 = local_t2p_l65_f9c133897b_565
                                                                                                        value_571 = _roots.keep(_t2p_float_text(value_570, 64, "Decimal"))
                                                                                                        value_569 = value_571
                                                                                                    value_572 = _roots.keep(value_569)
                                                                                                value_573 = value_562 + value_572
                                                                                                value_574 = value_573 + "}"
                                                                                                value_575 = value_489 + value_574
                                                                                                local_t2p_l60_9f8a8b22eb_462 = value_575
                                                                                        value_475()
                                                                                    except _Continue:
                                                                                        pass
                                                                                    except _Break:
                                                                                        break
                                                                                    try:
                                                                                        def value_576():
                                                                                            nonlocal local_t2p_l37_91a9f6584d_22, local_t2p_l40_8779ef86a9_68, local_t2p_l46_1d7e83e9bb_196, local_t2p_l47_e24738c294_201, local_t2p_l51_495981ac44_241, local_t2p_l54_0591951947_304, local_t2p_l60_9f8a8b22eb_462, local_t2p_l61_2f58a2b6a6_463
                                                                                            try:
                                                                                                value_577 = local_t2p_l61_2f58a2b6a6_463
                                                                                                value_578 = value_577 + 1.0
                                                                                                local_t2p_l61_2f58a2b6a6_463 = value_578
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_576()
                                                                                    except _Continue:
                                                                                        continue
                                                                                    except _Break:
                                                                                        break
                                                                        try:
                                                                            value_579 = None
                                                                            try:
                                                                                value_581 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                                if value_581 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_582 = value_581.get()
                                                                                value_580 = value_582
                                                                            except PortableFault as value_583:
                                                                                value_579 = value_583
                                                                                value_580 = None
                                                                            value_584 = local_t2p_l56_3eec12e389_309.get()
                                                                            if value_579 is not None:
                                                                                raise value_579
                                                                            value_580._cell(0).value = value_584
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            value_585 = None
                                                                            try:
                                                                                value_587 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                                if value_587 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_588 = value_587.get()
                                                                                value_586 = value_588
                                                                            except PortableFault as value_589:
                                                                                value_585 = value_589
                                                                                value_586 = None
                                                                            value_590 = local_t2p_l60_9f8a8b22eb_462
                                                                            if value_585 is not None:
                                                                                raise value_585
                                                                            value_586._cell(1).value = value_590
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            value_591 = None
                                                                            try:
                                                                                value_593 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                                if value_593 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_594 = value_593.get()
                                                                                value_592 = value_594
                                                                            except PortableFault as value_595:
                                                                                value_591 = value_595
                                                                                value_592 = None
                                                                            if value_591 is not None:
                                                                                raise value_591
                                                                            value_592._cell(2).value = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_596 = local_t2p_l46_1d7e83e9bb_196
                                                                    value_597 = not (value_596)
                                                                    if value_597:
                                                                        try:
                                                                            value_598 = local_t2p_l37_91a9f6584d_22
                                                                            value_599 = value_598 + ","
                                                                            local_t2p_l37_91a9f6584d_22 = value_599
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                try:
                                                                    local_t2p_l46_1d7e83e9bb_196 = False
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                try:
                                                                    value_600 = local_t2p_l37_91a9f6584d_22
                                                                    value_601 = local_t2p_l53_5fc9cb59f5_278.get()
                                                                    if value_601 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_602 = value_601.get()
                                                                    value_603 = (value_602._fields[1].get() if value_602._addressed & (1 << 1) else value_602._fields[1])
                                                                    value_604 = value_600 + value_603
                                                                    local_t2p_l37_91a9f6584d_22 = value_604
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
                                                            try:
                                                                value_605 = local_t2p_l51_495981ac44_241
                                                                value_606 = value_605 + 1.0
                                                                local_t2p_l51_495981ac44_241 = value_606
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_241()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_607 = local_t2p_l47_e24738c294_201
                                        value_608 = value_607 + 1.0
                                        local_t2p_l47_e24738c294_201 = value_608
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l66_5e235f308e_608 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_610 = local_t2p_l66_5e235f308e_608
                            value_611 = local_t2p_l34_ff37ecc8ca_6.get()
                            if value_611 is None:
                                raise PortableFault(1, None)
                            value_612 = value_611.get()
                            value_613 = len(value_612.cells)
                            value_614 = int(value_613) & ((1 << 64) - 1)
                            value_615 = float(value_614)
                            value_616 = value_610 < value_615
                            value_617 = value_616
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_617:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_618 = local_t2p_l34_ff37ecc8ca_6.get()
                                    if value_618 is None:
                                        raise PortableFault(1, None)
                                    value_619 = value_618.get()
                                    value_620 = local_t2p_l66_5e235f308e_608
                                    value_621 = value_620
                                    if math.isnan(value_621):
                                        value_621 = 0
                                    elif math.isinf(value_621):
                                        value_621 = ((1 << 64) - 1) if value_621 > 0 else 0
                                    else:
                                        value_621 = int(value_621)
                                    value_622 = int(value_621) & ((1 << 64) - 1)
                                    if value_622 < 0 or value_622 >= len(value_619.cells):
                                        raise PortableFault(1, None)
                                    value_623 = value_619.cells[value_622].get()
                                    local_t2p_l67_c324e1f797_623 = _roots.bind(_Cell(value_623))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_625 = local_t2p_l67_c324e1f797_623.get()
                                    if value_625 is None:
                                        raise PortableFault(1, None)
                                    value_626 = value_625.get()
                                    value_627 = (value_626._fields[0].get() if value_626._addressed & (1 << 0) else value_626._fields[0])
                                    local_t2p_l68_7c1e8a52bd_627 = value_627
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_629 = local_t2p_l68_7c1e8a52bd_627
                                    if 1024.0 == 0.0:
                                        value_630 = float('nan')
                                    else:
                                        try:
                                            value_630 = math.fmod(value_629, 1024.0)
                                        except ValueError:
                                            value_630 = float('nan')
                                    local_t2p_l69_b7c6e616fa_630 = value_630
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_632 = local_t2p_l68_7c1e8a52bd_627
                                    value_633 = local_t2p_l69_b7c6e616fa_630
                                    value_634 = value_632 - value_633
                                    if 1024.0 == 0.0:
                                        value_635 = float('nan') if value_634 == 0.0 or math.isnan(value_634) else math.copysign(float('inf'), value_634 * math.copysign(1.0, 1024.0))
                                    else:
                                        value_635 = value_634 / 1024.0
                                    if 1024.0 == 0.0:
                                        value_636 = float('nan')
                                    else:
                                        try:
                                            value_636 = math.fmod(value_635, 1024.0)
                                        except ValueError:
                                            value_636 = float('nan')
                                    local_t2p_l70_df915044d4_636 = value_636
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_638 = local_t2p_l68_7c1e8a52bd_627
                                    value_639 = local_t2p_l69_b7c6e616fa_630
                                    value_640 = value_638 - value_639
                                    value_641 = local_t2p_l70_df915044d4_636
                                    value_642 = value_641 * 1024.0
                                    value_643 = value_640 - value_642
                                    if 1048576.0 == 0.0:
                                        value_644 = float('nan') if value_643 == 0.0 or math.isnan(value_643) else math.copysign(float('inf'), value_643 * math.copysign(1.0, 1048576.0))
                                    else:
                                        value_644 = value_643 / 1048576.0
                                    local_t2p_l71_410ee583b3_644 = value_644
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l72_8a8b358134_645 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_647 = local_t2p_l72_8a8b358134_645
                                                value_648 = local_t2p_l67_c324e1f797_623.get()
                                                if value_648 is None:
                                                    raise PortableFault(1, None)
                                                value_649 = value_648.get()
                                                value_650 = (value_649._fields[1].get() if value_649._addressed & (1 << 1) else value_649._fields[1])
                                                if value_650 is None:
                                                    raise PortableFault(1, None)
                                                value_651 = value_650.get()
                                                value_652 = len(value_651.cells)
                                                value_653 = int(value_652) & ((1 << 64) - 1)
                                                value_654 = float(value_653)
                                                value_655 = value_647 < value_654
                                                value_656 = value_655
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_656:
                                                break
                                            try:
                                                def value_657():
                                                    nonlocal local_t2p_l37_91a9f6584d_22, local_t2p_l40_8779ef86a9_68, local_t2p_l46_1d7e83e9bb_196, local_t2p_l66_5e235f308e_608, local_t2p_l68_7c1e8a52bd_627, local_t2p_l69_b7c6e616fa_630, local_t2p_l70_df915044d4_636, local_t2p_l71_410ee583b3_644, local_t2p_l72_8a8b358134_645
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_658 = local_t2p_l67_c324e1f797_623.get()
                                                            if value_658 is None:
                                                                raise PortableFault(1, None)
                                                            value_659 = value_658.get()
                                                            value_660 = (value_659._fields[1].get() if value_659._addressed & (1 << 1) else value_659._fields[1])
                                                            if value_660 is None:
                                                                raise PortableFault(1, None)
                                                            value_661 = value_660.get()
                                                            value_662 = local_t2p_l72_8a8b358134_645
                                                            value_663 = value_662
                                                            if math.isnan(value_663):
                                                                value_663 = 0
                                                            elif math.isinf(value_663):
                                                                value_663 = ((1 << 64) - 1) if value_663 > 0 else 0
                                                            else:
                                                                value_663 = int(value_663)
                                                            value_664 = int(value_663) & ((1 << 64) - 1)
                                                            if value_664 < 0 or value_664 >= len(value_661.cells):
                                                                raise PortableFault(1, None)
                                                            value_665 = value_661.cells[value_664].get()
                                                            local_t2p_l73_0c46b7f83c_665 = value_665
                                                            _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_665)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_667 = local_t2p_l46_1d7e83e9bb_196
                                                            value_668 = not (value_667)
                                                            if value_668:
                                                                try:
                                                                    value_669 = local_t2p_l37_91a9f6584d_22
                                                                    value_670 = value_669 + ","
                                                                    local_t2p_l37_91a9f6584d_22 = value_670
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                        try:
                                                            local_t2p_l46_1d7e83e9bb_196 = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_671 = local_t2p_l37_91a9f6584d_22
                                                            value_672 = local_t2p_l73_0c46b7f83c_665
                                                            if value_672 is None:
                                                                raise PortableFault(1, None)
                                                            value_673 = value_672.get()
                                                            _stmt_stack[-1].append(value_673)
                                                            value_674 = (value_673._fields[0].get() if value_673._addressed & (1 << 0) else value_673._fields[0])
                                                            value_675 = _Cell(value_674)
                                                            _stmt_stack[-1].append(value_675)
                                                            value_676 = fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd(state, value_675)
                                                            value_677 = "{\"name\":" + value_676
                                                            value_678 = value_677 + ",\"value\":"
                                                            value_679 = local_t2p_l73_0c46b7f83c_665
                                                            if value_679 is None:
                                                                raise PortableFault(1, None)
                                                            value_680 = value_679.get()
                                                            _stmt_stack[-1].append(value_680)
                                                            value_681 = (value_680._fields[1].get() if value_680._addressed & (1 << 1) else value_680._fields[1])
                                                            value_682 = _Cell(value_681)
                                                            _stmt_stack[-1].append(value_682)
                                                            value_683 = fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd(state, value_682)
                                                            value_684 = value_678 + value_683
                                                            value_685 = value_684 + ",\"important\":"
                                                            value_686 = local_t2p_l73_0c46b7f83c_665
                                                            if value_686 is None:
                                                                raise PortableFault(1, None)
                                                            value_687 = value_686.get()
                                                            _stmt_stack[-1].append(value_687)
                                                            value_688 = (value_687._fields[2].get() if value_687._addressed & (1 << 2) else value_687._fields[2])
                                                            if value_688:
                                                                value_689 = "true"
                                                            else:
                                                                value_689 = "false"
                                                            value_690 = value_685 + value_689
                                                            value_691 = value_690 + ",\"ids\":"
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_692 = local_t2p_l71_410ee583b3_644
                                                                    local_t2p_l74_dfd2936577_692 = value_692
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_694 = local_t2p_l74_dfd2936577_692
                                                                value_695 = value_694 == 0.0
                                                                if value_695:
                                                                    value_696 = "0"
                                                                else:
                                                                    value_697 = local_t2p_l74_dfd2936577_692
                                                                    value_698 = _roots.keep(_t2p_float_text(value_697, 64, "Decimal"))
                                                                    value_696 = value_698
                                                                value_699 = _roots.keep(value_696)
                                                            value_700 = value_691 + value_699
                                                            value_701 = value_700 + ",\"classes\":"
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_702 = local_t2p_l70_df915044d4_636
                                                                    local_t2p_l75_8904cfc5f1_702 = value_702
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_704 = local_t2p_l75_8904cfc5f1_702
                                                                value_705 = value_704 == 0.0
                                                                if value_705:
                                                                    value_706 = "0"
                                                                else:
                                                                    value_707 = local_t2p_l75_8904cfc5f1_702
                                                                    value_708 = _roots.keep(_t2p_float_text(value_707, 64, "Decimal"))
                                                                    value_706 = value_708
                                                                value_709 = _roots.keep(value_706)
                                                            value_710 = value_701 + value_709
                                                            value_711 = value_710 + ",\"types\":"
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_712 = local_t2p_l69_b7c6e616fa_630
                                                                    local_t2p_l76_7abea40ec6_712 = value_712
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_714 = local_t2p_l76_7abea40ec6_712
                                                                value_715 = value_714 == 0.0
                                                                if value_715:
                                                                    value_716 = "0"
                                                                else:
                                                                    value_717 = local_t2p_l76_7abea40ec6_712
                                                                    value_718 = _roots.keep(_t2p_float_text(value_717, 64, "Decimal"))
                                                                    value_716 = value_718
                                                                value_719 = _roots.keep(value_716)
                                                            value_720 = value_711 + value_719
                                                            value_721 = value_720 + "}"
                                                            value_722 = value_671 + value_721
                                                            local_t2p_l37_91a9f6584d_22 = value_722
                                                value_657()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_723():
                                                    nonlocal local_t2p_l37_91a9f6584d_22, local_t2p_l40_8779ef86a9_68, local_t2p_l46_1d7e83e9bb_196, local_t2p_l66_5e235f308e_608, local_t2p_l68_7c1e8a52bd_627, local_t2p_l69_b7c6e616fa_630, local_t2p_l70_df915044d4_636, local_t2p_l71_410ee583b3_644, local_t2p_l72_8a8b358134_645
                                                    try:
                                                        value_724 = local_t2p_l72_8a8b358134_645
                                                        value_725 = value_724 + 1.0
                                                        local_t2p_l72_8a8b358134_645 = value_725
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_723()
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
                                value_726 = local_t2p_l66_5e235f308e_608
                                value_727 = value_726 + 1.0
                                local_t2p_l66_5e235f308e_608 = value_727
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
                value_728 = local_t2p_l37_91a9f6584d_22
                value_729 = value_728 + "]}"
                return value_729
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

_linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_a5cfc22913 = False
def fn_t2p_rt_browser_presentation_ts_jsBrowser_a5cfc22913(state, local_t2p_l77_93acd82ba8_0):
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_a5cfc22913"
    global _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_a5cfc22913, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_a5cfc22913:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_a5cfc22913 = True
    with state._heap.frame(state, (local_t2p_l77_93acd82ba8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_browser_presentation_ts_active_99_e8b313f641(state)
                value_3 = not (value_2)
                if value_3:
                    _stmt_stack.append([])
                    try:
                        def value_4():
                            def invoke():
                                return fn_t2p_rt_browser_presentation_ts_t2p_stati_471ed97538(state)
                            def clone():
                                return value_4()
                            return _Function(fn_t2p_rt_browser_presentation_ts_t2p_stati_471ed97538, invoke, clone, state._function_code(fn_t2p_rt_browser_presentation_ts_t2p_stati_471ed97538), (state, ))
                        value_5 = _roots.keep(value_4())
                        _roots.operands[0].append(value_5)
                        return value_5
                    except (_Return, _Thrown) as _stmt_error:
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
                value_6 = local_t2p_l77_93acd82ba8_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                local_t2p_l78_74f2c69a00_10 = value_10
                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("TAGC_FRAME_FULL")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l79_e582939d8a_13 = value_13
                _roots.scopes[-1].append(local_t2p_l79_e582939d8a_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = _Cell("TAGC_FRAME_STATS")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l80_57d75c6e32_16 = value_16
                _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_16)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = _Vector([], 0)
                        local_t2p_l81_ac80d6242e_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l81_ac80d6242e_18)
                    value_21 = value_20
                local_t2p_l82_620cd159b2_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = _Vector([], 0)
                        local_t2p_l83_8862fa430a_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l83_8862fa430a_23)
                    value_26 = value_25
                local_t2p_l84_b80febd6a6_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = -(1.0)
                local_t2p_l85_d19e62c43f_28 = _roots.bind(_Cell(value_28))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_30 = -(2.0)
                local_t2p_l86_e42fdd540d_30 = _roots.bind(_Cell(value_30))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_32 = -(1.0)
                local_t2p_l87_b8501ed3b0_32 = _roots.bind(_Cell(value_32))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_34 = -(1.0)
                local_t2p_l88_53a4f681e3_34 = _roots.bind(_Cell(value_34))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_36 = -(1.0)
                local_t2p_l89_8ab40717a2_36 = _roots.bind(_Cell(value_36))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_38 = _Vector([], 0)
                        local_t2p_l90_7eadb0def4_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l90_7eadb0def4_38)
                    value_41 = value_40
                local_t2p_l91_73f9084c56_41 = _roots.bind(_Cell(value_41))
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l78_74f2c69a00_10
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l79_e582939d8a_13
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l80_57d75c6e32_16
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _roots.keep(local_t2p_l82_620cd159b2_21)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _roots.keep(local_t2p_l84_b80febd6a6_26)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _roots.keep(local_t2p_l85_d19e62c43f_28)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _roots.keep(local_t2p_l86_e42fdd540d_30)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _roots.keep(local_t2p_l87_b8501ed3b0_32)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _roots.keep(local_t2p_l88_53a4f681e3_34)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _roots.keep(local_t2p_l89_8ab40717a2_36)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _roots.keep(local_t2p_l91_73f9084c56_41)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke():
                        return fn_t2p_rt_browser_presentation_ts_t2p_stati_506c9e32e6(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11)
                    def clone():
                        value_68 = capture0.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture1.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture2.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture3.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture4.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture5.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture6.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture7.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture8.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture9.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture10.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture11.get()
                        value_91 = _Cell(value_90)
                        return value_67(value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91)
                    return _Function(fn_t2p_rt_browser_presentation_ts_t2p_stati_506c9e32e6, invoke, clone, state._function_code(fn_t2p_rt_browser_presentation_ts_t2p_stati_506c9e32e6), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_92 = _roots.keep(value_67(value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                _roots.operands[0].append(value_92)
                return value_92
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_presentation_ts_jsBrowser_e1ee03ec90(state, local_t2p_l92_887e886a3b_0) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_e1ee03ec90"
    with state._heap.frame(state, (local_t2p_l92_887e886a3b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l92_887e886a3b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_presentation_ts_jsBrowser_a5cfc22913(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l93_bae8f70828_4 = value_4
                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_4)
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = local_t2p_l93_bae8f70828_4
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.invoke()
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_presentation_ts_t2p_stati_471ed97538(state) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_stati_471ed97538"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_presentation_ts_t2p_stati_c1cbc8902a(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3, local_t2p_l98_fb80d8a83a_4, local_t2p_l99_92f082e013_5, local_t2p_l100_b145b592de_6) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_stati_c1cbc8902a"
    with state._heap.frame(state, (local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3, local_t2p_l98_fb80d8a83a_4, local_t2p_l99_92f082e013_5, local_t2p_l100_b145b592de_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l94_457d2acd90_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l100_b145b592de_6.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l99_92f082e013_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l95_83189293b8_1.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l97_710aa6b62f_3.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l98_fb80d8a83a_4.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l96_15cb31a92e_2.get()
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l100_b145b592de_6.get()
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
                value_27 = value_23.cells[value_26].get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_t2p_rt_browser_presentation_ts_renderNod_9336fc8a00(state, value_9, value_11, value_13, value_16, value_18, value_20, value_28)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_506c9e32e6 = False
def fn_t2p_rt_browser_presentation_ts_t2p_stati_506c9e32e6(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, local_t2p_l105_94afa48e74_4, local_t2p_l106_ce297db04e_5, local_t2p_l107_4e12ac27c8_6, local_t2p_l108_d9cd7b3475_7, local_t2p_l109_9cb708f1bd_8, local_t2p_l110_ea352cdc7a_9, local_t2p_l111_90fcc95819_10, local_t2p_l112_d2555c70f0_11) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_stati_506c9e32e6"
    global _linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_506c9e32e6, unit_3aedb8bf3be5, unit_42b3f9be1e8e, unit_978244ecfe9e, unit_ac73ed8aef22, unit_afafec92a2a5, unit_bc6bfd611a40, unit_be57b8cdc201
    if not _linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_506c9e32e6:
        from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
        from pcc_web.runtime.units.runtime_source import browser_style_8e3493ecee as unit_42b3f9be1e8e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
        _linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_506c9e32e6 = True
    with state._heap.frame(state, (local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, local_t2p_l105_94afa48e74_4, local_t2p_l106_ce297db04e_5, local_t2p_l107_4e12ac27c8_6, local_t2p_l108_d9cd7b3475_7, local_t2p_l109_9cb708f1bd_8, local_t2p_l110_ea352cdc7a_9, local_t2p_l111_90fcc95819_10, local_t2p_l112_d2555c70f0_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l101_11840e347f_0.get()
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
                value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
                value_18 = value_17 > 0.0
                if value_18:
                    value_20 = local_t2p_l101_11840e347f_0.get()
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                    _stmt_stack[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
                    value_19 = value_24
                else:
                    value_25 = state.global_t2p_rt_browser_presentation_ts_windowWid_c685a4ec1e.get()
                    value_19 = value_25
                local_t2p_l113_2af19f2002_25 = value_19
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l101_11840e347f_0.get()
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
                value_32 = value_31 > 0.0
                if value_32:
                    value_34 = local_t2p_l101_11840e347f_0.get()
                    _stmt_stack[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                    _stmt_stack[-1].append(value_36)
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    _stmt_stack[-1].append(value_37)
                    value_38 = (value_37._fields[6].get() if value_37._addressed & (1 << 6) else value_37._fields[6])
                    value_33 = value_38
                else:
                    value_39 = state.global_t2p_rt_browser_presentation_ts_windowHei_473cd75fe7.get()
                    value_33 = value_39
                local_t2p_l114_c1b047f1d0_39 = value_33
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l101_11840e347f_0.get()
                _stmt_stack[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = (value_42._fields[10].get() if value_42._addressed & (1 << 10) else value_42._fields[10])
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                if value_45:
                    value_47 = local_t2p_l101_11840e347f_0.get()
                    _stmt_stack[-1].append(value_47)
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    _stmt_stack[-1].append(value_48)
                    value_49 = (value_48._fields[10].get() if value_48._addressed & (1 << 10) else value_48._fields[10])
                    _stmt_stack[-1].append(value_49)
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49.get()
                    _stmt_stack[-1].append(value_50)
                    value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                    value_46 = value_51
                else:
                    value_52 = -(1.0)
                    value_46 = value_52
                local_t2p_l115_7d3eede67d_52 = value_46
            except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = -(1.0)
                        value_55 = local_t2p_l115_7d3eede67d_52
                        value_56 = -(1.0)
                        value_57 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssSelectorObser_0aadd1d6ee(True, value_54, value_55, False, value_56)
                        local_t2p_l116_1b5eaeac14_57 = _roots.bind(_Cell(value_57))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = _roots.keep(local_t2p_l116_1b5eaeac14_57)
                    value_60 = value_59
                local_t2p_l117_eddef7ff3e_60 = value_60
                _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_60)
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = local_t2p_l103_c6600a5705_2.get()
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                value_65 = value_64 == "1"
                value_66 = value_65
                if not value_65:
                    value_67 = local_t2p_l107_4e12ac27c8_6.get()
                    _stmt_stack[-1].append(value_67)
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67.get()
                    value_69 = local_t2p_l102_cfdbf1cea5_1.get()
                    _stmt_stack[-1].append(value_69)
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69.get()
                    _stmt_stack[-1].append(value_70)
                    value_71 = (value_70._fields[5].get() if value_70._addressed & (1 << 5) else value_70._fields[5])
                    value_72 = value_68 != value_71
                    value_66 = value_72
                value_73 = value_66
                if not value_66:
                    value_74 = local_t2p_l108_d9cd7b3475_7.get()
                    _stmt_stack[-1].append(value_74)
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74.get()
                    value_76 = local_t2p_l115_7d3eede67d_52
                    value_77 = value_75 != value_76
                    value_73 = value_77
                value_78 = value_73
                if not value_73:
                    value_79 = local_t2p_l109_9cb708f1bd_8.get()
                    _stmt_stack[-1].append(value_79)
                    if value_79 is None:
                        raise PortableFault(1, None)
                    value_80 = value_79.get()
                    value_81 = local_t2p_l113_2af19f2002_25
                    value_82 = value_80 != value_81
                    value_78 = value_82
                value_83 = value_78
                if not value_78:
                    value_84 = local_t2p_l110_ea352cdc7a_9.get()
                    _stmt_stack[-1].append(value_84)
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84.get()
                    value_86 = local_t2p_l114_c1b047f1d0_39
                    value_87 = value_85 != value_86
                    value_83 = value_87
                value_88 = value_83
                if not value_83:
                    value_89 = local_t2p_l105_94afa48e74_4.get()
                    _stmt_stack[-1].append(value_89)
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89.get()
                    _stmt_stack[-1].append(value_90)
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90.get()
                    _stmt_stack[-1].append(value_91)
                    value_92 = len(value_91.cells)
                    value_93 = int(value_92) & ((1 << 64) - 1)
                    value_94 = float(value_93)
                    value_95 = local_t2p_l102_cfdbf1cea5_1.get()
                    _stmt_stack[-1].append(value_95)
                    if value_95 is None:
                        raise PortableFault(1, None)
                    value_96 = value_95.get()
                    _stmt_stack[-1].append(value_96)
                    value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                    _stmt_stack[-1].append(value_97)
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_98 = value_97.get()
                    _stmt_stack[-1].append(value_98)
                    value_99 = len(value_98.cells)
                    value_100 = int(value_99) & ((1 << 64) - 1)
                    value_101 = float(value_100)
                    value_102 = value_94 != value_101
                    value_88 = value_102
                local_t2p_l118_0f6ac37989_102 = value_88
            except (_Return, _Thrown) as _stmt_error:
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
                value_104 = local_t2p_l106_ce297db04e_5.get()
                _stmt_stack[-1].append(value_104)
                if value_104 is None:
                    raise PortableFault(1, None)
                value_105 = value_104.get()
                _stmt_stack[-1].append(value_105)
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105.get()
                _stmt_stack[-1].append(value_106)
                value_107 = len(value_106.cells)
                value_108 = int(value_107) & ((1 << 64) - 1)
                value_109 = float(value_108)
                value_110 = local_t2p_l101_11840e347f_0.get()
                _stmt_stack[-1].append(value_110)
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110.get()
                _stmt_stack[-1].append(value_111)
                value_112 = (value_111._fields[12].get() if value_111._addressed & (1 << 12) else value_111._fields[12])
                _stmt_stack[-1].append(value_112)
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112.get()
                _stmt_stack[-1].append(value_113)
                value_114 = len(value_113.cells)
                value_115 = int(value_114) & ((1 << 64) - 1)
                value_116 = float(value_115)
                value_117 = value_109 != value_116
                value_118 = value_117
                if not value_117:
                    value_119 = local_t2p_l109_9cb708f1bd_8.get()
                    _stmt_stack[-1].append(value_119)
                    if value_119 is None:
                        raise PortableFault(1, None)
                    value_120 = value_119.get()
                    value_121 = local_t2p_l113_2af19f2002_25
                    value_122 = value_120 != value_121
                    value_118 = value_122
                value_123 = value_118
                if not value_118:
                    value_124 = local_t2p_l110_ea352cdc7a_9.get()
                    _stmt_stack[-1].append(value_124)
                    if value_124 is None:
                        raise PortableFault(1, None)
                    value_125 = value_124.get()
                    value_126 = local_t2p_l114_c1b047f1d0_39
                    value_127 = value_125 != value_126
                    value_123 = value_127
                local_t2p_l119_ee62bc8e3f_127 = value_123
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l120_83e9545801_128 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_130 = local_t2p_l120_83e9545801_128
                            value_131 = local_t2p_l101_11840e347f_0.get()
                            if value_131 is None:
                                raise PortableFault(1, None)
                            value_132 = value_131.get()
                            value_133 = (value_132._fields[12].get() if value_132._addressed & (1 << 12) else value_132._fields[12])
                            if value_133 is None:
                                raise PortableFault(1, None)
                            value_134 = value_133.get()
                            value_135 = len(value_134.cells)
                            value_136 = int(value_135) & ((1 << 64) - 1)
                            value_137 = float(value_136)
                            value_138 = value_130 < value_137
                            value_139 = value_138
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_139:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_140 = local_t2p_l101_11840e347f_0.get()
                                    if value_140 is None:
                                        raise PortableFault(1, None)
                                    value_141 = value_140.get()
                                    value_142 = (value_141._fields[12].get() if value_141._addressed & (1 << 12) else value_141._fields[12])
                                    if value_142 is None:
                                        raise PortableFault(1, None)
                                    value_143 = value_142.get()
                                    value_144 = local_t2p_l120_83e9545801_128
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
                                    value_147 = value_143.cells[value_146].get()
                                    local_t2p_l121_e79894b9e9_147 = value_147
                                    _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_147)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_149 = local_t2p_l121_e79894b9e9_147
                                    if value_149 is None:
                                        raise PortableFault(1, None)
                                    value_150 = value_149.get()
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = (value_150._fields[4].get() if value_150._addressed & (1 << 4) else value_150._fields[4])
                                    _stmt_stack[-1].append(value_151)
                                    if value_151 is None:
                                        raise PortableFault(1, None)
                                    value_152 = value_151.invoke()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_153 = local_t2p_l120_83e9545801_128
                                    value_154 = local_t2p_l106_ce297db04e_5.get()
                                    _stmt_stack[-1].append(value_154)
                                    if value_154 is None:
                                        raise PortableFault(1, None)
                                    value_155 = value_154.get()
                                    _stmt_stack[-1].append(value_155)
                                    if value_155 is None:
                                        raise PortableFault(1, None)
                                    value_156 = value_155.get()
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = len(value_156.cells)
                                    value_158 = int(value_157) & ((1 << 64) - 1)
                                    value_159 = float(value_158)
                                    value_160 = value_153 >= value_159
                                    value_161 = value_160
                                    if not value_160:
                                        value_162 = local_t2p_l106_ce297db04e_5.get()
                                        _stmt_stack[-1].append(value_162)
                                        if value_162 is None:
                                            raise PortableFault(1, None)
                                        value_163 = value_162.get()
                                        _stmt_stack[-1].append(value_163)
                                        if value_163 is None:
                                            raise PortableFault(1, None)
                                        value_164 = value_163.get()
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = local_t2p_l120_83e9545801_128
                                        value_166 = value_165
                                        if math.isnan(value_166):
                                            value_166 = 0
                                        elif math.isinf(value_166):
                                            value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                                        else:
                                            value_166 = int(value_166)
                                        value_167 = int(value_166) & ((1 << 64) - 1)
                                        if value_167 < 0 or value_167 >= len(value_164.cells):
                                            raise PortableFault(1, None)
                                        value_168 = value_164.cells[value_167].get()
                                        _stmt_stack[-1].append(value_168)
                                        if value_168 is None:
                                            raise PortableFault(1, None)
                                        value_169 = value_168.get()
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = (value_169._fields[0].get() if value_169._addressed & (1 << 0) else value_169._fields[0])
                                        _stmt_stack[-1].append(value_170)
                                        value_171 = local_t2p_l121_e79894b9e9_147
                                        if value_171 is None:
                                            raise PortableFault(1, None)
                                        value_172 = value_171.get()
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = (value_172._fields[1].get() if value_172._addressed & (1 << 1) else value_172._fields[1])
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = _reference_identity(value_170) != _reference_identity(value_173)
                                        value_161 = value_174
                                    if value_161:
                                        def value_175():
                                            nonlocal local_t2p_l113_2af19f2002_25, local_t2p_l114_c1b047f1d0_39, local_t2p_l115_7d3eede67d_52, local_t2p_l118_0f6ac37989_102, local_t2p_l119_ee62bc8e3f_127, local_t2p_l120_83e9545801_128
                                            try:
                                                local_t2p_l119_ee62bc8e3f_127 = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_175()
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
                                    value_176 = local_t2p_l106_ce297db04e_5.get()
                                    if value_176 is None:
                                        raise PortableFault(1, None)
                                    value_177 = value_176.get()
                                    if value_177 is None:
                                        raise PortableFault(1, None)
                                    value_178 = value_177.get()
                                    value_179 = local_t2p_l120_83e9545801_128
                                    value_180 = value_179
                                    if math.isnan(value_180):
                                        value_180 = 0
                                    elif math.isinf(value_180):
                                        value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
                                    else:
                                        value_180 = int(value_180)
                                    value_181 = int(value_180) & ((1 << 64) - 1)
                                    if value_181 < 0 or value_181 >= len(value_178.cells):
                                        raise PortableFault(1, None)
                                    value_182 = value_178.cells[value_181].get()
                                    local_t2p_l122_6062ad4e09_182 = value_182
                                    _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_182)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_184 = local_t2p_l122_6062ad4e09_182
                                    if value_184 is None:
                                        raise PortableFault(1, None)
                                    value_185 = value_184.get()
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = (value_185._fields[1].get() if value_185._addressed & (1 << 1) else value_185._fields[1])
                                    value_187 = local_t2p_l121_e79894b9e9_147
                                    if value_187 is None:
                                        raise PortableFault(1, None)
                                    value_188 = value_187.get()
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = (value_188._fields[2].get() if value_188._addressed & (1 << 2) else value_188._fields[2])
                                    _stmt_stack[-1].append(value_189)
                                    if value_189 is None:
                                        raise PortableFault(1, None)
                                    value_190 = value_189.get()
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = (value_190._fields[0].get() if value_190._addressed & (1 << 0) else value_190._fields[0])
                                    value_192 = value_186 != value_191
                                    value_193 = value_192
                                    if not value_192:
                                        value_194 = local_t2p_l122_6062ad4e09_182
                                        if value_194 is None:
                                            raise PortableFault(1, None)
                                        value_195 = value_194.get()
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = (value_195._fields[2].get() if value_195._addressed & (1 << 2) else value_195._fields[2])
                                        value_197 = local_t2p_l121_e79894b9e9_147
                                        if value_197 is None:
                                            raise PortableFault(1, None)
                                        value_198 = value_197.get()
                                        _stmt_stack[-1].append(value_198)
                                        value_199 = (value_198._fields[2].get() if value_198._addressed & (1 << 2) else value_198._fields[2])
                                        _stmt_stack[-1].append(value_199)
                                        if value_199 is None:
                                            raise PortableFault(1, None)
                                        value_200 = value_199.get()
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = (value_200._fields[1].get() if value_200._addressed & (1 << 1) else value_200._fields[1])
                                        value_202 = value_196 != value_201
                                        value_193 = value_202
                                    if value_193:
                                        def value_203():
                                            nonlocal local_t2p_l113_2af19f2002_25, local_t2p_l114_c1b047f1d0_39, local_t2p_l115_7d3eede67d_52, local_t2p_l118_0f6ac37989_102, local_t2p_l119_ee62bc8e3f_127, local_t2p_l120_83e9545801_128
                                            try:
                                                local_t2p_l119_ee62bc8e3f_127 = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_203()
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
                                value_204 = local_t2p_l120_83e9545801_128
                                value_205 = value_204 + 1.0
                                local_t2p_l120_83e9545801_128 = value_205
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
            with _roots.heap.statement_context:
                value_206 = local_t2p_l119_ee62bc8e3f_127
                if value_206:
                    _stmt_stack.append([])
                    try:
                        value_207 = local_t2p_l106_ce297db04e_5.get()
                        _stmt_stack[-1].append(value_207)
                        with _roots.heap.scope_context:
                            try:
                                value_208 = _Vector([], 0)
                                local_t2p_l123_b768544202_208 = _roots.bind(_Cell(value_208))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_210 = _roots.keep(local_t2p_l123_b768544202_208)
                            value_211 = value_210
                        if value_207 is None:
                            raise PortableFault(1, None)
                        value_207.value = value_211
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l118_0f6ac37989_102 = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l124_90f030d837_211 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_213 = local_t2p_l124_90f030d837_211
                                    value_214 = local_t2p_l101_11840e347f_0.get()
                                    if value_214 is None:
                                        raise PortableFault(1, None)
                                    value_215 = value_214.get()
                                    value_216 = (value_215._fields[12].get() if value_215._addressed & (1 << 12) else value_215._fields[12])
                                    if value_216 is None:
                                        raise PortableFault(1, None)
                                    value_217 = value_216.get()
                                    value_218 = len(value_217.cells)
                                    value_219 = int(value_218) & ((1 << 64) - 1)
                                    value_220 = float(value_219)
                                    value_221 = value_213 < value_220
                                    value_222 = value_221
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_222:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_223 = local_t2p_l101_11840e347f_0.get()
                                            if value_223 is None:
                                                raise PortableFault(1, None)
                                            value_224 = value_223.get()
                                            value_225 = (value_224._fields[12].get() if value_224._addressed & (1 << 12) else value_224._fields[12])
                                            if value_225 is None:
                                                raise PortableFault(1, None)
                                            value_226 = value_225.get()
                                            value_227 = local_t2p_l124_90f030d837_211
                                            value_228 = value_227
                                            if math.isnan(value_228):
                                                value_228 = 0
                                            elif math.isinf(value_228):
                                                value_228 = ((1 << 64) - 1) if value_228 > 0 else 0
                                            else:
                                                value_228 = int(value_228)
                                            value_229 = int(value_228) & ((1 << 64) - 1)
                                            if value_229 < 0 or value_229 >= len(value_226.cells):
                                                raise PortableFault(1, None)
                                            value_230 = value_226.cells[value_229].get()
                                            local_t2p_l125_dfc203f750_230 = _roots.bind(_Cell(value_230))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            def value_232():
                                                nonlocal local_t2p_l113_2af19f2002_25, local_t2p_l114_c1b047f1d0_39, local_t2p_l115_7d3eede67d_52, local_t2p_l118_0f6ac37989_102, local_t2p_l119_ee62bc8e3f_127, local_t2p_l124_90f030d837_211
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_233 = _Vector([], 0)
                                                        local_t2p_l126_a538c967b7_233 = _roots.bind(_Cell(value_233))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_235 = _roots.keep(local_t2p_l126_a538c967b7_233)
                                                    value_236 = value_235
                                                return value_236
                                            value_237 = _roots.keep(value_232())
                                            local_t2p_l127_ca7e0756c7_237 = _roots.bind(_Cell(value_237))
                                        with _roots.heap.statement_context:
                                            def value_239():
                                                nonlocal local_t2p_l113_2af19f2002_25, local_t2p_l114_c1b047f1d0_39, local_t2p_l115_7d3eede67d_52, local_t2p_l118_0f6ac37989_102, local_t2p_l119_ee62bc8e3f_127, local_t2p_l124_90f030d837_211
                                                try:
                                                    local_t2p_l128_3a025aedb1_239 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_241 = local_t2p_l128_3a025aedb1_239
                                                            value_242 = local_t2p_l125_dfc203f750_230.get()
                                                            if value_242 is None:
                                                                raise PortableFault(1, None)
                                                            value_243 = value_242.get()
                                                            value_244 = (value_243._fields[1].get() if value_243._addressed & (1 << 1) else value_243._fields[1])
                                                            if value_244 is None:
                                                                raise PortableFault(1, None)
                                                            value_245 = value_244.get()
                                                            value_246 = (value_245._fields[1].get() if value_245._addressed & (1 << 1) else value_245._fields[1])
                                                            if value_246 is None:
                                                                raise PortableFault(1, None)
                                                            value_247 = value_246.get()
                                                            value_248 = len(value_247.cells)
                                                            value_249 = int(value_248) & ((1 << 64) - 1)
                                                            value_250 = float(value_249)
                                                            value_251 = value_241 < value_250
                                                            value_252 = value_251
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_252:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_253 = local_t2p_l127_ca7e0756c7_237.get()
                                                                _stmt_stack[-1].append(value_253)
                                                                if value_253 is None:
                                                                    raise PortableFault(1, None)
                                                                value_254 = value_253.get()
                                                                _stmt_stack[-1].append(value_254)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_255 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_545____3f1cab3f5e(0.0, 0.0, 0.0)
                                                                                local_t2p_l129_56603719a4_255 = _roots.bind(_Cell(value_255))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_257 = _roots.keep(local_t2p_l129_56603719a4_255)
                                                                            value_258 = value_257
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_259 = _Vector([], 0)
                                                                                local_t2p_l130_57da4bd172_259 = _roots.bind(_Cell(value_259))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_261 = _roots.keep(local_t2p_l130_57da4bd172_259)
                                                                            value_262 = value_261
                                                                        value_263 = _roots.keep(Type_t2p_rt_browser_presentation_ts_RuleText__c88a7dc5c2(value_258, "", False, False, False, value_262))
                                                                        local_t2p_l131_8161343142_263 = _roots.bind(_Cell(value_263))
                                                                    value_265 = _roots.keep(local_t2p_l131_8161343142_263)
                                                                    value_266 = value_265
                                                                value_267 = value_254.capacity
                                                                try:
                                                                    value_254.cells.append(_Cell(value_266))
                                                                    value_268 = len(value_254.cells)
                                                                    value_254.capacity = value_267 if value_268 <= value_267 else max(value_268, max(1, value_267 * 2))
                                                                    if value_254.capacity != value_267:
                                                                        value_254.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_269 = local_t2p_l128_3a025aedb1_239
                                                                value_270 = value_269 + 1.0
                                                                local_t2p_l128_3a025aedb1_239 = value_270
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_239()
                                        with _roots.heap.statement_context:
                                            value_271 = local_t2p_l106_ce297db04e_5.get()
                                            _stmt_stack[-1].append(value_271)
                                            if value_271 is None:
                                                raise PortableFault(1, None)
                                            value_272 = value_271.get()
                                            _stmt_stack[-1].append(value_272)
                                            if value_272 is None:
                                                raise PortableFault(1, None)
                                            value_273 = value_272.get()
                                            _stmt_stack[-1].append(value_273)
                                            def value_274():
                                                nonlocal local_t2p_l113_2af19f2002_25, local_t2p_l114_c1b047f1d0_39, local_t2p_l115_7d3eede67d_52, local_t2p_l118_0f6ac37989_102, local_t2p_l119_ee62bc8e3f_127, local_t2p_l124_90f030d837_211
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_275 = local_t2p_l125_dfc203f750_230.get()
                                                        if value_275 is None:
                                                            raise PortableFault(1, None)
                                                        value_276 = value_275.get()
                                                        value_277 = (value_276._fields[1].get() if value_276._addressed & (1 << 1) else value_276._fields[1])
                                                        value_278 = local_t2p_l125_dfc203f750_230.get()
                                                        if value_278 is None:
                                                            raise PortableFault(1, None)
                                                        value_279 = value_278.get()
                                                        value_280 = (value_279._fields[2].get() if value_279._addressed & (1 << 2) else value_279._fields[2])
                                                        if value_280 is None:
                                                            raise PortableFault(1, None)
                                                        value_281 = value_280.get()
                                                        value_282 = (value_281._fields[0].get() if value_281._addressed & (1 << 0) else value_281._fields[0])
                                                        value_283 = local_t2p_l125_dfc203f750_230.get()
                                                        if value_283 is None:
                                                            raise PortableFault(1, None)
                                                        value_284 = value_283.get()
                                                        value_285 = (value_284._fields[2].get() if value_284._addressed & (1 << 2) else value_284._fields[2])
                                                        if value_285 is None:
                                                            raise PortableFault(1, None)
                                                        value_286 = value_285.get()
                                                        value_287 = (value_286._fields[1].get() if value_286._addressed & (1 << 1) else value_286._fields[1])
                                                        value_288 = local_t2p_l127_ca7e0756c7_237.get()
                                                        value_289 = Type_t2p_rt_browser_presentation_ts_SheetFram_21f270dd03(value_277, value_282, value_287, value_288)
                                                        local_t2p_l132_5f21fb8a24_289 = _roots.bind(_Cell(value_289))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_291 = _roots.keep(local_t2p_l132_5f21fb8a24_289)
                                                    value_292 = value_291
                                                return value_292
                                            value_293 = _roots.keep(value_274())
                                            value_294 = value_273.capacity
                                            try:
                                                value_273.cells.append(_Cell(value_293))
                                                value_295 = len(value_273.cells)
                                                value_273.capacity = value_294 if value_295 <= value_294 else max(value_295, max(1, value_294 * 2))
                                                if value_273.capacity != value_294:
                                                    value_273.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_296 = local_t2p_l124_90f030d837_211
                                        value_297 = value_296 + 1.0
                                        local_t2p_l124_90f030d837_211 = value_297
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
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l133_93c8fd8dd5_297 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_299 = local_t2p_l133_93c8fd8dd5_297
                            value_300 = local_t2p_l106_ce297db04e_5.get()
                            if value_300 is None:
                                raise PortableFault(1, None)
                            value_301 = value_300.get()
                            if value_301 is None:
                                raise PortableFault(1, None)
                            value_302 = value_301.get()
                            value_303 = len(value_302.cells)
                            value_304 = int(value_303) & ((1 << 64) - 1)
                            value_305 = float(value_304)
                            value_306 = value_299 < value_305
                            value_307 = value_306
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_307:
                            break
                        try:
                            try:
                                value_308 = None
                                try:
                                    value_310 = local_t2p_l106_ce297db04e_5.get()
                                    if value_310 is None:
                                        raise PortableFault(1, None)
                                    value_311 = value_310.get()
                                    if value_311 is None:
                                        raise PortableFault(1, None)
                                    value_312 = value_311.get()
                                    value_313 = local_t2p_l133_93c8fd8dd5_297
                                    value_314 = value_313
                                    if math.isnan(value_314):
                                        value_314 = 0
                                    elif math.isinf(value_314):
                                        value_314 = ((1 << 64) - 1) if value_314 > 0 else 0
                                    else:
                                        value_314 = int(value_314)
                                    value_315 = int(value_314) & ((1 << 64) - 1)
                                    if value_315 < 0 or value_315 >= len(value_312.cells):
                                        raise PortableFault(1, None)
                                    value_316 = value_312.cells[value_315].get()
                                    if value_316 is None:
                                        raise PortableFault(1, None)
                                    value_317 = value_316.get()
                                    value_309 = value_317
                                except PortableFault as value_318:
                                    value_308 = value_318
                                    value_309 = None
                                value_319 = local_t2p_l101_11840e347f_0.get()
                                if value_319 is None:
                                    raise PortableFault(1, None)
                                value_320 = value_319.get()
                                value_321 = (value_320._fields[12].get() if value_320._addressed & (1 << 12) else value_320._fields[12])
                                if value_321 is None:
                                    raise PortableFault(1, None)
                                value_322 = value_321.get()
                                value_323 = local_t2p_l133_93c8fd8dd5_297
                                value_324 = value_323
                                if math.isnan(value_324):
                                    value_324 = 0
                                elif math.isinf(value_324):
                                    value_324 = ((1 << 64) - 1) if value_324 > 0 else 0
                                else:
                                    value_324 = int(value_324)
                                value_325 = int(value_324) & ((1 << 64) - 1)
                                if value_325 < 0 or value_325 >= len(value_322.cells):
                                    raise PortableFault(1, None)
                                value_326 = value_322.cells[value_325].get()
                                if value_326 is None:
                                    raise PortableFault(1, None)
                                value_327 = value_326.get()
                                value_328 = (value_327._fields[2].get() if value_327._addressed & (1 << 2) else value_327._fields[2])
                                if value_328 is None:
                                    raise PortableFault(1, None)
                                value_329 = value_328.get()
                                value_330 = (value_329._fields[0].get() if value_329._addressed & (1 << 0) else value_329._fields[0])
                                if value_308 is not None:
                                    raise value_308
                                value_309._cell(1).value = value_330
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_331 = None
                                try:
                                    value_333 = local_t2p_l106_ce297db04e_5.get()
                                    if value_333 is None:
                                        raise PortableFault(1, None)
                                    value_334 = value_333.get()
                                    if value_334 is None:
                                        raise PortableFault(1, None)
                                    value_335 = value_334.get()
                                    value_336 = local_t2p_l133_93c8fd8dd5_297
                                    value_337 = value_336
                                    if math.isnan(value_337):
                                        value_337 = 0
                                    elif math.isinf(value_337):
                                        value_337 = ((1 << 64) - 1) if value_337 > 0 else 0
                                    else:
                                        value_337 = int(value_337)
                                    value_338 = int(value_337) & ((1 << 64) - 1)
                                    if value_338 < 0 or value_338 >= len(value_335.cells):
                                        raise PortableFault(1, None)
                                    value_339 = value_335.cells[value_338].get()
                                    if value_339 is None:
                                        raise PortableFault(1, None)
                                    value_340 = value_339.get()
                                    value_332 = value_340
                                except PortableFault as value_341:
                                    value_331 = value_341
                                    value_332 = None
                                value_342 = local_t2p_l101_11840e347f_0.get()
                                if value_342 is None:
                                    raise PortableFault(1, None)
                                value_343 = value_342.get()
                                value_344 = (value_343._fields[12].get() if value_343._addressed & (1 << 12) else value_343._fields[12])
                                if value_344 is None:
                                    raise PortableFault(1, None)
                                value_345 = value_344.get()
                                value_346 = local_t2p_l133_93c8fd8dd5_297
                                value_347 = value_346
                                if math.isnan(value_347):
                                    value_347 = 0
                                elif math.isinf(value_347):
                                    value_347 = ((1 << 64) - 1) if value_347 > 0 else 0
                                else:
                                    value_347 = int(value_347)
                                value_348 = int(value_347) & ((1 << 64) - 1)
                                if value_348 < 0 or value_348 >= len(value_345.cells):
                                    raise PortableFault(1, None)
                                value_349 = value_345.cells[value_348].get()
                                if value_349 is None:
                                    raise PortableFault(1, None)
                                value_350 = value_349.get()
                                value_351 = (value_350._fields[2].get() if value_350._addressed & (1 << 2) else value_350._fields[2])
                                if value_351 is None:
                                    raise PortableFault(1, None)
                                value_352 = value_351.get()
                                value_353 = (value_352._fields[1].get() if value_352._addressed & (1 << 1) else value_352._fields[1])
                                if value_331 is not None:
                                    raise value_331
                                value_332._cell(2).value = value_353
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
                            try:
                                value_354 = local_t2p_l133_93c8fd8dd5_297
                                value_355 = value_354 + 1.0
                                local_t2p_l133_93c8fd8dd5_297 = value_355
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
            with _roots.heap.statement_context:
                value_356 = local_t2p_l118_0f6ac37989_102
                value_357 = value_356
                if not value_356:
                    value_358 = local_t2p_l111_90fcc95819_10.get()
                    _stmt_stack[-1].append(value_358)
                    if value_358 is None:
                        raise PortableFault(1, None)
                    value_359 = value_358.get()
                    value_360 = local_t2p_l102_cfdbf1cea5_1.get()
                    _stmt_stack[-1].append(value_360)
                    if value_360 is None:
                        raise PortableFault(1, None)
                    value_361 = value_360.get()
                    _stmt_stack[-1].append(value_361)
                    value_362 = (value_361._fields[4].get() if value_361._addressed & (1 << 4) else value_361._fields[4])
                    value_363 = value_359 != value_362
                    value_357 = value_363
                if value_357:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_364 = local_t2p_l102_cfdbf1cea5_1.get()
                            _stmt_stack[-1].append(value_364)
                            value_365 = _Cell(value_364)
                            _stmt_stack[-1].append(value_365)
                            value_366 = local_t2p_l101_11840e347f_0.get()
                            _stmt_stack[-1].append(value_366)
                            if value_366 is None:
                                raise PortableFault(1, None)
                            value_367 = value_366.get()
                            _stmt_stack[-1].append(value_367)
                            value_368 = (value_367._fields[12].get() if value_367._addressed & (1 << 12) else value_367._fields[12])
                            _stmt_stack[-1].append(value_368)
                            if value_368 is None:
                                raise PortableFault(1, None)
                            value_369 = value_368.get()
                            _stmt_stack[-1].append(value_369)
                            value_370 = len(value_369.cells)
                            value_371 = int(value_370) & ((1 << 64) - 1)
                            value_372 = float(value_371)
                            value_373 = value_372 > 0.0
                            value_374 = value_373
                            if value_373:
                                value_375 = local_t2p_l101_11840e347f_0.get()
                                _stmt_stack[-1].append(value_375)
                                if value_375 is None:
                                    raise PortableFault(1, None)
                                value_376 = value_375.get()
                                _stmt_stack[-1].append(value_376)
                                value_377 = (value_376._fields[12].get() if value_376._addressed & (1 << 12) else value_376._fields[12])
                                _stmt_stack[-1].append(value_377)
                                if value_377 is None:
                                    raise PortableFault(1, None)
                                value_378 = value_377.get()
                                _stmt_stack[-1].append(value_378)
                                value_379 = 0.0
                                if math.isnan(value_379):
                                    value_379 = 0
                                elif math.isinf(value_379):
                                    value_379 = ((1 << 64) - 1) if value_379 > 0 else 0
                                else:
                                    value_379 = int(value_379)
                                value_380 = int(value_379) & ((1 << 64) - 1)
                                if value_380 < 0 or value_380 >= len(value_378.cells):
                                    raise PortableFault(1, None)
                                value_381 = value_378.cells[value_380].get()
                                _stmt_stack[-1].append(value_381)
                                if value_381 is None:
                                    raise PortableFault(1, None)
                                value_382 = value_381.get()
                                _stmt_stack[-1].append(value_382)
                                value_383 = (value_382._fields[2].get() if value_382._addressed & (1 << 2) else value_382._fields[2])
                                _stmt_stack[-1].append(value_383)
                                if value_383 is None:
                                    raise PortableFault(1, None)
                                value_384 = value_383.get()
                                _stmt_stack[-1].append(value_384)
                                value_385 = (value_384._fields[0].get() if value_384._addressed & (1 << 0) else value_384._fields[0])
                                value_374 = value_385
                            value_386 = _Cell(value_374)
                            _stmt_stack[-1].append(value_386)
                            value_387 = unit_42b3f9be1e8e.fn_t2p_rt_browser_style_ts_jsBrowserLiveRul_c1e8691183(state, value_365, value_386)
                            _stmt_stack[-1].append(value_387)
                            local_t2p_l134_a802cd0be7_387 = _roots.bind(_Cell(value_387))
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_389 = local_t2p_l118_0f6ac37989_102
                            value_390 = not (value_389)
                            if value_390:
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l135_096085a258_390 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_392 = local_t2p_l135_096085a258_390
                                                value_393 = local_t2p_l134_a802cd0be7_387.get()
                                                if value_393 is None:
                                                    raise PortableFault(1, None)
                                                value_394 = value_393.get()
                                                value_395 = len(value_394.cells)
                                                value_396 = int(value_395) & ((1 << 64) - 1)
                                                value_397 = float(value_396)
                                                value_398 = value_392 < value_397
                                                value_399 = value_398
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_399:
                                                break
                                            try:
                                                def value_400():
                                                    nonlocal local_t2p_l113_2af19f2002_25, local_t2p_l114_c1b047f1d0_39, local_t2p_l115_7d3eede67d_52, local_t2p_l118_0f6ac37989_102, local_t2p_l119_ee62bc8e3f_127, local_t2p_l135_096085a258_390
                                                    with _roots.heap.statement_context:
                                                        value_401 = local_t2p_l134_a802cd0be7_387.get()
                                                        _stmt_stack[-1].append(value_401)
                                                        if value_401 is None:
                                                            raise PortableFault(1, None)
                                                        value_402 = value_401.get()
                                                        _stmt_stack[-1].append(value_402)
                                                        value_403 = local_t2p_l135_096085a258_390
                                                        value_404 = value_403
                                                        if math.isnan(value_404):
                                                            value_404 = 0
                                                        elif math.isinf(value_404):
                                                            value_404 = ((1 << 64) - 1) if value_404 > 0 else 0
                                                        else:
                                                            value_404 = int(value_404)
                                                        value_405 = int(value_404) & ((1 << 64) - 1)
                                                        if value_405 < 0 or value_405 >= len(value_402.cells):
                                                            raise PortableFault(1, None)
                                                        value_406 = value_402.cells[value_405].get()
                                                        _stmt_stack[-1].append(value_406)
                                                        if value_406 is None:
                                                            raise PortableFault(1, None)
                                                        value_407 = value_406.get()
                                                        _stmt_stack[-1].append(value_407)
                                                        value_408 = len(value_407.cells)
                                                        value_409 = int(value_408) & ((1 << 64) - 1)
                                                        value_410 = float(value_409)
                                                        value_411 = value_410 > 0.0
                                                        value_412 = value_411
                                                        if not value_411:
                                                            value_413 = local_t2p_l112_d2555c70f0_11.get()
                                                            _stmt_stack[-1].append(value_413)
                                                            if value_413 is None:
                                                                raise PortableFault(1, None)
                                                            value_414 = value_413.get()
                                                            _stmt_stack[-1].append(value_414)
                                                            if value_414 is None:
                                                                raise PortableFault(1, None)
                                                            value_415 = value_414.get()
                                                            _stmt_stack[-1].append(value_415)
                                                            value_416 = local_t2p_l135_096085a258_390
                                                            value_417 = value_416
                                                            if math.isnan(value_417):
                                                                value_417 = 0
                                                            elif math.isinf(value_417):
                                                                value_417 = ((1 << 64) - 1) if value_417 > 0 else 0
                                                            else:
                                                                value_417 = int(value_417)
                                                            value_418 = int(value_417) & ((1 << 64) - 1)
                                                            if value_418 < 0 or value_418 >= len(value_415.cells):
                                                                raise PortableFault(1, None)
                                                            value_419 = value_415.cells[value_418].get()
                                                            _stmt_stack[-1].append(value_419)
                                                            if value_419 is None:
                                                                raise PortableFault(1, None)
                                                            value_420 = value_419.get()
                                                            _stmt_stack[-1].append(value_420)
                                                            value_421 = len(value_420.cells)
                                                            value_422 = int(value_421) & ((1 << 64) - 1)
                                                            value_423 = float(value_422)
                                                            value_424 = value_423 > 0.0
                                                            value_412 = value_424
                                                        if value_412:
                                                            try:
                                                                local_t2p_l118_0f6ac37989_102 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                        else:
                                                            pass
                                                value_400()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_425():
                                                    nonlocal local_t2p_l113_2af19f2002_25, local_t2p_l114_c1b047f1d0_39, local_t2p_l115_7d3eede67d_52, local_t2p_l118_0f6ac37989_102, local_t2p_l119_ee62bc8e3f_127, local_t2p_l135_096085a258_390
                                                    try:
                                                        value_426 = local_t2p_l135_096085a258_390
                                                        value_427 = value_426 + 1.0
                                                        local_t2p_l135_096085a258_390 = value_427
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_425()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                            else:
                                pass
                        try:
                            value_428 = local_t2p_l112_d2555c70f0_11.get()
                            value_429 = local_t2p_l134_a802cd0be7_387.get()
                            if value_428 is None:
                                raise PortableFault(1, None)
                            value_428.value = value_429
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_430 = local_t2p_l111_90fcc95819_10.get()
                            _stmt_stack[-1].append(value_430)
                            value_431 = local_t2p_l102_cfdbf1cea5_1.get()
                            _stmt_stack[-1].append(value_431)
                            if value_431 is None:
                                raise PortableFault(1, None)
                            value_432 = value_431.get()
                            _stmt_stack[-1].append(value_432)
                            value_433 = (value_432._fields[4].get() if value_432._addressed & (1 << 4) else value_432._fields[4])
                            if value_430 is None:
                                raise PortableFault(1, None)
                            value_430.value = value_433
                        except (_Return, _Thrown) as _stmt_error:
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
                value_434 = local_t2p_l118_0f6ac37989_102
                if value_434:
                    _stmt_stack.append([])
                    try:
                        value_435 = local_t2p_l105_94afa48e74_4.get()
                        _stmt_stack[-1].append(value_435)
                        with _roots.heap.scope_context:
                            try:
                                value_436 = _Vector([], 0)
                                local_t2p_l136_ae846fa7aa_436 = _roots.bind(_Cell(value_436))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_438 = _roots.keep(local_t2p_l136_ae846fa7aa_436)
                            value_439 = value_438
                        if value_435 is None:
                            raise PortableFault(1, None)
                        value_435.value = value_439
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l137_81d478ef98_439 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_441 = state.global_t2p_rt_browser_presentation_ts_title_972_9de80a1c50.get()
                value_442 = _Cell(value_441)
                _stmt_stack[-1].append(value_442)
                value_443 = fn_t2p_rt_browser_presentation_ts_quoted_27_a56dc057fd(state, value_442)
                value_444 = "{\"schema\":\"t2-browser-presentation-v1\",\"title\":" + value_443
                value_445 = value_444 + ",\"width\":"
                with _roots.heap.scope_context:
                    try:
                        value_446 = local_t2p_l113_2af19f2002_25
                        local_t2p_l138_ca7e7b6362_446 = value_446
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_448 = local_t2p_l138_ca7e7b6362_446
                    value_449 = value_448 == 0.0
                    if value_449:
                        value_450 = "0"
                    else:
                        value_451 = local_t2p_l138_ca7e7b6362_446
                        value_452 = _roots.keep(_t2p_float_text(value_451, 64, "Decimal"))
                        value_450 = value_452
                    value_453 = _roots.keep(value_450)
                value_454 = value_445 + value_453
                value_455 = value_454 + ",\"height\":"
                with _roots.heap.scope_context:
                    try:
                        value_456 = local_t2p_l114_c1b047f1d0_39
                        local_t2p_l139_5521bc3a57_456 = value_456
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_458 = local_t2p_l139_5521bc3a57_456
                    value_459 = value_458 == 0.0
                    if value_459:
                        value_460 = "0"
                    else:
                        value_461 = local_t2p_l139_5521bc3a57_456
                        value_462 = _roots.keep(_t2p_float_text(value_461, 64, "Decimal"))
                        value_460 = value_462
                    value_463 = _roots.keep(value_460)
                value_464 = value_455 + value_463
                value_465 = value_464 + ",\"nodes\":["
                local_t2p_l140_e536a2cffc_465 = value_465
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l141_870182163f_466 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_468 = local_t2p_l141_870182163f_466
                            value_469 = local_t2p_l102_cfdbf1cea5_1.get()
                            if value_469 is None:
                                raise PortableFault(1, None)
                            value_470 = value_469.get()
                            value_471 = (value_470._fields[1].get() if value_470._addressed & (1 << 1) else value_470._fields[1])
                            if value_471 is None:
                                raise PortableFault(1, None)
                            value_472 = value_471.get()
                            value_473 = len(value_472.cells)
                            value_474 = int(value_473) & ((1 << 64) - 1)
                            value_475 = float(value_474)
                            value_476 = value_468 < value_475
                            value_477 = value_476
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_477:
                            break
                        try:
                            try:
                                value_478 = local_t2p_l141_870182163f_466
                                value_479 = local_t2p_l105_94afa48e74_4.get()
                                if value_479 is None:
                                    raise PortableFault(1, None)
                                value_480 = value_479.get()
                                if value_480 is None:
                                    raise PortableFault(1, None)
                                value_481 = value_480.get()
                                value_482 = len(value_481.cells)
                                value_483 = int(value_482) & ((1 << 64) - 1)
                                value_484 = float(value_483)
                                value_485 = value_478 >= value_484
                                local_t2p_l142_7614050236_485 = value_485
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_487 = local_t2p_l142_7614050236_485
                                value_488 = not (value_487)
                                if value_488:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_489 = local_t2p_l105_94afa48e74_4.get()
                                            if value_489 is None:
                                                raise PortableFault(1, None)
                                            value_490 = value_489.get()
                                            if value_490 is None:
                                                raise PortableFault(1, None)
                                            value_491 = value_490.get()
                                            value_492 = local_t2p_l141_870182163f_466
                                            value_493 = value_492
                                            if math.isnan(value_493):
                                                value_493 = 0
                                            elif math.isinf(value_493):
                                                value_493 = ((1 << 64) - 1) if value_493 > 0 else 0
                                            else:
                                                value_493 = int(value_493)
                                            value_494 = int(value_493) & ((1 << 64) - 1)
                                            if value_494 < 0 or value_494 >= len(value_491.cells):
                                                raise PortableFault(1, None)
                                            value_495 = value_491.cells[value_494].get()
                                            local_t2p_l143_6d81c35155_495 = _roots.bind(_Cell(value_495))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_497 = local_t2p_l102_cfdbf1cea5_1.get()
                                            if value_497 is None:
                                                raise PortableFault(1, None)
                                            value_498 = value_497.get()
                                            value_499 = (value_498._fields[1].get() if value_498._addressed & (1 << 1) else value_498._fields[1])
                                            if value_499 is None:
                                                raise PortableFault(1, None)
                                            value_500 = value_499.get()
                                            value_501 = local_t2p_l141_870182163f_466
                                            value_502 = value_501
                                            if math.isnan(value_502):
                                                value_502 = 0
                                            elif math.isinf(value_502):
                                                value_502 = ((1 << 64) - 1) if value_502 > 0 else 0
                                            else:
                                                value_502 = int(value_502)
                                            value_503 = int(value_502) & ((1 << 64) - 1)
                                            if value_503 < 0 or value_503 >= len(value_500.cells):
                                                raise PortableFault(1, None)
                                            value_504 = value_500.cells[value_503].get()
                                            if value_504 is None:
                                                raise PortableFault(1, None)
                                            value_505 = value_504.get()
                                            value_506 = (value_505._fields[7].get() if value_505._addressed & (1 << 7) else value_505._fields[7])
                                            value_507 = local_t2p_l143_6d81c35155_495.get()
                                            if value_507 is None:
                                                raise PortableFault(1, None)
                                            value_508 = value_507.get()
                                            value_509 = (value_508._fields[0].get() if value_508._addressed & (1 << 0) else value_508._fields[0])
                                            value_510 = value_506 > value_509
                                            local_t2p_l142_7614050236_485 = value_510
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            def value_511():
                                                nonlocal local_t2p_l113_2af19f2002_25, local_t2p_l114_c1b047f1d0_39, local_t2p_l115_7d3eede67d_52, local_t2p_l118_0f6ac37989_102, local_t2p_l119_ee62bc8e3f_127, local_t2p_l137_81d478ef98_439, local_t2p_l140_e536a2cffc_465, local_t2p_l141_870182163f_466, local_t2p_l142_7614050236_485
                                                try:
                                                    local_t2p_l144_afba9a0f90_511 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_513 = local_t2p_l142_7614050236_485
                                                            value_514 = not (value_513)
                                                            value_515 = value_514
                                                            if value_514:
                                                                value_516 = local_t2p_l144_afba9a0f90_511
                                                                value_517 = local_t2p_l143_6d81c35155_495.get()
                                                                if value_517 is None:
                                                                    raise PortableFault(1, None)
                                                                value_518 = value_517.get()
                                                                value_519 = (value_518._fields[1].get() if value_518._addressed & (1 << 1) else value_518._fields[1])
                                                                if value_519 is None:
                                                                    raise PortableFault(1, None)
                                                                value_520 = value_519.get()
                                                                value_521 = (value_520._fields[1].get() if value_520._addressed & (1 << 1) else value_520._fields[1])
                                                                if value_521 is None:
                                                                    raise PortableFault(1, None)
                                                                value_522 = value_521.get()
                                                                value_523 = len(value_522.cells)
                                                                value_524 = int(value_523) & ((1 << 64) - 1)
                                                                value_525 = float(value_524)
                                                                value_526 = value_516 < value_525
                                                                value_515 = value_526
                                                            value_527 = value_515
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_527:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_528 = local_t2p_l143_6d81c35155_495.get()
                                                                    if value_528 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_529 = value_528.get()
                                                                    value_530 = (value_529._fields[1].get() if value_529._addressed & (1 << 1) else value_529._fields[1])
                                                                    if value_530 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_531 = value_530.get()
                                                                    value_532 = (value_531._fields[1].get() if value_531._addressed & (1 << 1) else value_531._fields[1])
                                                                    if value_532 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_533 = value_532.get()
                                                                    value_534 = local_t2p_l144_afba9a0f90_511
                                                                    value_535 = value_534
                                                                    if math.isnan(value_535):
                                                                        value_535 = 0
                                                                    elif math.isinf(value_535):
                                                                        value_535 = ((1 << 64) - 1) if value_535 > 0 else 0
                                                                    else:
                                                                        value_535 = int(value_535)
                                                                    value_536 = int(value_535) & ((1 << 64) - 1)
                                                                    if value_536 < 0 or value_536 >= len(value_533.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_537 = value_533.cells[value_536].get()
                                                                    local_t2p_l145_0cd52f4c23_537 = value_537
                                                                    _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_537)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_539 = local_t2p_l102_cfdbf1cea5_1.get()
                                                                    _stmt_stack[-1].append(value_539)
                                                                    if value_539 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_540 = value_539.get()
                                                                    _stmt_stack[-1].append(value_540)
                                                                    value_541 = (value_540._fields[1].get() if value_540._addressed & (1 << 1) else value_540._fields[1])
                                                                    _stmt_stack[-1].append(value_541)
                                                                    if value_541 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_542 = value_541.get()
                                                                    _stmt_stack[-1].append(value_542)
                                                                    value_543 = local_t2p_l145_0cd52f4c23_537
                                                                    if value_543 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_544 = value_543.get()
                                                                    _stmt_stack[-1].append(value_544)
                                                                    value_545 = (value_544._fields[0].get() if value_544._addressed & (1 << 0) else value_544._fields[0])
                                                                    value_546 = value_545
                                                                    if math.isnan(value_546):
                                                                        value_546 = 0
                                                                    elif math.isinf(value_546):
                                                                        value_546 = ((1 << 64) - 1) if value_546 > 0 else 0
                                                                    else:
                                                                        value_546 = int(value_546)
                                                                    value_547 = int(value_546) & ((1 << 64) - 1)
                                                                    if value_547 < 0 or value_547 >= len(value_542.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_548 = value_542.cells[value_547].get()
                                                                    _stmt_stack[-1].append(value_548)
                                                                    if value_548 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_549 = value_548.get()
                                                                    _stmt_stack[-1].append(value_549)
                                                                    value_550 = (value_549._fields[7].get() if value_549._addressed & (1 << 7) else value_549._fields[7])
                                                                    value_551 = local_t2p_l143_6d81c35155_495.get()
                                                                    _stmt_stack[-1].append(value_551)
                                                                    if value_551 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_552 = value_551.get()
                                                                    _stmt_stack[-1].append(value_552)
                                                                    value_553 = (value_552._fields[0].get() if value_552._addressed & (1 << 0) else value_552._fields[0])
                                                                    value_554 = value_550 > value_553
                                                                    value_555 = value_554
                                                                    if value_554:
                                                                        value_556 = local_t2p_l102_cfdbf1cea5_1.get()
                                                                        _stmt_stack[-1].append(value_556)
                                                                        value_557 = _Cell(value_556)
                                                                        _stmt_stack[-1].append(value_557)
                                                                        value_558 = local_t2p_l145_0cd52f4c23_537
                                                                        if value_558 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_559 = value_558.get()
                                                                        _stmt_stack[-1].append(value_559)
                                                                        value_560 = (value_559._fields[0].get() if value_559._addressed & (1 << 0) else value_559._fields[0])
                                                                        value_561 = _Cell(value_560)
                                                                        _stmt_stack[-1].append(value_561)
                                                                        value_562 = local_t2p_l145_0cd52f4c23_537
                                                                        if value_562 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_563 = value_562.get()
                                                                        _stmt_stack[-1].append(value_563)
                                                                        value_564 = (value_563._fields[1].get() if value_563._addressed & (1 << 1) else value_563._fields[1])
                                                                        value_565 = _Cell(value_564)
                                                                        _stmt_stack[-1].append(value_565)
                                                                        value_566 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomAttributeRev_3abf667d6b(state, value_557, value_561, value_565)
                                                                        value_567 = local_t2p_l145_0cd52f4c23_537
                                                                        if value_567 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_568 = value_567.get()
                                                                        _stmt_stack[-1].append(value_568)
                                                                        value_569 = (value_568._fields[2].get() if value_568._addressed & (1 << 2) else value_568._fields[2])
                                                                        value_570 = value_566 != value_569
                                                                        value_555 = value_570
                                                                    if value_555:
                                                                        try:
                                                                            local_t2p_l142_7614050236_485 = True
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
                                                                value_571 = local_t2p_l144_afba9a0f90_511
                                                                value_572 = value_571 + 1.0
                                                                local_t2p_l144_afba9a0f90_511 = value_572
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_511()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_573 = local_t2p_l142_7614050236_485
                                if value_573:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_574 = local_t2p_l141_870182163f_466
                                            local_t2p_l146_e0c98ecf34_574 = value_574
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            def value_576():
                                                nonlocal local_t2p_l113_2af19f2002_25, local_t2p_l114_c1b047f1d0_39, local_t2p_l115_7d3eede67d_52, local_t2p_l118_0f6ac37989_102, local_t2p_l119_ee62bc8e3f_127, local_t2p_l137_81d478ef98_439, local_t2p_l140_e536a2cffc_465, local_t2p_l141_870182163f_466, local_t2p_l142_7614050236_485, local_t2p_l146_e0c98ecf34_574
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_577 = local_t2p_l146_e0c98ecf34_574
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_578 = _Vector([], 0)
                                                                local_t2p_l147_f90dc91665_578 = _roots.bind(_Cell(value_578))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_580 = _roots.keep(local_t2p_l147_f90dc91665_578)
                                                            value_581 = value_580
                                                        value_582 = _roots.keep(unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssSelectorReads_a92d504744(value_577, value_581))
                                                        local_t2p_l148_6d4368a803_582 = _roots.bind(_Cell(value_582))
                                                    value_584 = _roots.keep(local_t2p_l148_6d4368a803_582)
                                                    value_585 = value_584
                                                return value_585
                                            value_586 = _roots.keep(value_576())
                                            local_t2p_l149_a3697c3e83_586 = _roots.bind(_Cell(value_586))
                                        _stmt_stack.append([])
                                        try:
                                            value_588 = local_t2p_l149_a3697c3e83_586.get()
                                            _stmt_stack[-1].append(value_588)
                                            value_589 = _Cell(value_588)
                                            _stmt_stack[-1].append(value_589)
                                            value_590 = local_t2p_l101_11840e347f_0.get()
                                            _stmt_stack[-1].append(value_590)
                                            value_591 = _Cell(value_590)
                                            _stmt_stack[-1].append(value_591)
                                            value_592 = local_t2p_l106_ce297db04e_5.get()
                                            _stmt_stack[-1].append(value_592)
                                            value_593 = _Cell(value_592)
                                            _stmt_stack[-1].append(value_593)
                                            value_594 = local_t2p_l112_d2555c70f0_11.get()
                                            _stmt_stack[-1].append(value_594)
                                            value_595 = _Cell(value_594)
                                            _stmt_stack[-1].append(value_595)
                                            value_596 = local_t2p_l113_2af19f2002_25
                                            value_597 = _Cell(value_596)
                                            _stmt_stack[-1].append(value_597)
                                            value_598 = local_t2p_l114_c1b047f1d0_39
                                            value_599 = _Cell(value_598)
                                            _stmt_stack[-1].append(value_599)
                                            value_600 = local_t2p_l117_eddef7ff3e_60
                                            value_601 = _Cell(value_600)
                                            _stmt_stack[-1].append(value_601)
                                            value_602 = local_t2p_l146_e0c98ecf34_574
                                            value_603 = _Cell(value_602)
                                            _stmt_stack[-1].append(value_603)
                                            def value_604(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                                                def invoke():
                                                    return fn_t2p_rt_browser_presentation_ts_t2p_stati_c1cbc8902a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6)
                                                def clone():
                                                    value_605 = capture0.get()
                                                    value_606 = _Cell(value_605)
                                                    value_607 = capture1.get()
                                                    value_608 = _Cell(value_607)
                                                    value_609 = capture2.get()
                                                    value_610 = _Cell(value_609)
                                                    value_611 = capture3.get()
                                                    value_612 = _Cell(value_611)
                                                    value_613 = capture4.get()
                                                    value_614 = _Cell(value_613)
                                                    value_615 = capture5.get()
                                                    value_616 = _Cell(value_615)
                                                    value_617 = capture6.get()
                                                    value_618 = _Cell(value_617)
                                                    return value_604(value_606, value_608, value_610, value_612, value_614, value_616, value_618)
                                                return _Function(fn_t2p_rt_browser_presentation_ts_t2p_stati_c1cbc8902a, invoke, clone, state._function_code(fn_t2p_rt_browser_presentation_ts_t2p_stati_c1cbc8902a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                                            value_619 = _roots.keep(value_604(value_591, value_593, value_595, value_597, value_599, value_601, value_603))
                                            value_620 = _Cell(value_619)
                                            _stmt_stack[-1].append(value_620)
                                            value_621 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssWithSelectorR_e9258ff9f3(state, value_589, value_620)
                                            local_t2p_l150_e87f8ce08f_621 = value_621
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            def value_623():
                                                nonlocal local_t2p_l113_2af19f2002_25, local_t2p_l114_c1b047f1d0_39, local_t2p_l115_7d3eede67d_52, local_t2p_l118_0f6ac37989_102, local_t2p_l119_ee62bc8e3f_127, local_t2p_l137_81d478ef98_439, local_t2p_l140_e536a2cffc_465, local_t2p_l141_870182163f_466, local_t2p_l142_7614050236_485, local_t2p_l146_e0c98ecf34_574, local_t2p_l150_e87f8ce08f_621
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_624 = local_t2p_l102_cfdbf1cea5_1.get()
                                                        if value_624 is None:
                                                            raise PortableFault(1, None)
                                                        value_625 = value_624.get()
                                                        value_626 = (value_625._fields[4].get() if value_625._addressed & (1 << 4) else value_625._fields[4])
                                                        value_627 = local_t2p_l149_a3697c3e83_586.get()
                                                        value_628 = local_t2p_l150_e87f8ce08f_621
                                                        value_629 = Type_t2p_rt_browser_presentation_ts_NodeFrame_daa545b29e(value_626, value_627, value_628)
                                                        local_t2p_l151_9fc4f6207a_629 = _roots.bind(_Cell(value_629))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_631 = _roots.keep(local_t2p_l151_9fc4f6207a_629)
                                                    value_632 = value_631
                                                return value_632
                                            value_633 = _roots.keep(value_623())
                                            local_t2p_l152_3241db987f_633 = _roots.bind(_Cell(value_633))
                                        with _roots.heap.statement_context:
                                            value_635 = local_t2p_l141_870182163f_466
                                            value_636 = local_t2p_l105_94afa48e74_4.get()
                                            _stmt_stack[-1].append(value_636)
                                            if value_636 is None:
                                                raise PortableFault(1, None)
                                            value_637 = value_636.get()
                                            _stmt_stack[-1].append(value_637)
                                            if value_637 is None:
                                                raise PortableFault(1, None)
                                            value_638 = value_637.get()
                                            _stmt_stack[-1].append(value_638)
                                            value_639 = len(value_638.cells)
                                            value_640 = int(value_639) & ((1 << 64) - 1)
                                            value_641 = float(value_640)
                                            value_642 = value_635 == value_641
                                            if value_642:
                                                def value_643():
                                                    nonlocal local_t2p_l113_2af19f2002_25, local_t2p_l114_c1b047f1d0_39, local_t2p_l115_7d3eede67d_52, local_t2p_l118_0f6ac37989_102, local_t2p_l119_ee62bc8e3f_127, local_t2p_l137_81d478ef98_439, local_t2p_l140_e536a2cffc_465, local_t2p_l141_870182163f_466, local_t2p_l142_7614050236_485, local_t2p_l146_e0c98ecf34_574, local_t2p_l150_e87f8ce08f_621
                                                    with _roots.heap.statement_context:
                                                        value_644 = local_t2p_l105_94afa48e74_4.get()
                                                        _stmt_stack[-1].append(value_644)
                                                        if value_644 is None:
                                                            raise PortableFault(1, None)
                                                        value_645 = value_644.get()
                                                        _stmt_stack[-1].append(value_645)
                                                        if value_645 is None:
                                                            raise PortableFault(1, None)
                                                        value_646 = value_645.get()
                                                        _stmt_stack[-1].append(value_646)
                                                        value_647 = local_t2p_l152_3241db987f_633.get()
                                                        _stmt_stack[-1].append(value_647)
                                                        value_648 = value_646.capacity
                                                        try:
                                                            value_646.cells.append(_Cell(value_647))
                                                            value_649 = len(value_646.cells)
                                                            value_646.capacity = value_648 if value_649 <= value_648 else max(value_649, max(1, value_648 * 2))
                                                            if value_646.capacity != value_648:
                                                                value_646.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_643()
                                            else:
                                                def value_650():
                                                    nonlocal local_t2p_l113_2af19f2002_25, local_t2p_l114_c1b047f1d0_39, local_t2p_l115_7d3eede67d_52, local_t2p_l118_0f6ac37989_102, local_t2p_l119_ee62bc8e3f_127, local_t2p_l137_81d478ef98_439, local_t2p_l140_e536a2cffc_465, local_t2p_l141_870182163f_466, local_t2p_l142_7614050236_485, local_t2p_l146_e0c98ecf34_574, local_t2p_l150_e87f8ce08f_621
                                                    try:
                                                        value_651 = None
                                                        try:
                                                            value_653 = local_t2p_l105_94afa48e74_4.get()
                                                            if value_653 is None:
                                                                raise PortableFault(1, None)
                                                            value_654 = value_653.get()
                                                            if value_654 is None:
                                                                raise PortableFault(1, None)
                                                            value_655 = value_654.get()
                                                            value_652 = value_655
                                                        except PortableFault as value_656:
                                                            value_651 = value_656
                                                            value_652 = None
                                                        value_657 = local_t2p_l141_870182163f_466
                                                        value_658 = value_657
                                                        if math.isnan(value_658):
                                                            value_658 = 0
                                                        elif math.isinf(value_658):
                                                            value_658 = ((1 << 64) - 1) if value_658 > 0 else 0
                                                        else:
                                                            value_658 = int(value_658)
                                                        value_659 = int(value_658) & ((1 << 64) - 1)
                                                        value_660 = local_t2p_l152_3241db987f_633.get()
                                                        if value_651 is not None:
                                                            raise value_651
                                                        if value_659 < 0 or value_659 >= len(value_652.cells):
                                                            raise PortableFault(1, None)
                                                        value_652.cells[value_659].value = value_660
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_650()
                                        try:
                                            value_661 = local_t2p_l137_81d478ef98_439
                                            value_662 = value_661 + 1.0
                                            local_t2p_l137_81d478ef98_439 = value_662
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_663 = local_t2p_l141_870182163f_466
                                value_664 = value_663 != 0.0
                                if value_664:
                                    try:
                                        value_665 = local_t2p_l140_e536a2cffc_465
                                        value_666 = value_665 + ","
                                        local_t2p_l140_e536a2cffc_465 = value_666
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
                                value_667 = local_t2p_l140_e536a2cffc_465
                                value_668 = local_t2p_l105_94afa48e74_4.get()
                                if value_668 is None:
                                    raise PortableFault(1, None)
                                value_669 = value_668.get()
                                if value_669 is None:
                                    raise PortableFault(1, None)
                                value_670 = value_669.get()
                                value_671 = local_t2p_l141_870182163f_466
                                value_672 = value_671
                                if math.isnan(value_672):
                                    value_672 = 0
                                elif math.isinf(value_672):
                                    value_672 = ((1 << 64) - 1) if value_672 > 0 else 0
                                else:
                                    value_672 = int(value_672)
                                value_673 = int(value_672) & ((1 << 64) - 1)
                                if value_673 < 0 or value_673 >= len(value_670.cells):
                                    raise PortableFault(1, None)
                                value_674 = value_670.cells[value_673].get()
                                if value_674 is None:
                                    raise PortableFault(1, None)
                                value_675 = value_674.get()
                                value_676 = (value_675._fields[2].get() if value_675._addressed & (1 << 2) else value_675._fields[2])
                                value_677 = value_667 + value_676
                                local_t2p_l140_e536a2cffc_465 = value_677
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
                            try:
                                value_678 = local_t2p_l141_870182163f_466
                                value_679 = value_678 + 1.0
                                local_t2p_l141_870182163f_466 = value_679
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
                value_680 = local_t2p_l107_4e12ac27c8_6.get()
                _stmt_stack[-1].append(value_680)
                value_681 = local_t2p_l102_cfdbf1cea5_1.get()
                _stmt_stack[-1].append(value_681)
                if value_681 is None:
                    raise PortableFault(1, None)
                value_682 = value_681.get()
                _stmt_stack[-1].append(value_682)
                value_683 = (value_682._fields[5].get() if value_682._addressed & (1 << 5) else value_682._fields[5])
                if value_680 is None:
                    raise PortableFault(1, None)
                value_680.value = value_683
            except (_Return, _Thrown) as _stmt_error:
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
                value_684 = local_t2p_l108_d9cd7b3475_7.get()
                _stmt_stack[-1].append(value_684)
                value_685 = local_t2p_l115_7d3eede67d_52
                if value_684 is None:
                    raise PortableFault(1, None)
                value_684.value = value_685
            except (_Return, _Thrown) as _stmt_error:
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
                value_686 = local_t2p_l109_9cb708f1bd_8.get()
                _stmt_stack[-1].append(value_686)
                value_687 = local_t2p_l113_2af19f2002_25
                if value_686 is None:
                    raise PortableFault(1, None)
                value_686.value = value_687
            except (_Return, _Thrown) as _stmt_error:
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
                value_688 = local_t2p_l110_ea352cdc7a_9.get()
                _stmt_stack[-1].append(value_688)
                value_689 = local_t2p_l114_c1b047f1d0_39
                if value_688 is None:
                    raise PortableFault(1, None)
                value_688.value = value_689
            except (_Return, _Thrown) as _stmt_error:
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
                value_690 = local_t2p_l104_7e36effbcb_3.get()
                _stmt_stack[-1].append(value_690)
                if value_690 is None:
                    raise PortableFault(1, None)
                value_691 = value_690.get()
                _stmt_stack[-1].append(value_691)
                value_692 = (value_691._fields[1].get() if value_691._addressed & (1 << 1) else value_691._fields[1])
                value_693 = value_692 == "1"
                if value_693:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_694 = local_t2p_l137_81d478ef98_439
                                local_t2p_l153_32630c5be0_694 = value_694
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_696 = local_t2p_l153_32630c5be0_694
                            value_697 = value_696 == 0.0
                            if value_697:
                                value_698 = "0"
                            else:
                                value_699 = local_t2p_l153_32630c5be0_694
                                value_700 = _roots.keep(_t2p_float_text(value_699, 64, "Decimal"))
                                value_698 = value_700
                            value_701 = _roots.keep(value_698)
                        value_702 = "T2_BROWSER_RECOMPUTED " + value_701
                        value_703 = value_702 + "/"
                        with _roots.heap.scope_context:
                            try:
                                value_704 = local_t2p_l102_cfdbf1cea5_1.get()
                                if value_704 is None:
                                    raise PortableFault(1, None)
                                value_705 = value_704.get()
                                value_706 = (value_705._fields[1].get() if value_705._addressed & (1 << 1) else value_705._fields[1])
                                if value_706 is None:
                                    raise PortableFault(1, None)
                                value_707 = value_706.get()
                                value_708 = len(value_707.cells)
                                value_709 = int(value_708) & ((1 << 64) - 1)
                                value_710 = float(value_709)
                                local_t2p_l154_d6377fcd0c_710 = value_710
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_712 = local_t2p_l154_d6377fcd0c_710
                            value_713 = value_712 == 0.0
                            if value_713:
                                value_714 = "0"
                            else:
                                value_715 = local_t2p_l154_d6377fcd0c_710
                                value_716 = _roots.keep(_t2p_float_text(value_715, 64, "Decimal"))
                                value_714 = value_716
                            value_717 = _roots.keep(value_714)
                        value_718 = value_703 + value_717
                        value_719 = _roots.keep(value_718)
                        sys.stdout.write(" ".join([value_719]) + "\n")
                    except (_Return, _Thrown) as _stmt_error:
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
                value_720 = local_t2p_l102_cfdbf1cea5_1.get()
                _stmt_stack[-1].append(value_720)
                if value_720 is None:
                    raise PortableFault(1, None)
                value_721 = value_720.get()
                _stmt_stack[-1].append(value_721)
                value_722 = (value_721._fields[3].get() if value_721._addressed & (1 << 3) else value_721._fields[3])
                _stmt_stack[-1].append(value_722)
                value_723 = _Cell(value_722)
                _stmt_stack[-1].append(value_723)
                value_724 = _Cell("images")
                _stmt_stack[-1].append(value_724)
                value_725 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_723, value_724)
                _stmt_stack[-1].append(value_725)
                local_t2p_l155_a896252f35_725 = value_725
                _roots.scopes[-1].append(local_t2p_l155_a896252f35_725)
            except (_Return, _Thrown) as _stmt_error:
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
                value_727 = _Cell("TAGC_FRAME_IMAGE_REFS")
                _stmt_stack[-1].append(value_727)
                value_728 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_727)
                _stmt_stack[-1].append(value_728)
                local_t2p_l156_cfe87aebb9_728 = value_728
                _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_728)
            except (_Return, _Thrown) as _stmt_error:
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
                value_730 = local_t2p_l155_a896252f35_725
                value_731 = value_730.tag
                value_732 = value_731 == 0
                if value_732:
                    try:
                        value_733 = local_t2p_l140_e536a2cffc_465
                        value_734 = value_733 + "],\"images\":[]"
                        local_t2p_l140_e536a2cffc_465 = value_734
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_735 = local_t2p_l156_cfe87aebb9_728
                        if value_735 is None:
                            raise PortableFault(1, None)
                        value_736 = value_735.get()
                        _stmt_stack[-1].append(value_736)
                        value_737 = (value_736._fields[0].get() if value_736._addressed & (1 << 0) else value_736._fields[0])
                        value_738 = value_737
                        if value_737:
                            value_739 = local_t2p_l156_cfe87aebb9_728
                            if value_739 is None:
                                raise PortableFault(1, None)
                            value_740 = value_739.get()
                            _stmt_stack[-1].append(value_740)
                            value_741 = (value_740._fields[1].get() if value_740._addressed & (1 << 1) else value_740._fields[1])
                            value_742 = value_741 == "1"
                            value_738 = value_742
                        if value_738:
                            _stmt_stack.append([])
                            try:
                                value_743 = local_t2p_l140_e536a2cffc_465
                                value_744 = local_t2p_l155_a896252f35_725
                                value_745 = _Cell(value_744)
                                _stmt_stack[-1].append(value_745)
                                value_746 = fn_t2p_rt_browser_presentation_ts_imageRefe_d71fb7c3a7(state, value_745)
                                value_747 = "],\"image_refs\":" + value_746
                                value_748 = value_743 + value_747
                                local_t2p_l140_e536a2cffc_465 = value_748
                            except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_749 = local_t2p_l155_a896252f35_725
                                    value_750 = _Cell(value_749)
                                    _stmt_stack[-1].append(value_750)
                                    value_751 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_751)
                                    value_752 = _Cell(value_751)
                                    _stmt_stack[-1].append(value_752)
                                    value_753 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_753)
                                    value_754 = _Cell(value_753)
                                    _stmt_stack[-1].append(value_754)
                                    value_755 = unit_be57b8cdc201.fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf(state, value_750, value_752, value_754)
                                    _stmt_stack[-1].append(value_755)
                                    local_t2p_l157_50fb04dc1b_755 = value_755
                                    _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_755)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_757 = local_t2p_l157_50fb04dc1b_755
                                    value_758 = value_757.tag
                                    value_759 = value_758 != 4
                                    if value_759:
                                        def value_760():
                                            nonlocal local_t2p_l113_2af19f2002_25, local_t2p_l114_c1b047f1d0_39, local_t2p_l115_7d3eede67d_52, local_t2p_l118_0f6ac37989_102, local_t2p_l119_ee62bc8e3f_127, local_t2p_l137_81d478ef98_439, local_t2p_l140_e536a2cffc_465
                                            with _roots.heap.statement_context:
                                                value_761 = _Cell("t2p: document image catalog did not serialize")
                                                _stmt_stack[-1].append(value_761)
                                                value_762 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_761)
                                                _stmt_stack[-1].append(value_762)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_760()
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
                                    value_763 = local_t2p_l140_e536a2cffc_465
                                    value_764 = local_t2p_l157_50fb04dc1b_755
                                    if value_764.tag != 4:
                                        raise PortableFault(1, None)
                                    value_765 = value_764._read(0)
                                    value_766 = "],\"images\":" + value_765
                                    value_767 = value_763 + value_766
                                    local_t2p_l140_e536a2cffc_465 = value_767
                                finally:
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_768 = local_t2p_l140_e536a2cffc_465
                value_769 = "T2_BROWSER_FRAME " + value_768
                value_770 = value_769 + ",\"interactive\":false,\"application_ready\":false}"
                value_771 = _roots.keep(value_770)
                sys.stdout.write(" ".join([value_771]) + "\n")
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_presentation_ts_checked_9_d8282f789c(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_checked_9_d8282f789c"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_enabled_9_ca62d18cd9(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_enabled_9_ca62d18cd9"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_windowWid_439d43821e(state) -> float:
    "Generated function: fn_t2p_rt_browser_presentation_ts_windowWid_439d43821e"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 600.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_windowHei_864d31928e(state) -> float:
    "Generated function: fn_t2p_rt_browser_presentation_ts_windowHei_864d31928e"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 700.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_presentation_ts_title_972_1ff69b51e0(state) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_title_972_1ff69b51e0"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = ""
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
