# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_dom_document_ts_JsDomAttribute_33_69cce6807d(_RecordFields):
    "Source record: t2p_u7432705f72745f646f6d5f646f63756d656e745f7473_s4a73446f6d4174747269627574655f333338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_namespace_9359f3bb2e(self):
        return self._cell(2)

    @property
    def _slot_prefix_e7a2e8b216(self):
        return self._cell(3)

    @property
    def _slot_revision_2b214ddf33(self):
        return self._cell(4)

class Type_t2p_rt_dom_document_ts_JsDomNode_450____3dc3f0fa36(_RecordFields):
    "Source record: t2p_u7432705f72745f646f6d5f646f63756d656e745f7473_s4a73446f6d4e6f64655f343530"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_index_1bc04b5291(self):
        return self._cell(0)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(1)

    @property
    def _slot_tag_2a1073a6e6(self):
        return self._cell(2)

    @property
    def _slot_namespace_9359f3bb2e(self):
        return self._cell(3)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(4)

    @property
    def _slot_parent_e47125968b(self):
        return self._cell(5)

    @property
    def _slot_children_10910087de(self):
        return self._cell(6)

    @property
    def _slot_attributeRevision_92af6303ba(self):
        return self._cell(7)

    @property
    def _slot_attributes_f1b4db36f9(self):
        return self._cell(8)

    @property
    def _slot_templateContent_efc98f2952(self):
        return self._cell(9)

class Type_t2p_rt_dom_document_ts_JsDomChange_720___d3833fa0cd(_RecordFields):
    "Source record: t2p_u7432705f72745f646f6d5f646f63756d656e745f7473_s4a73446f6d4368616e67655f373230"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(0)

    @property
    def _slot_type_1303c06b0b(self):
        return self._cell(1)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(2)

    @property
    def _slot_old_cba06b5736(self):
        return self._cell(3)

    @property
    def _slot_added_279b8a60f4(self):
        return self._cell(4)

    @property
    def _slot_removed_e1f79758cc(self):
        return self._cell(5)

    @property
    def _slot_previous_6da0633528(self):
        return self._cell(6)

    @property
    def _slot_next_c6c1c9a9c8(self):
        return self._cell(7)

class Type_t2p_rt_dom_document_ts_JsDomDocument_943_04ff2fc668(_RecordFields):
    "Source record: t2p_u7432705f72745f646f6d5f646f63756d656e745f7473_s4a73446f6d446f63756d656e745f393433"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_mutate_3f440ef4a0(self):
        return self._cell(0)

    @property
    def _slot_nodes_45978ecb29(self):
        return self._cell(1)

    @property
    def _slot_mode_e642b12901(self):
        return self._cell(2)

    @property
    def _slot_input_c96c6d5be8(self):
        return self._cell(3)

    @property
    def _slot_revision_2b214ddf33(self):
        return self._cell(4)

    @property
    def _slot_treeRevision_6b540c43a7(self):
        return self._cell(5)

    @property
    def _slot_attributeChanged_334a27ba86(self):
        return self._cell(6)

    @property
    def _slot_beforeDetach_d204d14942(self):
        return self._cell(7)

_linked_fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7 = False
def fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7(state, local_t2p_l0_f2d30b3280_0) -> str:
    "Generated function: fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7"
    global _linked_fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 4
                if value_4:
                    try:
                        value_5 = local_t2p_l0_f2d30b3280_0.get()
                        if value_5.tag != 4:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        return value_6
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
                value_7 = _Cell("t2p: DOM input requires a string")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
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

def fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610(state, local_t2p_l1_135d58562b_0) -> str:
    "Generated function: fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610"
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 1
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l1_135d58562b_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = value_6.tag
                    value_8 = value_7 == 0
                    value_5 = value_8
                if value_5:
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
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7(state, value_10)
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

_linked_fn_t2p_rt_dom_document_ts_number_1482____183ae80f75 = False
def fn_t2p_rt_dom_document_ts_number_1482____183ae80f75(state, local_t2p_l2_2f5406a576_0) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_number_1482____183ae80f75"
    global _linked_fn_t2p_rt_dom_document_ts_number_1482____183ae80f75, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_dom_document_ts_number_1482____183ae80f75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_dom_document_ts_number_1482____183ae80f75 = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2_2f5406a576_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 3
                if value_4:
                    try:
                        value_5 = local_t2p_l2_2f5406a576_0.get()
                        if value_5.tag != 3:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        return value_6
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
                value_7 = _Cell("t2p: DOM input requires a number")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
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
            try:
                return 0.0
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

