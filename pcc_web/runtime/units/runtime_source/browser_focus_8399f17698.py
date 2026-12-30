# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_focus_ts_FocusData_1183___a9d3ce8203(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363636663633373537333566373437335f7334363666363337353733343436313734363135663331333133383333"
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

class Type_t2p_rt_browser_focus_ts_JsBrowserFocus_1_3ac06fa3f0(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363636663633373537333566373437335f733461373334323732366637373733363537323436366636333735373335663331333533333330"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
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
    def _slot_editor_1553cc62ff(self):
        return self._cell(7)

    @property
    def _slot_actions_2b0dcdd400(self):
        return self._cell(8)

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(9)

class Type_t2p_rt_browser_focus_ts_EditorDetails_90_f02112c59e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363636663633373537333566373437335f73343536343639373436663732343436353734363136393663373335663339333033323338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_ranges_47da8304ae(self):
        return self._cell(0)

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(1)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(2)

    @property
    def _slot_composing_e2d4e951bf(self):
        return self._cell(3)

    @property
    def _slot_inputType_7a58b32447(self):
        return self._cell(4)

    @property
    def _slot_view_2bcb43cbc8(self):
        return self._cell(5)

    @property
    def _slot_detail_9c0211c51d(self):
        return self._cell(6)

class Type_t2p_rt_browser_focus_ts_ActionDetails_18_632275de63(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363636663633373537333566373437335f733431363337343639366636653434363537343631363936633733356633313338333133303338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_type_1303c06b0b(self):
        return self._cell(1)

    @property
    def _slot_detail_9c0211c51d(self):
        return self._cell(2)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(3)

    @property
    def _slot_which_77bc06c55d(self):
        return self._cell(4)

    @property
    def _slot_coordinates_29abdbc922(self):
        return self._cell(5)

    @property
    def _slot_modifiers_8527867bb5(self):
        return self._cell(6)

_linked_fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96 = False
def fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, local_t2p_l10654_f6599f6fcd_0, local_t2p_l10655_351a80585d_1) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96"
    global _linked_fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96 = True
    with state._heap.frame(state, (local_t2p_l10654_f6599f6fcd_0, local_t2p_l10655_351a80585d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_3 = local_t2p_l10655_351a80585d_1.get()
                        value_4 = value_3 >= 0.0
                        value_5 = value_4
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_5:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l10655_351a80585d_1.get()
                            value_7 = value_6 == 0.0
                            if value_7:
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
                            value_8 = local_t2p_l10654_f6599f6fcd_0.get()
                            _stmt_stack[-1].append(value_8)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            _stmt_stack[-1].append(value_9)
                            value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                            _stmt_stack[-1].append(value_10)
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                            _stmt_stack[-1].append(value_12)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l10655_351a80585d_1.get()
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_15, value_17)
                            _stmt_stack[-1].append(value_18)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                            local_t2p_l10655_351a80585d_1.value = value_20
                        except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d = False
def fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d(state, local_t2p_l10656_ee326a2007_0):
    "Generated function: fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d"
    global _linked_fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d = True
    with state._heap.frame(state, (local_t2p_l10656_ee326a2007_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l10656_ee326a2007_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_6)
                        _roots.operands[0].append(value_6)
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
                value_7 = local_t2p_l10656_ee326a2007_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = value_9 >= 0.0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l10656_ee326a2007_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l10656_ee326a2007_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_13, value_17)
                    value_11 = value_18
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l10656_ee326a2007_0.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                        _stmt_stack[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l10656_ee326a2007_0.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_24, value_28)
                        _stmt_stack[-1].append(value_29)
                        _roots.operands[0].append(value_29)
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
                value_30 = local_t2p_l10656_ee326a2007_0.get()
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
                local_t2p_l10657_cadc65f537_36 = value_36
                _roots.scopes[-1].append(local_t2p_l10657_cadc65f537_36)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l10657_cadc65f537_36
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(0.0)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("html")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_39, value_40, value_41)
                local_t2p_l10658_d335f0782e_42 = value_42
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l10656_ee326a2007_0.get()
                _stmt_stack[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                _stmt_stack[-1].append(value_46)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l10658_d335f0782e_42
                value_51 = value_50 < 0.0
                if value_51:
                    value_53 = -(1.0)
                    value_52 = value_53
                else:
                    value_54 = local_t2p_l10657_cadc65f537_36
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = local_t2p_l10658_d335f0782e_42
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = _Cell("body")
                    _stmt_stack[-1].append(value_58)
                    value_59 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_55, value_57, value_58)
                    value_52 = value_59
                value_60 = _Cell(value_52)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_49, value_60)
                _stmt_stack[-1].append(value_61)
                _roots.operands[0].append(value_61)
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

_linked_fn_t2p_rt_browser_focus_ts_data_2400____514f329896 = False
def fn_t2p_rt_browser_focus_ts_data_2400____514f329896(state, local_t2p_l10659_72e9b37ab4_0, local_t2p_l10660_b115a585bc_1):
    "Generated function: fn_t2p_rt_browser_focus_ts_data_2400____514f329896"
    global _linked_fn_t2p_rt_browser_focus_ts_data_2400____514f329896, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_focus_ts_data_2400____514f329896:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_focus_ts_data_2400____514f329896 = True
    with state._heap.frame(state, (local_t2p_l10659_72e9b37ab4_0, local_t2p_l10660_b115a585bc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10660_b115a585bc_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                if value_5:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l10659_72e9b37ab4_0.get()
                            _stmt_stack[-1].append(value_6)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            _stmt_stack[-1].append(value_7)
                            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                            _stmt_stack[-1].append(value_8)
                            value_9 = local_t2p_l10660_b115a585bc_1.get()
                            _stmt_stack[-1].append(value_9)
                            if value_9.tag != 7:
                                raise PortableFault(1, None)
                            value_10 = value_9._read(0)
                            _stmt_stack[-1].append(value_10)
                            value_11 = state.global_t2p_rt_browser_focus_ts_missing_1490____1c087482c2.get()
                            _stmt_stack[-1].append(value_11)
                            if not isinstance(value_8, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_8.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
                            value_12 = _roots.keep(value_8.entries.get(id(value_10)))
                            if value_12 is None:
                                value_13 = value_11
                            else:
                                value_13 = value_12[1]
                            value_14 = _roots.keep(value_13)
                            local_t2p_l10661_dfa2512101_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l10661_dfa2512101_14)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_16 = local_t2p_l10661_dfa2512101_14
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_20 != 0.0
                            if value_21:
                                try:
                                    value_22 = local_t2p_l10661_dfa2512101_14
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
            _stmt_stack.append([])
            try:
                value_27 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_27)
                _stmt_stack[-1].append(value_28)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _roots.keep(Type_t2p_rt_browser_focus_ts_FocusData_1183___a9d3ce8203(value_29, value_30))
                        local_t2p_l10662_10f2c566ef_31 = _roots.bind(_Cell(value_31))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l10662_10f2c566ef_31)
                    value_34 = value_33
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

_linked_fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918 = False
def fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, local_t2p_l10663_ca28015f18_0, local_t2p_l10664_4c526c98d4_1, local_t2p_l10665_eff174c04d_2, local_t2p_l10666_6ac3e4dc3d_3) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918"
    global _linked_fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918, unit_557cc4ea44b0, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918 = True
    with state._heap.frame(state, (local_t2p_l10663_ca28015f18_0, local_t2p_l10664_4c526c98d4_1, local_t2p_l10665_eff174c04d_2, local_t2p_l10666_6ac3e4dc3d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10663_ca28015f18_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("FocusEvent")
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10665_eff174c04d_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l10665_eff174c04d_2.get()
                value_13 = value_12 == "focusin"
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l10665_eff174c04d_2.get()
                    value_16 = value_15 == "focusout"
                    value_14 = value_16
                value_17 = _Cell(value_14)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_8, value_9, value_11, value_17, value_18, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l10667_b87a04788f_21 = value_21
                _roots.scopes[-1].append(local_t2p_l10667_b87a04788f_21)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = local_t2p_l10663_ca28015f18_0.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l10666_6ac3e4dc3d_3.get()
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l10663_ca28015f18_0.get()
                        _stmt_stack[-1].append(value_32)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                        _stmt_stack[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                        _stmt_stack[-1].append(value_36)
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _roots.keep(Type_t2p_rt_browser_focus_ts_FocusData_1183___a9d3ce8203(value_31, value_37))
                        local_t2p_l10668_6acc2133ad_38 = _roots.bind(_Cell(value_38))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l10668_6acc2133ad_38)
                    value_41 = value_40
                local_t2p_l10669_33dff0d179_41 = value_41
                _roots.scopes[-1].append(local_t2p_l10669_33dff0d179_41)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = local_t2p_l10669_33dff0d179_41
                        value_44 = _Cell(value_43)
                        value_45 = _Vector([value_44], 1)
                        local_t2p_l10670_ad843b73e6_45 = _roots.bind(_Cell(value_45))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l10670_ad843b73e6_45)
                    value_48 = value_47
                local_t2p_l10671_72b808990c_48 = value_48
                _roots.scopes[-1].append(local_t2p_l10671_72b808990c_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l10667_b87a04788f_21
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                _stmt_stack[-1].append(value_52)
                value_53 = _storage._read_tag_722c8d56560652(value_52, _roots.operands[-1])
                value_54 = value_53 == 7
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l10663_ca28015f18_0.get()
                        _stmt_stack[-1].append(value_55)
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = (value_56._fields[6].get() if value_56._addressed & (1 << 6) else value_56._fields[6])
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l10667_b87a04788f_21
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = (value_59._fields[3].get() if value_59._addressed & (1 << 3) else value_59._fields[3])
                        _stmt_stack[-1].append(value_60)
                        if value_60.tag != 7:
                            raise PortableFault(1, None)
                        value_61 = value_60._read(0)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l10671_72b808990c_48
                        if not isinstance(value_57, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_57.check(state._heap, value_61, 1, "t2p: invalid weak-table handle")
                        value_57.set_entry(value_61, value_62)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_63 = local_t2p_l10663_ca28015f18_0.get()
                _stmt_stack[-1].append(value_63)
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _stmt_stack[-1].append(value_64)
                value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l10663_ca28015f18_0.get()
                _stmt_stack[-1].append(value_67)
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _stmt_stack[-1].append(value_68)
                value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l10664_4c526c98d4_1.get()
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_72, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l10667_b87a04788f_21
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_66, value_76, value_78)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, local_t2p_l10672_87babeadeb_0, local_t2p_l10673_2b27fce0a8_1) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353, unit_978244ecfe9e, unit_bc6bfd611a40, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353 = True
    with state._heap.frame(state, (local_t2p_l10672_87babeadeb_0, local_t2p_l10673_2b27fce0a8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10672_87babeadeb_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: document focus owner is retired")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
                        _stmt_stack[-1].append(value_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        raise _Return(None)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l10673_2b27fce0a8_1.get()
                value_10 = -(1.0)
                value_11 = value_9 < value_10
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l10673_2b27fce0a8_1.get()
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
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("t2p: native focus selection requires an owned element index or no element")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_16)
                        _stmt_stack[-1].append(value_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        raise _Return(None)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l10673_2b27fce0a8_1.get()
                value_19 = value_18 >= 0.0
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l10672_87babeadeb_0.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l10673_2b27fce0a8_1.get()
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_22, value_24)
                    value_26 = not (value_25)
                    value_27 = value_26
                    if not value_26:
                        value_28 = local_t2p_l10672_87babeadeb_0.get()
                        _stmt_stack[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                        _stmt_stack[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                        _stmt_stack[-1].append(value_32)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l10673_2b27fce0a8_1.get()
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_35, value_37)
                        _stmt_stack[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                        value_41 = value_40 == ""
                        value_27 = value_41
                    value_20 = value_27
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_42 = _Cell("t2p: native focus selection must name a connected element")
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_42)
                        _stmt_stack[-1].append(value_43)
                    except (_Return, _Thrown) as _stmt_error:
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
                        raise _Return(None)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l10673_2b27fce0a8_1.get()
                value_45 = local_t2p_l10672_87babeadeb_0.get()
                _stmt_stack[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _stmt_stack[-1].append(value_46)
                value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                value_48 = value_44 == value_47
                if value_48:
                    _stmt_stack.append([])
                    try:
                        raise _Return(None)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l10672_87babeadeb_0.get()
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = (value_50._fields[4].get() if value_50._addressed & (1 << 4) else value_50._fields[4])
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_52 = _Cell("t2p: reentrant focus selection requires its native transition protocol")
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_52)
                        _stmt_stack[-1].append(value_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                        raise _Return(None)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_54 = None
                try:
                    value_56 = local_t2p_l10672_87babeadeb_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = None
                try:
                    try:
                        try:
                            value_61 = local_t2p_l10672_87babeadeb_0.get()
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                            local_t2p_l10674_b8d4d73ebb_63 = value_63
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_65 = None
                            try:
                                value_67 = local_t2p_l10672_87babeadeb_0.get()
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
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l10672_87babeadeb_0.get()
                            _stmt_stack[-1].append(value_71)
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = (value_72._fields[2].get() if value_72._addressed & (1 << 2) else value_72._fields[2])
                            value_74 = value_73
                            if value_73:
                                value_75 = local_t2p_l10674_b8d4d73ebb_63
                                value_76 = value_75 >= 0.0
                                value_74 = value_76
                            if value_74:
                                _stmt_stack.append([])
                                try:
                                    value_77 = local_t2p_l10672_87babeadeb_0.get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l10674_b8d4d73ebb_63
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("blur")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l10673_2b27fce0a8_1.get()
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_78, value_80, value_81, value_83)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_85 = local_t2p_l10672_87babeadeb_0.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l10674_b8d4d73ebb_63
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell("focusout")
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l10673_2b27fce0a8_1.get()
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_86, value_88, value_89, value_91)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_93 = local_t2p_l10673_2b27fce0a8_1.get()
                            value_94 = value_93 >= 0.0
                            value_95 = value_94
                            if value_94:
                                value_96 = local_t2p_l10672_87babeadeb_0.get()
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = local_t2p_l10673_2b27fce0a8_1.get()
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_97, value_99)
                                value_101 = not (value_100)
                                value_95 = value_101
                            if value_95:
                                _stmt_stack.append([])
                                try:
                                    raise _Return(None)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_102 = None
                            try:
                                value_104 = local_t2p_l10672_87babeadeb_0.get()
                                if value_104 is None:
                                    raise PortableFault(1, None)
                                value_105 = value_104.get()
                                value_103 = value_105
                            except PortableFault as value_106:
                                value_102 = value_106
                                value_103 = None
                            value_107 = local_t2p_l10673_2b27fce0a8_1.get()
                            if value_102 is not None:
                                raise value_102
                            value_103._cell(1).value = value_107
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_108 = local_t2p_l10673_2b27fce0a8_1.get()
                            value_109 = value_108 >= 0.0
                            if value_109:
                                _stmt_stack.append([])
                                try:
                                    value_110 = local_t2p_l10672_87babeadeb_0.get()
                                    _stmt_stack[-1].append(value_110)
                                    if value_110 is None:
                                        raise PortableFault(1, None)
                                    value_111 = value_110.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = (value_111._fields[0].get() if value_111._addressed & (1 << 0) else value_111._fields[0])
                                    _stmt_stack[-1].append(value_112)
                                    if value_112 is None:
                                        raise PortableFault(1, None)
                                    value_113 = value_112.get()
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = (value_113._fields[1].get() if value_113._addressed & (1 << 1) else value_113._fields[1])
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = local_t2p_l10673_2b27fce0a8_1.get()
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEnsu_cc9314c58d(state, value_115, value_117)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_119 = local_t2p_l10672_87babeadeb_0.get()
                            _stmt_stack[-1].append(value_119)
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119.get()
                            _stmt_stack[-1].append(value_120)
                            value_121 = (value_120._fields[2].get() if value_120._addressed & (1 << 2) else value_120._fields[2])
                            value_122 = value_121
                            if value_121:
                                value_123 = local_t2p_l10673_2b27fce0a8_1.get()
                                value_124 = value_123 >= 0.0
                                value_122 = value_124
                            if value_122:
                                _stmt_stack.append([])
                                try:
                                    value_125 = local_t2p_l10672_87babeadeb_0.get()
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = local_t2p_l10673_2b27fce0a8_1.get()
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell("focus")
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = local_t2p_l10674_b8d4d73ebb_63
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_126, value_128, value_129, value_131)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_133 = local_t2p_l10672_87babeadeb_0.get()
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = local_t2p_l10673_2b27fce0a8_1.get()
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell("focusin")
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = local_t2p_l10674_b8d4d73ebb_63
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_134, value_136, value_137, value_139)
                                except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_60:
                        raise
                except BaseException as value_60:
                    value_59 = value_60
                if not isinstance(value_59, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_59):
                            try:
                                value_141 = None
                                try:
                                    value_143 = local_t2p_l10672_87babeadeb_0.get()
                                    if value_143 is None:
                                        raise PortableFault(1, None)
                                    value_144 = value_143.get()
                                    value_142 = value_144
                                except PortableFault as value_145:
                                    value_141 = value_145
                                    value_142 = None
                                if value_141 is not None:
                                    raise value_141
                                value_142._cell(4).value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_60:
                        value_59 = value_60
                if value_59 is not None:
                    raise value_59
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6(state, local_t2p_l10675_a1181ece88_0, local_t2p_l10676_b28bedf111_1, local_t2p_l10677_6cd7a90458_2) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6 = True
    with state._heap.frame(state, (local_t2p_l10675_a1181ece88_0, local_t2p_l10676_b28bedf111_1, local_t2p_l10677_6cd7a90458_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10675_a1181ece88_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l10675_a1181ece88_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                    value_11 = value_10 >= 0.0
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: document focus host is already bound")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_12)
                        _stmt_stack[-1].append(value_13)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_14 = None
                try:
                    value_16 = local_t2p_l10675_a1181ece88_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l10675_a1181ece88_0.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l10676_b28bedf111_1.get()
                if value_19 is not None:
                    raise value_19
                value_20._cell(2).value = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = None
                try:
                    value_27 = local_t2p_l10675_a1181ece88_0.get()
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                value_30 = local_t2p_l10677_6cd7a90458_2.get()
                if value_25 is not None:
                    raise value_25
                value_26._cell(9).value = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515(state, local_t2p_l10678_33c2916a6f_0):
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515 = True
    with state._heap.frame(state, (local_t2p_l10678_33c2916a6f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l10678_33c2916a6f_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = -(1.0)
                        value_4 = _roots.keep(_WeakMap(state._heap))
                        value_5 = _roots.keep(_WeakMap(state._heap))
                        value_6 = _roots.keep(_WeakMap(state._heap))
                        def value_7():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_7()
                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _roots.keep(Type_t2p_rt_browser_focus_ts_JsBrowserFocus_1_3ac06fa3f0(value_2, value_3, False, False, False, True, value_6, value_5, value_4, value_8))
                        local_t2p_l10679_d114a26620_9 = _roots.bind(_Cell(value_9))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l10679_d114a26620_9)
                    value_12 = value_11
                local_t2p_l10680_b04fa71a65_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l10678_33c2916a6f_0.get()
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                local_t2p_l10681_d864143878_16 = _roots.bind(_Cell(value_16))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l10681_d864143878_16.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("Document")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_19, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("activeElement")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("get")
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l10680_b04fa71a65_12.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10681_d864143878_16.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        return value_31(value_33, value_35)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7), (state, capture0, capture1,))
                value_36 = _roots.keep(value_31(value_28, value_30))
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_23, value_24, value_25, value_26, value_37)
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
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l10681_d864143878_16.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("Document")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_40, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("hasFocus")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("value")
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l10680_b04fa71a65_12.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l10681_d864143878_16.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                def value_52(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture1.get()
                        value_56 = _Cell(value_55)
                        return value_52(value_54, value_56)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f), (state, capture0, capture1,))
                value_57 = _roots.keep(value_52(value_49, value_51))
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_44, value_45, value_46, value_47, value_58)
                _stmt_stack[-1].append(value_59)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_60 = _Cell("HTMLElement")
                        value_61 = _Cell("SVGElement")
                        value_62 = _Vector([value_60, value_61], 2)
                        local_t2p_l10682_4c7333bafc_62 = _roots.bind(_Cell(value_62))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = _roots.keep(local_t2p_l10682_4c7333bafc_62)
                    value_65 = value_64
                local_t2p_l10683_725e4c97dc_65 = value_65
                _roots.scopes[-1].append(local_t2p_l10683_725e4c97dc_65)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l10684_745426607a_66 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_68 = local_t2p_l10684_745426607a_66
                            value_69 = local_t2p_l10683_725e4c97dc_65
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69.get()
                            value_71 = len(value_70.cells)
                            value_72 = int(value_71) & ((1 << 64) - 1)
                            value_73 = float(value_72)
                            value_74 = value_68 < value_73
                            value_75 = value_74
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_75:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_76 = local_t2p_l10683_725e4c97dc_65
                                    if value_76 is None:
                                        raise PortableFault(1, None)
                                    value_77 = value_76.get()
                                    value_78 = local_t2p_l10684_745426607a_66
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
                                    local_t2p_l10685_0ea0e08e12_81 = value_81
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l10681_d864143878_16.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l10685_0ea0e08e12_81
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(True)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_84, value_86, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    local_t2p_l10686_57a2b9c1fc_88 = _roots.bind(_Cell(value_88))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l10687_ec0ba5828f_89 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_91 = local_t2p_l10687_ec0ba5828f_89
                                                value_92 = value_91 < 2.0
                                                value_93 = value_92
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_93:
                                                break
                                            try:
                                                def value_94():
                                                    nonlocal local_t2p_l10684_745426607a_66, local_t2p_l10685_0ea0e08e12_81, local_t2p_l10687_ec0ba5828f_89
                                                    with _roots.heap.statement_context:
                                                        value_95 = local_t2p_l10687_ec0ba5828f_89
                                                        value_96 = value_95 == 0.0
                                                        if value_96:
                                                            value_97 = "focus"
                                                        else:
                                                            value_97 = "blur"
                                                        local_t2p_l10688_c39fb5ddbe_97 = value_97
                                                    with _roots.heap.statement_context:
                                                        value_99 = local_t2p_l10686_57a2b9c1fc_88.get()
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = _storage._copy_722c8d56560652(value_99, False)
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = _Cell(value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = local_t2p_l10685_0ea0e08e12_81
                                                        value_103 = value_102 + ".prototype"
                                                        value_104 = _Cell(value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = local_t2p_l10688_c39fb5ddbe_97
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell("value")
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = local_t2p_l10680_b04fa71a65_12.get()
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = _Cell(value_108)
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = local_t2p_l10681_d864143878_16.get()
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = local_t2p_l10685_0ea0e08e12_81
                                                        value_113 = _Cell(value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = local_t2p_l10688_c39fb5ddbe_97
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        def value_116(capture0, capture1, capture2, capture3):
                                                            def invoke(argument4, argument5):
                                                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                                            def clone():
                                                                value_117 = capture0.get()
                                                                value_118 = _Cell(value_117)
                                                                value_119 = capture1.get()
                                                                value_120 = _Cell(value_119)
                                                                value_121 = capture2.get()
                                                                value_122 = _Cell(value_121)
                                                                value_123 = capture3.get()
                                                                value_124 = _Cell(value_123)
                                                                return value_116(value_118, value_120, value_122, value_124)
                                                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9), (state, capture0, capture1, capture2, capture3,))
                                                        value_125 = _roots.keep(value_116(value_109, value_111, value_113, value_115))
                                                        value_126 = _Cell(value_125)
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_101, value_104, value_106, value_107, value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                value_94()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_128():
                                                    nonlocal local_t2p_l10684_745426607a_66, local_t2p_l10685_0ea0e08e12_81, local_t2p_l10687_ec0ba5828f_89
                                                    try:
                                                        value_129 = local_t2p_l10687_ec0ba5828f_89
                                                        value_130 = value_129 + 1.0
                                                        local_t2p_l10687_ec0ba5828f_89 = value_130
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_128()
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
                                value_131 = local_t2p_l10684_745426607a_66
                                value_132 = value_131 + 1.0
                                local_t2p_l10684_745426607a_66 = value_132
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
                value_133 = local_t2p_l10681_d864143878_16.get()
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("FocusEvent")
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(True)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_134, value_135, value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("FocusEvent.prototype")
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell("relatedTarget")
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("get")
                _stmt_stack[-1].append(value_141)
                value_142 = local_t2p_l10680_b04fa71a65_12.get()
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                def value_144(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_73_e92ae8a77f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_145 = capture0.get()
                        value_146 = _Cell(value_145)
                        return value_144(value_146)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_73_e92ae8a77f, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_73_e92ae8a77f), (state, capture0,))
                value_147 = _roots.keep(value_144(value_143))
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_138, value_139, value_140, value_141, value_148)
                _stmt_stack[-1].append(value_149)
            except (_Return, _Thrown) as _stmt_error:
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
                value_150 = None
                try:
                    value_152 = local_t2p_l10681_d864143878_16.get()
                    _stmt_stack[-1].append(value_152)
                    if value_152 is None:
                        raise PortableFault(1, None)
                    value_153 = value_152.get()
                    _stmt_stack[-1].append(value_153)
                    value_151 = value_153
                except PortableFault as value_154:
                    value_150 = value_154
                    value_151 = None
                value_155 = local_t2p_l10680_b04fa71a65_12.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                def value_157(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_3a46a1ec64(state, capture0, _Cell(argument1))
                    def clone():
                        value_158 = capture0.get()
                        value_159 = _Cell(value_158)
                        return value_157(value_159)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_3a46a1ec64, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_3a46a1ec64), (state, capture0,))
                value_160 = _roots.keep(value_157(value_156))
                if value_150 is not None:
                    raise value_150
                value_151._cell(7).value = value_160
            except (_Return, _Thrown) as _stmt_error:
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
                value_161 = local_t2p_l10678_33c2916a6f_0.get()
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = local_t2p_l10680_b04fa71a65_12.get()
                _stmt_stack[-1].append(value_163)
                if value_163 is None:
                    raise PortableFault(1, None)
                value_164 = value_163.get()
                _stmt_stack[-1].append(value_164)
                value_165 = (value_164._fields[7].get() if value_164._addressed & (1 << 7) else value_164._fields[7])
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc(state, value_162, value_166)
                _stmt_stack[-1].append(value_167)
                local_t2p_l10689_699abf3e99_167 = value_167
                _roots.scopes[-1].append(local_t2p_l10689_699abf3e99_167)
            except (_Return, _Thrown) as _stmt_error:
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
                value_169 = local_t2p_l10680_b04fa71a65_12.get()
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020(state, value_170)
            except (_Return, _Thrown) as _stmt_error:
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
                value_172 = local_t2p_l10681_d864143878_16.get()
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell("UIEvent")
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(True)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_173, value_174, value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("UIEvent.prototype")
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("view")
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("get")
                _stmt_stack[-1].append(value_180)
                value_181 = local_t2p_l10680_b04fa71a65_12.get()
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = local_t2p_l10689_699abf3e99_167
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                def value_185(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_56aaaeafc1(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_186 = capture0.get()
                        value_187 = _Cell(value_186)
                        value_188 = capture1.get()
                        value_189 = value_188.clone() if value_188 is not None else None
                        value_190 = _Cell(value_189)
                        return value_185(value_187, value_190)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_56aaaeafc1, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_56aaaeafc1), (state, capture0, capture1,))
                value_191 = _roots.keep(value_185(value_182, value_184))
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_177, value_178, value_179, value_180, value_192)
                _stmt_stack[-1].append(value_193)
            except (_Return, _Thrown) as _stmt_error:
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
                value_194 = local_t2p_l10681_d864143878_16.get()
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell("UIEvent")
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(True)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_195, value_196, value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell("UIEvent.prototype")
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell("detail")
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell("get")
                _stmt_stack[-1].append(value_202)
                value_203 = local_t2p_l10680_b04fa71a65_12.get()
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = local_t2p_l10689_699abf3e99_167
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                def value_207(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_208 = capture0.get()
                        value_209 = _Cell(value_208)
                        value_210 = capture1.get()
                        value_211 = value_210.clone() if value_210 is not None else None
                        value_212 = _Cell(value_211)
                        return value_207(value_209, value_212)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d), (state, capture0, capture1,))
                value_213 = _roots.keep(value_207(value_204, value_206))
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_199, value_200, value_201, value_202, value_214)
                _stmt_stack[-1].append(value_215)
            except (_Return, _Thrown) as _stmt_error:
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
                value_216 = local_t2p_l10681_d864143878_16.get()
                if value_216 is None:
                    raise PortableFault(1, None)
                value_217 = value_216.get()
                value_218 = (value_217._fields[0].get() if value_217._addressed & (1 << 0) else value_217._fields[0])
                if value_218 is None:
                    raise PortableFault(1, None)
                value_219 = value_218.get()
                value_220 = (value_219._fields[7].get() if value_219._addressed & (1 << 7) else value_219._fields[7])
                local_t2p_l10690_4fa2f5a02d_220 = value_220
                _roots.scopes[-1].append(local_t2p_l10690_4fa2f5a02d_220)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_222 = None
                try:
                    value_224 = local_t2p_l10681_d864143878_16.get()
                    _stmt_stack[-1].append(value_224)
                    if value_224 is None:
                        raise PortableFault(1, None)
                    value_225 = value_224.get()
                    _stmt_stack[-1].append(value_225)
                    value_226 = (value_225._fields[0].get() if value_225._addressed & (1 << 0) else value_225._fields[0])
                    _stmt_stack[-1].append(value_226)
                    if value_226 is None:
                        raise PortableFault(1, None)
                    value_227 = value_226.get()
                    _stmt_stack[-1].append(value_227)
                    value_223 = value_227
                except PortableFault as value_228:
                    value_222 = value_228
                    value_223 = None
                value_229 = local_t2p_l10680_b04fa71a65_12.get()
                _stmt_stack[-1].append(value_229)
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = local_t2p_l10681_d864143878_16.get()
                _stmt_stack[-1].append(value_231)
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = local_t2p_l10690_4fa2f5a02d_220
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                def value_235(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_236 = capture0.get()
                        value_237 = _Cell(value_236)
                        value_238 = capture1.get()
                        value_239 = _Cell(value_238)
                        value_240 = capture2.get()
                        value_241 = value_240.clone() if value_240 is not None else None
                        value_242 = _Cell(value_241)
                        return value_235(value_237, value_239, value_242)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d), (state, capture0, capture1, capture2,))
                value_243 = _roots.keep(value_235(value_230, value_232, value_234))
                if value_222 is not None:
                    raise value_222
                value_223._cell(7).value = value_243
            except (_Return, _Thrown) as _stmt_error:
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
                value_244 = local_t2p_l10681_d864143878_16.get()
                if value_244 is None:
                    raise PortableFault(1, None)
                value_245 = value_244.get()
                value_246 = (value_245._fields[0].get() if value_245._addressed & (1 << 0) else value_245._fields[0])
                if value_246 is None:
                    raise PortableFault(1, None)
                value_247 = value_246.get()
                value_248 = (value_247._fields[6].get() if value_247._addressed & (1 << 6) else value_247._fields[6])
                local_t2p_l10691_ab25558f48_248 = value_248
                _roots.scopes[-1].append(local_t2p_l10691_ab25558f48_248)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_250 = None
                try:
                    value_252 = local_t2p_l10681_d864143878_16.get()
                    _stmt_stack[-1].append(value_252)
                    if value_252 is None:
                        raise PortableFault(1, None)
                    value_253 = value_252.get()
                    _stmt_stack[-1].append(value_253)
                    value_254 = (value_253._fields[0].get() if value_253._addressed & (1 << 0) else value_253._fields[0])
                    _stmt_stack[-1].append(value_254)
                    if value_254 is None:
                        raise PortableFault(1, None)
                    value_255 = value_254.get()
                    _stmt_stack[-1].append(value_255)
                    value_251 = value_255
                except PortableFault as value_256:
                    value_250 = value_256
                    value_251 = None
                value_257 = local_t2p_l10680_b04fa71a65_12.get()
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = local_t2p_l10681_d864143878_16.get()
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = local_t2p_l10691_ab25558f48_248
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                def value_263(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_264 = capture0.get()
                        value_265 = _Cell(value_264)
                        value_266 = capture1.get()
                        value_267 = _Cell(value_266)
                        value_268 = capture2.get()
                        value_269 = value_268.clone() if value_268 is not None else None
                        value_270 = _Cell(value_269)
                        return value_263(value_265, value_267, value_270)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b), (state, capture0, capture1, capture2,))
                value_271 = _roots.keep(value_263(value_258, value_260, value_262))
                if value_250 is not None:
                    raise value_250
                value_251._cell(6).value = value_271
            except (_Return, _Thrown) as _stmt_error:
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
                value_272 = local_t2p_l10680_b04fa71a65_12.get()
                _roots.operands[0].append(value_272)
                return value_272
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