_linked_fn_t2p_rt_dom_document_ts_jsDomDocument_163_d9706ff498 = False
def fn_t2p_rt_dom_document_ts_jsDomDocument_163_d9706ff498(state, local_t2p_l3_4724bf89c3_0):
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomDocument_163_d9706ff498"
    global _linked_fn_t2p_rt_dom_document_ts_jsDomDocument_163_d9706ff498, unit_3d0c4d3b503e, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomDocument_163_d9706ff498:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_dom_document_ts_jsDomDocument_163_d9706ff498 = True
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("nodes")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l4_683efe3e44_5 = value_5
                _roots.scopes[-1].append(local_t2p_l4_683efe3e44_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_7 = _Vector([], 0)
                        local_t2p_l5_b0cb50bf84_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l5_b0cb50bf84_7)
                    value_10 = value_9
                local_t2p_l6_67104717c4_10 = value_10
                _roots.scopes[-1].append(local_t2p_l6_67104717c4_10)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7_cf2c831fd4_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l7_cf2c831fd4_11
                            value_14 = local_t2p_l4_683efe3e44_5
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_15)
                            value_17 = value_13 < value_16
                            value_18 = value_17
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_19 = local_t2p_l4_683efe3e44_5
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = local_t2p_l7_cf2c831fd4_11
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_20, value_22)
                                    _stmt_stack[-1].append(value_23)
                                    local_t2p_l8_73d7c64049_23 = value_23
                                    _roots.scopes[-1].append(local_t2p_l8_73d7c64049_23)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_25 = _Vector([], 0)
                                            local_t2p_l9_48b1474cb7_25 = _roots.bind(_Cell(value_25))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_27 = _roots.keep(local_t2p_l9_48b1474cb7_25)
                                        value_28 = value_27
                                    local_t2p_l10_bfb1783f2d_28 = _roots.bind(_Cell(value_28))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            local_t2p_l11_3de17e38ad_30 = _roots.bind(_Cell(value_30))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_32 = _roots.keep(local_t2p_l11_3de17e38ad_30)
                                        value_33 = value_32
                                    local_t2p_l12_ce5cecb714_33 = _roots.bind(_Cell(value_33))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l8_73d7c64049_23
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell("children")
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l13_7c5e0b83ce_38 = _roots.bind(_Cell(value_38))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l8_73d7c64049_23
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("attributes")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l14_1e0578a88a_43 = _roots.bind(_Cell(value_43))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l15_c11a0aeb31_44 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            _stmt_stack.append([])
                                            try:
                                                value_46 = local_t2p_l15_c11a0aeb31_44
                                                value_47 = local_t2p_l13_7c5e0b83ce_38.get()
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = _Cell(value_47)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_48)
                                                value_50 = value_46 < value_49
                                                value_51 = value_50
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_51:
                                                break
                                            try:
                                                def value_52():
                                                    nonlocal local_t2p_l15_c11a0aeb31_44, local_t2p_l7_cf2c831fd4_11
                                                    with _roots.heap.statement_context:
                                                        value_53 = local_t2p_l10_bfb1783f2d_28.get()
                                                        _stmt_stack[-1].append(value_53)
                                                        if value_53 is None:
                                                            raise PortableFault(1, None)
                                                        value_54 = value_53.get()
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = local_t2p_l13_7c5e0b83ce_38.get()
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = _Cell(value_55)
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = local_t2p_l15_c11a0aeb31_44
                                                        value_58 = _Cell(value_57)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_56, value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = _Cell(value_59)
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = fn_t2p_rt_dom_document_ts_number_1482____183ae80f75(state, value_60)
                                                        value_62 = value_54.capacity
                                                        try:
                                                            value_54.cells.append(_Cell(value_61))
                                                            value_63 = len(value_54.cells)
                                                            value_54.capacity = value_62 if value_63 <= value_62 else max(value_63, max(1, value_62 * 2))
                                                            if value_54.capacity != value_62:
                                                                value_54.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_52()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_64():
                                                    nonlocal local_t2p_l15_c11a0aeb31_44, local_t2p_l7_cf2c831fd4_11
                                                    try:
                                                        value_65 = local_t2p_l15_c11a0aeb31_44
                                                        value_66 = value_65 + 1.0
                                                        local_t2p_l15_c11a0aeb31_44 = value_66
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_64()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l16_0ee134e0ea_66 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            _stmt_stack.append([])
                                            try:
                                                value_68 = local_t2p_l16_0ee134e0ea_66
                                                value_69 = local_t2p_l14_1e0578a88a_43.get()
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = _Cell(value_69)
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_70)
                                                value_72 = value_68 < value_71
                                                value_73 = value_72
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_73:
                                                break
                                            try:
                                                def value_74():
                                                    nonlocal local_t2p_l16_0ee134e0ea_66, local_t2p_l7_cf2c831fd4_11
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_75 = local_t2p_l14_1e0578a88a_43.get()
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = _Cell(value_75)
                                                            _stmt_stack[-1].append(value_76)
                                                            value_77 = local_t2p_l16_0ee134e0ea_66
                                                            value_78 = _Cell(value_77)
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_76, value_78)
                                                            _stmt_stack[-1].append(value_79)
                                                            local_t2p_l17_abcbcd630c_79 = value_79
                                                            _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_79)
                                                        with _roots.heap.statement_context:
                                                            value_81 = local_t2p_l12_ce5cecb714_33.get()
                                                            _stmt_stack[-1].append(value_81)
                                                            if value_81 is None:
                                                                raise PortableFault(1, None)
                                                            value_82 = value_81.get()
                                                            _stmt_stack[-1].append(value_82)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_83 = local_t2p_l17_abcbcd630c_79
                                                                    value_84 = _Cell(value_83)
                                                                    _stmt_stack[-1].append(value_84)
                                                                    value_85 = _Cell("name")
                                                                    _stmt_stack[-1].append(value_85)
                                                                    value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_84, value_85)
                                                                    _stmt_stack[-1].append(value_86)
                                                                    value_87 = _Cell(value_86)
                                                                    _stmt_stack[-1].append(value_87)
                                                                    value_88 = fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7(state, value_87)
                                                                    value_89 = local_t2p_l17_abcbcd630c_79
                                                                    value_90 = _Cell(value_89)
                                                                    _stmt_stack[-1].append(value_90)
                                                                    value_91 = _Cell("value")
                                                                    _stmt_stack[-1].append(value_91)
                                                                    value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_90, value_91)
                                                                    _stmt_stack[-1].append(value_92)
                                                                    value_93 = _Cell(value_92)
                                                                    _stmt_stack[-1].append(value_93)
                                                                    value_94 = fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7(state, value_93)
                                                                    value_95 = local_t2p_l17_abcbcd630c_79
                                                                    value_96 = _Cell(value_95)
                                                                    _stmt_stack[-1].append(value_96)
                                                                    value_97 = _Cell("namespace")
                                                                    _stmt_stack[-1].append(value_97)
                                                                    value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_96, value_97)
                                                                    _stmt_stack[-1].append(value_98)
                                                                    value_99 = _Cell(value_98)
                                                                    _stmt_stack[-1].append(value_99)
                                                                    value_100 = fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610(state, value_99)
                                                                    value_101 = local_t2p_l17_abcbcd630c_79
                                                                    value_102 = _Cell(value_101)
                                                                    _stmt_stack[-1].append(value_102)
                                                                    value_103 = _Cell("prefix")
                                                                    _stmt_stack[-1].append(value_103)
                                                                    value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_102, value_103)
                                                                    _stmt_stack[-1].append(value_104)
                                                                    value_105 = _Cell(value_104)
                                                                    _stmt_stack[-1].append(value_105)
                                                                    value_106 = fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610(state, value_105)
                                                                    value_107 = _roots.keep(Type_t2p_rt_dom_document_ts_JsDomAttribute_33_69cce6807d(value_88, value_94, value_100, value_106, 0.0))
                                                                    local_t2p_l18_8601e4b9fd_107 = _roots.bind(_Cell(value_107))
                                                                value_109 = _roots.keep(local_t2p_l18_8601e4b9fd_107)
                                                                value_110 = value_109
                                                            value_111 = value_82.capacity
                                                            try:
                                                                value_82.cells.append(_Cell(value_110))
                                                                value_112 = len(value_82.cells)
                                                                value_82.capacity = value_111 if value_112 <= value_111 else max(value_112, max(1, value_111 * 2))
                                                                if value_82.capacity != value_111:
                                                                    value_82.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                value_74()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_113():
                                                    nonlocal local_t2p_l16_0ee134e0ea_66, local_t2p_l7_cf2c831fd4_11
                                                    try:
                                                        value_114 = local_t2p_l16_0ee134e0ea_66
                                                        value_115 = value_114 + 1.0
                                                        local_t2p_l16_0ee134e0ea_66 = value_115
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_113()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_116 = local_t2p_l8_73d7c64049_23
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("template_content")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_117, value_118)
                                    _stmt_stack[-1].append(value_119)
                                    local_t2p_l19_4c1a73dcb3_119 = value_119
                                    _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_119)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_121 = local_t2p_l6_67104717c4_10
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121.get()
                                    _stmt_stack[-1].append(value_122)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_123 = local_t2p_l7_cf2c831fd4_11
                                            value_124 = local_t2p_l8_73d7c64049_23
                                            value_125 = _Cell(value_124)
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = _Cell("node_name")
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_125, value_126)
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = _Cell(value_127)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7(state, value_128)
                                            value_130 = local_t2p_l8_73d7c64049_23
                                            value_131 = _Cell(value_130)
                                            _stmt_stack[-1].append(value_131)
                                            value_132 = _Cell("tag")
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_131, value_132)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = _Cell(value_133)
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610(state, value_134)
                                            value_136 = local_t2p_l8_73d7c64049_23
                                            value_137 = _Cell(value_136)
                                            _stmt_stack[-1].append(value_137)
                                            value_138 = _Cell("namespace")
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_137, value_138)
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = _Cell(value_139)
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610(state, value_140)
                                            value_142 = local_t2p_l8_73d7c64049_23
                                            value_143 = _Cell(value_142)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = _Cell("value")
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_143, value_144)
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = _Cell(value_145)
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610(state, value_146)
                                            value_148 = local_t2p_l8_73d7c64049_23
                                            value_149 = _Cell(value_148)
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = _Cell("parent")
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_149, value_150)
                                            _stmt_stack[-1].append(value_151)
                                            value_152 = _Cell(value_151)
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = fn_t2p_rt_dom_document_ts_number_1482____183ae80f75(state, value_152)
                                            value_154 = local_t2p_l10_bfb1783f2d_28.get()
                                            _stmt_stack[-1].append(value_154)
                                            value_155 = local_t2p_l12_ce5cecb714_33.get()
                                            _stmt_stack[-1].append(value_155)
                                            value_156 = local_t2p_l19_4c1a73dcb3_119
                                            value_157 = value_156.tag
                                            value_158 = value_157 == 3
                                            if value_158:
                                                value_160 = local_t2p_l19_4c1a73dcb3_119
                                                if value_160.tag != 3:
                                                    raise PortableFault(1, None)
                                                value_161 = value_160._read(0)
                                                value_159 = value_161
                                            else:
                                                value_162 = -(1.0)
                                                value_159 = value_162
                                            value_163 = _roots.keep(Type_t2p_rt_dom_document_ts_JsDomNode_450____3dc3f0fa36(value_123, value_129, value_135, value_141, value_147, value_153, value_154, 0.0, value_155, value_159))
                                            local_t2p_l20_414de710bd_163 = _roots.bind(_Cell(value_163))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_165 = _roots.keep(local_t2p_l20_414de710bd_163)
                                        value_166 = value_165
                                    value_167 = value_122.capacity
                                    try:
                                        value_122.cells.append(_Cell(value_166))
                                        value_168 = len(value_122.cells)
                                        value_122.capacity = value_167 if value_168 <= value_167 else max(value_168, max(1, value_167 * 2))
                                        if value_122.capacity != value_167:
                                            value_122.owner = object()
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
                                value_169 = local_t2p_l7_cf2c831fd4_11
                                value_170 = value_169 + 1.0
                                local_t2p_l7_cf2c831fd4_11 = value_170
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
                try:
                    local_t2p_l21_5df930dc86_170 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_172 = local_t2p_l21_5df930dc86_170
                            value_173 = local_t2p_l6_67104717c4_10
                            if value_173 is None:
                                raise PortableFault(1, None)
                            value_174 = value_173.get()
                            value_175 = len(value_174.cells)
                            value_176 = int(value_175) & ((1 << 64) - 1)
                            value_177 = float(value_176)
                            value_178 = value_172 < value_177
                            value_179 = value_178
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_179:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_180 = local_t2p_l6_67104717c4_10
                                if value_180 is None:
                                    raise PortableFault(1, None)
                                value_181 = value_180.get()
                                _stmt_stack[-1].append(value_181)
                                value_182 = local_t2p_l21_5df930dc86_170
                                value_183 = value_182
                                if math.isnan(value_183):
                                    value_183 = 0
                                elif math.isinf(value_183):
                                    value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                                else:
                                    value_183 = int(value_183)
                                value_184 = int(value_183) & ((1 << 64) - 1)
                                if value_184 < 0 or value_184 >= len(value_181.cells):
                                    raise PortableFault(1, None)
                                value_185 = value_181.cells[value_184].get()
                                _stmt_stack[-1].append(value_185)
                                if value_185 is None:
                                    raise PortableFault(1, None)
                                value_186 = value_185.get()
                                _stmt_stack[-1].append(value_186)
                                value_187 = (value_186._fields[9].get() if value_186._addressed & (1 << 9) else value_186._fields[9])
                                value_188 = value_187 >= 0.0
                                if value_188:
                                    try:
                                        value_189 = None
                                        try:
                                            value_191 = local_t2p_l6_67104717c4_10
                                            if value_191 is None:
                                                raise PortableFault(1, None)
                                            value_192 = value_191.get()
                                            value_193 = local_t2p_l6_67104717c4_10
                                            if value_193 is None:
                                                raise PortableFault(1, None)
                                            value_194 = value_193.get()
                                            value_195 = local_t2p_l21_5df930dc86_170
                                            value_196 = value_195
                                            if math.isnan(value_196):
                                                value_196 = 0
                                            elif math.isinf(value_196):
                                                value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                                            else:
                                                value_196 = int(value_196)
                                            value_197 = int(value_196) & ((1 << 64) - 1)
                                            if value_197 < 0 or value_197 >= len(value_194.cells):
                                                raise PortableFault(1, None)
                                            value_198 = value_194.cells[value_197].get()
                                            if value_198 is None:
                                                raise PortableFault(1, None)
                                            value_199 = value_198.get()
                                            value_200 = (value_199._fields[9].get() if value_199._addressed & (1 << 9) else value_199._fields[9])
                                            value_201 = value_200
                                            if math.isnan(value_201):
                                                value_201 = 0
                                            elif math.isinf(value_201):
                                                value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                                            else:
                                                value_201 = int(value_201)
                                            value_202 = int(value_201) & ((1 << 64) - 1)
                                            if value_202 < 0 or value_202 >= len(value_192.cells):
                                                raise PortableFault(1, None)
                                            value_203 = value_192.cells[value_202].get()
                                            if value_203 is None:
                                                raise PortableFault(1, None)
                                            value_204 = value_203.get()
                                            value_190 = value_204
                                        except PortableFault as value_205:
                                            value_189 = value_205
                                            value_190 = None
                                        value_206 = -(1.0)
                                        if value_189 is not None:
                                            raise value_189
                                        value_190._cell(5).value = value_206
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
                                value_207 = local_t2p_l21_5df930dc86_170
                                value_208 = value_207 + 1.0
                                local_t2p_l21_5df930dc86_170 = value_208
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
                        value_209 = local_t2p_l6_67104717c4_10
                        def value_210():
                            def invoke(argument0):
                                return fn_t2p_rt_dom_document_ts_t2p_static_fn_294_ccef8b0313(state, _Cell(argument0))
                            def clone():
                                return value_210()
                            return _Function(fn_t2p_rt_dom_document_ts_t2p_static_fn_294_ccef8b0313, invoke, clone, state._function_code(fn_t2p_rt_dom_document_ts_t2p_static_fn_294_ccef8b0313), (state, ))
                        value_211 = _roots.keep(value_210())
                        value_212 = local_t2p_l3_4724bf89c3_0.get()
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("document")
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_213, value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell("mode")
                        _stmt_stack[-1].append(value_217)
                        value_218 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_216, value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7(state, value_219)
                        value_221 = local_t2p_l3_4724bf89c3_0.get()
                        _stmt_stack[-1].append(value_221)
                        def value_222():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_dom_document_ts_t2p_static_fn_307_9d65c576ee(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_222()
                            return _Function(fn_t2p_rt_dom_document_ts_t2p_static_fn_307_9d65c576ee, invoke, clone, state._function_code(fn_t2p_rt_dom_document_ts_t2p_static_fn_307_9d65c576ee), (state, ))
                        value_223 = _roots.keep(value_222())
                        def value_224():
                            def invoke(argument0):
                                return fn_t2p_rt_dom_document_ts_t2p_static_fn_312_65fd8d24e7(state, _Cell(argument0))
                            def clone():
                                return value_224()
                            return _Function(fn_t2p_rt_dom_document_ts_t2p_static_fn_312_65fd8d24e7, invoke, clone, state._function_code(fn_t2p_rt_dom_document_ts_t2p_static_fn_312_65fd8d24e7), (state, ))
                        value_225 = _roots.keep(value_224())
                        value_226 = _roots.keep(Type_t2p_rt_dom_document_ts_JsDomDocument_943_04ff2fc668(value_211, value_209, value_220, value_221, 0.0, 0.0, value_223, value_225))
                        local_t2p_l22_ac72df1520_226 = _roots.bind(_Cell(value_226))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_228 = _roots.keep(local_t2p_l22_ac72df1520_226)
                    value_229 = value_228
                _roots.operands[0].append(value_229)
                return value_229
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3 = False
def fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1):
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3"
    global _linked_fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3 = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24_80c640f929_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l24_80c640f929_1.get()
                    value_7 = local_t2p_l23_70c7383ef8_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = len(value_10.cells)
                    value_12 = int(value_11) & ((1 << 64) - 1)
                    value_13 = float(value_12)
                    value_14 = value_6 >= value_13
                    value_5 = value_14
                value_15 = value_5
                if not value_5:
                    value_16 = local_t2p_l24_80c640f929_1.get()
                    if 1.0 == 0.0:
                        value_17 = float('nan')
                    else:
                        try:
                            value_17 = math.fmod(value_16, 1.0)
                        except ValueError:
                            value_17 = float('nan')
                    value_18 = value_17 != 0.0
                    value_15 = value_18
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("t2p: DOM node index is not owned by this document")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_19)
                        _stmt_stack[-1].append(value_20)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l23_70c7383ef8_0.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = local_t2p_l24_80c640f929_1.get()
                value_26 = value_25
                if math.isnan(value_26):
                    value_26 = 0
                elif math.isinf(value_26):
                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                else:
                    value_26 = int(value_26)
                value_27 = int(value_26) & ((1 << 64) - 1)
                if value_27 < 0 or value_27 >= len(value_24.cells):
                    raise PortableFault(1, None)
                value_28 = value_24.cells[value_27].get()
                _roots.operands[0].append(value_28)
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

def fn_t2p_rt_dom_document_ts_qualified_3386____dfab49764b(state, local_t2p_l25_e68f9c066f_0) -> str:
    "Generated function: fn_t2p_rt_dom_document_ts_qualified_3386____dfab49764b"
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l25_e68f9c066f_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                value_5 = value_4 == ""
                if value_5:
                    value_7 = local_t2p_l25_e68f9c066f_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    value_6 = value_9
                else:
                    value_10 = local_t2p_l25_e68f9c066f_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[3].get() if value_11._addressed & (1 << 3) else value_11._fields[3])
                    value_13 = value_12 + ":"
                    value_14 = local_t2p_l25_e68f9c066f_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    value_17 = value_13 + value_16
                    value_6 = value_17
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

_linked_fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8 = False
def fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, local_t2p_l28_fa5f01525c_2):
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8"
    global _linked_fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8 = True
    with state._heap.frame(state, (local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, local_t2p_l28_fa5f01525c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l26_3953cfda15_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l27_bbe1d21ecf_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l29_4c5d1997b2_8 = value_8
                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l30_f4b3324412_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l30_f4b3324412_9
                            value_12 = local_t2p_l29_4c5d1997b2_8
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_11 < value_18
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
                                value_21 = local_t2p_l29_4c5d1997b2_8
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[8].get() if value_22._addressed & (1 << 8) else value_22._fields[8])
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l30_f4b3324412_9
                                value_26 = value_25
                                if math.isnan(value_26):
                                    value_26 = 0
                                elif math.isinf(value_26):
                                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                else:
                                    value_26 = int(value_26)
                                value_27 = int(value_26) & ((1 << 64) - 1)
                                if value_27 < 0 or value_27 >= len(value_24.cells):
                                    raise PortableFault(1, None)
                                value_28 = value_24.cells[value_27].get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = fn_t2p_rt_dom_document_ts_qualified_3386____dfab49764b(state, value_29)
                                value_31 = local_t2p_l28_fa5f01525c_2.get()
                                value_32 = value_30 == value_31
                                if value_32:
                                    try:
                                        value_33 = local_t2p_l29_4c5d1997b2_8
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = (value_34._fields[8].get() if value_34._addressed & (1 << 8) else value_34._fields[8])
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        value_37 = local_t2p_l30_f4b3324412_9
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
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                                        value_43 = value_42
                                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                        _roots.operands[0].append(value_44)
                                        return value_44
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
                                value_45 = local_t2p_l30_f4b3324412_9
                                value_46 = value_45 + 1.0
                                local_t2p_l30_f4b3324412_9 = value_46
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
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _roots.operands[0].append(value_47)
                return value_47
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

def fn_t2p_rt_dom_document_ts_jsDomAttributeRev_3abf667d6b(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomAttributeRev_3abf667d6b"
    with state._heap.frame(state, (local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l31_c45a39a612_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l32_adacdc6612_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[8].get() if value_9._addressed & (1 << 8) else value_9._fields[8])
                _stmt_stack[-1].append(value_10)
                local_t2p_l34_ff37ecc8ca_10 = value_10
                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l35_b2aa569bbd_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l35_b2aa569bbd_11
                            value_14 = local_t2p_l34_ff37ecc8ca_10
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
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l34_ff37ecc8ca_10
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l35_b2aa569bbd_11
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
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = fn_t2p_rt_dom_document_ts_qualified_3386____dfab49764b(state, value_27)
                                value_29 = local_t2p_l33_2273933e52_2.get()
                                value_30 = value_28 == value_29
                                if value_30:
                                    try:
                                        value_31 = local_t2p_l34_ff37ecc8ca_10
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        value_33 = local_t2p_l35_b2aa569bbd_11
                                        value_34 = value_33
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
                                        if value_36 is None:
                                            raise PortableFault(1, None)
                                        value_37 = value_36.get()
                                        value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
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
                                value_39 = local_t2p_l35_b2aa569bbd_11
                                value_40 = value_39 + 1.0
                                local_t2p_l35_b2aa569bbd_11 = value_40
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
                value_41 = -(1.0)
                return value_41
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

def fn_t2p_rt_dom_document_ts_attributeChange_4_283b9f62fc(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_attributeChange_4_283b9f62fc"
    with state._heap.frame(state, (local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l36_817f2a98e4_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l37_91a9f6584d_1.get()
                        value_9 = local_t2p_l38_1ba6fabe56_2.get()
                        value_10 = local_t2p_l39_f5e4bdac94_3.get()
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = _Vector([], 0)
                                local_t2p_l40_8779ef86a9_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l40_8779ef86a9_11)
                            value_14 = value_13
                        with _roots.heap.scope_context:
                            try:
                                value_15 = _Vector([], 0)
                                local_t2p_l41_2e65edf862_15 = _roots.bind(_Cell(value_15))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_17 = _roots.keep(local_t2p_l41_2e65edf862_15)
                            value_18 = value_17
                        value_19 = -(1.0)
                        value_20 = -(1.0)
                        value_21 = _roots.keep(Type_t2p_rt_dom_document_ts_JsDomChange_720___d3833fa0cd(value_8, "attributes", value_9, value_10, value_14, value_18, value_19, value_20))
                        local_t2p_l42_cf6373f4d7_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l42_cf6373f4d7_21)
                    value_24 = value_23
                if value_7 is None:
                    raise PortableFault(1, None)
                value_25 = value_7.invoke(value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l36_817f2a98e4_0.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l37_91a9f6584d_1.get()
                value_30 = local_t2p_l38_1ba6fabe56_2.get()
                if value_28 is None:
                    raise PortableFault(1, None)
                value_31 = value_28.invoke(value_29, value_30)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d = False
def fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, local_t2p_l46_1d7e83e9bb_3) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d"
    global _linked_fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d = True
    with state._heap.frame(state, (local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, local_t2p_l46_1d7e83e9bb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l43_afdf41e8b9_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l44_98e87f3811_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l47_e24738c294_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l47_e24738c294_9.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                value_14 = value_13 == ""
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: DOM attributes require an element")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_15)
                        _stmt_stack[-1].append(value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l48_6e13c3f6c3_16 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_18 = local_t2p_l48_6e13c3f6c3_16
                            value_19 = local_t2p_l47_e24738c294_9.get()
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = (value_20._fields[8].get() if value_20._addressed & (1 << 8) else value_20._fields[8])
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_18 < value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_28 = local_t2p_l47_e24738c294_9.get()
                                _stmt_stack[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = (value_29._fields[8].get() if value_29._addressed & (1 << 8) else value_29._fields[8])
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l48_6e13c3f6c3_16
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
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = fn_t2p_rt_dom_document_ts_qualified_3386____dfab49764b(state, value_36)
                                value_38 = local_t2p_l45_43479e4ff3_2.get()
                                value_39 = value_37 == value_38
                                if value_39:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_40 = local_t2p_l47_e24738c294_9.get()
                                            _stmt_stack[-1].append(value_40)
                                            if value_40 is None:
                                                raise PortableFault(1, None)
                                            value_41 = value_40.get()
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = (value_41._fields[8].get() if value_41._addressed & (1 << 8) else value_41._fields[8])
                                            _stmt_stack[-1].append(value_42)
                                            if value_42 is None:
                                                raise PortableFault(1, None)
                                            value_43 = value_42.get()
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = local_t2p_l48_6e13c3f6c3_16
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
                                            _stmt_stack[-1].append(value_47)
                                            if value_47 is None:
                                                raise PortableFault(1, None)
                                            value_48 = value_47.get()
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_50)
                                            _stmt_stack[-1].append(value_51)
                                            local_t2p_l49_dfa465f779_51 = value_51
                                            _roots.scopes[-1].append(local_t2p_l49_dfa465f779_51)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_53 = None
                                            try:
                                                value_55 = local_t2p_l43_afdf41e8b9_0.get()
                                                if value_55 is None:
                                                    raise PortableFault(1, None)
                                                value_56 = value_55.get()
                                                value_54 = value_56
                                            except PortableFault as value_57:
                                                value_53 = value_57
                                                value_54 = None
                                            value_58 = local_t2p_l43_afdf41e8b9_0.get()
                                            if value_58 is None:
                                                raise PortableFault(1, None)
                                            value_59 = value_58.get()
                                            value_60 = (value_59._fields[4].get() if value_59._addressed & (1 << 4) else value_59._fields[4])
                                            value_61 = value_60 + 1.0
                                            if value_53 is not None:
                                                raise value_53
                                            value_54._cell(4).value = value_61
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_62 = local_t2p_l47_e24738c294_9.get()
                                            _stmt_stack[-1].append(value_62)
                                            if value_62 is None:
                                                raise PortableFault(1, None)
                                            value_63 = value_62.get()
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = (value_63._fields[8].get() if value_63._addressed & (1 << 8) else value_63._fields[8])
                                            _stmt_stack[-1].append(value_64)
                                            if value_64 is None:
                                                raise PortableFault(1, None)
                                            value_65 = value_64.get()
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = local_t2p_l48_6e13c3f6c3_16
                                            value_67 = value_66
                                            if math.isnan(value_67):
                                                value_67 = 0
                                            elif math.isinf(value_67):
                                                value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                            else:
                                                value_67 = int(value_67)
                                            value_68 = int(value_67) & ((1 << 64) - 1)
                                            if value_68 < 0 or value_68 >= len(value_65.cells):
                                                raise PortableFault(1, None)
                                            value_69 = value_65.cells[value_68].get()
                                            _stmt_stack[-1].append(value_69)
                                            if value_69 is None:
                                                raise PortableFault(1, None)
                                            value_70 = value_69.get()
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                                            value_72 = local_t2p_l46_1d7e83e9bb_3.get()
                                            value_73 = value_71 != value_72
                                            if value_73:
                                                def value_74():
                                                    nonlocal local_t2p_l48_6e13c3f6c3_16
                                                    try:
                                                        value_75 = None
                                                        try:
                                                            value_77 = local_t2p_l47_e24738c294_9.get()
                                                            if value_77 is None:
                                                                raise PortableFault(1, None)
                                                            value_78 = value_77.get()
                                                            value_76 = value_78
                                                        except PortableFault as value_79:
                                                            value_75 = value_79
                                                            value_76 = None
                                                        value_80 = local_t2p_l43_afdf41e8b9_0.get()
                                                        if value_80 is None:
                                                            raise PortableFault(1, None)
                                                        value_81 = value_80.get()
                                                        value_82 = (value_81._fields[4].get() if value_81._addressed & (1 << 4) else value_81._fields[4])
                                                        if value_75 is not None:
                                                            raise value_75
                                                        value_76._cell(7).value = value_82
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_83 = None
                                                        try:
                                                            value_85 = local_t2p_l47_e24738c294_9.get()
                                                            if value_85 is None:
                                                                raise PortableFault(1, None)
                                                            value_86 = value_85.get()
                                                            value_87 = (value_86._fields[8].get() if value_86._addressed & (1 << 8) else value_86._fields[8])
                                                            if value_87 is None:
                                                                raise PortableFault(1, None)
                                                            value_88 = value_87.get()
                                                            value_89 = local_t2p_l48_6e13c3f6c3_16
                                                            value_90 = value_89
                                                            if math.isnan(value_90):
                                                                value_90 = 0
                                                            elif math.isinf(value_90):
                                                                value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                                                            else:
                                                                value_90 = int(value_90)
                                                            value_91 = int(value_90) & ((1 << 64) - 1)
                                                            if value_91 < 0 or value_91 >= len(value_88.cells):
                                                                raise PortableFault(1, None)
                                                            value_92 = value_88.cells[value_91].get()
                                                            if value_92 is None:
                                                                raise PortableFault(1, None)
                                                            value_93 = value_92.get()
                                                            value_84 = value_93
                                                        except PortableFault as value_94:
                                                            value_83 = value_94
                                                            value_84 = None
                                                        value_95 = local_t2p_l43_afdf41e8b9_0.get()
                                                        if value_95 is None:
                                                            raise PortableFault(1, None)
                                                        value_96 = value_95.get()
                                                        value_97 = (value_96._fields[4].get() if value_96._addressed & (1 << 4) else value_96._fields[4])
                                                        if value_83 is not None:
                                                            raise value_83
                                                        value_84._cell(4).value = value_97
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_98 = None
                                                        try:
                                                            value_100 = local_t2p_l47_e24738c294_9.get()
                                                            if value_100 is None:
                                                                raise PortableFault(1, None)
                                                            value_101 = value_100.get()
                                                            value_102 = (value_101._fields[8].get() if value_101._addressed & (1 << 8) else value_101._fields[8])
                                                            if value_102 is None:
                                                                raise PortableFault(1, None)
                                                            value_103 = value_102.get()
                                                            value_104 = local_t2p_l48_6e13c3f6c3_16
                                                            value_105 = value_104
                                                            if math.isnan(value_105):
                                                                value_105 = 0
                                                            elif math.isinf(value_105):
                                                                value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                                                            else:
                                                                value_105 = int(value_105)
                                                            value_106 = int(value_105) & ((1 << 64) - 1)
                                                            if value_106 < 0 or value_106 >= len(value_103.cells):
                                                                raise PortableFault(1, None)
                                                            value_107 = value_103.cells[value_106].get()
                                                            if value_107 is None:
                                                                raise PortableFault(1, None)
                                                            value_108 = value_107.get()
                                                            value_99 = value_108
                                                        except PortableFault as value_109:
                                                            value_98 = value_109
                                                            value_99 = None
                                                        value_110 = local_t2p_l46_1d7e83e9bb_3.get()
                                                        if value_98 is not None:
                                                            raise value_98
                                                        value_99._cell(1).value = value_110
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_74()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_111 = local_t2p_l43_afdf41e8b9_0.get()
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _Cell(value_111)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = local_t2p_l44_98e87f3811_1.get()
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = local_t2p_l45_43479e4ff3_2.get()
                                            value_116 = _Cell(value_115)
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = local_t2p_l49_dfa465f779_51
                                            value_118 = _Cell(value_117)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = fn_t2p_rt_dom_document_ts_attributeChange_4_283b9f62fc(state, value_112, value_114, value_116, value_118)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_120 = local_t2p_l48_6e13c3f6c3_16
                                value_121 = value_120 + 1.0
                                local_t2p_l48_6e13c3f6c3_16 = value_121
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
                value_122 = None
                try:
                    value_124 = local_t2p_l43_afdf41e8b9_0.get()
                    if value_124 is None:
                        raise PortableFault(1, None)
                    value_125 = value_124.get()
                    value_123 = value_125
                except PortableFault as value_126:
                    value_122 = value_126
                    value_123 = None
                value_127 = local_t2p_l43_afdf41e8b9_0.get()
                if value_127 is None:
                    raise PortableFault(1, None)
                value_128 = value_127.get()
                value_129 = (value_128._fields[4].get() if value_128._addressed & (1 << 4) else value_128._fields[4])
                value_130 = value_129 + 1.0
                if value_122 is not None:
                    raise value_122
                value_123._cell(4).value = value_130
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_131 = None
                try:
                    value_133 = local_t2p_l47_e24738c294_9.get()
                    if value_133 is None:
                        raise PortableFault(1, None)
                    value_134 = value_133.get()
                    value_132 = value_134
                except PortableFault as value_135:
                    value_131 = value_135
                    value_132 = None
                value_136 = local_t2p_l43_afdf41e8b9_0.get()
                if value_136 is None:
                    raise PortableFault(1, None)
                value_137 = value_136.get()
                value_138 = (value_137._fields[4].get() if value_137._addressed & (1 << 4) else value_137._fields[4])
                if value_131 is not None:
                    raise value_131
                value_132._cell(7).value = value_138
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_139 = local_t2p_l47_e24738c294_9.get()
                _stmt_stack[-1].append(value_139)
                if value_139 is None:
                    raise PortableFault(1, None)
                value_140 = value_139.get()
                _stmt_stack[-1].append(value_140)
                value_141 = (value_140._fields[8].get() if value_140._addressed & (1 << 8) else value_140._fields[8])
                _stmt_stack[-1].append(value_141)
                if value_141 is None:
                    raise PortableFault(1, None)
                value_142 = value_141.get()
                _stmt_stack[-1].append(value_142)
                with _roots.heap.scope_context:
                    try:
                        value_143 = local_t2p_l45_43479e4ff3_2.get()
                        value_144 = local_t2p_l46_1d7e83e9bb_3.get()
                        value_145 = local_t2p_l43_afdf41e8b9_0.get()
                        if value_145 is None:
                            raise PortableFault(1, None)
                        value_146 = value_145.get()
                        value_147 = (value_146._fields[4].get() if value_146._addressed & (1 << 4) else value_146._fields[4])
                        value_148 = Type_t2p_rt_dom_document_ts_JsDomAttribute_33_69cce6807d(value_143, value_144, "", "", value_147)
                        local_t2p_l50_a93244f920_148 = _roots.bind(_Cell(value_148))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_150 = _roots.keep(local_t2p_l50_a93244f920_148)
                    value_151 = value_150
                value_152 = value_142.capacity
                try:
                    value_142.cells.append(_Cell(value_151))
                    value_153 = len(value_142.cells)
                    value_142.capacity = value_152 if value_153 <= value_152 else max(value_153, max(1, value_152 * 2))
                    if value_142.capacity != value_152:
                        value_142.owner = object()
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
            _stmt_stack.append([])
            try:
                value_154 = local_t2p_l43_afdf41e8b9_0.get()
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = local_t2p_l44_98e87f3811_1.get()
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = local_t2p_l45_43479e4ff3_2.get()
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = fn_t2p_rt_dom_document_ts_attributeChange_4_283b9f62fc(state, value_155, value_157, value_159, value_161)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c = False
def fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c"
    global _linked_fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c = True
    with state._heap.frame(state, (local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l51_495981ac44_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l52_4223434bf1_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l54_0591951947_8 = value_8
                _roots.scopes[-1].append(local_t2p_l54_0591951947_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l55_88de113ff7_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l55_88de113ff7_10)
                    value_13 = value_12
                local_t2p_l56_3eec12e389_13 = value_13
                _roots.scopes[-1].append(local_t2p_l56_3eec12e389_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                _stmt_stack[-1].append(value_15)
                local_t2p_l57_b6d032597d_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l58_6c79e4146d_16 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_18 = local_t2p_l58_6c79e4146d_16
                            value_19 = local_t2p_l54_0591951947_8
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = (value_20._fields[8].get() if value_20._addressed & (1 << 8) else value_20._fields[8])
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_18 < value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l54_0591951947_8
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = (value_29._fields[8].get() if value_29._addressed & (1 << 8) else value_29._fields[8])
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l58_6c79e4146d_16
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
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = fn_t2p_rt_dom_document_ts_qualified_3386____dfab49764b(state, value_36)
                                value_38 = local_t2p_l53_5fc9cb59f5_2.get()
                                value_39 = value_37 == value_38
                                if value_39:
                                    with _roots.heap.statement_context:
                                        value_40 = local_t2p_l54_0591951947_8
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = (value_41._fields[8].get() if value_41._addressed & (1 << 8) else value_41._fields[8])
                                        _stmt_stack[-1].append(value_42)
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = local_t2p_l58_6c79e4146d_16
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
                                        _stmt_stack[-1].append(value_47)
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_50)
                                        _stmt_stack[-1].append(value_51)
                                        local_t2p_l57_b6d032597d_15.value = value_51
                                else:
                                    with _roots.heap.statement_context:
                                        value_52 = local_t2p_l56_3eec12e389_13
                                        if value_52 is None:
                                            raise PortableFault(1, None)
                                        value_53 = value_52.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = local_t2p_l54_0591951947_8
                                        if value_54 is None:
                                            raise PortableFault(1, None)
                                        value_55 = value_54.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = (value_55._fields[8].get() if value_55._addressed & (1 << 8) else value_55._fields[8])
                                        _stmt_stack[-1].append(value_56)
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = local_t2p_l58_6c79e4146d_16
                                        value_59 = value_58
                                        if math.isnan(value_59):
                                            value_59 = 0
                                        elif math.isinf(value_59):
                                            value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                        else:
                                            value_59 = int(value_59)
                                        value_60 = int(value_59) & ((1 << 64) - 1)
                                        if value_60 < 0 or value_60 >= len(value_57.cells):
                                            raise PortableFault(1, None)
                                        value_61 = value_57.cells[value_60].get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = value_53.capacity
                                        try:
                                            value_53.cells.append(_Cell(value_61))
                                            value_63 = len(value_53.cells)
                                            value_53.capacity = value_62 if value_63 <= value_62 else max(value_63, max(1, value_62 * 2))
                                            if value_53.capacity != value_62:
                                                value_53.owner = object()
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
                                value_64 = local_t2p_l58_6c79e4146d_16
                                value_65 = value_64 + 1.0
                                local_t2p_l58_6c79e4146d_16 = value_65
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
                value_66 = local_t2p_l57_b6d032597d_15.get()
                _stmt_stack[-1].append(value_66)
                value_67 = value_66.tag
                value_68 = value_67 != 1
                if value_68:
                    try:
                        value_69 = None
                        try:
                            value_71 = local_t2p_l54_0591951947_8
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            value_70 = value_72
                        except PortableFault as value_73:
                            value_69 = value_73
                            value_70 = None
                        value_74 = local_t2p_l56_3eec12e389_13
                        if value_69 is not None:
                            raise value_69
                        value_70._cell(8).value = value_74
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_75 = None
                        try:
                            value_77 = local_t2p_l51_495981ac44_0.get()
                            if value_77 is None:
                                raise PortableFault(1, None)
                            value_78 = value_77.get()
                            value_76 = value_78
                        except PortableFault as value_79:
                            value_75 = value_79
                            value_76 = None
                        value_80 = local_t2p_l51_495981ac44_0.get()
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        value_82 = (value_81._fields[4].get() if value_81._addressed & (1 << 4) else value_81._fields[4])
                        value_83 = value_82 + 1.0
                        if value_75 is not None:
                            raise value_75
                        value_76._cell(4).value = value_83
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_84 = None
                        try:
                            value_86 = local_t2p_l54_0591951947_8
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86.get()
                            value_85 = value_87
                        except PortableFault as value_88:
                            value_84 = value_88
                            value_85 = None
                        value_89 = local_t2p_l51_495981ac44_0.get()
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89.get()
                        value_91 = (value_90._fields[4].get() if value_90._addressed & (1 << 4) else value_90._fields[4])
                        if value_84 is not None:
                            raise value_84
                        value_85._cell(7).value = value_91
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l51_495981ac44_0.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = local_t2p_l52_4223434bf1_1.get()
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l53_5fc9cb59f5_2.get()
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l57_b6d032597d_15.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = fn_t2p_rt_dom_document_ts_attributeChange_4_283b9f62fc(state, value_93, value_95, value_97, value_99)
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_dom_document_ts_jsDomToggleAttrib_a5931e08cc(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3) -> bool:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomToggleAttrib_a5931e08cc"
    with state._heap.frame(state, (local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l60_9f8a8b22eb_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l61_2f58a2b6a6_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 != 1
                local_t2p_l63_db453540ac_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l63_db453540ac_13
                value_16 = not (value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l62_b3013a9588_3.get()
                        value_18 = value_17 != 0.0
                        if value_18:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l59_1390630493_0.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l60_9f8a8b22eb_1.get()
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l61_2f58a2b6a6_2.get()
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("")
                                _stmt_stack[-1].append(value_25)
                                value_26 = fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_20, value_22, value_24, value_25)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l62_b3013a9588_3.get()
                value_28 = value_27 == 1.0
                if value_28:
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
                value_29 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l60_9f8a8b22eb_1.get()
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l61_2f58a2b6a6_2.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, value_30, value_32, value_34)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2"
    with state._heap.frame(state, (local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l64_adcd6ff785_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l65_f9c133897b_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                _stmt_stack[-1].append(value_10)
                local_t2p_l67_c324e1f797_10 = value_10
                _roots.scopes[-1].append(local_t2p_l67_c324e1f797_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l68_7c1e8a52bd_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l68_7c1e8a52bd_11
                            value_14 = local_t2p_l67_c324e1f797_10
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l64_adcd6ff785_0.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = local_t2p_l67_c324e1f797_10
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l68_7c1e8a52bd_11
                                    value_26 = value_25
                                    if math.isnan(value_26):
                                        value_26 = 0
                                    elif math.isinf(value_26):
                                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                    else:
                                        value_26 = int(value_26)
                                    value_27 = int(value_26) & ((1 << 64) - 1)
                                    if value_27 < 0 or value_27 >= len(value_24.cells):
                                        raise PortableFault(1, None)
                                    value_28 = value_24.cells[value_27].get()
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_22, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    local_t2p_l69_b7c6e616fa_30 = _roots.bind(_Cell(value_30))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l69_b7c6e616fa_30.get()
                                    _stmt_stack[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = (value_33._fields[3].get() if value_33._addressed & (1 << 3) else value_33._fields[3])
                                    value_35 = value_34 == "http://www.w3.org/1999/xhtml"
                                    value_36 = value_35
                                    if value_35:
                                        value_37 = local_t2p_l69_b7c6e616fa_30.get()
                                        _stmt_stack[-1].append(value_37)
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                                        value_40 = local_t2p_l66_5e235f308e_2.get()
                                        value_41 = value_39 == value_40
                                        value_36 = value_41
                                    if value_36:
                                        def value_42():
                                            nonlocal local_t2p_l68_7c1e8a52bd_11
                                            with _roots.heap.statement_context:
                                                value_43 = local_t2p_l69_b7c6e616fa_30.get()
                                                _stmt_stack[-1].append(value_43)
                                                if value_43 is None:
                                                    raise PortableFault(1, None)
                                                value_44 = value_43.get()
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                                                return (value_45,)
                                        _forwarded = value_42()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_46 = local_t2p_l68_7c1e8a52bd_11
                                value_47 = value_46 + 1.0
                                local_t2p_l68_7c1e8a52bd_11 = value_47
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
                value_48 = -(1.0)
                return value_48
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

def fn_t2p_rt_dom_document_ts_jsDomGetElementBy_89fb2b88e6(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomGetElementBy_89fb2b88e6"
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l71_410ee583b3_1.get()
                value_4 = value_3 == ""
                if value_4:
                    try:
                        value_5 = -(1.0)
                        return value_5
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
                        value_6 = _Cell(0.0)
                        value_7 = _Vector([value_6], 1)
                        local_t2p_l72_8a8b358134_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l72_8a8b358134_7)
                    value_10 = value_9
                local_t2p_l73_0c46b7f83c_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                while True:
                    try:
                        value_12 = local_t2p_l73_0c46b7f83c_10.get()
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        value_14 = len(value_13.cells)
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        value_16 = float(value_15)
                        value_17 = value_16 > 0.0
                        value_18 = value_17
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_18:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l73_0c46b7f83c_10.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = fn_t2p_rt_dom_document_ts_take_7212____261582d4a0(state, value_20)
                                local_t2p_l74_dfd2936577_21 = value_21
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l70_df915044d4_0.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l74_dfd2936577_21
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_24, value_26)
                                _stmt_stack[-1].append(value_27)
                                local_t2p_l75_8904cfc5f1_27 = _roots.bind(_Cell(value_27))
                            except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l76_7abea40ec6_28 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_30 = local_t2p_l76_7abea40ec6_28
                                            value_31 = local_t2p_l75_8904cfc5f1_27.get()
                                            if value_31 is None:
                                                raise PortableFault(1, None)
                                            value_32 = value_31.get()
                                            value_33 = (value_32._fields[8].get() if value_32._addressed & (1 << 8) else value_32._fields[8])
                                            if value_33 is None:
                                                raise PortableFault(1, None)
                                            value_34 = value_33.get()
                                            value_35 = len(value_34.cells)
                                            value_36 = int(value_35) & ((1 << 64) - 1)
                                            value_37 = float(value_36)
                                            value_38 = value_30 < value_37
                                            value_39 = value_38
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_39:
                                            break
                                        try:
                                            def value_40():
                                                nonlocal local_t2p_l74_dfd2936577_21, local_t2p_l76_7abea40ec6_28
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_41 = local_t2p_l75_8904cfc5f1_27.get()
                                                        if value_41 is None:
                                                            raise PortableFault(1, None)
                                                        value_42 = value_41.get()
                                                        value_43 = (value_42._fields[8].get() if value_42._addressed & (1 << 8) else value_42._fields[8])
                                                        if value_43 is None:
                                                            raise PortableFault(1, None)
                                                        value_44 = value_43.get()
                                                        value_45 = local_t2p_l76_7abea40ec6_28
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
                                                        local_t2p_l77_93acd82ba8_48 = value_48
                                                        _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_48)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_50 = local_t2p_l77_93acd82ba8_48
                                                        if value_50 is None:
                                                            raise PortableFault(1, None)
                                                        value_51 = value_50.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
                                                        value_53 = value_52 == ""
                                                        value_54 = value_53
                                                        if value_53:
                                                            value_55 = local_t2p_l77_93acd82ba8_48
                                                            if value_55 is None:
                                                                raise PortableFault(1, None)
                                                            value_56 = value_55.get()
                                                            _stmt_stack[-1].append(value_56)
                                                            value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                                                            value_58 = value_57 == "id"
                                                            value_54 = value_58
                                                        value_59 = value_54
                                                        if value_54:
                                                            value_60 = local_t2p_l77_93acd82ba8_48
                                                            if value_60 is None:
                                                                raise PortableFault(1, None)
                                                            value_61 = value_60.get()
                                                            _stmt_stack[-1].append(value_61)
                                                            value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                                                            value_63 = local_t2p_l71_410ee583b3_1.get()
                                                            value_64 = value_62 == value_63
                                                            value_59 = value_64
                                                        if value_59:
                                                            with _roots.heap.statement_context:
                                                                value_65 = local_t2p_l74_dfd2936577_21
                                                                return (value_65,)
                                                        else:
                                                            pass
                                            _forwarded = value_40()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_66():
                                                nonlocal local_t2p_l74_dfd2936577_21, local_t2p_l76_7abea40ec6_28
                                                try:
                                                    value_67 = local_t2p_l76_7abea40ec6_28
                                                    value_68 = value_67 + 1.0
                                                    local_t2p_l76_7abea40ec6_28 = value_68
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_66()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                try:
                                    value_69 = local_t2p_l75_8904cfc5f1_27.get()
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    value_71 = (value_70._fields[6].get() if value_70._addressed & (1 << 6) else value_70._fields[6])
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    value_73 = len(value_72.cells)
                                    value_74 = int(value_73) & ((1 << 64) - 1)
                                    value_75 = float(value_74)
                                    value_76 = value_75 - 1.0
                                    local_t2p_l78_74f2c69a00_76 = value_76
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_78 = local_t2p_l78_74f2c69a00_76
                                            value_79 = value_78 >= 0.0
                                            value_80 = value_79
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_80:
                                            break
                                        try:
                                            def value_81():
                                                nonlocal local_t2p_l74_dfd2936577_21, local_t2p_l78_74f2c69a00_76
                                                with _roots.heap.statement_context:
                                                    value_82 = local_t2p_l73_0c46b7f83c_10.get()
                                                    _stmt_stack[-1].append(value_82)
                                                    if value_82 is None:
                                                        raise PortableFault(1, None)
                                                    value_83 = value_82.get()
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = local_t2p_l75_8904cfc5f1_27.get()
                                                    _stmt_stack[-1].append(value_84)
                                                    if value_84 is None:
                                                        raise PortableFault(1, None)
                                                    value_85 = value_84.get()
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = (value_85._fields[6].get() if value_85._addressed & (1 << 6) else value_85._fields[6])
                                                    _stmt_stack[-1].append(value_86)
                                                    if value_86 is None:
                                                        raise PortableFault(1, None)
                                                    value_87 = value_86.get()
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = local_t2p_l78_74f2c69a00_76
                                                    value_89 = value_88
                                                    if math.isnan(value_89):
                                                        value_89 = 0
                                                    elif math.isinf(value_89):
                                                        value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                    else:
                                                        value_89 = int(value_89)
                                                    value_90 = int(value_89) & ((1 << 64) - 1)
                                                    if value_90 < 0 or value_90 >= len(value_87.cells):
                                                        raise PortableFault(1, None)
                                                    value_91 = value_87.cells[value_90].get()
                                                    value_92 = value_83.capacity
                                                    try:
                                                        value_83.cells.append(_Cell(value_91))
                                                        value_93 = len(value_83.cells)
                                                        value_83.capacity = value_92 if value_93 <= value_92 else max(value_93, max(1, value_92 * 2))
                                                        if value_83.capacity != value_92:
                                                            value_83.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_81()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_94():
                                                nonlocal local_t2p_l74_dfd2936577_21, local_t2p_l78_74f2c69a00_76
                                                try:
                                                    value_95 = local_t2p_l78_74f2c69a00_76
                                                    value_96 = value_95 - 1.0
                                                    local_t2p_l78_74f2c69a00_76 = value_96
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_94()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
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
                value_97 = -(1.0)
                return value_97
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

def fn_t2p_rt_dom_document_ts_take_7212____261582d4a0(state, local_t2p_l79_e582939d8a_0) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_take_7212____261582d4a0"
    with state._heap.frame(state, (local_t2p_l79_e582939d8a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l79_e582939d8a_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = local_t2p_l79_e582939d8a_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 - 1.0
                value_10 = value_9
                if math.isnan(value_10):
                    value_10 = 0
                elif math.isinf(value_10):
                    value_10 = ((1 << 64) - 1) if value_10 > 0 else 0
                else:
                    value_10 = int(value_10)
                value_11 = int(value_10) & ((1 << 64) - 1)
                if value_11 < 0 or value_11 >= len(value_3.cells):
                    raise PortableFault(1, None)
                value_12 = value_3.cells[value_11].get()
                local_t2p_l80_57d75c6e32_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l79_e582939d8a_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = value_17 > 0
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l79_e582939d8a_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l79_e582939d8a_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = len(value_21.cells)
                        value_23 = int(value_22) & ((1 << 64) - 1)
                        value_24 = value_23 - 1
                        value_25 = int(value_24) & ((1 << 64) - 1)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_26 = value_19.get()
                        _stmt_stack[-1].append(value_26)
                        if value_25 < 0 or value_25 > len(value_26.cells):
                            raise PortableFault(1, None)
                        for value_27 in value_26.cells[value_25:]:
                            value_27.clear()
                        del value_26.cells[value_25:]
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l80_57d75c6e32_12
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

_linked_fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962 = False
def fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1):
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962"
    global _linked_fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962 = True
    with state._heap.frame(state, (local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l81_ac80d6242e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l82_620cd159b2_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l83_8862fa430a_7 = value_7
                _roots.scopes[-1].append(local_t2p_l83_8862fa430a_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l83_8862fa430a_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                value_12 = value_11 == "#document"
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l83_8862fa430a_7
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                    value_17 = value_16 == "#documentType"
                    value_13 = value_17
                if value_13:
                    try:
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _roots.operands[0].append(value_18)
                        return value_18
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
                value_19 = local_t2p_l83_8862fa430a_7
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                value_22 = value_21 == "#text"
                value_23 = value_22
                if not value_22:
                    value_24 = local_t2p_l83_8862fa430a_7
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                    value_27 = value_26 == "#comment"
                    value_23 = value_27
                if value_23:
                    try:
                        value_28 = local_t2p_l83_8862fa430a_7
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        value_30 = (value_29._fields[4].get() if value_29._addressed & (1 << 4) else value_29._fields[4])
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _roots.operands[0].append(value_32)
                        return value_32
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
                local_t2p_l84_b80febd6a6_32 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_34 = _Vector([], 0)
                        local_t2p_l85_d19e62c43f_34 = _roots.bind(_Cell(value_34))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l85_d19e62c43f_34)
                    value_37 = value_36
                local_t2p_l86_e42fdd540d_37 = _roots.bind(_Cell(value_37))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_39 = local_t2p_l83_8862fa430a_7
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    value_41 = (value_40._fields[6].get() if value_40._addressed & (1 << 6) else value_40._fields[6])
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    value_43 = len(value_42.cells)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    value_45 = float(value_44)
                    value_46 = value_45 - 1.0
                    local_t2p_l87_b8501ed3b0_46 = value_46
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_48 = local_t2p_l87_b8501ed3b0_46
                            value_49 = value_48 >= 0.0
                            value_50 = value_49
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_50:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l86_e42fdd540d_37.get()
                                _stmt_stack[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l83_8862fa430a_7
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = (value_54._fields[6].get() if value_54._addressed & (1 << 6) else value_54._fields[6])
                                _stmt_stack[-1].append(value_55)
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l87_b8501ed3b0_46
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
                                value_61 = value_52.capacity
                                try:
                                    value_52.cells.append(_Cell(value_60))
                                    value_62 = len(value_52.cells)
                                    value_52.capacity = value_61 if value_62 <= value_61 else max(value_62, max(1, value_61 * 2))
                                    if value_52.capacity != value_61:
                                        value_52.owner = object()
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
                                value_63 = local_t2p_l87_b8501ed3b0_46
                                value_64 = value_63 - 1.0
                                local_t2p_l87_b8501ed3b0_46 = value_64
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
                while True:
                    try:
                        value_65 = local_t2p_l86_e42fdd540d_37.get()
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65.get()
                        value_67 = len(value_66.cells)
                        value_68 = int(value_67) & ((1 << 64) - 1)
                        value_69 = float(value_68)
                        value_70 = value_69 > 0.0
                        value_71 = value_70
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_71:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l81_ac80d6242e_0.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = local_t2p_l86_e42fdd540d_37.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = fn_t2p_rt_dom_document_ts_take_7212____261582d4a0(state, value_75)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_73, value_77)
                                _stmt_stack[-1].append(value_78)
                                local_t2p_l88_53a4f681e3_78 = _roots.bind(_Cell(value_78))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_80 = local_t2p_l88_53a4f681e3_78.get()
                                _stmt_stack[-1].append(value_80)
                                if value_80 is None:
                                    raise PortableFault(1, None)
                                value_81 = value_80.get()
                                _stmt_stack[-1].append(value_81)
                                value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                                value_83 = value_82 == "#text"
                                if value_83:
                                    try:
                                        value_84 = local_t2p_l84_b80febd6a6_32
                                        value_85 = local_t2p_l88_53a4f681e3_78.get()
                                        if value_85 is None:
                                            raise PortableFault(1, None)
                                        value_86 = value_85.get()
                                        value_87 = (value_86._fields[4].get() if value_86._addressed & (1 << 4) else value_86._fields[4])
                                        value_88 = value_84 + value_87
                                        local_t2p_l84_b80febd6a6_32 = value_88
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
                                    value_89 = local_t2p_l88_53a4f681e3_78.get()
                                    if value_89 is None:
                                        raise PortableFault(1, None)
                                    value_90 = value_89.get()
                                    value_91 = (value_90._fields[6].get() if value_90._addressed & (1 << 6) else value_90._fields[6])
                                    if value_91 is None:
                                        raise PortableFault(1, None)
                                    value_92 = value_91.get()
                                    value_93 = len(value_92.cells)
                                    value_94 = int(value_93) & ((1 << 64) - 1)
                                    value_95 = float(value_94)
                                    value_96 = value_95 - 1.0
                                    local_t2p_l89_8ab40717a2_96 = value_96
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_98 = local_t2p_l89_8ab40717a2_96
                                            value_99 = value_98 >= 0.0
                                            value_100 = value_99
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_100:
                                            break
                                        try:
                                            def value_101():
                                                nonlocal local_t2p_l84_b80febd6a6_32, local_t2p_l89_8ab40717a2_96
                                                with _roots.heap.statement_context:
                                                    value_102 = local_t2p_l86_e42fdd540d_37.get()
                                                    _stmt_stack[-1].append(value_102)
                                                    if value_102 is None:
                                                        raise PortableFault(1, None)
                                                    value_103 = value_102.get()
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = local_t2p_l88_53a4f681e3_78.get()
                                                    _stmt_stack[-1].append(value_104)
                                                    if value_104 is None:
                                                        raise PortableFault(1, None)
                                                    value_105 = value_104.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = (value_105._fields[6].get() if value_105._addressed & (1 << 6) else value_105._fields[6])
                                                    _stmt_stack[-1].append(value_106)
                                                    if value_106 is None:
                                                        raise PortableFault(1, None)
                                                    value_107 = value_106.get()
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = local_t2p_l89_8ab40717a2_96
                                                    value_109 = value_108
                                                    if math.isnan(value_109):
                                                        value_109 = 0
                                                    elif math.isinf(value_109):
                                                        value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                                                    else:
                                                        value_109 = int(value_109)
                                                    value_110 = int(value_109) & ((1 << 64) - 1)
                                                    if value_110 < 0 or value_110 >= len(value_107.cells):
                                                        raise PortableFault(1, None)
                                                    value_111 = value_107.cells[value_110].get()
                                                    value_112 = value_103.capacity
                                                    try:
                                                        value_103.cells.append(_Cell(value_111))
                                                        value_113 = len(value_103.cells)
                                                        value_103.capacity = value_112 if value_113 <= value_112 else max(value_113, max(1, value_112 * 2))
                                                        if value_103.capacity != value_112:
                                                            value_103.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_101()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_114():
                                                nonlocal local_t2p_l84_b80febd6a6_32, local_t2p_l89_8ab40717a2_96
                                                try:
                                                    value_115 = local_t2p_l89_8ab40717a2_96
                                                    value_116 = value_115 - 1.0
                                                    local_t2p_l89_8ab40717a2_96 = value_116
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_114()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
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
                value_117 = local_t2p_l84_b80febd6a6_32
                value_118 = value_117
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                _roots.operands[0].append(value_119)
                return value_119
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

_linked_fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__20b0dae1c7 = False
def fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__20b0dae1c7(state, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__20b0dae1c7"
    global _linked_fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__20b0dae1c7, unit_ac73ed8aef22, unit_eb89fb697373
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__20b0dae1c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__20b0dae1c7 = True
    with state._heap.frame(state, (local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l90_7eadb0def4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l91_73f9084c56_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l92_887e886a3b_7 = value_7
                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_7)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l93_bae8f70828_8 = "http://www.w3.org/1999/xhtml"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l92_887e886a3b_7
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
                value_13 = value_12 != "button"
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l92_887e886a3b_7
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                    value_18 = local_t2p_l93_bae8f70828_8
                    value_19 = value_17 != value_18
                    value_14 = value_19
                value_20 = value_14
                if not value_14:
                    value_21 = local_t2p_l90_7eadb0def4_0.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l91_73f9084c56_1.get()
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell("disabled")
                    _stmt_stack[-1].append(value_25)
                    value_26 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_22, value_24, value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = value_26.tag
                    value_28 = value_27 != 1
                    value_20 = value_28
                if value_20:
                    try:
                        value_29 = -(1.0)
                        return value_29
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
                value_30 = local_t2p_l90_7eadb0def4_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l91_73f9084c56_1.get()
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("type")
                _stmt_stack[-1].append(value_34)
                value_35 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_31, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l94_457d2acd90_35 = value_35
                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l94_457d2acd90_35
                value_38 = value_37.tag
                value_39 = value_38 == 4
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l94_457d2acd90_35
                        if value_40.tag != 4:
                            raise PortableFault(1, None)
                        value_41 = value_40._read(0)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_42)
                        local_t2p_l95_83189293b8_43 = value_43
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l95_83189293b8_43
                        value_46 = value_45 == "button"
                        value_47 = value_46
                        if not value_46:
                            value_48 = local_t2p_l95_83189293b8_43
                            value_49 = value_48 == "reset"
                            value_47 = value_49
                        if value_47:
                            try:
                                value_50 = -(1.0)
                                return value_50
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
                        value_51 = local_t2p_l95_83189293b8_43
                        value_52 = value_51 != "submit"
                        value_53 = value_52
                        if value_52:
                            value_54 = local_t2p_l90_7eadb0def4_0.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l91_73f9084c56_1.get()
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell("command")
                            _stmt_stack[-1].append(value_58)
                            value_59 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_55, value_57, value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = value_59.tag
                            value_61 = value_60 != 1
                            value_62 = value_61
                            if not value_61:
                                value_63 = local_t2p_l90_7eadb0def4_0.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = local_t2p_l91_73f9084c56_1.get()
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell("commandfor")
                                _stmt_stack[-1].append(value_67)
                                value_68 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_64, value_66, value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = value_68.tag
                                value_70 = value_69 != 1
                                value_62 = value_70
                            value_53 = value_62
                        if value_53:
                            try:
                                value_71 = -(1.0)
                                return value_71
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
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l90_7eadb0def4_0.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l91_73f9084c56_1.get()
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("command")
                        _stmt_stack[-1].append(value_76)
                        value_77 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_73, value_75, value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = value_77.tag
                        value_79 = value_78 != 1
                        value_80 = value_79
                        if not value_79:
                            value_81 = local_t2p_l90_7eadb0def4_0.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l91_73f9084c56_1.get()
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell("commandfor")
                            _stmt_stack[-1].append(value_85)
                            value_86 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_82, value_84, value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = value_86.tag
                            value_88 = value_87 != 1
                            value_80 = value_88
                        if value_80:
                            try:
                                value_89 = -(1.0)
                                return value_89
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_90 = -(1.0)
                local_t2p_l96_15cb31a92e_90 = value_90
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_92 = local_t2p_l92_887e886a3b_7
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                value_94 = (value_93._fields[5].get() if value_93._addressed & (1 << 5) else value_93._fields[5])
                local_t2p_l97_710aa6b62f_94 = value_94
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_96 = local_t2p_l97_710aa6b62f_94
                        value_97 = value_96 >= 0.0
                        value_98 = value_97
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_98:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_99 = local_t2p_l90_7eadb0def4_0.get()
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = local_t2p_l97_710aa6b62f_94
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_100, value_102)
                                _stmt_stack[-1].append(value_103)
                                local_t2p_l98_fb80d8a83a_103 = value_103
                                _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_103)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_105 = local_t2p_l98_fb80d8a83a_103
                                if value_105 is None:
                                    raise PortableFault(1, None)
                                value_106 = value_105.get()
                                _stmt_stack[-1].append(value_106)
                                value_107 = (value_106._fields[3].get() if value_106._addressed & (1 << 3) else value_106._fields[3])
                                value_108 = local_t2p_l93_bae8f70828_8
                                value_109 = value_107 == value_108
                                value_110 = value_109
                                if value_109:
                                    value_111 = local_t2p_l98_fb80d8a83a_103
                                    if value_111 is None:
                                        raise PortableFault(1, None)
                                    value_112 = value_111.get()
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = (value_112._fields[2].get() if value_112._addressed & (1 << 2) else value_112._fields[2])
                                    value_114 = value_113 == "form"
                                    value_110 = value_114
                                value_115 = value_110
                                if value_110:
                                    value_116 = local_t2p_l96_15cb31a92e_90
                                    value_117 = value_116 < 0.0
                                    value_115 = value_117
                                if value_115:
                                    try:
                                        value_118 = local_t2p_l97_710aa6b62f_94
                                        local_t2p_l96_15cb31a92e_90 = value_118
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
                                value_119 = local_t2p_l98_fb80d8a83a_103
                                if value_119 is None:
                                    raise PortableFault(1, None)
                                value_120 = value_119.get()
                                _stmt_stack[-1].append(value_120)
                                value_121 = (value_120._fields[3].get() if value_120._addressed & (1 << 3) else value_120._fields[3])
                                value_122 = local_t2p_l93_bae8f70828_8
                                value_123 = value_121 == value_122
                                value_124 = value_123
                                if value_123:
                                    value_125 = local_t2p_l98_fb80d8a83a_103
                                    if value_125 is None:
                                        raise PortableFault(1, None)
                                    value_126 = value_125.get()
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = (value_126._fields[2].get() if value_126._addressed & (1 << 2) else value_126._fields[2])
                                    value_128 = value_127 == "fieldset"
                                    value_124 = value_128
                                value_129 = value_124
                                if value_124:
                                    value_130 = local_t2p_l90_7eadb0def4_0.get()
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = local_t2p_l97_710aa6b62f_94
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell("disabled")
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_131, value_133, value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = value_135.tag
                                    value_137 = value_136 != 1
                                    value_129 = value_137
                                if value_129:
                                    _stmt_stack.append([])
                                    try:
                                        value_138 = _Cell("t2p: disabled fieldset submit activation requires its first-legend protocol")
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_138)
                                        _stmt_stack[-1].append(value_139)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_140 = -(1.0)
                                        return value_140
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
                                value_141 = local_t2p_l97_710aa6b62f_94
                                value_142 = value_141 == 0.0
                                if value_142:
                                    _stmt_stack.append([])
                                    try:
                                        raise _Break()
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_143 = local_t2p_l98_fb80d8a83a_103
                                if value_143 is None:
                                    raise PortableFault(1, None)
                                value_144 = value_143.get()
                                value_145 = (value_144._fields[5].get() if value_144._addressed & (1 << 5) else value_144._fields[5])
                                local_t2p_l97_710aa6b62f_94 = value_145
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
                value_146 = local_t2p_l97_710aa6b62f_94
                value_147 = value_146 != 0.0
                if value_147:
                    try:
                        value_148 = -(1.0)
                        return value_148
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
                value_149 = local_t2p_l90_7eadb0def4_0.get()
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = local_t2p_l91_73f9084c56_1.get()
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("form")
                _stmt_stack[-1].append(value_153)
                value_154 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_150, value_152, value_153)
                _stmt_stack[-1].append(value_154)
                local_t2p_l99_92f082e013_154 = value_154
                _roots.scopes[-1].append(local_t2p_l99_92f082e013_154)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_156 = local_t2p_l99_92f082e013_154
                value_157 = value_156.tag
                value_158 = value_157 != 4
                if value_158:
                    try:
                        value_159 = local_t2p_l96_15cb31a92e_90
                        return value_159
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
                value_160 = local_t2p_l90_7eadb0def4_0.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l99_92f082e013_154
                if value_162.tag != 4:
                    raise PortableFault(1, None)
                value_163 = value_162._read(0)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = fn_t2p_rt_dom_document_ts_jsDomGetElementBy_89fb2b88e6(state, value_161, value_164)
                local_t2p_l100_b145b592de_165 = value_165
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_167 = local_t2p_l100_b145b592de_165
                value_168 = value_167 < 0.0
                if value_168:
                    try:
                        value_169 = -(1.0)
                        return value_169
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
                value_170 = local_t2p_l90_7eadb0def4_0.get()
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = local_t2p_l100_b145b592de_165
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_171, value_173)
                _stmt_stack[-1].append(value_174)
                local_t2p_l101_11840e347f_174 = value_174
                _roots.scopes[-1].append(local_t2p_l101_11840e347f_174)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_176 = local_t2p_l101_11840e347f_174
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176.get()
                _stmt_stack[-1].append(value_177)
                value_178 = (value_177._fields[2].get() if value_177._addressed & (1 << 2) else value_177._fields[2])
                value_179 = value_178 == "form"
                value_180 = value_179
                if value_179:
                    value_181 = local_t2p_l101_11840e347f_174
                    if value_181 is None:
                        raise PortableFault(1, None)
                    value_182 = value_181.get()
                    _stmt_stack[-1].append(value_182)
                    value_183 = (value_182._fields[3].get() if value_182._addressed & (1 << 3) else value_182._fields[3])
                    value_184 = local_t2p_l93_bae8f70828_8
                    value_185 = value_183 == value_184
                    value_180 = value_185
                if value_180:
                    value_187 = local_t2p_l100_b145b592de_165
                    value_186 = value_187
                else:
                    value_188 = -(1.0)
                    value_186 = value_188
                return value_186
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_dom_document_ts_t2p_static_fn_294_ccef8b0313(state, local_t2p_l102_cfdbf1cea5_0) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_t2p_static_fn_294_ccef8b0313"
    with state._heap.frame(state, (local_t2p_l102_cfdbf1cea5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_document_ts_t2p_static_fn_307_9d65c576ee(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_t2p_static_fn_307_9d65c576ee"
    with state._heap.frame(state, (local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_document_ts_t2p_static_fn_312_65fd8d24e7(state, local_t2p_l105_94afa48e74_0) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_t2p_static_fn_312_65fd8d24e7"
    with state._heap.frame(state, (local_t2p_l105_94afa48e74_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