def fn_t2p_rt_browser_focus_ts_jsBrowserFocusRe_cf01e48816(state, local_t2p_l10692_d4c21376f5_0) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocusRe_cf01e48816"
    with state._heap.frame(state, (local_t2p_l10692_d4c21376f5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l10692_d4c21376f5_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l10692_d4c21376f5_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l10692_d4c21376f5_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = _roots.keep(_WeakMap(state._heap))
                if value_13 is not None:
                    raise value_13
                value_14._cell(6).value = value_18
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = None
                try:
                    value_21 = local_t2p_l10692_d4c21376f5_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = _roots.keep(_WeakMap(state._heap))
                if value_19 is not None:
                    raise value_19
                value_20._cell(7).value = value_24
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = None
                try:
                    value_27 = local_t2p_l10692_d4c21376f5_0.get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                value_30 = _roots.keep(_WeakMap(state._heap))
                if value_25 is not None:
                    raise value_25
                value_26._cell(8).value = value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a = False
def fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, local_t2p_l10693_b7139744e9_0, local_t2p_l10694_64affb863a_1):
    "Generated function: fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a"
    global _linked_fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a = True
    with state._heap.frame(state, (local_t2p_l10693_b7139744e9_0, local_t2p_l10694_64affb863a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10693_b7139744e9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                if value_5:
                    value_7 = local_t2p_l10693_b7139744e9_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._copy_722c8d56560652(value_7, False)
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = local_t2p_l10694_64affb863a_1.get()
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, value_11)
                    _stmt_stack[-1].append(value_12)
                    value_6 = value_12
                else:
                    value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_13)
                    value_6 = value_13
                _roots.operands[0].append(value_6)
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

def fn_t2p_rt_browser_focus_ts_inputOperation_9_a4e804bdc7(state, local_t2p_l10695_7d82067fed_0) -> str:
    "Generated function: fn_t2p_rt_browser_focus_ts_inputOperation_9_a4e804bdc7"
    with state._heap.frame(state, (local_t2p_l10695_7d82067fed_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = [_Cell(item) for item in ("insertText", "insertLineBreak", "insertParagraph", "insertOrderedList", "insertUnorderedList", "insertHorizontalRule", "insertFromPaste", "insertFromDrop", "insertFromYank", "insertReplacementText", "insertCompositionText", "insertLink", "deleteWordBackward", "deleteWordForward", "deleteSoftLineBackward", "deleteSoftLineForward", "deleteHardLineBackward", "deleteHardLineForward", "deleteContentBackward", "deleteContentForward", "deleteByCut", "deleteByDrag", "historyUndo", "historyRedo", "formatBold", "formatItalic", "formatUnderline", "formatStrikeThrough", "formatSuperscript", "formatSubscript", "formatJustifyCenter", "formatJustifyFull", "formatJustifyRight", "formatJustifyLeft", "formatIndent", "formatOutdent", "formatRemove", "formatSetBlockTextDirection",)]
                        value_3 = _Vector(value_2, 38)
                        local_t2p_l10696_8a4ea89fb0_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l10696_8a4ea89fb0_3)
                    value_6 = value_5
                local_t2p_l10697_c492f8c835_6 = value_6
                _roots.scopes[-1].append(local_t2p_l10697_c492f8c835_6)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l10698_94800eb19a_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l10698_94800eb19a_7
                            value_10 = local_t2p_l10697_c492f8c835_6
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l10695_7d82067fed_0.get()
                                value_18 = local_t2p_l10697_c492f8c835_6
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l10698_94800eb19a_7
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
                                value_23 = value_19.cells[value_22].get()
                                value_24 = value_17 == value_23
                                if value_24:
                                    try:
                                        value_25 = local_t2p_l10695_7d82067fed_0.get()
                                        return value_25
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
                                value_26 = local_t2p_l10698_94800eb19a_7
                                value_27 = value_26 + 1.0
                                local_t2p_l10698_94800eb19a_7 = value_27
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

_linked_fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc = False
def fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc(state, local_t2p_l10699_1c48fd631c_0, local_t2p_l10700_81d6a7465f_1):
    "Generated function: fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc"
    global _linked_fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc = True
    with state._heap.frame(state, (local_t2p_l10699_1c48fd631c_0, local_t2p_l10700_81d6a7465f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l10699_1c48fd631c_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                local_t2p_l10701_06954157d2_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l10700_81d6a7465f_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                def value_9(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_46dc547183(state, capture0, _Cell(argument1))
                    def clone():
                        value_10 = capture0.get()
                        value_11 = _Cell(value_10)
                        return value_9(value_11)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_46dc547183, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_46dc547183), (state, capture0,))
                value_12 = _roots.keep(value_9(value_8))
                local_t2p_l10702_02c9ba91ae_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_14 = _Cell("InputEvent")
                        value_15 = _Cell("CompositionEvent")
                        value_16 = _Vector([value_14, value_15], 2)
                        local_t2p_l10703_c336940f6f_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l10703_c336940f6f_16)
                    value_19 = value_18
                local_t2p_l10704_7a708b69ef_19 = value_19
                _roots.scopes[-1].append(local_t2p_l10704_7a708b69ef_19)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l10705_422ae8797a_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_22 = local_t2p_l10705_422ae8797a_20
                            value_23 = local_t2p_l10704_7a708b69ef_19
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = len(value_24.cells)
                            value_26 = int(value_25) & ((1 << 64) - 1)
                            value_27 = float(value_26)
                            value_28 = value_22 < value_27
                            value_29 = value_28
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_29:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = local_t2p_l10704_7a708b69ef_19
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    value_32 = local_t2p_l10705_422ae8797a_20
                                    value_33 = value_32
                                    if math.isnan(value_33):
                                        value_33 = 0
                                    elif math.isinf(value_33):
                                        value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                    else:
                                        value_33 = int(value_33)
                                    value_34 = int(value_33) & ((1 << 64) - 1)
                                    if value_34 < 0 or value_34 >= len(value_31.cells):
                                        raise PortableFault(1, None)
                                    value_35 = value_31.cells[value_34].get()
                                    local_t2p_l10706_ff96dc537e_35 = value_35
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_37 = local_t2p_l10706_ff96dc537e_35
                                    value_38 = value_37 == "InputEvent"
                                    local_t2p_l10707_64bb35ceb6_38 = value_38
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l10701_06954157d2_5.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l10706_ff96dc537e_35
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(False)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_41, value_43, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    local_t2p_l10708_d2674b2797_45 = _roots.bind(_Cell(value_45))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_47 = local_t2p_l10701_06954157d2_5.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l10706_ff96dc537e_35
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(True)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_48, value_50, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    local_t2p_l10709_1ad14ae9ed_52 = _roots.bind(_Cell(value_52))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_54 = local_t2p_l10706_ff96dc537e_35
                                    value_55 = "Failed to construct '" + value_54
                                    value_56 = value_55 + "': "
                                    local_t2p_l10710_2e621346cb_56 = value_56
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_58 = local_t2p_l10708_d2674b2797_45.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _storage._read_tag_722c8d56560652(value_58, _roots.operands[-1])
                                    value_60 = value_59 == 7
                                    if value_60:
                                        def value_61():
                                            nonlocal local_t2p_l10705_422ae8797a_20, local_t2p_l10706_ff96dc537e_35, local_t2p_l10707_64bb35ceb6_38, local_t2p_l10710_2e621346cb_56
                                            with _roots.heap.statement_context:
                                                value_62 = None
                                                try:
                                                    value_64 = local_t2p_l10708_d2674b2797_45.get()
                                                    _stmt_stack[-1].append(value_64)
                                                    if value_64.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_65 = value_64._read(0)
                                                    _stmt_stack[-1].append(value_65)
                                                    if value_65 is None:
                                                        raise PortableFault(1, None)
                                                    value_66 = value_65.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    value_63 = value_66
                                                except PortableFault as value_67:
                                                    value_62 = value_67
                                                    value_63 = None
                                                value_68 = local_t2p_l10706_ff96dc537e_35
                                                value_69 = value_68
                                                value_70 = local_t2p_l10710_2e621346cb_56
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                def value_72(capture0):
                                                    def invoke(argument1, argument2):
                                                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6(state, capture0, _Cell(argument1), _Cell(argument2))
                                                    def clone():
                                                        value_73 = capture0.get()
                                                        value_74 = _Cell(value_73)
                                                        return value_72(value_74)
                                                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6), (state, capture0,))
                                                value_75 = _roots.keep(value_72(value_71))
                                                value_76 = value_75
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = local_t2p_l10699_1c48fd631c_0.get()
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = _Cell(value_77)
                                                _stmt_stack[-1].append(value_78)
                                                value_79 = local_t2p_l10700_81d6a7465f_1.get()
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = _Cell(value_79)
                                                _stmt_stack[-1].append(value_80)
                                                value_81 = local_t2p_l10701_06954157d2_5.get()
                                                _stmt_stack[-1].append(value_81)
                                                value_82 = _Cell(value_81)
                                                _stmt_stack[-1].append(value_82)
                                                value_83 = local_t2p_l10706_ff96dc537e_35
                                                value_84 = _Cell(value_83)
                                                _stmt_stack[-1].append(value_84)
                                                value_85 = local_t2p_l10707_64bb35ceb6_38
                                                value_86 = _Cell(value_85)
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = local_t2p_l10710_2e621346cb_56
                                                value_88 = _Cell(value_87)
                                                _stmt_stack[-1].append(value_88)
                                                def value_89(capture0, capture1, capture2, capture3, capture4, capture5):
                                                    def invoke(argument6, argument7):
                                                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                                                    def clone():
                                                        value_90 = capture0.get()
                                                        value_91 = _Cell(value_90)
                                                        value_92 = capture1.get()
                                                        value_93 = _Cell(value_92)
                                                        value_94 = capture2.get()
                                                        value_95 = _Cell(value_94)
                                                        value_96 = capture3.get()
                                                        value_97 = _Cell(value_96)
                                                        value_98 = capture4.get()
                                                        value_99 = _Cell(value_98)
                                                        value_100 = capture5.get()
                                                        value_101 = _Cell(value_100)
                                                        return value_89(value_91, value_93, value_95, value_97, value_99, value_101)
                                                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                                value_102 = _roots.keep(value_89(value_78, value_80, value_82, value_84, value_86, value_88))
                                                value_103 = value_102
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = local_t2p_l10706_ff96dc537e_35
                                                value_105 = _Cell(value_104)
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, value_105)
                                                _stmt_stack[-1].append(value_106)
                                                if value_106 is None:
                                                    raise PortableFault(1, None)
                                                value_107 = value_106.get()
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = (value_107._fields[2].get() if value_107._addressed & (1 << 2) else value_107._fields[2])
                                                value_109 = value_108
                                                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_69, value_76, value_103, value_109,))
                                                _stmt_stack[-1].append(value_110)
                                                if value_62 is not None:
                                                    raise value_62
                                                value_63._cell(6).value = _storage._store_bd2038ed2e069f(value_63._cell(6).value, value_110)
                                        value_61()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l10707_64bb35ceb6_38
                                    if value_111:
                                        def value_113():
                                            nonlocal local_t2p_l10705_422ae8797a_20, local_t2p_l10706_ff96dc537e_35, local_t2p_l10707_64bb35ceb6_38, local_t2p_l10710_2e621346cb_56
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_114 = [_Cell(item) for item in ("data", "isComposing", "inputType", "dataTransfer", "getTargetRanges",)]
                                                    value_115 = _Vector(value_114, 5)
                                                    local_t2p_l10711_4a1df73622_115 = _roots.bind(_Cell(value_115))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_117 = _roots.keep(local_t2p_l10711_4a1df73622_115)
                                                value_118 = value_117
                                            return value_118
                                        value_119 = _roots.keep(value_113())
                                        value_112 = value_119
                                    else:
                                        def value_120():
                                            nonlocal local_t2p_l10705_422ae8797a_20, local_t2p_l10706_ff96dc537e_35, local_t2p_l10707_64bb35ceb6_38, local_t2p_l10710_2e621346cb_56
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_121 = _Cell("data")
                                                    value_122 = _Vector([value_121], 1)
                                                    local_t2p_l10712_bd4b707af9_122 = _roots.bind(_Cell(value_122))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_124 = _roots.keep(local_t2p_l10712_bd4b707af9_122)
                                                value_125 = value_124
                                            return value_125
                                        value_126 = _roots.keep(value_120())
                                        value_112 = value_126
                                    local_t2p_l10713_a229e5a3e5_126 = _roots.bind(_Cell(value_112))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l10714_dc7ce0c5f8_127 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_129 = local_t2p_l10714_dc7ce0c5f8_127
                                                value_130 = local_t2p_l10713_a229e5a3e5_126.get()
                                                if value_130 is None:
                                                    raise PortableFault(1, None)
                                                value_131 = value_130.get()
                                                value_132 = len(value_131.cells)
                                                value_133 = int(value_132) & ((1 << 64) - 1)
                                                value_134 = float(value_133)
                                                value_135 = value_129 < value_134
                                                value_136 = value_135
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_136:
                                                break
                                            try:
                                                def value_137():
                                                    nonlocal local_t2p_l10705_422ae8797a_20, local_t2p_l10706_ff96dc537e_35, local_t2p_l10707_64bb35ceb6_38, local_t2p_l10710_2e621346cb_56, local_t2p_l10714_dc7ce0c5f8_127
                                                    try:
                                                        value_138 = local_t2p_l10713_a229e5a3e5_126.get()
                                                        if value_138 is None:
                                                            raise PortableFault(1, None)
                                                        value_139 = value_138.get()
                                                        value_140 = local_t2p_l10714_dc7ce0c5f8_127
                                                        value_141 = value_140
                                                        if math.isnan(value_141):
                                                            value_141 = 0
                                                        elif math.isinf(value_141):
                                                            value_141 = ((1 << 64) - 1) if value_141 > 0 else 0
                                                        else:
                                                            value_141 = int(value_141)
                                                        value_142 = int(value_141) & ((1 << 64) - 1)
                                                        if value_142 < 0 or value_142 >= len(value_139.cells):
                                                            raise PortableFault(1, None)
                                                        value_143 = value_139.cells[value_142].get()
                                                        local_t2p_l10715_aff6786bba_143 = value_143
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_145 = local_t2p_l10709_1ad14ae9ed_52.get()
                                                        _stmt_stack[-1].append(value_145)
                                                        value_146 = _storage._copy_722c8d56560652(value_145, False)
                                                        _stmt_stack[-1].append(value_146)
                                                        value_147 = _Cell(value_146)
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = local_t2p_l10706_ff96dc537e_35
                                                        value_149 = value_148 + ".prototype"
                                                        value_150 = _Cell(value_149)
                                                        _stmt_stack[-1].append(value_150)
                                                        value_151 = local_t2p_l10715_aff6786bba_143
                                                        value_152 = _Cell(value_151)
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = local_t2p_l10715_aff6786bba_143
                                                        value_154 = value_153 == "getTargetRanges"
                                                        if value_154:
                                                            value_155 = "value"
                                                        else:
                                                            value_155 = "get"
                                                        value_156 = _Cell(value_155)
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = local_t2p_l10701_06954157d2_5.get()
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = _Cell(value_157)
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = local_t2p_l10702_02c9ba91ae_12.get()
                                                        _stmt_stack[-1].append(value_159)
                                                        value_160 = _Cell(value_159)
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = local_t2p_l10706_ff96dc537e_35
                                                        value_162 = _Cell(value_161)
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = local_t2p_l10715_aff6786bba_143
                                                        value_164 = _Cell(value_163)
                                                        _stmt_stack[-1].append(value_164)
                                                        def value_165(capture0, capture1, capture2, capture3):
                                                            def invoke(argument4, argument5):
                                                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                                            def clone():
                                                                value_166 = capture0.get()
                                                                value_167 = _Cell(value_166)
                                                                value_168 = capture1.get()
                                                                value_169 = value_168.clone() if value_168 is not None else None
                                                                value_170 = _Cell(value_169)
                                                                value_171 = capture2.get()
                                                                value_172 = _Cell(value_171)
                                                                value_173 = capture3.get()
                                                                value_174 = _Cell(value_173)
                                                                return value_165(value_167, value_170, value_172, value_174)
                                                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf), (state, capture0, capture1, capture2, capture3,))
                                                        value_175 = _roots.keep(value_165(value_158, value_160, value_162, value_164))
                                                        value_176 = _Cell(value_175)
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_147, value_150, value_152, value_156, value_176)
                                                        _stmt_stack[-1].append(value_177)
                                                value_137()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_178():
                                                    nonlocal local_t2p_l10705_422ae8797a_20, local_t2p_l10706_ff96dc537e_35, local_t2p_l10707_64bb35ceb6_38, local_t2p_l10710_2e621346cb_56, local_t2p_l10714_dc7ce0c5f8_127
                                                    try:
                                                        value_179 = local_t2p_l10714_dc7ce0c5f8_127
                                                        value_180 = value_179 + 1.0
                                                        local_t2p_l10714_dc7ce0c5f8_127 = value_180
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_178()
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
                                value_181 = local_t2p_l10705_422ae8797a_20
                                value_182 = value_181 + 1.0
                                local_t2p_l10705_422ae8797a_20 = value_182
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
                value_183 = local_t2p_l10702_02c9ba91ae_12.get()
                _roots.operands[0].append(value_183)
                return value_183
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

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764(state, local_t2p_l10716_06e52161aa_0) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764 = True
    with state._heap.frame(state, (local_t2p_l10716_06e52161aa_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l10716_06e52161aa_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                local_t2p_l10717_c2aa2715da_6 = value_6
                _roots.scopes[-1].append(local_t2p_l10717_c2aa2715da_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10717_c2aa2715da_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("Document")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l10718_327fb672df_12 = value_12
                _roots.scopes[-1].append(local_t2p_l10718_327fb672df_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l10716_06e52161aa_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                value_17 = not (value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l10716_06e52161aa_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(False)
                        _stmt_stack[-1].append(value_20)
                        def value_21():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_812cac8f5d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_21()
                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_812cac8f5d, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_812cac8f5d), (state, ))
                        value_22 = _roots.keep(value_21())
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6(state, value_19, value_20, value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l10718_327fb672df_12
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("visibilityState")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("get")
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10716_06e52161aa_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10717_c2aa2715da_6
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _Cell(value_38)
                        return value_35(value_37, value_39)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978), (state, capture0, capture1,))
                value_40 = _roots.keep(value_35(value_32, value_34))
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_27, value_28, value_29, value_30, value_41)
                _stmt_stack[-1].append(value_42)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l10718_327fb672df_12
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("hidden")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("get")
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10716_06e52161aa_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10717_c2aa2715da_6
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                def value_53(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_54 = capture0.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture1.get()
                        value_57 = _Cell(value_56)
                        return value_53(value_55, value_57)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3), (state, capture0, capture1,))
                value_58 = _roots.keep(value_53(value_50, value_52))
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_45, value_46, value_47, value_48, value_59)
                _stmt_stack[-1].append(value_60)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_focus_ts_jsBrowserEnableI_c82045e00a(state, local_t2p_l10719_efc64fdde8_0) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserEnableI_c82045e00a"
    with state._heap.frame(state, (local_t2p_l10719_efc64fdde8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l10719_efc64fdde8_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                local_t2p_l10720_ff874afdc9_6 = value_6
                _roots.scopes[-1].append(local_t2p_l10720_ff874afdc9_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10719_efc64fdde8_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10719_efc64fdde8_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l10720_ff874afdc9_6
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        return value_15(value_17, value_19)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b), (state, capture0, capture1,))
                value_20 = _roots.keep(value_15(value_12, value_14))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6(state, value_9, value_10, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13(state, local_t2p_l10721_9577d5270c_0, local_t2p_l10722_879122d4cf_1) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13 = True
    with state._heap.frame(state, (local_t2p_l10721_9577d5270c_0, local_t2p_l10722_879122d4cf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10721_9577d5270c_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = not (value_5)
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l10721_9577d5270c_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
                    value_11 = not (value_10)
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: window event without document focus owner")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_12)
                        _stmt_stack[-1].append(value_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l10721_9577d5270c_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                value_17 = local_t2p_l10722_879122d4cf_1.get()
                value_18 = value_16 == value_17
                if value_18:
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
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l10721_9577d5270c_0.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l10722_879122d4cf_1.get()
                if value_19 is not None:
                    raise value_19
                value_20._cell(2).value = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l10721_9577d5270c_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("FocusEvent")
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l10722_879122d4cf_1.get()
                if value_30:
                    value_31 = "focus"
                else:
                    value_31 = "blur"
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(True)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_28, value_29, value_32, value_33, value_34, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l10723_70d2d57cef_37 = value_37
                _roots.scopes[-1].append(local_t2p_l10723_70d2d57cef_37)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l10721_9577d5270c_0.get()
                        _stmt_stack[-1].append(value_40)
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                        _stmt_stack[-1].append(value_42)
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                        _stmt_stack[-1].append(value_44)
                        value_45 = _storage._copy_722c8d56560652(value_44, False)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _roots.keep(Type_t2p_rt_browser_focus_ts_FocusData_1183___a9d3ce8203(value_39, value_45))
                        local_t2p_l10724_60116007fc_46 = _roots.bind(_Cell(value_46))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l10724_60116007fc_46)
                    value_49 = value_48
                local_t2p_l10725_3fd5c9d6d2_49 = value_49
                _roots.scopes[-1].append(local_t2p_l10725_3fd5c9d6d2_49)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_51 = local_t2p_l10725_3fd5c9d6d2_49
                        value_52 = _Cell(value_51)
                        value_53 = _Vector([value_52], 1)
                        local_t2p_l10726_5c55bd2538_53 = _roots.bind(_Cell(value_53))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l10726_5c55bd2538_53)
                    value_56 = value_55
                local_t2p_l10727_a6539b7fa3_56 = value_56
                _roots.scopes[-1].append(local_t2p_l10727_a6539b7fa3_56)
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l10723_70d2d57cef_37
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _stmt_stack[-1].append(value_59)
                value_60 = (value_59._fields[3].get() if value_59._addressed & (1 << 3) else value_59._fields[3])
                _stmt_stack[-1].append(value_60)
                value_61 = _storage._read_tag_722c8d56560652(value_60, _roots.operands[-1])
                value_62 = value_61 == 7
                if value_62:
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l10721_9577d5270c_0.get()
                        _stmt_stack[-1].append(value_63)
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = (value_64._fields[6].get() if value_64._addressed & (1 << 6) else value_64._fields[6])
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l10723_70d2d57cef_37
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = (value_67._fields[3].get() if value_67._addressed & (1 << 3) else value_67._fields[3])
                        _stmt_stack[-1].append(value_68)
                        if value_68.tag != 7:
                            raise PortableFault(1, None)
                        value_69 = value_68._read(0)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l10727_a6539b7fa3_56
                        if not isinstance(value_65, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_65.check(state._heap, value_69, 1, "t2p: invalid weak-table handle")
                        value_65.set_entry(value_69, value_70)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l10722_879122d4cf_1.get()
                value_72 = not (value_71)
                value_73 = value_72
                if value_72:
                    value_74 = local_t2p_l10721_9577d5270c_0.get()
                    _stmt_stack[-1].append(value_74)
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74.get()
                    _stmt_stack[-1].append(value_75)
                    value_76 = (value_75._fields[1].get() if value_75._addressed & (1 << 1) else value_75._fields[1])
                    value_77 = value_76 >= 0.0
                    value_73 = value_77
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l10721_9577d5270c_0.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l10721_9577d5270c_0.get()
                        _stmt_stack[-1].append(value_80)
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell("blur")
                        _stmt_stack[-1].append(value_84)
                        value_85 = -(1.0)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_79, value_83, value_84, value_86)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_88 = local_t2p_l10721_9577d5270c_0.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l10721_9577d5270c_0.get()
                        _stmt_stack[-1].append(value_90)
                        if value_90 is None:
                            raise PortableFault(1, None)
                        value_91 = value_90.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("focusout")
                        _stmt_stack[-1].append(value_94)
                        value_95 = -(1.0)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_89, value_93, value_94, value_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_98 = local_t2p_l10721_9577d5270c_0.get()
                _stmt_stack[-1].append(value_98)
                if value_98 is None:
                    raise PortableFault(1, None)
                value_99 = value_98.get()
                _stmt_stack[-1].append(value_99)
                value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
                _stmt_stack[-1].append(value_100)
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100.get()
                _stmt_stack[-1].append(value_101)
                value_102 = (value_101._fields[6].get() if value_101._addressed & (1 << 6) else value_101._fields[6])
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l10721_9577d5270c_0.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = local_t2p_l10723_70d2d57cef_37
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                def value_107(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e(state, capture0, capture1)
                    def clone():
                        value_108 = capture0.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture1.get()
                        value_111 = _Cell(value_110)
                        return value_107(value_109, value_111)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e), (state, capture0, capture1,))
                value_112 = _roots.keep(value_107(value_104, value_106))
                if value_102 is None:
                    raise PortableFault(1, None)
                value_113 = value_102.invoke(value_112)
                _stmt_stack[-1].append(value_113)
            except (_Return, _Thrown) as _stmt_error:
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
                value_114 = local_t2p_l10722_879122d4cf_1.get()
                value_115 = value_114
                if value_114:
                    value_116 = local_t2p_l10721_9577d5270c_0.get()
                    _stmt_stack[-1].append(value_116)
                    if value_116 is None:
                        raise PortableFault(1, None)
                    value_117 = value_116.get()
                    _stmt_stack[-1].append(value_117)
                    value_118 = (value_117._fields[1].get() if value_117._addressed & (1 << 1) else value_117._fields[1])
                    value_119 = value_118 >= 0.0
                    value_115 = value_119
                if value_115:
                    _stmt_stack.append([])
                    try:
                        value_120 = local_t2p_l10721_9577d5270c_0.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l10721_9577d5270c_0.get()
                        _stmt_stack[-1].append(value_122)
                        if value_122 is None:
                            raise PortableFault(1, None)
                        value_123 = value_122.get()
                        _stmt_stack[-1].append(value_123)
                        value_124 = (value_123._fields[1].get() if value_123._addressed & (1 << 1) else value_123._fields[1])
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell("focus")
                        _stmt_stack[-1].append(value_126)
                        value_127 = -(1.0)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_121, value_125, value_126, value_128)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_130 = local_t2p_l10721_9577d5270c_0.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l10721_9577d5270c_0.get()
                        _stmt_stack[-1].append(value_132)
                        if value_132 is None:
                            raise PortableFault(1, None)
                        value_133 = value_132.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = (value_133._fields[1].get() if value_133._addressed & (1 << 1) else value_133._fields[1])
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell("focusin")
                        _stmt_stack[-1].append(value_136)
                        value_137 = -(1.0)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_131, value_135, value_136, value_138)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af = False
def fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af(state, local_t2p_l10728_61cafe83bc_0) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af = True
    with state._heap.frame(state, (local_t2p_l10728_61cafe83bc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l10728_61cafe83bc_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                local_t2p_l10729_9c5ccd0ed3_6 = value_6
                _roots.scopes[-1].append(local_t2p_l10729_9c5ccd0ed3_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10728_61cafe83bc_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                value_11 = not (value_10)
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l10729_9c5ccd0ed3_6
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserTake_d682e2d5a5(state, value_14)
                    value_16 = not (value_15)
                    value_12 = value_16
                if value_12:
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
                value_17 = local_t2p_l10728_61cafe83bc_0.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10729_9c5ccd0ed3_6
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(0.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l10728_61cafe83bc_0.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("Event")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("selectionchange")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_29, value_30, value_31, value_32, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_20, value_25, value_37)
            except (_Return, _Thrown) as _stmt_error:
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
                return True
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

_linked_fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db = False
def fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db(state, local_t2p_l10730_ce9b468198_0, local_t2p_l10731_8c4afa5f5f_1, local_t2p_l10732_7bfdf74236_2, local_t2p_l10733_b09562b74c_3, local_t2p_l10734_2fb3e4efb2_4) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db"
    global _linked_fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_c5fed1039dd5, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db = True
    with state._heap.frame(state, (local_t2p_l10730_ce9b468198_0, local_t2p_l10731_8c4afa5f5f_1, local_t2p_l10732_7bfdf74236_2, local_t2p_l10733_b09562b74c_3, local_t2p_l10734_2fb3e4efb2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l10730_ce9b468198_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                local_t2p_l10735_5b62dd10ab_10 = value_10
                _roots.scopes[-1].append(local_t2p_l10735_5b62dd10ab_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l10730_ce9b468198_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("InputEvent")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l10734_2fb3e4efb2_4.get()
                if value_17:
                    value_18 = "beforeinput"
                else:
                    value_18 = "input"
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10734_2fb3e4efb2_4.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_15, value_16, value_19, value_20, value_22, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l10736_6ac989e29a_25 = value_25
                _roots.scopes[-1].append(local_t2p_l10736_6ac989e29a_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l10734_2fb3e4efb2_4.get()
                if value_27:
                    value_29 = local_t2p_l10735_5b62dd10ab_10
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserStat_b382cbd6eb(state, value_30)
                    _stmt_stack[-1].append(value_31)
                    value_28 = value_31
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_32 = _Vector([], 0)
                            local_t2p_l10737_b83c0bc0d5_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l10737_b83c0bc0d5_32)
                        value_35 = value_34
                    value_28 = value_35
                local_t2p_l10738_d87e4b5fbf_35 = value_28
                _roots.scopes[-1].append(local_t2p_l10738_d87e4b5fbf_35)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_37 = local_t2p_l10738_d87e4b5fbf_35
                        value_38 = local_t2p_l10732_7bfdf74236_2.get()
                        value_39 = value_38 == "insertText"
                        if value_39:
                            value_41 = local_t2p_l10733_b09562b74c_3.get()
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_40 = value_43
                        else:
                            value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                            _stmt_stack[-1].append(value_44)
                            value_40 = value_44
                        value_45 = local_t2p_l10732_7bfdf74236_2.get()
                        value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _roots.keep(Type_t2p_rt_browser_focus_ts_EditorDetails_90_f02112c59e(value_37, "InputEvent", value_40, False, value_45, value_46, 0.0))
                        local_t2p_l10739_60da35d86d_47 = _roots.bind(_Cell(value_47))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_49 = _roots.keep(local_t2p_l10739_60da35d86d_47)
                    value_50 = value_49
                local_t2p_l10740_0221521e2f_50 = value_50
                _roots.scopes[-1].append(local_t2p_l10740_0221521e2f_50)
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l10736_6ac989e29a_25
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _stmt_stack[-1].append(value_53)
                value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
                _stmt_stack[-1].append(value_54)
                value_55 = _storage._read_tag_722c8d56560652(value_54, _roots.operands[-1])
                value_56 = value_55 == 7
                if value_56:
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l10730_ce9b468198_0.get()
                        _stmt_stack[-1].append(value_57)
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = (value_58._fields[7].get() if value_58._addressed & (1 << 7) else value_58._fields[7])
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l10736_6ac989e29a_25
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = (value_61._fields[3].get() if value_61._addressed & (1 << 3) else value_61._fields[3])
                        _stmt_stack[-1].append(value_62)
                        if value_62.tag != 7:
                            raise PortableFault(1, None)
                        value_63 = value_62._read(0)
                        _stmt_stack[-1].append(value_63)
                        with _roots.heap.scope_context:
                            try:
                                value_64 = local_t2p_l10740_0221521e2f_50
                                value_65 = _Cell(value_64)
                                value_66 = _Vector([value_65], 1)
                                local_t2p_l10741_922b9315ba_66 = _roots.bind(_Cell(value_66))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = _roots.keep(local_t2p_l10741_922b9315ba_66)
                            value_69 = value_68
                        if not isinstance(value_59, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_59.check(state._heap, value_63, 1, "t2p: invalid weak-table handle")
                        value_59.set_entry(value_63, value_69)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l10730_ce9b468198_0.get()
                _stmt_stack[-1].append(value_70)
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                _stmt_stack[-1].append(value_71)
                value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l10735_5b62dd10ab_10
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l10731_8c4afa5f5f_1.get()
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_75, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l10736_6ac989e29a_25
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_73, value_79, value_81)
            except (_Return, _Thrown) as _stmt_error:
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
                value_83 = local_t2p_l10736_6ac989e29a_25
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                value_85 = (value_84._fields[14].get() if value_84._addressed & (1 << 14) else value_84._fields[14])
                value_86 = not (value_85)
                return value_86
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

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e = False
def fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e(state, local_t2p_l10742_cc9b6aa8a7_0, local_t2p_l10743_ee38c30d3e_1, local_t2p_l10744_0613a5f5fb_2, local_t2p_l10745_78fe6b9a28_3) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e:
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e = True
    with state._heap.frame(state, (local_t2p_l10742_cc9b6aa8a7_0, local_t2p_l10743_ee38c30d3e_1, local_t2p_l10744_0613a5f5fb_2, local_t2p_l10745_78fe6b9a28_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l10742_cc9b6aa8a7_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                local_t2p_l10746_8ddc11acf0_9 = value_9
                _roots.scopes[-1].append(local_t2p_l10746_8ddc11acf0_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l10742_cc9b6aa8a7_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                value_14 = not (value_13)
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l10742_cc9b6aa8a7_0.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                    value_19 = not (value_18)
                    value_15 = value_19
                value_20 = value_15
                if not value_15:
                    value_21 = local_t2p_l10742_cc9b6aa8a7_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                    value_24 = local_t2p_l10743_ee38c30d3e_1.get()
                    value_25 = value_23 != value_24
                    value_20 = value_25
                value_26 = value_20
                if not value_20:
                    value_27 = local_t2p_l10742_cc9b6aa8a7_0.get()
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l10743_ee38c30d3e_1.get()
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_28, value_30)
                    value_32 = not (value_31)
                    value_26 = value_32
                value_33 = value_26
                if not value_26:
                    value_34 = local_t2p_l10746_8ddc11acf0_9
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l10743_ee38c30d3e_1.get()
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, value_35, value_37)
                    value_39 = not (value_38)
                    value_33 = value_39
                if value_33:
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
                value_40 = local_t2p_l10746_8ddc11acf0_9
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l10743_ee38c30d3e_1.get()
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEnsu_cc9314c58d(state, value_41, value_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l10742_cc9b6aa8a7_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10743_ee38c30d3e_1.get()
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10744_0613a5f5fb_2.get()
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10745_78fe6b9a28_3.get()
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(True)
                _stmt_stack[-1].append(value_53)
                value_54 = fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db(state, value_46, value_48, value_50, value_52, value_53)
                value_55 = not (value_54)
                if value_55:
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
                value_56 = local_t2p_l10742_cc9b6aa8a7_0.get()
                _stmt_stack[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _stmt_stack[-1].append(value_57)
                value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                value_59 = local_t2p_l10743_ee38c30d3e_1.get()
                value_60 = value_58 != value_59
                value_61 = value_60
                if not value_60:
                    value_62 = local_t2p_l10742_cc9b6aa8a7_0.get()
                    _stmt_stack[-1].append(value_62)
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l10743_ee38c30d3e_1.get()
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_63, value_65)
                    value_67 = not (value_66)
                    value_61 = value_67
                if value_61:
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
                value_68 = local_t2p_l10746_8ddc11acf0_9
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l10743_ee38c30d3e_1.get()
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l10744_0613a5f5fb_2.get()
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l10745_78fe6b9a28_3.get()
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c(state, value_69, value_71, value_73, value_75)
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l10742_cc9b6aa8a7_0.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l10743_ee38c30d3e_1.get()
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l10744_0613a5f5fb_2.get()
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l10745_78fe6b9a28_3.get()
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(False)
                        _stmt_stack[-1].append(value_85)
                        value_86 = fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db(state, value_78, value_80, value_82, value_84, value_85)
                    except (_Return, _Thrown) as _stmt_error:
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
                return True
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

def fn_t2p_rt_browser_focus_ts_actionDetails_18_ac82f2157b(state, local_t2p_l10747_13ae8d6777_0, local_t2p_l10748_5d09ca57f5_1):
    "Generated function: fn_t2p_rt_browser_focus_ts_actionDetails_18_ac82f2157b"
    with state._heap.frame(state, (local_t2p_l10747_13ae8d6777_0, local_t2p_l10748_5d09ca57f5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l10749_3868760dec_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l10749_3868760dec_3)
                    value_6 = value_5
                local_t2p_l10750_6199acb93d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l10750_6199acb93d_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l10748_5d09ca57f5_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l10747_13ae8d6777_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l10748_5d09ca57f5_1.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15.tag != 7:
                        raise PortableFault(1, None)
                    value_16 = value_15._read(0)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l10750_6199acb93d_6
                    if not isinstance(value_14, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_14.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
                    value_18 = _roots.keep(value_14.entries.get(id(value_16)))
                    if value_18 is None:
                        value_19 = value_17
                    else:
                        value_19 = value_18[1]
                    value_20 = _roots.keep(value_19)
                    value_11 = value_20
                else:
                    value_21 = local_t2p_l10750_6199acb93d_6
                    value_11 = value_21
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_focus_ts_modifier_18430___a42ecf150b(state, local_t2p_l10751_22664ada47_0, local_t2p_l10752_608bd9c759_1) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_modifier_18430___a42ecf150b"
    with state._heap.frame(state, (local_t2p_l10751_22664ada47_0, local_t2p_l10752_608bd9c759_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10752_608bd9c759_1.get()
                value_4 = value_3 == "shiftKey"
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l10752_608bd9c759_1.get()
                    value_7 = value_6 == "Shift"
                    value_5 = value_7
                if value_5:
                    value_8 = 1.0
                else:
                    value_9 = local_t2p_l10752_608bd9c759_1.get()
                    value_10 = value_9 == "ctrlKey"
                    value_11 = value_10
                    if not value_10:
                        value_12 = local_t2p_l10752_608bd9c759_1.get()
                        value_13 = value_12 == "Control"
                        value_11 = value_13
                    if value_11:
                        value_14 = 2.0
                    else:
                        value_15 = local_t2p_l10752_608bd9c759_1.get()
                        value_16 = value_15 == "altKey"
                        value_17 = value_16
                        if not value_16:
                            value_18 = local_t2p_l10752_608bd9c759_1.get()
                            value_19 = value_18 == "Alt"
                            value_17 = value_19
                        if value_17:
                            value_20 = 4.0
                        else:
                            value_21 = local_t2p_l10752_608bd9c759_1.get()
                            value_22 = value_21 == "metaKey"
                            value_23 = value_22
                            if not value_22:
                                value_24 = local_t2p_l10752_608bd9c759_1.get()
                                value_25 = value_24 == "Meta"
                                value_23 = value_25
                            if value_23:
                                value_26 = 8.0
                            else:
                                value_26 = 0.0
                            value_20 = value_26
                        value_14 = value_20
                    value_8 = value_14
                local_t2p_l10753_858fe49ddf_26 = value_8
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l10753_858fe49ddf_26
                value_29 = value_28 != 0.0
                value_30 = value_29
                if value_29:
                    value_31 = local_t2p_l10751_22664ada47_0.get()
                    value_32 = local_t2p_l10753_858fe49ddf_26
                    value_33 = 2.0 * value_32
                    if value_33 == 0.0:
                        value_34 = float('nan')
                    else:
                        try:
                            value_34 = math.fmod(value_31, value_33)
                        except ValueError:
                            value_34 = float('nan')
                    value_35 = local_t2p_l10753_858fe49ddf_26
                    value_36 = value_34 >= value_35
                    value_30 = value_36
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

_linked_fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020 = False
def fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020(state, local_t2p_l10754_32638fb3bb_0) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020"
    global _linked_fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020 = True
    with state._heap.frame(state, (local_t2p_l10754_32638fb3bb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l10754_32638fb3bb_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                local_t2p_l10755_77fee1bd43_6 = value_6
                _roots.scopes[-1].append(local_t2p_l10755_77fee1bd43_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10755_77fee1bd43_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("UIEvent")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("UIEvent.prototype")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("which")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("get")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l10754_32638fb3bb_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4), (state, capture0,))
                value_22 = _roots.keep(value_19(value_18))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_13, value_14, value_15, value_16, value_23)
                _stmt_stack[-1].append(value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = _Cell("MouseEvent")
                        value_26 = _Cell("PointerEvent")
                        value_27 = _Cell("KeyboardEvent")
                        value_28 = _Vector([value_25, value_26, value_27], 3)
                        local_t2p_l10756_3a850b2112_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l10756_3a850b2112_28)
                    value_31 = value_30
                local_t2p_l10757_ae4fd3b999_31 = value_31
                _roots.scopes[-1].append(local_t2p_l10757_ae4fd3b999_31)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l10758_a00cc79720_32 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_34 = local_t2p_l10758_a00cc79720_32
                            value_35 = local_t2p_l10757_ae4fd3b999_31
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_37 = len(value_36.cells)
                            value_38 = int(value_37) & ((1 << 64) - 1)
                            value_39 = float(value_38)
                            value_40 = value_34 < value_39
                            value_41 = value_40
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_41:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = local_t2p_l10757_ae4fd3b999_31
                                    if value_42 is None:
                                        raise PortableFault(1, None)
                                    value_43 = value_42.get()
                                    value_44 = local_t2p_l10758_a00cc79720_32
                                    value_45 = value_44
                                    if math.isnan(value_45):
                                        value_45 = 0
                                    elif math.isinf(value_45):
                                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                    else:
                                        value_45 = int(value_45)
                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                    if value_46 < 0 or value_46 >= len(value_43.cells):
                                        raise PortableFault(1, None)
                                    value_47 = value_43.cells[value_46].get()
                                    local_t2p_l10759_aa668dc8b8_47 = value_47
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l10755_77fee1bd43_6
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l10759_aa668dc8b8_47
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(True)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_50, value_52, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    local_t2p_l10760_81f518b55a_54 = _roots.bind(_Cell(value_54))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_56 = local_t2p_l10759_aa668dc8b8_47
                                    value_57 = value_56 == "MouseEvent"
                                    if value_57:
                                        def value_59():
                                            nonlocal local_t2p_l10758_a00cc79720_32, local_t2p_l10759_aa668dc8b8_47
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_60 = [_Cell(item) for item in ("screenX", "screenY", "clientX", "clientY", "pageX", "pageY", "x", "y", "offsetX", "offsetY", "movementX", "movementY", "ctrlKey", "altKey", "shiftKey", "metaKey", "button", "buttons", "relatedTarget", "getModifierState",)]
                                                    value_61 = _Vector(value_60, 20)
                                                    local_t2p_l10761_f606c87af8_61 = _roots.bind(_Cell(value_61))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_63 = _roots.keep(local_t2p_l10761_f606c87af8_61)
                                                value_64 = value_63
                                            return value_64
                                        value_65 = _roots.keep(value_59())
                                        value_58 = value_65
                                    else:
                                        value_66 = local_t2p_l10759_aa668dc8b8_47
                                        value_67 = value_66 == "PointerEvent"
                                        if value_67:
                                            def value_69():
                                                nonlocal local_t2p_l10758_a00cc79720_32, local_t2p_l10759_aa668dc8b8_47
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_70 = [_Cell(item) for item in ("pointerId", "width", "height", "pressure", "tiltX", "tiltY", "twist", "tangentialPressure", "pointerType", "isPrimary",)]
                                                        value_71 = _Vector(value_70, 10)
                                                        local_t2p_l10762_fef73e512c_71 = _roots.bind(_Cell(value_71))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_73 = _roots.keep(local_t2p_l10762_fef73e512c_71)
                                                    value_74 = value_73
                                                return value_74
                                            value_75 = _roots.keep(value_69())
                                            value_68 = value_75
                                        else:
                                            def value_76():
                                                nonlocal local_t2p_l10758_a00cc79720_32, local_t2p_l10759_aa668dc8b8_47
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_77 = [_Cell(item) for item in ("key", "code", "location", "ctrlKey", "altKey", "shiftKey", "metaKey", "repeat", "isComposing", "charCode", "keyCode", "getModifierState",)]
                                                        value_78 = _Vector(value_77, 12)
                                                        local_t2p_l10763_74d2ef7dad_78 = _roots.bind(_Cell(value_78))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_80 = _roots.keep(local_t2p_l10763_74d2ef7dad_78)
                                                    value_81 = value_80
                                                return value_81
                                            value_82 = _roots.keep(value_76())
                                            value_68 = value_82
                                        value_58 = value_68
                                    local_t2p_l10764_9578d75ab8_82 = _roots.bind(_Cell(value_58))
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l10765_ad07df4782_83 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_85 = local_t2p_l10765_ad07df4782_83
                                                value_86 = local_t2p_l10764_9578d75ab8_82.get()
                                                if value_86 is None:
                                                    raise PortableFault(1, None)
                                                value_87 = value_86.get()
                                                value_88 = len(value_87.cells)
                                                value_89 = int(value_88) & ((1 << 64) - 1)
                                                value_90 = float(value_89)
                                                value_91 = value_85 < value_90
                                                value_92 = value_91
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_92:
                                                break
                                            try:
                                                def value_93():
                                                    nonlocal local_t2p_l10758_a00cc79720_32, local_t2p_l10759_aa668dc8b8_47, local_t2p_l10765_ad07df4782_83
                                                    try:
                                                        value_94 = local_t2p_l10764_9578d75ab8_82.get()
                                                        if value_94 is None:
                                                            raise PortableFault(1, None)
                                                        value_95 = value_94.get()
                                                        value_96 = local_t2p_l10765_ad07df4782_83
                                                        value_97 = value_96
                                                        if math.isnan(value_97):
                                                            value_97 = 0
                                                        elif math.isinf(value_97):
                                                            value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                                        else:
                                                            value_97 = int(value_97)
                                                        value_98 = int(value_97) & ((1 << 64) - 1)
                                                        if value_98 < 0 or value_98 >= len(value_95.cells):
                                                            raise PortableFault(1, None)
                                                        value_99 = value_95.cells[value_98].get()
                                                        local_t2p_l10766_df372de366_99 = value_99
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_101 = local_t2p_l10760_81f518b55a_54.get()
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = _storage._copy_722c8d56560652(value_101, False)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(value_102)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = local_t2p_l10759_aa668dc8b8_47
                                                        value_105 = value_104 + ".prototype"
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = local_t2p_l10766_df372de366_99
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = local_t2p_l10766_df372de366_99
                                                        value_110 = value_109 == "getModifierState"
                                                        if value_110:
                                                            value_111 = "value"
                                                        else:
                                                            value_111 = "get"
                                                        value_112 = _Cell(value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = local_t2p_l10754_32638fb3bb_0.get()
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = _Cell(value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = local_t2p_l10759_aa668dc8b8_47
                                                        value_116 = _Cell(value_115)
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = local_t2p_l10766_df372de366_99
                                                        value_118 = _Cell(value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        def value_119(capture0, capture1, capture2):
                                                            def invoke(argument3, argument4):
                                                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                                            def clone():
                                                                value_120 = capture0.get()
                                                                value_121 = _Cell(value_120)
                                                                value_122 = capture1.get()
                                                                value_123 = _Cell(value_122)
                                                                value_124 = capture2.get()
                                                                value_125 = _Cell(value_124)
                                                                return value_119(value_121, value_123, value_125)
                                                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d), (state, capture0, capture1, capture2,))
                                                        value_126 = _roots.keep(value_119(value_114, value_116, value_118))
                                                        value_127 = _Cell(value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_103, value_106, value_108, value_112, value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                value_93()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_129():
                                                    nonlocal local_t2p_l10758_a00cc79720_32, local_t2p_l10759_aa668dc8b8_47, local_t2p_l10765_ad07df4782_83
                                                    try:
                                                        value_130 = local_t2p_l10765_ad07df4782_83
                                                        value_131 = value_130 + 1.0
                                                        local_t2p_l10765_ad07df4782_83 = value_131
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_129()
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
                                value_132 = local_t2p_l10758_a00cc79720_32
                                value_133 = value_132 + 1.0
                                local_t2p_l10758_a00cc79720_32 = value_133
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58 = False
def fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58(state, local_t2p_l10767_ff701160bf_0, local_t2p_l10768_c433d0fe7d_1, local_t2p_l10769_7a9f0e8f3e_2) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58"
    global _linked_fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58 = True
    with state._heap.frame(state, (local_t2p_l10767_ff701160bf_0, local_t2p_l10768_c433d0fe7d_1, local_t2p_l10769_7a9f0e8f3e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10767_ff701160bf_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l10769_7a9f0e8f3e_2.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l10769_7a9f0e8f3e_2.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_7, value_11, value_15, value_16, value_17, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l10770_6f019e1595_20 = value_20
                _roots.scopes[-1].append(local_t2p_l10770_6f019e1595_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l10770_6f019e1595_20
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                value_26 = value_25 == 7
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l10767_ff701160bf_0.get()
                        _stmt_stack[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = (value_28._fields[8].get() if value_28._addressed & (1 << 8) else value_28._fields[8])
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l10770_6f019e1595_20
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                        _stmt_stack[-1].append(value_32)
                        if value_32.tag != 7:
                            raise PortableFault(1, None)
                        value_33 = value_32._read(0)
                        _stmt_stack[-1].append(value_33)
                        with _roots.heap.scope_context:
                            try:
                                value_34 = local_t2p_l10769_7a9f0e8f3e_2.get()
                                value_35 = _Cell(value_34)
                                value_36 = _Vector([value_35], 1)
                                local_t2p_l10771_4016515032_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l10771_4016515032_36)
                            value_39 = value_38
                        if not isinstance(value_29, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_29.check(state._heap, value_33, 1, "t2p: invalid weak-table handle")
                        value_29.set_entry(value_33, value_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l10767_ff701160bf_0.get()
                _stmt_stack[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l10767_ff701160bf_0.get()
                _stmt_stack[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                _stmt_stack[-1].append(value_46)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l10768_c433d0fe7d_1.get()
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_49, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l10770_6f019e1595_20
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_43, value_53, value_55)
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l10769_7a9f0e8f3e_2.get()
                _stmt_stack[-1].append(value_57)
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                _stmt_stack[-1].append(value_58)
                value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                value_60 = value_59 == "click"
                value_61 = value_60
                if value_60:
                    value_62 = local_t2p_l10767_ff701160bf_0.get()
                    _stmt_stack[-1].append(value_62)
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62.get()
                    _stmt_stack[-1].append(value_63)
                    value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                    _stmt_stack[-1].append(value_64)
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64.get()
                    _stmt_stack[-1].append(value_65)
                    value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                    _stmt_stack[-1].append(value_66)
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = local_t2p_l10768_c433d0fe7d_1.get()
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_69, value_71)
                    _stmt_stack[-1].append(value_72)
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72.get()
                    _stmt_stack[-1].append(value_73)
                    value_74 = (value_73._fields[2].get() if value_73._addressed & (1 << 2) else value_73._fields[2])
                    value_75 = value_74 == "button"
                    value_61 = value_75
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l10767_ff701160bf_0.get()
                        _stmt_stack[-1].append(value_76)
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l10768_c433d0fe7d_1.get()
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l10770_6f019e1595_20
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38(state, value_79, value_81, value_83)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l10770_6f019e1595_20
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                value_87 = (value_86._fields[14].get() if value_86._addressed & (1 << 14) else value_86._fields[14])
                value_88 = not (value_87)
                return value_88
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

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022(state, local_t2p_l10772_45b1b63d31_0, local_t2p_l10773_01a4b27905_1, local_t2p_l10774_40d9553c2e_2) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022 = True
    with state._heap.frame(state, (local_t2p_l10772_45b1b63d31_0, local_t2p_l10773_01a4b27905_1, local_t2p_l10774_40d9553c2e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l10772_45b1b63d31_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                local_t2p_l10775_dd5f1204df_8 = value_8
                _roots.scopes[-1].append(local_t2p_l10775_dd5f1204df_8)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l10772_45b1b63d31_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                value_13 = not (value_12)
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l10772_45b1b63d31_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                    value_18 = not (value_17)
                    value_14 = value_18
                value_19 = value_14
                if not value_14:
                    value_20 = local_t2p_l10772_45b1b63d31_0.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l10773_01a4b27905_1.get()
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_21, value_23)
                    value_25 = not (value_24)
                    value_19 = value_25
                value_26 = value_19
                if not value_19:
                    value_27 = local_t2p_l10774_40d9553c2e_2.get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = len(value_28.cells)
                    value_30 = int(value_29) & ((1 << 64) - 1)
                    value_31 = float(value_30)
                    value_32 = value_31 != 7.0
                    value_26 = value_32
                if value_26:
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
                value_33 = local_t2p_l10775_dd5f1204df_8
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10773_01a4b27905_1.get()
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomControlState_121dcbaa98(state, value_36, value_38)
                value_40 = value_39 == 1.0
                if value_40:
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
                with _roots.heap.scope_context:
                    try:
                        value_41 = [_Cell(item) for item in ("pointerdown", "mousedown", "pointerup", "mouseup", "click",)]
                        value_42 = _Vector(value_41, 5)
                        local_t2p_l10776_48a07032d1_42 = _roots.bind(_Cell(value_42))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l10776_48a07032d1_42)
                    value_45 = value_44
                local_t2p_l10777_592c8dc5a7_45 = value_45
                _roots.scopes[-1].append(local_t2p_l10777_592c8dc5a7_45)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l10778_270d93572f_46 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l10779_8fcf16ac7b_47 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_49 = local_t2p_l10779_8fcf16ac7b_47
                            value_50 = local_t2p_l10777_592c8dc5a7_45
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_52 = len(value_51.cells)
                            value_53 = int(value_52) & ((1 << 64) - 1)
                            value_54 = float(value_53)
                            value_55 = value_49 < value_54
                            value_56 = value_55
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_56:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_57 = local_t2p_l10777_592c8dc5a7_45
                                    if value_57 is None:
                                        raise PortableFault(1, None)
                                    value_58 = value_57.get()
                                    value_59 = local_t2p_l10779_8fcf16ac7b_47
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
                                    local_t2p_l10780_4b91b67868_62 = value_62
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_64 = local_t2p_l10779_8fcf16ac7b_47
                                    value_65 = value_64 == 0.0
                                    value_66 = value_65
                                    if not value_65:
                                        value_67 = local_t2p_l10779_8fcf16ac7b_47
                                        value_68 = value_67 == 2.0
                                        value_66 = value_68
                                    value_69 = value_66
                                    if not value_66:
                                        value_70 = local_t2p_l10779_8fcf16ac7b_47
                                        value_71 = value_70 == 4.0
                                        value_69 = value_71
                                    local_t2p_l10781_52b0c1115a_71 = value_69
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l10778_270d93572f_46
                                    value_74 = not (value_73)
                                    value_75 = value_74
                                    if value_74:
                                        value_76 = local_t2p_l10781_52b0c1115a_71
                                        value_77 = not (value_76)
                                        value_75 = value_77
                                    if value_75:
                                        def value_78():
                                            nonlocal local_t2p_l10778_270d93572f_46, local_t2p_l10779_8fcf16ac7b_47, local_t2p_l10780_4b91b67868_62, local_t2p_l10781_52b0c1115a_71
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_78()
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
                                    value_79 = local_t2p_l10772_45b1b63d31_0.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = local_t2p_l10773_01a4b27905_1.get()
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_80, value_82)
                                    value_84 = not (value_83)
                                    if value_84:
                                        def value_85():
                                            nonlocal local_t2p_l10778_270d93572f_46, local_t2p_l10779_8fcf16ac7b_47, local_t2p_l10780_4b91b67868_62, local_t2p_l10781_52b0c1115a_71
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_85()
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
                                        with _roots.heap.statement_context:
                                            value_86 = local_t2p_l10780_4b91b67868_62
                                            value_87 = local_t2p_l10781_52b0c1115a_71
                                            if value_87:
                                                value_88 = "PointerEvent"
                                            else:
                                                value_88 = "MouseEvent"
                                            value_89 = local_t2p_l10774_40d9553c2e_2.get()
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = local_t2p_l10774_40d9553c2e_2.get()
                                            _stmt_stack[-1].append(value_90)
                                            if value_90 is None:
                                                raise PortableFault(1, None)
                                            value_91 = value_90.get()
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = 6.0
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
                                            value_95 = local_t2p_l10779_8fcf16ac7b_47
                                            value_96 = value_95 == 0.0
                                            value_97 = value_96
                                            if not value_96:
                                                value_98 = local_t2p_l10779_8fcf16ac7b_47
                                                value_99 = value_98 == 2.0
                                                value_97 = value_99
                                            if value_97:
                                                value_100 = 0.0
                                            else:
                                                value_100 = 1.0
                                            value_101 = _roots.keep(Type_t2p_rt_browser_focus_ts_ActionDetails_18_632275de63(value_88, value_86, value_100, "", 1.0, value_89, value_94))
                                            local_t2p_l10782_4a8d474ebf_101 = _roots.bind(_Cell(value_101))
                                        value_103 = _roots.keep(local_t2p_l10782_4a8d474ebf_101)
                                        value_104 = value_103
                                    local_t2p_l10783_a1a31b948b_104 = value_104
                                    _roots.scopes[-1].append(local_t2p_l10783_a1a31b948b_104)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_106 = local_t2p_l10772_45b1b63d31_0.get()
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = local_t2p_l10773_01a4b27905_1.get()
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = local_t2p_l10783_a1a31b948b_104
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58(state, value_107, value_109, value_111)
                                    local_t2p_l10784_f33c81c9c6_112 = value_112
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_114 = local_t2p_l10780_4b91b67868_62
                                    value_115 = value_114 == "pointerdown"
                                    if value_115:
                                        def value_116():
                                            nonlocal local_t2p_l10778_270d93572f_46, local_t2p_l10779_8fcf16ac7b_47, local_t2p_l10780_4b91b67868_62, local_t2p_l10781_52b0c1115a_71, local_t2p_l10784_f33c81c9c6_112
                                            try:
                                                value_117 = local_t2p_l10784_f33c81c9c6_112
                                                local_t2p_l10778_270d93572f_46 = value_117
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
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
                                    value_118 = local_t2p_l10780_4b91b67868_62
                                    value_119 = value_118 == "mousedown"
                                    value_120 = value_119
                                    if value_119:
                                        value_121 = local_t2p_l10784_f33c81c9c6_112
                                        value_120 = value_121
                                    value_122 = value_120
                                    if value_120:
                                        value_123 = local_t2p_l10772_45b1b63d31_0.get()
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = local_t2p_l10773_01a4b27905_1.get()
                                        value_126 = _Cell(value_125)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_124, value_126)
                                        value_122 = value_127
                                    value_128 = value_122
                                    if value_122:
                                        value_129 = local_t2p_l10772_45b1b63d31_0.get()
                                        _stmt_stack[-1].append(value_129)
                                        if value_129 is None:
                                            raise PortableFault(1, None)
                                        value_130 = value_129.get()
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = (value_130._fields[9].get() if value_130._addressed & (1 << 9) else value_130._fields[9])
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = local_t2p_l10773_01a4b27905_1.get()
                                        value_133 = -(1.0)
                                        if value_131 is None:
                                            raise PortableFault(1, None)
                                        value_134 = value_131.invoke(value_132, False, False, value_133)
                                        value_128 = value_134
                                    if value_128:
                                        def value_135():
                                            nonlocal local_t2p_l10778_270d93572f_46, local_t2p_l10779_8fcf16ac7b_47, local_t2p_l10780_4b91b67868_62, local_t2p_l10781_52b0c1115a_71, local_t2p_l10784_f33c81c9c6_112
                                            with _roots.heap.statement_context:
                                                value_136 = local_t2p_l10772_45b1b63d31_0.get()
                                                _stmt_stack[-1].append(value_136)
                                                value_137 = _Cell(value_136)
                                                _stmt_stack[-1].append(value_137)
                                                value_138 = local_t2p_l10773_01a4b27905_1.get()
                                                value_139 = _Cell(value_138)
                                                _stmt_stack[-1].append(value_139)
                                                value_140 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_137, value_139)
                                        value_135()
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
                                value_141 = local_t2p_l10779_8fcf16ac7b_47
                                value_142 = value_141 + 1.0
                                local_t2p_l10779_8fcf16ac7b_47 = value_142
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
                return True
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

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff = False
def fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff(state, local_t2p_l10785_35a3b1d854_0, local_t2p_l10786_536e31e9b5_1, local_t2p_l10787_709d752822_2, local_t2p_l10788_900e12504c_3) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff:
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff = True
    with state._heap.frame(state, (local_t2p_l10785_35a3b1d854_0, local_t2p_l10786_536e31e9b5_1, local_t2p_l10787_709d752822_2, local_t2p_l10788_900e12504c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l10785_35a3b1d854_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                local_t2p_l10789_10ce804d19_9 = value_9
                _roots.scopes[-1].append(local_t2p_l10789_10ce804d19_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l10785_35a3b1d854_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                value_14 = not (value_13)
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l10785_35a3b1d854_0.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                    value_19 = not (value_18)
                    value_15 = value_19
                value_20 = value_15
                if not value_15:
                    value_21 = local_t2p_l10785_35a3b1d854_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                    value_24 = local_t2p_l10786_536e31e9b5_1.get()
                    value_25 = value_23 != value_24
                    value_20 = value_25
                value_26 = value_20
                if not value_20:
                    value_27 = local_t2p_l10785_35a3b1d854_0.get()
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l10786_536e31e9b5_1.get()
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_28, value_30)
                    value_32 = not (value_31)
                    value_26 = value_32
                if value_26:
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
                value_33 = local_t2p_l10787_709d752822_2.get()
                if value_33:
                    value_34 = "Backspace"
                else:
                    value_34 = "Enter"
                local_t2p_l10790_a7967b2f2b_34 = value_34
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l10787_709d752822_2.get()
                if value_36:
                    value_37 = 8.0
                else:
                    value_37 = 13.0
                local_t2p_l10791_bf93e3b12f_37 = value_37
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l10788_900e12504c_3.get()
                if value_39:
                    value_40 = 1.0
                else:
                    value_40 = 0.0
                local_t2p_l10792_a053110f23_40 = value_40
            except (_Return, _Thrown) as _stmt_error:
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
                        value_42 = local_t2p_l10790_a7967b2f2b_34
                        value_43 = local_t2p_l10791_bf93e3b12f_37
                        value_44 = local_t2p_l10792_a053110f23_40
                        with _roots.heap.scope_context:
                            try:
                                value_45 = _Vector([], 0)
                                local_t2p_l10793_1de5d5eed4_45 = _roots.bind(_Cell(value_45))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = _roots.keep(local_t2p_l10793_1de5d5eed4_45)
                            value_48 = value_47
                        value_49 = _roots.keep(Type_t2p_rt_browser_focus_ts_ActionDetails_18_632275de63("KeyboardEvent", "keydown", 0.0, value_42, value_43, value_48, value_44))
                        local_t2p_l10794_ea5485b244_49 = _roots.bind(_Cell(value_49))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l10794_ea5485b244_49)
                    value_52 = value_51
                local_t2p_l10795_16efdfd5b0_52 = value_52
                _roots.scopes[-1].append(local_t2p_l10795_16efdfd5b0_52)
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l10785_35a3b1d854_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l10786_536e31e9b5_1.get()
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l10795_16efdfd5b0_52
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58(state, value_55, value_57, value_59)
                value_61 = value_60
                if value_60:
                    value_62 = local_t2p_l10789_10ce804d19_9
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l10786_536e31e9b5_1.get()
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, value_63, value_65)
                    value_61 = value_66
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l10787_709d752822_2.get()
                        if value_67:
                            value_68 = "deleteContentBackward"
                        else:
                            value_69 = local_t2p_l10788_900e12504c_3.get()
                            if value_69:
                                value_70 = "insertLineBreak"
                            else:
                                value_70 = "insertParagraph"
                            value_68 = value_70
                        local_t2p_l10796_a772ab3ae4_70 = value_68
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_72 = local_t2p_l10785_35a3b1d854_0.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l10786_536e31e9b5_1.get()
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l10796_a772ab3ae4_70
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("")
                        _stmt_stack[-1].append(value_78)
                        value_79 = fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e(state, value_73, value_75, value_77, value_78)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l10785_35a3b1d854_0.get()
                _stmt_stack[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                value_83 = local_t2p_l10786_536e31e9b5_1.get()
                value_84 = value_82 == value_83
                value_85 = value_84
                if value_84:
                    value_86 = local_t2p_l10785_35a3b1d854_0.get()
                    _stmt_stack[-1].append(value_86)
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = local_t2p_l10786_536e31e9b5_1.get()
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_87, value_89)
                    value_85 = value_90
                if value_85:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l10790_a7967b2f2b_34
                                    value_92 = local_t2p_l10791_bf93e3b12f_37
                                    value_93 = local_t2p_l10792_a053110f23_40
                                    with _roots.heap.scope_context:
                                        try:
                                            value_94 = _Vector([], 0)
                                            local_t2p_l10797_3b89676580_94 = _roots.bind(_Cell(value_94))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_96 = _roots.keep(local_t2p_l10797_3b89676580_94)
                                        value_97 = value_96
                                    value_98 = _roots.keep(Type_t2p_rt_browser_focus_ts_ActionDetails_18_632275de63("KeyboardEvent", "keyup", 0.0, value_91, value_92, value_97, value_93))
                                    local_t2p_l10798_bba7860bc5_98 = _roots.bind(_Cell(value_98))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_100 = _roots.keep(local_t2p_l10798_bba7860bc5_98)
                                value_101 = value_100
                            local_t2p_l10799_e88c6f92c7_101 = value_101
                            _roots.scopes[-1].append(local_t2p_l10799_e88c6f92c7_101)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_103 = local_t2p_l10785_35a3b1d854_0.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l10786_536e31e9b5_1.get()
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l10799_e88c6f92c7_101
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58(state, value_104, value_106, value_108)
                        except (_Return, _Thrown) as _stmt_error:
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
                return True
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e(state, local_t2p_l10800_638f0d6972_0, local_t2p_l10801_60f7a8d41d_1, local_t2p_l10802_b1d2111e08_2, local_t2p_l10803_a698cea140_3) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e = True
    with state._heap.frame(state, (local_t2p_l10800_638f0d6972_0, local_t2p_l10801_60f7a8d41d_1, local_t2p_l10802_b1d2111e08_2, local_t2p_l10803_a698cea140_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: element focus requires native focusability and window ownership")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_5)
                _stmt_stack[-1].append(value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7(state, local_t2p_l10804_ea957d7e39_0, local_t2p_l10805_210563e4f5_1, local_t2p_l10806_d43b4de812_2, local_t2p_l10807_71c8f9dc51_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7 = True
    with state._heap.frame(state, (local_t2p_l10804_ea957d7e39_0, local_t2p_l10805_210563e4f5_1, local_t2p_l10806_d43b4de812_2, local_t2p_l10807_71c8f9dc51_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10805_210563e4f5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10806_d43b4de812_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("Document")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_6, value_9, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l10804_ea957d7e39_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d(state, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f(state, local_t2p_l10808_f6bc0c9df7_0, local_t2p_l10809_0acd7664fa_1, local_t2p_l10810_4a2d2282cd_2, local_t2p_l10811_a5854116ec_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f, unit_557cc4ea44b0, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f = True
    with state._heap.frame(state, (local_t2p_l10808_f6bc0c9df7_0, local_t2p_l10809_0acd7664fa_1, local_t2p_l10810_4a2d2282cd_2, local_t2p_l10811_a5854116ec_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10809_0acd7664fa_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10810_4a2d2282cd_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("Document")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_6, value_9, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l10808_f6bc0c9df7_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
                value_15 = not (value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("t2p: document.hasFocus requires native window activation")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                    except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l10808_f6bc0c9df7_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l10808_f6bc0c9df7_0.get()
                    _stmt_stack[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                    value_21 = value_24
                value_25 = _Cell(value_21)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_25)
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9(state, local_t2p_l10812_24d7c5932b_0, local_t2p_l10813_dfffc53ea2_1, local_t2p_l10814_b8b843a86c_2, local_t2p_l10815_46b32474c9_3, local_t2p_l10816_84647d3330_4, local_t2p_l10817_5445becd3e_5):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3f5c78ce292, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9 = True
    with state._heap.frame(state, (local_t2p_l10812_24d7c5932b_0, local_t2p_l10813_dfffc53ea2_1, local_t2p_l10814_b8b843a86c_2, local_t2p_l10815_46b32474c9_3, local_t2p_l10816_84647d3330_4, local_t2p_l10817_5445becd3e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l10813_dfffc53ea2_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10816_84647d3330_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("Element")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_8, value_11, value_12)
                local_t2p_l10818_2243395a4b_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l10813_dfffc53ea2_1.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l10818_2243395a4b_13
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_18, value_20)
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
                local_t2p_l10819_9f884b9fbf_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l10819_9f884b9fbf_23
                value_26 = local_t2p_l10814_b8b843a86c_2.get()
                value_27 = value_26 == "HTMLElement"
                if value_27:
                    value_28 = "http://www.w3.org/1999/xhtml"
                else:
                    value_28 = "http://www.w3.org/2000/svg"
                value_29 = value_25 != value_28
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        _roots.operands[0].append(value_31)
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
                value_32 = local_t2p_l10815_46b32474c9_3.get()
                value_33 = value_32 == "blur"
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l10818_2243395a4b_13
                        value_35 = local_t2p_l10812_24d7c5932b_0.get()
                        _stmt_stack[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                        value_38 = value_34 == value_37
                        value_39 = value_38
                        if value_38:
                            value_40 = local_t2p_l10812_24d7c5932b_0.get()
                            _stmt_stack[-1].append(value_40)
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = (value_41._fields[9].get() if value_41._addressed & (1 << 9) else value_41._fields[9])
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l10818_2243395a4b_13
                            value_44 = -(1.0)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_45 = value_42.invoke(value_43, True, False, value_44)
                            value_39 = value_45
                        if value_39:
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l10812_24d7c5932b_0.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = -(1.0)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_47, value_49)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_51)
                        _roots.operands[0].append(value_51)
                        return value_51
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l10820_159e0e23f9_51 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_53 = -(1.0)
                local_t2p_l10821_8e120d9242_53 = value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l10817_5445becd3e_5.get()
                _stmt_stack[-1].append(value_55)
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _stmt_stack[-1].append(value_56)
                value_57 = len(value_56.cells)
                value_58 = int(value_57) & ((1 << 64) - 1)
                value_59 = float(value_58)
                value_60 = value_59 != 0.0
                value_61 = value_60
                if value_60:
                    value_62 = local_t2p_l10817_5445becd3e_5.get()
                    _stmt_stack[-1].append(value_62)
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62.get()
                    _stmt_stack[-1].append(value_63)
                    value_64 = 0.0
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
                    _stmt_stack[-1].append(value_66)
                    value_67 = _storage._read_tag_722c8d56560652(value_66, _roots.operands[-1])
                    value_68 = value_67 != 1
                    value_61 = value_68
                value_69 = value_61
                if value_61:
                    value_70 = local_t2p_l10817_5445becd3e_5.get()
                    _stmt_stack[-1].append(value_70)
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    _stmt_stack[-1].append(value_71)
                    value_72 = 0.0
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
                    _stmt_stack[-1].append(value_74)
                    value_75 = _storage._read_tag_722c8d56560652(value_74, _roots.operands[-1])
                    value_76 = value_75 != 0
                    value_69 = value_76
                if value_69:
                    with _roots.heap.scope_context:
                        try:
                            value_77 = local_t2p_l10817_5445becd3e_5.get()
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
                            value_82 = _storage._copy_722c8d56560652(value_81, False)
                            local_t2p_l10822_c41f9e0281_82 = value_82
                            _roots.scopes[-1].append(local_t2p_l10822_c41f9e0281_82)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_84 = local_t2p_l10822_c41f9e0281_82
                            value_85 = _storage._read_tag_722c8d56560652(value_84, _roots.operands[-1])
                            value_86 = value_85 != 7
                            if value_86:
                                _stmt_stack.append([])
                                try:
                                    value_87 = _Cell("t2p: primitive FocusOptions requires its original dictionary diagnostic")
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    _roots.operands[0].append(value_88)
                                    return value_88
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_89 = local_t2p_l10822_c41f9e0281_82
                            value_90 = _storage._copy_722c8d56560652(value_89, False)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell("focusVisible")
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_91, value_92)
                            _stmt_stack[-1].append(value_93)
                            local_t2p_l10823_a0b2cb8f7b_93 = value_93
                            _roots.scopes[-1].append(local_t2p_l10823_a0b2cb8f7b_93)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_95 = local_t2p_l10823_a0b2cb8f7b_93
                            value_96 = _storage._read_tag_722c8d56560652(value_95, _roots.operands[-1])
                            value_97 = value_96 != 0
                            if value_97:
                                _stmt_stack.append([])
                                try:
                                    value_98 = local_t2p_l10823_a0b2cb8f7b_93
                                    value_99 = _storage._copy_722c8d56560652(value_98, False)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_100)
                                    if value_101:
                                        value_102 = 1.0
                                    else:
                                        value_102 = 0.0
                                    local_t2p_l10821_8e120d9242_53 = value_102
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_103 = local_t2p_l10822_c41f9e0281_82
                            value_104 = _storage._copy_722c8d56560652(value_103, False)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell("preventScroll")
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_105, value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_108)
                            local_t2p_l10820_159e0e23f9_51 = value_109
                        except (_Return, _Thrown) as _stmt_error:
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
                value_110 = local_t2p_l10812_24d7c5932b_0.get()
                _stmt_stack[-1].append(value_110)
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110.get()
                _stmt_stack[-1].append(value_111)
                value_112 = (value_111._fields[9].get() if value_111._addressed & (1 << 9) else value_111._fields[9])
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l10818_2243395a4b_13
                value_114 = local_t2p_l10820_159e0e23f9_51
                value_115 = local_t2p_l10821_8e120d9242_53
                if value_112 is None:
                    raise PortableFault(1, None)
                value_116 = value_112.invoke(value_113, False, value_114, value_115)
                if value_116:
                    _stmt_stack.append([])
                    try:
                        value_117 = local_t2p_l10812_24d7c5932b_0.get()
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = local_t2p_l10818_2243395a4b_13
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_118, value_120)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_122)
                _roots.operands[0].append(value_122)
                return value_122
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_73_e92ae8a77f(state, local_t2p_l10824_192f45419e_0, local_t2p_l10825_9e7af3a71b_1, local_t2p_l10826_93e617a509_2):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_73_e92ae8a77f"
    with state._heap.frame(state, (local_t2p_l10824_192f45419e_0, local_t2p_l10825_9e7af3a71b_1, local_t2p_l10826_93e617a509_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10824_192f45419e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10825_9e7af3a71b_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_focus_ts_data_2400____514f329896(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_3a46a1ec64(state, local_t2p_l10827_5fc2089bfc_0, local_t2p_l10828_54b0df25ff_1) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_3a46a1ec64"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l10827_5fc2089bfc_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
            value_6 = value_5
            if value_5:
                value_7 = local_t2p_l10827_5fc2089bfc_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                value_6 = value_9
            value_10 = value_6
            if value_6:
                value_11 = local_t2p_l10827_5fc2089bfc_0.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = local_t2p_l10828_54b0df25ff_1.get()
                value_15 = value_13 == value_14
                value_10 = value_15
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l10827_5fc2089bfc_0, local_t2p_l10828_54b0df25ff_1, _leaf_result))

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_56aaaeafc1(state, local_t2p_l10829_0fce69e97f_0, local_t2p_l10830_bc43b5d3c6_1, local_t2p_l10831_e8f7b14f69_2, local_t2p_l10832_b58fff1944_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_56aaaeafc1"
    with state._heap.frame(state, (local_t2p_l10829_0fce69e97f_0, local_t2p_l10830_bc43b5d3c6_1, local_t2p_l10831_e8f7b14f69_2, local_t2p_l10832_b58fff1944_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10830_bc43b5d3c6_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10831_e8f7b14f69_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l10833_6cfb666f48_8 = value_8
                _roots.scopes[-1].append(local_t2p_l10833_6cfb666f48_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l10833_6cfb666f48_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 != 0.0
                if value_15:
                    try:
                        value_16 = local_t2p_l10833_6cfb666f48_8
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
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
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                        value_23 = _storage._copy_722c8d56560652(value_22, False)
                        _roots.operands[0].append(value_23)
                        return value_23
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
                value_24 = local_t2p_l10829_0fce69e97f_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l10831_e8f7b14f69_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_t2p_rt_browser_focus_ts_actionDetails_18_ac82f2157b(state, value_25, value_28)
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = len(value_30.cells)
                value_32 = int(value_31) & ((1 << 64) - 1)
                value_33 = float(value_32)
                value_34 = value_33 != 0.0
                if value_34:
                    try:
                        value_35 = local_t2p_l10829_0fce69e97f_0.get()
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        _roots.operands[0].append(value_40)
                        return value_40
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
                value_41 = local_t2p_l10829_0fce69e97f_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10831_e8f7b14f69_2.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = fn_t2p_rt_browser_focus_ts_data_2400____514f329896(state, value_42, value_45)
                _stmt_stack[-1].append(value_46)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                _stmt_stack[-1].append(value_48)
                value_49 = _storage._copy_722c8d56560652(value_48, False)
                _stmt_stack[-1].append(value_49)
                _roots.operands[0].append(value_49)
                return value_49
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d(state, local_t2p_l10834_ffed60aac9_0, local_t2p_l10835_2b3570eda3_1, local_t2p_l10836_349da2ffbe_2, local_t2p_l10837_792074255f_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d = True
    with state._heap.frame(state, (local_t2p_l10834_ffed60aac9_0, local_t2p_l10835_2b3570eda3_1, local_t2p_l10836_349da2ffbe_2, local_t2p_l10837_792074255f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10835_2b3570eda3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10836_349da2ffbe_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l10838_b57b411389_8 = value_8
                _roots.scopes[-1].append(local_t2p_l10838_b57b411389_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l10838_b57b411389_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 != 0.0
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l10838_b57b411389_8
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
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_23)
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
                value_25 = local_t2p_l10834_ffed60aac9_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l10836_349da2ffbe_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_browser_focus_ts_actionDetails_18_ac82f2157b(state, value_26, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l10839_ceb79fd81a_30 = value_30
                _roots.scopes[-1].append(local_t2p_l10839_ceb79fd81a_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l10839_ceb79fd81a_30
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = len(value_33.cells)
                value_35 = int(value_34) & ((1 << 64) - 1)
                value_36 = float(value_35)
                value_37 = value_36 != 0.0
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l10839_ceb79fd81a_30
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = 0.0
                        if math.isnan(value_40):
                            value_40 = 0
                        elif math.isinf(value_40):
                            value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                        else:
                            value_40 = int(value_40)
                        value_41 = int(value_40) & ((1 << 64) - 1)
                        if value_41 < 0 or value_41 >= len(value_39.cells):
                            raise PortableFault(1, None)
                        value_42 = value_39.cells[value_41].get()
                        _stmt_stack[-1].append(value_42)
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_45)
                        _stmt_stack[-1].append(value_46)
                        _roots.operands[0].append(value_46)
                        return value_46
                    except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l10834_ffed60aac9_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10836_349da2ffbe_2.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _storage._copy_722c8d56560652(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = fn_t2p_rt_browser_focus_ts_data_2400____514f329896(state, value_48, value_51)
                _stmt_stack[-1].append(value_52)
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = _Cell(0.0)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_53)
                _stmt_stack[-1].append(value_54)
                _roots.operands[0].append(value_54)
                return value_54
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d(state, local_t2p_l10840_8090ead7e8_0, local_t2p_l10841_0a7330dfaf_1, local_t2p_l10842_407ec8a223_2, local_t2p_l10843_a30a1c652b_3) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d = True
    with state._heap.frame(state, (local_t2p_l10840_8090ead7e8_0, local_t2p_l10841_0a7330dfaf_1, local_t2p_l10842_407ec8a223_2, local_t2p_l10843_a30a1c652b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10842_407ec8a223_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10843_a30a1c652b_3.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l10840_8090ead7e8_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                local_t2p_l10844_a0ac398e88_10 = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_12 = local_t2p_l10844_a0ac398e88_10
                        value_13 = value_12 >= 0.0
                        value_14 = value_13
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_14:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l10844_a0ac398e88_10
                            value_16 = local_t2p_l10843_a30a1c652b_3.get()
                            value_17 = value_15 == value_16
                            if value_17:
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l10840_8090ead7e8_0.get()
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = -(1.0)
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_19, value_21)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_23 = local_t2p_l10841_0a7330dfaf_1.get()
                            _stmt_stack[-1].append(value_23)
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l10844_a0ac398e88_10
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_26, value_28)
                            _stmt_stack[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = (value_30._fields[5].get() if value_30._addressed & (1 << 5) else value_30._fields[5])
                            local_t2p_l10844_a0ac398e88_10 = value_31
                        except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b(state, local_t2p_l10845_d5f4a9a8e8_0, local_t2p_l10846_486d40da46_1, local_t2p_l10847_797a711367_2, local_t2p_l10848_20060bcc3f_3, local_t2p_l10849_780524cd50_4) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b = True
    with state._heap.frame(state, (local_t2p_l10845_d5f4a9a8e8_0, local_t2p_l10846_486d40da46_1, local_t2p_l10847_797a711367_2, local_t2p_l10848_20060bcc3f_3, local_t2p_l10849_780524cd50_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l10847_797a711367_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10848_20060bcc3f_3.get()
                value_8 = local_t2p_l10849_780524cd50_4.get()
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
                value_10 = local_t2p_l10845_d5f4a9a8e8_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                value_13 = value_12 > 0.0
                value_14 = value_13
                if value_13:
                    value_15 = local_t2p_l10849_780524cd50_4.get()
                    value_16 = value_15 == "disabled"
                    value_14 = value_16
                value_17 = value_14
                if value_14:
                    value_18 = local_t2p_l10846_486d40da46_1.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l10845_d5f4a9a8e8_0.get()
                    _stmt_stack[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomControlState_121dcbaa98(state, value_21, value_25)
                    value_27 = value_26 == 1.0
                    value_17 = value_27
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l10845_d5f4a9a8e8_0.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = -(1.0)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_29, value_31)
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_46dc547183(state, local_t2p_l10850_a8ae6f92c5_0, local_t2p_l10851_7e1e7222d4_1):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_46dc547183"
    with state._heap.frame(state, (local_t2p_l10850_a8ae6f92c5_0, local_t2p_l10851_7e1e7222d4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l10852_d93ce72d5d_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l10852_d93ce72d5d_3)
                    value_6 = value_5
                local_t2p_l10853_f4881263e8_6 = value_6
                _roots.scopes[-1].append(local_t2p_l10853_f4881263e8_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l10851_7e1e7222d4_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l10850_a8ae6f92c5_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l10851_7e1e7222d4_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l10853_f4881263e8_6
                    if not isinstance(value_12, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
                    value_16 = _roots.keep(value_12.entries.get(id(value_14)))
                    if value_16 is None:
                        value_17 = value_15
                    else:
                        value_17 = value_16[1]
                    value_18 = _roots.keep(value_17)
                    value_11 = value_18
                else:
                    value_19 = local_t2p_l10853_f4881263e8_6
                    value_11 = value_19
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6(state, local_t2p_l10854_effe6f9b66_0, local_t2p_l10855_75fdf405c5_1, local_t2p_l10856_2764cffd8f_2):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6 = True
    with state._heap.frame(state, (local_t2p_l10854_effe6f9b66_0, local_t2p_l10855_75fdf405c5_1, local_t2p_l10856_2764cffd8f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10854_effe6f9b66_0.get()
                value_5 = value_4 + "Please use the 'new' operator, this DOM object constructor cannot be called as a function."
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_6)
                _stmt_stack[-1].append(value_7)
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591(state, local_t2p_l10857_dd4bfd9edc_0, local_t2p_l10858_d932aa0a48_1, local_t2p_l10859_2cdd1df9d4_2, local_t2p_l10860_ee5f44f2be_3, local_t2p_l10861_f54f13c16c_4, local_t2p_l10862_5b587ac6ae_5, local_t2p_l10863_f8c58c7ad6_6, local_t2p_l10864_891bc29ff8_7):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591, unit_51fda80c043a, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d4a918f8e741, unit_e40210403328, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591 = True
    with state._heap.frame(state, (local_t2p_l10857_dd4bfd9edc_0, local_t2p_l10858_d932aa0a48_1, local_t2p_l10859_2cdd1df9d4_2, local_t2p_l10860_ee5f44f2be_3, local_t2p_l10861_f54f13c16c_4, local_t2p_l10862_5b587ac6ae_5, local_t2p_l10863_f8c58c7ad6_6, local_t2p_l10864_891bc29ff8_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l10864_891bc29ff8_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(1.0)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l10862_5b587ac6ae_5.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_10, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l10864_891bc29ff8_7.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = 0.0
                if math.isnan(value_17):
                    value_17 = 0
                elif math.isinf(value_17):
                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                else:
                    value_17 = int(value_17)
                value_18 = int(value_17) & ((1 << 64) - 1)
                if value_18 < 0 or value_18 >= len(value_16.cells):
                    raise PortableFault(1, None)
                value_19 = value_16.cells[value_18].get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10862_5b587ac6ae_5.get()
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_21, value_23)
                local_t2p_l10865_b64fe3f9c9_24 = value_24
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l10864_891bc29ff8_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(1.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l10866_cb149b2f82_29 = value_29
                _roots.scopes[-1].append(local_t2p_l10866_cb149b2f82_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l10866_cb149b2f82_29
                value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                value_33 = value_32 != 7
                value_34 = value_33
                if value_33:
                    value_35 = local_t2p_l10866_cb149b2f82_29
                    value_36 = _storage._read_tag_722c8d56560652(value_35, _roots.operands[-1])
                    value_37 = value_36 != 0
                    value_34 = value_37
                value_38 = value_34
                if value_34:
                    value_39 = local_t2p_l10866_cb149b2f82_29
                    value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                    value_41 = value_40 != 1
                    value_38 = value_41
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l10862_5b587ac6ae_5.get()
                        value_43 = value_42 + "Expected a dictionary"
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_44)
                        _stmt_stack[-1].append(value_45)
                        _roots.operands[0].append(value_45)
                        return value_45
                    except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l10866_cb149b2f82_29
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("bubbles")
                _stmt_stack[-1].append(value_49)
                value_50 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51)
                local_t2p_l10867_0c46202a24_52 = value_52
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l10866_cb149b2f82_29
                value_55 = _storage._copy_722c8d56560652(value_54, False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("cancelable")
                _stmt_stack[-1].append(value_57)
                value_58 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59)
                local_t2p_l10868_08bb2c0ceb_60 = value_60
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = local_t2p_l10866_cb149b2f82_29
                value_63 = _storage._copy_722c8d56560652(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("composed")
                _stmt_stack[-1].append(value_65)
                value_66 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_67)
                local_t2p_l10869_fdc0eff56e_68 = value_68
            except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l10866_cb149b2f82_29
                value_71 = _storage._copy_722c8d56560652(value_70, False)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("detail")
                _stmt_stack[-1].append(value_73)
                value_74 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToInt32_377934____c93e17ce48(state, value_75)
                local_t2p_l10870_c65f7fe5dd_76 = value_76
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l10866_cb149b2f82_29
                value_79 = _storage._copy_722c8d56560652(value_78, False)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("view")
                _stmt_stack[-1].append(value_81)
                value_82 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                local_t2p_l10871_f68447ed1c_82 = value_82
                _roots.scopes[-1].append(local_t2p_l10871_f68447ed1c_82)
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l10871_f68447ed1c_82
                value_85 = _storage._read_tag_722c8d56560652(value_84, _roots.operands[-1])
                value_86 = value_85 != 0
                value_87 = value_86
                if value_86:
                    value_88 = local_t2p_l10871_f68447ed1c_82
                    value_89 = _storage._read_tag_722c8d56560652(value_88, _roots.operands[-1])
                    value_90 = value_89 != 1
                    value_87 = value_90
                value_91 = value_87
                if value_87:
                    value_92 = local_t2p_l10871_f68447ed1c_82
                    value_93 = _storage._copy_722c8d56560652(value_92, False)
                    _stmt_stack[-1].append(value_93)
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = local_t2p_l10857_dd4bfd9edc_0.get()
                    _stmt_stack[-1].append(value_95)
                    if value_95 is None:
                        raise PortableFault(1, None)
                    value_96 = value_95.get()
                    _stmt_stack[-1].append(value_96)
                    value_97 = (value_96._fields[2].get() if value_96._addressed & (1 << 2) else value_96._fields[2])
                    _stmt_stack[-1].append(value_97)
                    value_98 = _storage._copy_722c8d56560652(value_97, False)
                    _stmt_stack[-1].append(value_98)
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_94, value_99)
                    value_101 = not (value_100)
                    value_91 = value_101
                if value_91:
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l10862_5b587ac6ae_5.get()
                        value_103 = value_102 + "Expected a Window"
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_104)
                        _stmt_stack[-1].append(value_105)
                        _roots.operands[0].append(value_105)
                        return value_105
                    except (_Return, _Thrown) as _stmt_error:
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
                value_106 = local_t2p_l10866_cb149b2f82_29
                value_107 = _storage._copy_722c8d56560652(value_106, False)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("data")
                _stmt_stack[-1].append(value_109)
                value_110 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_108, value_109)
                _stmt_stack[-1].append(value_110)
                local_t2p_l10872_5d776e84cf_110 = value_110
                _roots.scopes[-1].append(local_t2p_l10872_5d776e84cf_110)
            except (_Return, _Thrown) as _stmt_error:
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
                value_112 = local_t2p_l10861_f54f13c16c_4.get()
                value_113 = value_112
                if value_112:
                    value_114 = local_t2p_l10872_5d776e84cf_110
                    value_115 = _storage._read_tag_722c8d56560652(value_114, _roots.operands[-1])
                    value_116 = value_115 == 0
                    value_117 = value_116
                    if not value_116:
                        value_118 = local_t2p_l10872_5d776e84cf_110
                        value_119 = _storage._read_tag_722c8d56560652(value_118, _roots.operands[-1])
                        value_120 = value_119 == 1
                        value_117 = value_120
                    value_113 = value_117
                if value_113:
                    value_122 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                    _stmt_stack[-1].append(value_122)
                    value_121 = value_122
                else:
                    value_123 = local_t2p_l10872_5d776e84cf_110
                    value_124 = _storage._read_tag_722c8d56560652(value_123, _roots.operands[-1])
                    value_125 = value_124 == 0
                    if value_125:
                        value_126 = ""
                    else:
                        value_127 = local_t2p_l10872_5d776e84cf_110
                        value_128 = _storage._copy_722c8d56560652(value_127, False)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l10862_5b587ac6ae_5.get()
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_129, value_131)
                        value_126 = value_132
                    value_133 = _Cell(value_126)
                    _stmt_stack[-1].append(value_133)
                    value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_133)
                    _stmt_stack[-1].append(value_134)
                    value_121 = value_134
                local_t2p_l10873_ab988322a0_134 = value_121
                _roots.scopes[-1].append(local_t2p_l10873_ab988322a0_134)
            except (_Return, _Thrown) as _stmt_error:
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
                value_136 = local_t2p_l10861_f54f13c16c_4.get()
                if value_136:
                    value_138 = local_t2p_l10866_cb149b2f82_29
                    value_139 = _storage._copy_722c8d56560652(value_138, False)
                    _stmt_stack[-1].append(value_139)
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    value_141 = _Cell("dataTransfer")
                    _stmt_stack[-1].append(value_141)
                    value_142 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_140, value_141)
                    _stmt_stack[-1].append(value_142)
                    value_137 = value_142
                else:
                    value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_143)
                    value_137 = value_143
                local_t2p_l10874_8a02f63851_143 = value_137
                _roots.scopes[-1].append(local_t2p_l10874_8a02f63851_143)
            except (_Return, _Thrown) as _stmt_error:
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
                value_145 = local_t2p_l10874_8a02f63851_143
                value_146 = _storage._read_tag_722c8d56560652(value_145, _roots.operands[-1])
                value_147 = value_146 != 1
                value_148 = value_147
                if value_147:
                    value_149 = local_t2p_l10874_8a02f63851_143
                    value_150 = _storage._read_tag_722c8d56560652(value_149, _roots.operands[-1])
                    value_151 = value_150 != 0
                    value_148 = value_151
                if value_148:
                    _stmt_stack.append([])
                    try:
                        value_152 = _Cell("t2p: synthetic input data transfer requires a DataTransfer owner")
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_152)
                        _stmt_stack[-1].append(value_153)
                        _roots.operands[0].append(value_153)
                        return value_153
                    except (_Return, _Thrown) as _stmt_error:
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
                value_154 = local_t2p_l10861_f54f13c16c_4.get()
                if value_154:
                    value_156 = local_t2p_l10866_cb149b2f82_29
                    value_157 = _storage._copy_722c8d56560652(value_156, False)
                    _stmt_stack[-1].append(value_157)
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    value_159 = _Cell("inputType")
                    _stmt_stack[-1].append(value_159)
                    value_160 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_158, value_159)
                    _stmt_stack[-1].append(value_160)
                    value_155 = value_160
                else:
                    value_161 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_161)
                    value_155 = value_161
                local_t2p_l10875_87a4349e36_161 = value_155
                _roots.scopes[-1].append(local_t2p_l10875_87a4349e36_161)
            except (_Return, _Thrown) as _stmt_error:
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
                value_163 = local_t2p_l10875_87a4349e36_161
                value_164 = _storage._read_tag_722c8d56560652(value_163, _roots.operands[-1])
                value_165 = value_164 == 0
                if value_165:
                    value_166 = ""
                else:
                    value_167 = local_t2p_l10875_87a4349e36_161
                    value_168 = _storage._copy_722c8d56560652(value_167, False)
                    _stmt_stack[-1].append(value_168)
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = local_t2p_l10862_5b587ac6ae_5.get()
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_169, value_171)
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = fn_t2p_rt_browser_focus_ts_inputOperation_9_a4e804bdc7(state, value_173)
                    value_166 = value_174
                local_t2p_l10876_b3fc0e1772_174 = value_166
            except (_Return, _Thrown) as _stmt_error:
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
                value_176 = local_t2p_l10861_f54f13c16c_4.get()
                value_177 = value_176
                if value_176:
                    value_178 = local_t2p_l10866_cb149b2f82_29
                    value_179 = _storage._copy_722c8d56560652(value_178, False)
                    _stmt_stack[-1].append(value_179)
                    value_180 = _Cell(value_179)
                    _stmt_stack[-1].append(value_180)
                    value_181 = _Cell("isComposing")
                    _stmt_stack[-1].append(value_181)
                    value_182 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_180, value_181)
                    _stmt_stack[-1].append(value_182)
                    value_183 = _Cell(value_182)
                    _stmt_stack[-1].append(value_183)
                    value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_183)
                    value_177 = value_184
                local_t2p_l10877_afbc49bfc6_184 = value_177
            except (_Return, _Thrown) as _stmt_error:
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
                value_186 = local_t2p_l10861_f54f13c16c_4.get()
                if value_186:
                    value_188 = local_t2p_l10866_cb149b2f82_29
                    value_189 = _storage._copy_722c8d56560652(value_188, False)
                    _stmt_stack[-1].append(value_189)
                    value_190 = _Cell(value_189)
                    _stmt_stack[-1].append(value_190)
                    value_191 = _Cell("targetRanges")
                    _stmt_stack[-1].append(value_191)
                    value_192 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_190, value_191)
                    _stmt_stack[-1].append(value_192)
                    value_187 = value_192
                else:
                    value_193 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_193)
                    value_187 = value_193
                local_t2p_l10878_c109885729_193 = value_187
                _roots.scopes[-1].append(local_t2p_l10878_c109885729_193)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_195 = _Vector([], 0)
                        local_t2p_l10879_9fffb55621_195 = _roots.bind(_Cell(value_195))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_197 = _roots.keep(local_t2p_l10879_9fffb55621_195)
                    value_198 = value_197
                local_t2p_l10880_1d27a175cd_198 = value_198
                _roots.scopes[-1].append(local_t2p_l10880_1d27a175cd_198)
            except (_Return, _Thrown) as _stmt_error:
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
                value_200 = local_t2p_l10878_c109885729_193
                value_201 = _storage._read_tag_722c8d56560652(value_200, _roots.operands[-1])
                value_202 = value_201 != 0
                if value_202:
                    _stmt_stack.append([])
                    try:
                        value_203 = local_t2p_l10878_c109885729_193
                        value_204 = _storage._copy_722c8d56560652(value_203, False)
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_205)
                        value_207 = not (value_206)
                        if value_207:
                            _stmt_stack.append([])
                            try:
                                value_208 = _Cell("t2p: input event requires a StaticRange sequence")
                                _stmt_stack[-1].append(value_208)
                                value_209 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_208)
                                _stmt_stack[-1].append(value_209)
                                _roots.operands[0].append(value_209)
                                return value_209
                            except (_Return, _Thrown) as _stmt_error:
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
                        try:
                            local_t2p_l10881_c4d7cbd4b9_209 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                with _roots.heap.statement_context:
                                    value_211 = local_t2p_l10881_c4d7cbd4b9_209
                                    value_212 = local_t2p_l10878_c109885729_193
                                    value_213 = _storage._copy_722c8d56560652(value_212, False)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_214)
                                    value_216 = value_211 < value_215
                                    value_217 = value_216
                                if not value_217:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_218 = local_t2p_l10880_1d27a175cd_198
                                        if value_218 is None:
                                            raise PortableFault(1, None)
                                        value_219 = value_218.get()
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = local_t2p_l10859_2cdd1df9d4_2.get()
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = _Cell(value_220)
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = local_t2p_l10878_c109885729_193
                                        value_223 = _storage._copy_722c8d56560652(value_222, False)
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = _Cell(value_223)
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = local_t2p_l10881_c4d7cbd4b9_209
                                        value_226 = _Cell(value_225)
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_224, value_226)
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = _Cell(value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314(state, value_221, value_228)
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = value_219.capacity
                                        try:
                                            value_219.cells.append(_Cell(value_229))
                                            value_231 = len(value_219.cells)
                                            value_219.capacity = value_230 if value_231 <= value_230 else max(value_231, max(1, value_230 * 2))
                                            if value_219.capacity != value_230:
                                                value_219.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_232 = local_t2p_l10881_c4d7cbd4b9_209
                                        value_233 = value_232 + 1.0
                                        local_t2p_l10881_c4d7cbd4b9_209 = value_233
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
                value_234 = local_t2p_l10857_dd4bfd9edc_0.get()
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = local_t2p_l10860_ee5f44f2be_3.get()
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = local_t2p_l10865_b64fe3f9c9_24
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = local_t2p_l10867_0c46202a24_52
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = local_t2p_l10868_08bb2c0ceb_60
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = local_t2p_l10869_fdc0eff56e_68
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell(False)
                _stmt_stack[-1].append(value_246)
                value_247 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_235, value_237, value_239, value_241, value_243, value_245, value_246)
                _stmt_stack[-1].append(value_247)
                local_t2p_l10882_943786f3d6_247 = value_247
                _roots.scopes[-1].append(local_t2p_l10882_943786f3d6_247)
            except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_249 = local_t2p_l10860_ee5f44f2be_3.get()
                                value_250 = local_t2p_l10880_1d27a175cd_198
                                value_251 = local_t2p_l10873_ab988322a0_134
                                value_252 = _storage._copy_722c8d56560652(value_251, False)
                                _stmt_stack[-1].append(value_252)
                                value_253 = local_t2p_l10877_afbc49bfc6_184
                                value_254 = local_t2p_l10876_b3fc0e1772_174
                                value_255 = local_t2p_l10871_f68447ed1c_82
                                value_256 = _storage._read_tag_722c8d56560652(value_255, _roots.operands[-1])
                                value_257 = value_256 == 0
                                if value_257:
                                    value_259 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                                    _stmt_stack[-1].append(value_259)
                                    value_258 = value_259
                                else:
                                    value_260 = local_t2p_l10871_f68447ed1c_82
                                    value_261 = _storage._copy_722c8d56560652(value_260, False)
                                    _stmt_stack[-1].append(value_261)
                                    value_258 = value_261
                                value_262 = local_t2p_l10870_c65f7fe5dd_76
                                value_263 = _roots.keep(Type_t2p_rt_browser_focus_ts_EditorDetails_90_f02112c59e(value_250, value_249, value_252, value_253, value_254, value_258, value_262))
                                local_t2p_l10883_ee2b26bcef_263 = _roots.bind(_Cell(value_263))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_265 = _roots.keep(local_t2p_l10883_ee2b26bcef_263)
                            value_266 = value_265
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = _roots.keep(_Vector([value_267], 1))
                        local_t2p_l10884_b1c11eb086_268 = _roots.bind(_Cell(value_268))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_270 = _roots.keep(local_t2p_l10884_b1c11eb086_268)
                    value_271 = value_270
                local_t2p_l10885_468a8fc3fa_271 = value_271
                _roots.scopes[-1].append(local_t2p_l10885_468a8fc3fa_271)
            except (_Return, _Thrown) as _stmt_error:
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
                value_273 = local_t2p_l10882_943786f3d6_247
                if value_273 is None:
                    raise PortableFault(1, None)
                value_274 = value_273.get()
                _stmt_stack[-1].append(value_274)
                value_275 = (value_274._fields[3].get() if value_274._addressed & (1 << 3) else value_274._fields[3])
                _stmt_stack[-1].append(value_275)
                value_276 = _storage._read_tag_722c8d56560652(value_275, _roots.operands[-1])
                value_277 = value_276 == 7
                value_278 = value_277
                if value_277:
                    value_279 = local_t2p_l10863_f8c58c7ad6_6.get()
                    _stmt_stack[-1].append(value_279)
                    value_280 = _storage._read_tag_722c8d56560652(value_279, _roots.operands[-1])
                    value_281 = value_280 == 7
                    value_278 = value_281
                if value_278:
                    try:
                        value_282 = None
                        try:
                            value_284 = local_t2p_l10882_943786f3d6_247
                            if value_284 is None:
                                raise PortableFault(1, None)
                            value_285 = value_284.get()
                            value_286 = (value_285._fields[3].get() if value_285._addressed & (1 << 3) else value_285._fields[3])
                            if value_286.tag != 7:
                                raise PortableFault(1, None)
                            value_287 = value_286._read(0)
                            if value_287 is None:
                                raise PortableFault(1, None)
                            value_288 = value_287.get()
                            value_283 = value_288
                        except PortableFault as value_289:
                            value_282 = value_289
                            value_283 = None
                        value_290 = local_t2p_l10863_f8c58c7ad6_6.get()
                        if value_290.tag != 7:
                            raise PortableFault(1, None)
                        value_291 = value_290._read(0)
                        if value_291 is None:
                            raise PortableFault(1, None)
                        value_292 = value_291.get()
                        value_293 = (value_292._fields[0].get() if value_292._addressed & (1 << 0) else value_292._fields[0])
                        value_294 = _storage._copy_722c8d56560652(value_293, False)
                        if value_282 is not None:
                            raise value_282
                        value_283._cell(0).value = _storage._store_722c8d56560652(value_283._cell(0).value, value_294)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_295 = local_t2p_l10858_d932aa0a48_1.get()
                        _stmt_stack[-1].append(value_295)
                        value_296 = local_t2p_l10882_943786f3d6_247
                        if value_296 is None:
                            raise PortableFault(1, None)
                        value_297 = value_296.get()
                        _stmt_stack[-1].append(value_297)
                        value_298 = (value_297._fields[3].get() if value_297._addressed & (1 << 3) else value_297._fields[3])
                        _stmt_stack[-1].append(value_298)
                        if value_298.tag != 7:
                            raise PortableFault(1, None)
                        value_299 = value_298._read(0)
                        _stmt_stack[-1].append(value_299)
                        value_300 = local_t2p_l10885_468a8fc3fa_271
                        if not isinstance(value_295, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_295.check(state._heap, value_299, 1, "t2p: invalid weak-table handle")
                        value_295.set_entry(value_299, value_300)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_301 = local_t2p_l10882_943786f3d6_247
                if value_301 is None:
                    raise PortableFault(1, None)
                value_302 = value_301.get()
                value_303 = (value_302._fields[3].get() if value_302._addressed & (1 << 3) else value_302._fields[3])
                value_304 = _storage._copy_722c8d56560652(value_303, False)
                _roots.operands[0].append(value_304)
                return value_304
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf(state, local_t2p_l10886_994b6d1cb0_0, local_t2p_l10887_ee1f6b2b48_1, local_t2p_l10888_49c9cb3f54_2, local_t2p_l10889_de1c4b58c0_3, local_t2p_l10890_74ae902fd9_4, local_t2p_l10891_b38cd4f3c5_5):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf, unit_51fda80c043a, unit_c5fed1039dd5, unit_de618a50001c, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf = True
    with state._heap.frame(state, (local_t2p_l10886_994b6d1cb0_0, local_t2p_l10887_ee1f6b2b48_1, local_t2p_l10888_49c9cb3f54_2, local_t2p_l10889_de1c4b58c0_3, local_t2p_l10890_74ae902fd9_4, local_t2p_l10891_b38cd4f3c5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l10887_ee1f6b2b48_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l10890_74ae902fd9_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_10 = value_7.invoke(value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l10892_dee292d8d0_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l10892_dee292d8d0_10.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 == 0.0
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l10892_dee292d8d0_10.get()
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = 0.0
                    if math.isnan(value_21):
                        value_21 = 0
                    elif math.isinf(value_21):
                        value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                    else:
                        value_21 = int(value_21)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    if value_22 < 0 or value_22 >= len(value_20.cells):
                        raise PortableFault(1, None)
                    value_23 = value_20.cells[value_22].get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                    value_26 = local_t2p_l10888_49c9cb3f54_2.get()
                    value_27 = value_25 != value_26
                    value_18 = value_27
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_28 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_28)
                        _stmt_stack[-1].append(value_29)
                        _roots.operands[0].append(value_29)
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
                value_30 = local_t2p_l10889_de1c4b58c0_3.get()
                value_31 = value_30 == "data"
                if value_31:
                    try:
                        value_32 = local_t2p_l10892_dee292d8d0_10.get()
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        value_34 = 0.0
                        if math.isnan(value_34):
                            value_34 = 0
                        elif math.isinf(value_34):
                            value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                        else:
                            value_34 = int(value_34)
                        value_35 = int(value_34) & ((1 << 64) - 1)
                        if value_35 < 0 or value_35 >= len(value_33.cells):
                            raise PortableFault(1, None)
                        value_36 = value_33.cells[value_35].get()
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _roots.operands[0].append(value_39)
                        return value_39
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
                value_40 = local_t2p_l10889_de1c4b58c0_3.get()
                value_41 = value_40 == "inputType"
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l10892_dee292d8d0_10.get()
                        _stmt_stack[-1].append(value_42)
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        _stmt_stack[-1].append(value_43)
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
                        value_46 = value_43.cells[value_45].get()
                        _stmt_stack[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = (value_47._fields[4].get() if value_47._addressed & (1 << 4) else value_47._fields[4])
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        _roots.operands[0].append(value_50)
                        return value_50
                    except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l10889_de1c4b58c0_3.get()
                value_52 = value_51 == "isComposing"
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l10892_dee292d8d0_10.get()
                        _stmt_stack[-1].append(value_53)
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = 0.0
                        if math.isnan(value_55):
                            value_55 = 0
                        elif math.isinf(value_55):
                            value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                        else:
                            value_55 = int(value_55)
                        value_56 = int(value_55) & ((1 << 64) - 1)
                        if value_56 < 0 or value_56 >= len(value_54.cells):
                            raise PortableFault(1, None)
                        value_57 = value_54.cells[value_56].get()
                        _stmt_stack[-1].append(value_57)
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = (value_58._fields[3].get() if value_58._addressed & (1 << 3) else value_58._fields[3])
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_60)
                        _stmt_stack[-1].append(value_61)
                        _roots.operands[0].append(value_61)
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
            with _roots.heap.statement_context:
                value_62 = local_t2p_l10889_de1c4b58c0_3.get()
                value_63 = value_62 == "getTargetRanges"
                if value_63:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_64 = _Vector([], 0)
                                    local_t2p_l10893_c686dd6126_64 = _roots.bind(_Cell(value_64))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_66 = _roots.keep(local_t2p_l10893_c686dd6126_64)
                                value_67 = value_66
                            local_t2p_l10894_94321ca88a_67 = _roots.bind(_Cell(value_67))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l10895_21ae8980c0_68 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_70 = local_t2p_l10895_21ae8980c0_68
                                        value_71 = local_t2p_l10892_dee292d8d0_10.get()
                                        if value_71 is None:
                                            raise PortableFault(1, None)
                                        value_72 = value_71.get()
                                        value_73 = 0.0
                                        if math.isnan(value_73):
                                            value_73 = 0
                                        elif math.isinf(value_73):
                                            value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                        else:
                                            value_73 = int(value_73)
                                        value_74 = int(value_73) & ((1 << 64) - 1)
                                        if value_74 < 0 or value_74 >= len(value_72.cells):
                                            raise PortableFault(1, None)
                                        value_75 = value_72.cells[value_74].get()
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_76 = value_75.get()
                                        value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                        if value_77 is None:
                                            raise PortableFault(1, None)
                                        value_78 = value_77.get()
                                        value_79 = len(value_78.cells)
                                        value_80 = int(value_79) & ((1 << 64) - 1)
                                        value_81 = float(value_80)
                                        value_82 = value_70 < value_81
                                        value_83 = value_82
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_83:
                                        break
                                    try:
                                        def value_84():
                                            nonlocal local_t2p_l10895_21ae8980c0_68
                                            with _roots.heap.statement_context:
                                                value_85 = local_t2p_l10894_94321ca88a_67.get()
                                                _stmt_stack[-1].append(value_85)
                                                if value_85 is None:
                                                    raise PortableFault(1, None)
                                                value_86 = value_85.get()
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = local_t2p_l10886_994b6d1cb0_0.get()
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = _Cell(value_87)
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = local_t2p_l10892_dee292d8d0_10.get()
                                                _stmt_stack[-1].append(value_89)
                                                if value_89 is None:
                                                    raise PortableFault(1, None)
                                                value_90 = value_89.get()
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = 0.0
                                                if math.isnan(value_91):
                                                    value_91 = 0
                                                elif math.isinf(value_91):
                                                    value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                                else:
                                                    value_91 = int(value_91)
                                                value_92 = int(value_91) & ((1 << 64) - 1)
                                                if value_92 < 0 or value_92 >= len(value_90.cells):
                                                    raise PortableFault(1, None)
                                                value_93 = value_90.cells[value_92].get()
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
                                                value_97 = local_t2p_l10895_21ae8980c0_68
                                                value_98 = value_97
                                                if math.isnan(value_98):
                                                    value_98 = 0
                                                elif math.isinf(value_98):
                                                    value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                                                else:
                                                    value_98 = int(value_98)
                                                value_99 = int(value_98) & ((1 << 64) - 1)
                                                if value_99 < 0 or value_99 >= len(value_96.cells):
                                                    raise PortableFault(1, None)
                                                value_100 = value_96.cells[value_99].get()
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = _storage._copy_722c8d56560652(value_100, False)
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell(value_101)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314(state, value_88, value_102)
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = value_86.capacity
                                                try:
                                                    value_86.cells.append(_Cell(value_103))
                                                    value_105 = len(value_86.cells)
                                                    value_86.capacity = value_104 if value_105 <= value_104 else max(value_105, max(1, value_104 * 2))
                                                    if value_86.capacity != value_104:
                                                        value_86.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_84()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_106():
                                            nonlocal local_t2p_l10895_21ae8980c0_68
                                            try:
                                                value_107 = local_t2p_l10895_21ae8980c0_68
                                                value_108 = value_107 + 1.0
                                                local_t2p_l10895_21ae8980c0_68 = value_108
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_106()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_109 = local_t2p_l10894_94321ca88a_67.get()
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_110)
                            _stmt_stack[-1].append(value_111)
                            _roots.operands[0].append(value_111)
                            return value_111
                        except (_Return, _Thrown) as _stmt_error:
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
                value_112 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                _stmt_stack[-1].append(value_112)
                _roots.operands[0].append(value_112)
                return value_112
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_812cac8f5d(state, local_t2p_l10896_a85ff7c7e3_0, local_t2p_l10897_46b22aabb6_1, local_t2p_l10898_ce731c9f32_2, local_t2p_l10899_7d35f98965_3) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_812cac8f5d"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l10896_a85ff7c7e3_0, local_t2p_l10897_46b22aabb6_1, local_t2p_l10898_ce731c9f32_2, local_t2p_l10899_7d35f98965_3, _leaf_result))

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978(state, local_t2p_l10900_b9635a1abe_0, local_t2p_l10901_2b13803d57_1, local_t2p_l10902_b17dac42ef_2, local_t2p_l10903_d6574960b8_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978, unit_557cc4ea44b0, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978 = True
    with state._heap.frame(state, (local_t2p_l10900_b9635a1abe_0, local_t2p_l10901_2b13803d57_1, local_t2p_l10902_b17dac42ef_2, local_t2p_l10903_d6574960b8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10901_2b13803d57_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10902_b17dac42ef_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("Document")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_6, value_9, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l10900_b9635a1abe_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                if value_14:
                    value_15 = "visible"
                else:
                    value_15 = "hidden"
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3(state, local_t2p_l10904_26407622bd_0, local_t2p_l10905_6b0dd99b99_1, local_t2p_l10906_6955f6c64a_2, local_t2p_l10907_5ccfd1d1ec_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3, unit_557cc4ea44b0, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3 = True
    with state._heap.frame(state, (local_t2p_l10904_26407622bd_0, local_t2p_l10905_6b0dd99b99_1, local_t2p_l10906_6955f6c64a_2, local_t2p_l10907_5ccfd1d1ec_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10905_6b0dd99b99_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10906_6955f6c64a_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("Document")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_6, value_9, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l10904_26407622bd_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                value_15 = not (value_14)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b(state, local_t2p_l10908_1ce8aa65f4_0, local_t2p_l10909_4fea027284_1, local_t2p_l10910_2f257e9f0c_2, local_t2p_l10911_e1a1b93a49_3, local_t2p_l10912_25aaa21389_4, local_t2p_l10913_31cf8a4755_5) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b, unit_bc6bfd611a40, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b = True
    with state._heap.frame(state, (local_t2p_l10908_1ce8aa65f4_0, local_t2p_l10909_4fea027284_1, local_t2p_l10910_2f257e9f0c_2, local_t2p_l10911_e1a1b93a49_3, local_t2p_l10912_25aaa21389_4, local_t2p_l10913_31cf8a4755_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l10911_e1a1b93a49_3.get()
                if value_7:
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
                value_8 = local_t2p_l10908_1ce8aa65f4_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                value_11 = not (value_10)
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l10908_1ce8aa65f4_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l10910_2f257e9f0c_2.get()
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_14, value_16)
                    value_18 = not (value_17)
                    value_12 = value_18
                value_19 = value_12
                if not value_12:
                    value_20 = local_t2p_l10909_4fea027284_1.get()
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l10910_2f257e9f0c_2.get()
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomControlState_121dcbaa98(state, value_23, value_25)
                    value_27 = value_26 == 1.0
                    value_19 = value_27
                if value_19:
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
                value_28 = local_t2p_l10910_2f257e9f0c_2.get()
                local_t2p_l10914_a0b38e57ea_28 = value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_30 = local_t2p_l10914_a0b38e57ea_28
                        value_31 = value_30 > 0.0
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
                            value_33 = local_t2p_l10909_4fea027284_1.get()
                            _stmt_stack[-1].append(value_33)
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l10914_a0b38e57ea_28
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("hidden")
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_36, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = value_40.tag
                            value_42 = value_41 != 1
                            value_43 = value_42
                            if not value_42:
                                value_44 = local_t2p_l10909_4fea027284_1.get()
                                _stmt_stack[-1].append(value_44)
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l10914_a0b38e57ea_28
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell("inert")
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_47, value_49, value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = value_51.tag
                                value_53 = value_52 != 1
                                value_43 = value_53
                            if value_43:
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
                            value_54 = local_t2p_l10909_4fea027284_1.get()
                            _stmt_stack[-1].append(value_54)
                            if value_54 is None:
                                raise PortableFault(1, None)
                            value_55 = value_54.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l10914_a0b38e57ea_28
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_57, value_59)
                            _stmt_stack[-1].append(value_60)
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = (value_61._fields[5].get() if value_61._addressed & (1 << 5) else value_61._fields[5])
                            local_t2p_l10914_a0b38e57ea_28 = value_62
                        except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l10909_4fea027284_1.get()
                _stmt_stack[-1].append(value_63)
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _stmt_stack[-1].append(value_64)
                value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l10910_2f257e9f0c_2.get()
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_66, value_68)
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
                local_t2p_l10915_33de990a5b_71 = value_71
            except (_Return, _Thrown) as _stmt_error:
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
                value_73 = local_t2p_l10915_33de990a5b_71
                value_74 = value_73 == "button"
                value_75 = value_74
                if not value_74:
                    value_76 = local_t2p_l10915_33de990a5b_71
                    value_77 = value_76 == "input"
                    value_75 = value_77
                value_78 = value_75
                if not value_75:
                    value_79 = local_t2p_l10915_33de990a5b_71
                    value_80 = value_79 == "textarea"
                    value_78 = value_80
                value_81 = value_78
                if not value_78:
                    value_82 = local_t2p_l10915_33de990a5b_71
                    value_83 = value_82 == "select"
                    value_81 = value_83
                value_84 = value_81
                if not value_81:
                    value_85 = local_t2p_l10909_4fea027284_1.get()
                    _stmt_stack[-1].append(value_85)
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = local_t2p_l10910_2f257e9f0c_2.get()
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, value_86, value_88)
                    value_84 = value_89
                value_90 = value_84
                if not value_84:
                    value_91 = local_t2p_l10909_4fea027284_1.get()
                    _stmt_stack[-1].append(value_91)
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91.get()
                    _stmt_stack[-1].append(value_92)
                    value_93 = (value_92._fields[0].get() if value_92._addressed & (1 << 0) else value_92._fields[0])
                    _stmt_stack[-1].append(value_93)
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = local_t2p_l10910_2f257e9f0c_2.get()
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = _Cell("tabindex")
                    _stmt_stack[-1].append(value_97)
                    value_98 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_94, value_96, value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = value_98.tag
                    value_100 = value_99 == 4
                    value_90 = value_100
                value_101 = value_90
                if not value_90:
                    value_102 = local_t2p_l10915_33de990a5b_71
                    value_103 = value_102 == "a"
                    value_104 = value_103
                    if value_103:
                        value_105 = local_t2p_l10909_4fea027284_1.get()
                        _stmt_stack[-1].append(value_105)
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_106 = value_105.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = (value_106._fields[0].get() if value_106._addressed & (1 << 0) else value_106._fields[0])
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = local_t2p_l10910_2f257e9f0c_2.get()
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell("href")
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_108, value_110, value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = value_112.tag
                        value_114 = value_113 == 4
                        value_104 = value_114
                    value_101 = value_104
                return value_101
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e(state, local_t2p_l10916_3df2fe3a8d_0, local_t2p_l10917_a1ef680eac_1):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e, unit_6ae9d39a37b1, unit_b33da46ed721, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e = True
    with state._heap.frame(state, (local_t2p_l10916_3df2fe3a8d_0, local_t2p_l10917_a1ef680eac_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10916_3df2fe3a8d_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10916_3df2fe3a8d_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_6, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l10917_a1ef680eac_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_15, value_17)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_19)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4(state, local_t2p_l10918_281c953dac_0, local_t2p_l10919_1311bf2786_1, local_t2p_l10920_8c7348a692_2):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4 = True
    with state._heap.frame(state, (local_t2p_l10918_281c953dac_0, local_t2p_l10919_1311bf2786_1, local_t2p_l10920_8c7348a692_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10918_281c953dac_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10919_1311bf2786_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_focus_ts_actionDetails_18_ac82f2157b(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l10921_8f712997ab_9 = value_9
                _roots.scopes[-1].append(local_t2p_l10921_8f712997ab_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l10921_8f712997ab_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_15 != 0.0
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l10921_8f712997ab_9
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = 0.0
                        if math.isnan(value_19):
                            value_19 = 0
                        elif math.isinf(value_19):
                            value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                        else:
                            value_19 = int(value_19)
                        value_20 = int(value_19) & ((1 << 64) - 1)
                        if value_20 < 0 or value_20 >= len(value_18.cells):
                            raise PortableFault(1, None)
                        value_21 = value_18.cells[value_20].get()
                        _stmt_stack[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[4].get() if value_22._addressed & (1 << 4) else value_22._fields[4])
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
                    except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l10919_1311bf2786_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                value_28 = value_27 == 7
                if value_28:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_29 = _Vector([], 0)
                                    local_t2p_l10922_b2b7e896ac_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_31 = _roots.keep(local_t2p_l10922_b2b7e896ac_29)
                                value_32 = value_31
                            local_t2p_l10923_41c8c39b42_32 = value_32
                            _roots.scopes[-1].append(local_t2p_l10923_41c8c39b42_32)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_34 = local_t2p_l10918_281c953dac_0.get()
                            _stmt_stack[-1].append(value_34)
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = (value_35._fields[7].get() if value_35._addressed & (1 << 7) else value_35._fields[7])
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l10919_1311bf2786_1.get()
                            _stmt_stack[-1].append(value_37)
                            if value_37.tag != 7:
                                raise PortableFault(1, None)
                            value_38 = value_37._read(0)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l10923_41c8c39b42_32
                            if not isinstance(value_36, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_36.check(state._heap, value_38, 1, "t2p: invalid weak-table handle")
                            value_40 = _roots.keep(value_36.entries.get(id(value_38)))
                            if value_40 is None:
                                value_41 = value_39
                            else:
                                value_41 = value_40[1]
                            value_42 = _roots.keep(value_41)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = len(value_43.cells)
                            value_45 = int(value_44) & ((1 << 64) - 1)
                            value_46 = float(value_45)
                            value_47 = value_46 != 0.0
                            value_48 = value_47
                            if not value_47:
                                value_49 = local_t2p_l10918_281c953dac_0.get()
                                _stmt_stack[-1].append(value_49)
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = (value_50._fields[6].get() if value_50._addressed & (1 << 6) else value_50._fields[6])
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l10919_1311bf2786_1.get()
                                _stmt_stack[-1].append(value_52)
                                if value_52.tag != 7:
                                    raise PortableFault(1, None)
                                value_53 = value_52._read(0)
                                _stmt_stack[-1].append(value_53)
                                value_54 = state.global_t2p_rt_browser_focus_ts_missing_1490____1c087482c2.get()
                                _stmt_stack[-1].append(value_54)
                                if not isinstance(value_51, _WeakMap):
                                    raise PortableFault(1, "t2p: invalid weak-table handle")
                                value_51.check(state._heap, value_53, 1, "t2p: invalid weak-table handle")
                                value_55 = _roots.keep(value_51.entries.get(id(value_53)))
                                if value_55 is None:
                                    value_56 = value_54
                                else:
                                    value_56 = value_55[1]
                                value_57 = _roots.keep(value_56)
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = len(value_58.cells)
                                value_60 = int(value_59) & ((1 << 64) - 1)
                                value_61 = float(value_60)
                                value_62 = value_61 != 0.0
                                value_48 = value_62
                            if value_48:
                                _stmt_stack.append([])
                                try:
                                    value_63 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_63)
                                    _stmt_stack[-1].append(value_64)
                                    _roots.operands[0].append(value_64)
                                    return value_64
                                except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_65 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_65)
                value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_65)
                _stmt_stack[-1].append(value_66)
                _roots.operands[0].append(value_66)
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d(state, local_t2p_l10924_e1dfb0fd92_0, local_t2p_l10925_3d453508ab_1, local_t2p_l10926_87ca5ced5c_2, local_t2p_l10927_27a1a363d1_3, local_t2p_l10928_ce20754676_4):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d, unit_c5fed1039dd5, unit_d4a918f8e741, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d = True
    with state._heap.frame(state, (local_t2p_l10924_e1dfb0fd92_0, local_t2p_l10925_3d453508ab_1, local_t2p_l10926_87ca5ced5c_2, local_t2p_l10927_27a1a363d1_3, local_t2p_l10928_ce20754676_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l10924_e1dfb0fd92_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l10927_27a1a363d1_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_focus_ts_actionDetails_18_ac82f2157b(state, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l10929_74dbb828bc_11 = value_11
                _roots.scopes[-1].append(local_t2p_l10929_74dbb828bc_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l10929_74dbb828bc_11
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = len(value_14.cells)
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = float(value_16)
                value_18 = value_17 == 0.0
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19)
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
            try:
                value_21 = local_t2p_l10929_74dbb828bc_11
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = 0.0
                if math.isnan(value_23):
                    value_23 = 0
                elif math.isinf(value_23):
                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                else:
                    value_23 = int(value_23)
                value_24 = int(value_23) & ((1 << 64) - 1)
                if value_24 < 0 or value_24 >= len(value_22.cells):
                    raise PortableFault(1, None)
                value_25 = value_22.cells[value_24].get()
                local_t2p_l10930_cdb293f558_25 = value_25
                _roots.scopes[-1].append(local_t2p_l10930_cdb293f558_25)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l10930_cdb293f558_25
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                value_30 = local_t2p_l10925_3d453508ab_1.get()
                value_31 = value_29 != value_30
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l10925_3d453508ab_1.get()
                    value_34 = value_33 == "MouseEvent"
                    value_35 = value_34
                    if value_34:
                        value_36 = local_t2p_l10930_cdb293f558_25
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                        value_39 = value_38 == "PointerEvent"
                        value_35 = value_39
                    value_40 = not (value_35)
                    value_32 = value_40
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_41 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_41)
                        _stmt_stack[-1].append(value_42)
                        _roots.operands[0].append(value_42)
                        return value_42
                    except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l10926_87ca5ced5c_2.get()
                value_44 = value_43 == "getModifierState"
                if value_44:
                    try:
                        value_45 = local_t2p_l10925_3d453508ab_1.get()
                        value_46 = "Failed to execute 'getModifierState' on '" + value_45
                        value_47 = value_46 + "': "
                        local_t2p_l10931_6d97256fc1_47 = value_47
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l10928_ce20754676_4.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(1.0)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l10931_6d97256fc1_47
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_50, value_51, value_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l10930_cdb293f558_25
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = (value_56._fields[6].get() if value_56._addressed & (1 << 6) else value_56._fields[6])
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l10928_ce20754676_4.get()
                        _stmt_stack[-1].append(value_59)
                        if value_59 is None:
                            raise PortableFault(1, None)
                        value_60 = value_59.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = 0.0
                        if math.isnan(value_61):
                            value_61 = 0
                        elif math.isinf(value_61):
                            value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                        else:
                            value_61 = int(value_61)
                        value_62 = int(value_61) & ((1 << 64) - 1)
                        if value_62 < 0 or value_62 >= len(value_60.cells):
                            raise PortableFault(1, None)
                        value_63 = value_60.cells[value_62].get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _storage._copy_722c8d56560652(value_63, False)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l10931_6d97256fc1_47
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_65, value_67)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = fn_t2p_rt_browser_focus_ts_modifier_18430___a42ecf150b(state, value_58, value_69)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        _roots.operands[0].append(value_72)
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
                value_73 = local_t2p_l10926_87ca5ced5c_2.get()
                value_74 = value_73 == "shiftKey"
                value_75 = value_74
                if not value_74:
                    value_76 = local_t2p_l10926_87ca5ced5c_2.get()
                    value_77 = value_76 == "metaKey"
                    value_75 = value_77
                value_78 = value_75
                if not value_75:
                    value_79 = local_t2p_l10926_87ca5ced5c_2.get()
                    value_80 = value_79 == "altKey"
                    value_78 = value_80
                value_81 = value_78
                if not value_78:
                    value_82 = local_t2p_l10926_87ca5ced5c_2.get()
                    value_83 = value_82 == "ctrlKey"
                    value_81 = value_83
                if value_81:
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l10930_cdb293f558_25
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = (value_85._fields[6].get() if value_85._addressed & (1 << 6) else value_85._fields[6])
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l10926_87ca5ced5c_2.get()
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = fn_t2p_rt_browser_focus_ts_modifier_18430___a42ecf150b(state, value_87, value_89)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_91)
                        _stmt_stack[-1].append(value_92)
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
                value_93 = local_t2p_l10926_87ca5ced5c_2.get()
                value_94 = value_93 == "key"
                value_95 = value_94
                if not value_94:
                    value_96 = local_t2p_l10926_87ca5ced5c_2.get()
                    value_97 = value_96 == "code"
                    value_95 = value_97
                if value_95:
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l10930_cdb293f558_25
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = (value_99._fields[3].get() if value_99._addressed & (1 << 3) else value_99._fields[3])
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_101)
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
                value_103 = local_t2p_l10926_87ca5ced5c_2.get()
                value_104 = value_103 == "keyCode"
                if value_104:
                    _stmt_stack.append([])
                    try:
                        value_105 = local_t2p_l10930_cdb293f558_25
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_106 = value_105.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = (value_106._fields[4].get() if value_106._addressed & (1 << 4) else value_106._fields[4])
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_108)
                        _stmt_stack[-1].append(value_109)
                        _roots.operands[0].append(value_109)
                        return value_109
                    except (_Return, _Thrown) as _stmt_error:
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
                value_110 = local_t2p_l10926_87ca5ced5c_2.get()
                value_111 = value_110 == "repeat"
                value_112 = value_111
                if not value_111:
                    value_113 = local_t2p_l10926_87ca5ced5c_2.get()
                    value_114 = value_113 == "isComposing"
                    value_112 = value_114
                if value_112:
                    _stmt_stack.append([])
                    try:
                        value_115 = _Cell(False)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_115)
                        _stmt_stack[-1].append(value_116)
                        _roots.operands[0].append(value_116)
                        return value_116
                    except (_Return, _Thrown) as _stmt_error:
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
                value_117 = local_t2p_l10926_87ca5ced5c_2.get()
                value_118 = value_117 == "clientX"
                value_119 = value_118
                if not value_118:
                    value_120 = local_t2p_l10926_87ca5ced5c_2.get()
                    value_121 = value_120 == "x"
                    value_119 = value_121
                value_122 = value_119
                if not value_119:
                    value_123 = local_t2p_l10926_87ca5ced5c_2.get()
                    value_124 = value_123 == "pageX"
                    value_122 = value_124
                if value_122:
                    _stmt_stack.append([])
                    try:
                        value_125 = local_t2p_l10930_cdb293f558_25
                        if value_125 is None:
                            raise PortableFault(1, None)
                        value_126 = value_125.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = (value_126._fields[5].get() if value_126._addressed & (1 << 5) else value_126._fields[5])
                        _stmt_stack[-1].append(value_127)
                        if value_127 is None:
                            raise PortableFault(1, None)
                        value_128 = value_127.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = 0.0
                        if math.isnan(value_129):
                            value_129 = 0
                        elif math.isinf(value_129):
                            value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                        else:
                            value_129 = int(value_129)
                        value_130 = int(value_129) & ((1 << 64) - 1)
                        if value_130 < 0 or value_130 >= len(value_128.cells):
                            raise PortableFault(1, None)
                        value_131 = value_128.cells[value_130].get()
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_132)
                        _stmt_stack[-1].append(value_133)
                        _roots.operands[0].append(value_133)
                        return value_133
                    except (_Return, _Thrown) as _stmt_error:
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
                value_134 = local_t2p_l10926_87ca5ced5c_2.get()
                value_135 = value_134 == "clientY"
                value_136 = value_135
                if not value_135:
                    value_137 = local_t2p_l10926_87ca5ced5c_2.get()
                    value_138 = value_137 == "y"
                    value_136 = value_138
                value_139 = value_136
                if not value_136:
                    value_140 = local_t2p_l10926_87ca5ced5c_2.get()
                    value_141 = value_140 == "pageY"
                    value_139 = value_141
                if value_139:
                    _stmt_stack.append([])
                    try:
                        value_142 = local_t2p_l10930_cdb293f558_25
                        if value_142 is None:
                            raise PortableFault(1, None)
                        value_143 = value_142.get()
                        _stmt_stack[-1].append(value_143)
                        value_144 = (value_143._fields[5].get() if value_143._addressed & (1 << 5) else value_143._fields[5])
                        _stmt_stack[-1].append(value_144)
                        if value_144 is None:
                            raise PortableFault(1, None)
                        value_145 = value_144.get()
                        _stmt_stack[-1].append(value_145)
                        value_146 = 1.0
                        if math.isnan(value_146):
                            value_146 = 0
                        elif math.isinf(value_146):
                            value_146 = ((1 << 64) - 1) if value_146 > 0 else 0
                        else:
                            value_146 = int(value_146)
                        value_147 = int(value_146) & ((1 << 64) - 1)
                        if value_147 < 0 or value_147 >= len(value_145.cells):
                            raise PortableFault(1, None)
                        value_148 = value_145.cells[value_147].get()
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_149)
                        _stmt_stack[-1].append(value_150)
                        _roots.operands[0].append(value_150)
                        return value_150
                    except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l10926_87ca5ced5c_2.get()
                value_152 = value_151 == "screenX"
                value_153 = value_152
                if not value_152:
                    value_154 = local_t2p_l10926_87ca5ced5c_2.get()
                    value_155 = value_154 == "screenY"
                    value_153 = value_155
                if value_153:
                    _stmt_stack.append([])
                    try:
                        value_156 = local_t2p_l10930_cdb293f558_25
                        if value_156 is None:
                            raise PortableFault(1, None)
                        value_157 = value_156.get()
                        _stmt_stack[-1].append(value_157)
                        value_158 = (value_157._fields[5].get() if value_157._addressed & (1 << 5) else value_157._fields[5])
                        _stmt_stack[-1].append(value_158)
                        if value_158 is None:
                            raise PortableFault(1, None)
                        value_159 = value_158.get()
                        _stmt_stack[-1].append(value_159)
                        value_160 = local_t2p_l10926_87ca5ced5c_2.get()
                        value_161 = value_160 == "screenX"
                        if value_161:
                            value_162 = 2.0
                        else:
                            value_162 = 3.0
                        value_163 = value_162
                        if math.isnan(value_163):
                            value_163 = 0
                        elif math.isinf(value_163):
                            value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                        else:
                            value_163 = int(value_163)
                        value_164 = int(value_163) & ((1 << 64) - 1)
                        if value_164 < 0 or value_164 >= len(value_159.cells):
                            raise PortableFault(1, None)
                        value_165 = value_159.cells[value_164].get()
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_166)
                        _stmt_stack[-1].append(value_167)
                        _roots.operands[0].append(value_167)
                        return value_167
                    except (_Return, _Thrown) as _stmt_error:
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
                value_168 = local_t2p_l10926_87ca5ced5c_2.get()
                value_169 = value_168 == "offsetX"
                value_170 = value_169
                if not value_169:
                    value_171 = local_t2p_l10926_87ca5ced5c_2.get()
                    value_172 = value_171 == "offsetY"
                    value_170 = value_172
                if value_170:
                    _stmt_stack.append([])
                    try:
                        value_173 = local_t2p_l10930_cdb293f558_25
                        if value_173 is None:
                            raise PortableFault(1, None)
                        value_174 = value_173.get()
                        _stmt_stack[-1].append(value_174)
                        value_175 = (value_174._fields[5].get() if value_174._addressed & (1 << 5) else value_174._fields[5])
                        _stmt_stack[-1].append(value_175)
                        if value_175 is None:
                            raise PortableFault(1, None)
                        value_176 = value_175.get()
                        _stmt_stack[-1].append(value_176)
                        value_177 = local_t2p_l10926_87ca5ced5c_2.get()
                        value_178 = value_177 == "offsetX"
                        if value_178:
                            value_179 = 4.0
                        else:
                            value_179 = 5.0
                        value_180 = value_179
                        if math.isnan(value_180):
                            value_180 = 0
                        elif math.isinf(value_180):
                            value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
                        else:
                            value_180 = int(value_180)
                        value_181 = int(value_180) & ((1 << 64) - 1)
                        if value_181 < 0 or value_181 >= len(value_176.cells):
                            raise PortableFault(1, None)
                        value_182 = value_176.cells[value_181].get()
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_183)
                        _stmt_stack[-1].append(value_184)
                        _roots.operands[0].append(value_184)
                        return value_184
                    except (_Return, _Thrown) as _stmt_error:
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
                value_185 = local_t2p_l10926_87ca5ced5c_2.get()
                value_186 = value_185 == "relatedTarget"
                if value_186:
                    _stmt_stack.append([])
                    try:
                        value_187 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_187)
                        _roots.operands[0].append(value_187)
                        return value_187
                    except (_Return, _Thrown) as _stmt_error:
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
                value_188 = local_t2p_l10930_cdb293f558_25
                if value_188 is None:
                    raise PortableFault(1, None)
                value_189 = value_188.get()
                value_190 = (value_189._fields[1].get() if value_189._addressed & (1 << 1) else value_189._fields[1])
                value_191 = value_190 == "mousedown"
                value_192 = value_191
                if not value_191:
                    value_193 = local_t2p_l10930_cdb293f558_25
                    if value_193 is None:
                        raise PortableFault(1, None)
                    value_194 = value_193.get()
                    value_195 = (value_194._fields[1].get() if value_194._addressed & (1 << 1) else value_194._fields[1])
                    value_196 = value_195 == "pointerdown"
                    value_192 = value_196
                local_t2p_l10932_266a4a3df2_196 = value_192
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_198 = local_t2p_l10926_87ca5ced5c_2.get()
                value_199 = value_198 == "buttons"
                if value_199:
                    _stmt_stack.append([])
                    try:
                        value_200 = local_t2p_l10932_266a4a3df2_196
                        if value_200:
                            value_201 = 1.0
                        else:
                            value_201 = 0.0
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_202)
                        _stmt_stack[-1].append(value_203)
                        _roots.operands[0].append(value_203)
                        return value_203
                    except (_Return, _Thrown) as _stmt_error:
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
                value_204 = local_t2p_l10926_87ca5ced5c_2.get()
                value_205 = value_204 == "pressure"
                if value_205:
                    _stmt_stack.append([])
                    try:
                        value_206 = local_t2p_l10932_266a4a3df2_196
                        if value_206:
                            value_207 = 0.5
                        else:
                            value_207 = 0.0
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_208)
                        _stmt_stack[-1].append(value_209)
                        _roots.operands[0].append(value_209)
                        return value_209
                    except (_Return, _Thrown) as _stmt_error:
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
                value_210 = local_t2p_l10926_87ca5ced5c_2.get()
                value_211 = value_210 == "isPrimary"
                if value_211:
                    _stmt_stack.append([])
                    try:
                        value_212 = local_t2p_l10930_cdb293f558_25
                        if value_212 is None:
                            raise PortableFault(1, None)
                        value_213 = value_212.get()
                        _stmt_stack[-1].append(value_213)
                        value_214 = (value_213._fields[1].get() if value_213._addressed & (1 << 1) else value_213._fields[1])
                        value_215 = value_214 != "click"
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_216)
                        _stmt_stack[-1].append(value_217)
                        _roots.operands[0].append(value_217)
                        return value_217
                    except (_Return, _Thrown) as _stmt_error:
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
                value_218 = local_t2p_l10926_87ca5ced5c_2.get()
                value_219 = value_218 == "pointerId"
                value_220 = value_219
                if not value_219:
                    value_221 = local_t2p_l10926_87ca5ced5c_2.get()
                    value_222 = value_221 == "width"
                    value_220 = value_222
                value_223 = value_220
                if not value_220:
                    value_224 = local_t2p_l10926_87ca5ced5c_2.get()
                    value_225 = value_224 == "height"
                    value_223 = value_225
                if value_223:
                    _stmt_stack.append([])
                    try:
                        value_226 = _Cell(1.0)
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_226)
                        _stmt_stack[-1].append(value_227)
                        _roots.operands[0].append(value_227)
                        return value_227
                    except (_Return, _Thrown) as _stmt_error:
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
                value_228 = local_t2p_l10926_87ca5ced5c_2.get()
                value_229 = value_228 == "pointerType"
                if value_229:
                    _stmt_stack.append([])
                    try:
                        value_230 = _Cell("mouse")
                        _stmt_stack[-1].append(value_230)
                        value_231 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_230)
                        _stmt_stack[-1].append(value_231)
                        _roots.operands[0].append(value_231)
                        return value_231
                    except (_Return, _Thrown) as _stmt_error:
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
                value_232 = _Cell(0.0)
                _stmt_stack[-1].append(value_232)
                value_233 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_232)
                _stmt_stack[-1].append(value_233)
                _roots.operands[0].append(value_233)
                return value_233
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_focus_ts_missing_1490___i_0d8ff25b68(state):
    "Generated function: fn_t2p_rt_browser_focus_ts_missing_1490___i_0d8ff25b68"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71395_1c771508ed_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71395_1c771508ed_1)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_focus_ts_t2p_u7432705f727_8b5f410038(state):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_u7432705f727_8b5f410038"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_focus_ts_missing_1490___i_0d8ff25b68(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
