# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363536343639373436313632366336353566373437335f733530366636393665373435663333333733393332"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_offset_c1d60fe581(self):
        return self._cell(1)

class Type_t2p_rt_browser_editable_ts_Edit_3836____f68bd52e96(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363536343639373436313632366336353566373437335f73343536343639373435663333333833333336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(0)

    @property
    def _slot_at_b1d6b91b67(self):
        return self._cell(1)

    @property
    def _slot_lost_76f75e6129(self):
        return self._cell(2)

    @property
    def _slot_removed_e1f79758cc(self):
        return self._cell(3)

    @property
    def _slot_added_279b8a60f4(self):
        return self._cell(4)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(5)

    @property
    def _slot_next_c6c1c9a9c8(self):
        return self._cell(6)

class Type_t2p_rt_browser_editable_ts_HistoryCell_3_0eb0c8d965(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363536343639373436313632366336353566373437335f733438363937333734366637323739343336353663366335663333333933343339"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_edits_9af489b54b(self):
        return self._cell(0)

class Type_t2p_rt_browser_editable_ts_Span_3986____9992db6c9e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363536343639373436313632366336353566373437335f73353337303631366535663333333933383336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_low_6c1ff09db3(self):
        return self._cell(0)

    @property
    def _slot_high_6ef7c9b15e(self):
        return self._cell(1)

    @property
    def _slot_fixed_992a93455c(self):
        return self._cell(2)

    @property
    def _slot_cursor_46a4eebd20(self):
        return self._cell(3)

class Type_t2p_rt_browser_editable_ts_SelectionStat_46bc2071fd(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363536343639373436313632366336353566373437335f733533363536633635363337343639366636653533373436313734363535663334333033353337"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_dom_7e6e9877ff(self):
        return self._cell(0)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(1)

    @property
    def _slot_frozen_ffb304816a(self):
        return self._cell(2)

    @property
    def _slot_ranges_47da8304ae(self):
        return self._cell(3)

    @property
    def _slot_current_97b0560280(self):
        return self._cell(4)

    @property
    def _slot_direction_93c4abe27c(self):
        return self._cell(5)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(6)

    @property
    def _slot_tail_0c62f876ef(self):
        return self._cell(7)

    @property
    def _slot_observing_a08c21fc7b(self):
        return self._cell(8)

    @property
    def _slot_focus_c51faa1485(self):
        return self._cell(9)

_linked_fn_t2p_rt_browser_editable_ts_index_1054____5590998590 = False
def fn_t2p_rt_browser_editable_ts_index_1054____5590998590(state, local_t2p_l10263_d1eee24863_0, local_t2p_l10264_31b759d7d0_1) -> float:
    "Generated function: fn_t2p_rt_browser_editable_ts_index_1054____5590998590"
    global _linked_fn_t2p_rt_browser_editable_ts_index_1054____5590998590, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_index_1054____5590998590:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_index_1054____5590998590 = True
    with state._heap.frame(state, (local_t2p_l10263_d1eee24863_0, local_t2p_l10264_31b759d7d0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10263_d1eee24863_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l10264_31b759d7d0_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("Element")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_4, value_7, value_8)
                local_t2p_l10265_6319acdbd4_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l10263_d1eee24863_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l10265_6319acdbd4_9
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[3].get() if value_18._addressed & (1 << 3) else value_18._fields[3])
                value_20 = value_19 != "http://www.w3.org/1999/xhtml"
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_21)
                        _stmt_stack[-1].append(value_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = -(1.0)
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
            try:
                value_24 = local_t2p_l10265_6319acdbd4_9
                return value_24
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

_linked_fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7 = False
def fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7(state, local_t2p_l10266_f40fd25e30_0, local_t2p_l10267_e34b1ce7de_1) -> str:
    "Generated function: fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7"
    global _linked_fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7, unit_bc6bfd611a40, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7 = True
    with state._heap.frame(state, (local_t2p_l10266_f40fd25e30_0, local_t2p_l10267_e34b1ce7de_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10266_f40fd25e30_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10267_e34b1ce7de_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("contenteditable")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_6, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l10268_5257196292_10 = value_10
                _roots.scopes[-1].append(local_t2p_l10268_5257196292_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l10268_5257196292_10
                value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                value_14 = value_13 != 4
                if value_14:
                    try:
                        return "inherit"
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
                value_15 = local_t2p_l10268_5257196292_10
                if value_15.tag != 4:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_17)
                local_t2p_l10269_3df2a1efcb_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l10269_3df2a1efcb_18
                value_21 = value_20 == ""
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l10269_3df2a1efcb_18
                    value_24 = value_23 == "true"
                    value_22 = value_24
                if value_22:
                    value_25 = "true"
                else:
                    value_26 = local_t2p_l10269_3df2a1efcb_18
                    value_27 = value_26 == "false"
                    if value_27:
                        value_28 = "false"
                    else:
                        value_29 = local_t2p_l10269_3df2a1efcb_18
                        value_30 = value_29 == "plaintext-only"
                        if value_30:
                            value_32 = local_t2p_l10269_3df2a1efcb_18
                            value_31 = value_32
                        else:
                            value_31 = "inherit"
                        value_28 = value_31
                    value_25 = value_28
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

_linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890 = False
def fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890(state, local_t2p_l10270_6ffe55cd10_0, local_t2p_l10271_d9fedba818_1) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890"
    global _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890 = True
    with state._heap.frame(state, (local_t2p_l10270_6ffe55cd10_0, local_t2p_l10271_d9fedba818_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10270_6ffe55cd10_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l10271_d9fedba818_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10270_6ffe55cd10_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("HTMLElement")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l10272_200e8e5542_12 = value_12
                _roots.scopes[-1].append(local_t2p_l10272_200e8e5542_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l10272_200e8e5542_12
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("HTMLElement.prototype")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("contentEditable")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("get")
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l10270_6ffe55cd10_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _Cell(value_23)
                        return value_22(value_24)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d), (state, capture0,))
                value_25 = _roots.keep(value_22(value_21))
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_16, value_17, value_18, value_19, value_26)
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
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l10272_200e8e5542_12
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("HTMLElement.prototype")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("contentEditable")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("set")
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l10270_6ffe55cd10_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _Cell(value_37)
                        return value_36(value_38)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e), (state, capture0,))
                value_39 = _roots.keep(value_36(value_35))
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_30, value_31, value_32, value_33, value_40)
                _stmt_stack[-1].append(value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l10272_200e8e5542_12
                value_43 = _storage._copy_722c8d56560652(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("HTMLElement.prototype")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("isContentEditable")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("get")
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l10270_6ffe55cd10_0.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                def value_50(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        return value_50(value_52)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96), (state, capture0,))
                value_53 = _roots.keep(value_50(value_49))
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_44, value_45, value_46, value_47, value_54)
                _stmt_stack[-1].append(value_55)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7 = False
def fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, local_t2p_l10273_f52e6ea105_0):
    "Generated function: fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7"
    global _linked_fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7 = True
    with state._heap.frame(state, (local_t2p_l10273_f52e6ea105_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l10274_f12d0fb8ed_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l10274_f12d0fb8ed_2)
                    value_5 = value_4
                local_t2p_l10275_6d4dbfd0ac_5 = value_5
                _roots.scopes[-1].append(local_t2p_l10275_6d4dbfd0ac_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_browser_editable_ts_realms_4272___a75663de0d.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l10273_f52e6ea105_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10275_6d4dbfd0ac_5
                if not isinstance(value_7, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_7.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                value_10 = _roots.keep(value_7.entries.get(id(value_8)))
                if value_10 is None:
                    value_11 = value_9
                else:
                    value_11 = value_10[1]
                value_12 = _roots.keep(value_11)
                local_t2p_l10276_6843cbd0e0_12 = value_12
                _roots.scopes[-1].append(local_t2p_l10276_6843cbd0e0_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l10276_6843cbd0e0_12
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_18 == 0.0
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = _Cell("t2p: document selection is unavailable")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_20)
                        _stmt_stack[-1].append(value_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l10276_6843cbd0e0_12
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

_linked_fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59 = False
def fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59(state, local_t2p_l10277_39f2deb561_0, local_t2p_l10278_3bda31d8d8_1) -> float:
    "Generated function: fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59"
    global _linked_fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59 = True
    with state._heap.frame(state, (local_t2p_l10277_39f2deb561_0, local_t2p_l10278_3bda31d8d8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10277_39f2deb561_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10278_3bda31d8d8_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l10279_d9484b39e6_9 = value_9
                _roots.scopes[-1].append(local_t2p_l10279_d9484b39e6_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l10279_d9484b39e6_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = value_13 == "#text"
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l10279_d9484b39e6_9
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                    value_19 = value_18 == "#comment"
                    value_15 = value_19
                if value_15:
                    value_21 = local_t2p_l10279_d9484b39e6_9
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[4].get() if value_22._addressed & (1 << 4) else value_22._fields[4])
                    value_24 = _roots.keep(len(value_23.encode('utf-16-le')) // 2)
                    value_25 = int(value_24) & ((1 << 64) - 1)
                    value_26 = float(value_25)
                    value_20 = value_26
                else:
                    value_27 = local_t2p_l10279_d9484b39e6_9
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = (value_28._fields[6].get() if value_28._addressed & (1 << 6) else value_28._fields[6])
                    _stmt_stack[-1].append(value_29)
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = len(value_30.cells)
                    value_32 = int(value_31) & ((1 << 64) - 1)
                    value_33 = float(value_32)
                    value_20 = value_33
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

_linked_fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531 = False
def fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531(state, local_t2p_l10280_8e61c4e315_0, local_t2p_l10281_9cebd4b151_1, local_t2p_l10282_87dc824b34_2, local_t2p_l10283_dba020ff73_3):
    "Generated function: fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531"
    global _linked_fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531 = True
    with state._heap.frame(state, (local_t2p_l10280_8e61c4e315_0, local_t2p_l10281_9cebd4b151_1, local_t2p_l10282_87dc824b34_2, local_t2p_l10283_dba020ff73_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10282_87dc824b34_2.get()
                value_6 = local_t2p_l10280_8e61c4e315_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l10281_9cebd4b151_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59(state, value_7, value_9)
                value_11 = value_5 > value_10
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l10280_8e61c4e315_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("IndexSizeError")
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l10283_dba020ff73_3.get()
                        value_16 = value_15 + "There is no child at offset "
                        with _roots.heap.scope_context:
                            try:
                                value_17 = local_t2p_l10282_87dc824b34_2.get()
                                local_t2p_l10284_2869f1db73_17 = value_17
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = local_t2p_l10284_2869f1db73_17
                            value_20 = value_19 == 0.0
                            if value_20:
                                value_21 = "0"
                            else:
                                value_22 = local_t2p_l10284_2869f1db73_17
                                value_23 = _roots.keep(_t2p_float_text(value_22, 64, "Decimal"))
                                value_21 = value_23
                            value_24 = _roots.keep(value_21)
                        value_25 = value_16 + value_24
                        value_26 = value_25 + "."
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_13, value_14, value_27)
                        _stmt_stack[-1].append(value_28)
                        raise _Thrown("_exception_722c8d56560652", value_28, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l10281_9cebd4b151_1.get()
                        value_30 = local_t2p_l10282_87dc824b34_2.get()
                        value_31 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_29, value_30)
                        local_t2p_l10285_11075989e7_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l10285_11075989e7_31)
                    value_34 = value_33
                raise _Return(value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc = False
def fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, local_t2p_l10286_35dc6e48ed_0, local_t2p_l10287_38caeff0c5_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc"
    global _linked_fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc = True
    with state._heap.frame(state, (local_t2p_l10286_35dc6e48ed_0, local_t2p_l10287_38caeff0c5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l10288_c683d17f3e_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l10288_c683d17f3e_3)
                    value_6 = value_5
                local_t2p_l10289_88ad8c99d7_6 = value_6
                _roots.scopes[-1].append(local_t2p_l10289_88ad8c99d7_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l10287_38caeff0c5_1.get()
                local_t2p_l10290_d6819144bf_8 = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_10 = local_t2p_l10290_d6819144bf_8
                        value_11 = value_10 >= 0.0
                        value_12 = value_11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_12:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l10289_88ad8c99d7_6
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l10290_d6819144bf_8
                            value_16 = value_14.capacity
                            try:
                                value_14.cells.append(_Cell(value_15))
                                value_17 = len(value_14.cells)
                                value_14.capacity = value_16 if value_17 <= value_16 else max(value_17, max(1, value_16 * 2))
                                if value_14.capacity != value_16:
                                    value_14.owner = object()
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
                            value_18 = local_t2p_l10286_35dc6e48ed_0.get()
                            _stmt_stack[-1].append(value_18)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l10290_d6819144bf_8
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_21, value_23)
                            _stmt_stack[-1].append(value_24)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
                            local_t2p_l10290_d6819144bf_8 = value_26
                        except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l10289_88ad8c99d7_6
                _roots.operands[0].append(value_27)
                return value_27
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

_linked_fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7 = False
def fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, local_t2p_l10291_426511cc06_0, local_t2p_l10292_1cd8e53b54_1, local_t2p_l10293_5bd766310c_2) -> float:
    "Generated function: fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7"
    global _linked_fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7 = True
    with state._heap.frame(state, (local_t2p_l10291_426511cc06_0, local_t2p_l10292_1cd8e53b54_1, local_t2p_l10293_5bd766310c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10291_426511cc06_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l10292_1cd8e53b54_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                _stmt_stack[-1].append(value_12)
                local_t2p_l10294_108fdf5491_12 = value_12
                _roots.scopes[-1].append(local_t2p_l10294_108fdf5491_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l10295_40428a0502_13 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_15 = local_t2p_l10295_40428a0502_13
                            value_16 = local_t2p_l10294_108fdf5491_12
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_15 < value_20
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l10294_108fdf5491_12
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l10295_40428a0502_13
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
                                value_29 = local_t2p_l10293_5bd766310c_2.get()
                                value_30 = value_28 == value_29
                                if value_30:
                                    try:
                                        value_31 = local_t2p_l10295_40428a0502_13
                                        return value_31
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
                                value_32 = local_t2p_l10295_40428a0502_13
                                value_33 = value_32 + 1.0
                                local_t2p_l10295_40428a0502_13 = value_33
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
                value_34 = _Cell("t2p: invalid range ancestry")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_34)
                _stmt_stack[-1].append(value_35)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = -(1.0)
                return value_36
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

def fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, local_t2p_l10296_2c309400d0_0, local_t2p_l10297_4d9e08b6ec_1) -> bool:
    "Generated function: fn_t2p_rt_browser_editable_ts_same_5416____03332ae093"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l10296_2c309400d0_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
            value_6 = local_t2p_l10297_4d9e08b6ec_1.get()
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6.get()
            value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
            value_9 = value_5 == value_8
            value_10 = value_9
            if value_9:
                value_11 = local_t2p_l10296_2c309400d0_0.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = local_t2p_l10297_4d9e08b6ec_1.get()
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                value_17 = value_13 == value_16
                value_10 = value_17
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l10296_2c309400d0_0, local_t2p_l10297_4d9e08b6ec_1, _leaf_result))

def fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, local_t2p_l10298_3dd625a881_0, local_t2p_l10299_c0b636c9a0_1, local_t2p_l10300_102c7fb772_2) -> float:
    "Generated function: fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c"
    with state._heap.frame(state, (local_t2p_l10298_3dd625a881_0, local_t2p_l10299_c0b636c9a0_1, local_t2p_l10300_102c7fb772_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10298_3dd625a881_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10299_c0b636c9a0_1.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_5, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l10301_bad2f6cad0_10 = value_10
                _roots.scopes[-1].append(local_t2p_l10301_bad2f6cad0_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l10298_3dd625a881_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l10300_102c7fb772_2.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_13, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l10302_4c658258e6_18 = value_18
                _roots.scopes[-1].append(local_t2p_l10302_4c658258e6_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l10301_bad2f6cad0_10
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_24 - 1.0
                local_t2p_l10303_2048f9c5b3_25 = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_27 = local_t2p_l10302_4c658258e6_18
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                value_29 = len(value_28.cells)
                value_30 = int(value_29) & ((1 << 64) - 1)
                value_31 = float(value_30)
                value_32 = value_31 - 1.0
                local_t2p_l10304_47dd1635a4_32 = value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_34 = -(1.0)
                local_t2p_l10305_5260920e1f_34 = value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_36 = local_t2p_l10303_2048f9c5b3_25
                        value_37 = value_36 >= 0.0
                        value_38 = value_37
                        if value_37:
                            value_39 = local_t2p_l10304_47dd1635a4_32
                            value_40 = value_39 >= 0.0
                            value_38 = value_40
                        value_41 = value_38
                        if value_38:
                            value_42 = local_t2p_l10301_bad2f6cad0_10
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            value_44 = local_t2p_l10303_2048f9c5b3_25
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
                            value_48 = local_t2p_l10302_4c658258e6_18
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            value_50 = local_t2p_l10304_47dd1635a4_32
                            value_51 = value_50
                            if math.isnan(value_51):
                                value_51 = 0
                            elif math.isinf(value_51):
                                value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                            else:
                                value_51 = int(value_51)
                            value_52 = int(value_51) & ((1 << 64) - 1)
                            if value_52 < 0 or value_52 >= len(value_49.cells):
                                raise PortableFault(1, None)
                            value_53 = value_49.cells[value_52].get()
                            value_54 = value_47 == value_53
                            value_41 = value_54
                        value_55 = value_41
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_55:
                        break
                    try:
                        try:
                            value_56 = local_t2p_l10301_bad2f6cad0_10
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            value_58 = local_t2p_l10303_2048f9c5b3_25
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
                            local_t2p_l10305_5260920e1f_34 = value_61
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_62 = local_t2p_l10303_2048f9c5b3_25
                            value_63 = value_62 - 1.0
                            local_t2p_l10303_2048f9c5b3_25 = value_63
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_64 = local_t2p_l10304_47dd1635a4_32
                            value_65 = value_64 - 1.0
                            local_t2p_l10304_47dd1635a4_32 = value_65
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
            try:
                value_66 = local_t2p_l10305_5260920e1f_34
                return value_66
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

def fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e(state, local_t2p_l10306_0452c610c3_0, local_t2p_l10307_beb7d74b20_1, local_t2p_l10308_536db9b243_2) -> bool:
    "Generated function: fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e"
    with state._heap.frame(state, (local_t2p_l10306_0452c610c3_0, local_t2p_l10307_beb7d74b20_1, local_t2p_l10308_536db9b243_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10307_beb7d74b20_1.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                value_7 = local_t2p_l10308_536db9b243_2.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = value_6 == value_9
                if value_10:
                    try:
                        value_11 = local_t2p_l10307_beb7d74b20_1.get()
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.get()
                        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                        value_14 = local_t2p_l10308_536db9b243_2.get()
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                        value_17 = value_13 < value_16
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
                value_18 = local_t2p_l10306_0452c610c3_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l10307_beb7d74b20_1.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_19, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l10309_9fde724776_24 = value_24
                _roots.scopes[-1].append(local_t2p_l10309_9fde724776_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l10306_0452c610c3_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l10308_536db9b243_2.get()
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_27, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l10310_0aecc101fe_32 = value_32
                _roots.scopes[-1].append(local_t2p_l10310_0aecc101fe_32)
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l10309_9fde724776_24
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                value_36 = len(value_35.cells)
                value_37 = int(value_36) & ((1 << 64) - 1)
                value_38 = float(value_37)
                value_39 = value_38 - 1.0
                local_t2p_l10311_15174a0c83_39 = value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_41 = local_t2p_l10310_0aecc101fe_32
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                value_43 = len(value_42.cells)
                value_44 = int(value_43) & ((1 << 64) - 1)
                value_45 = float(value_44)
                value_46 = value_45 - 1.0
                local_t2p_l10312_6fa9649048_46 = value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_48 = -(1.0)
                local_t2p_l10313_4467832a38_48 = value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_50 = local_t2p_l10311_15174a0c83_39
                        value_51 = value_50 >= 0.0
                        value_52 = value_51
                        if value_51:
                            value_53 = local_t2p_l10312_6fa9649048_46
                            value_54 = value_53 >= 0.0
                            value_52 = value_54
                        value_55 = value_52
                        if value_52:
                            value_56 = local_t2p_l10309_9fde724776_24
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            value_58 = local_t2p_l10311_15174a0c83_39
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
                            value_62 = local_t2p_l10310_0aecc101fe_32
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            value_64 = local_t2p_l10312_6fa9649048_46
                            value_65 = value_64
                            if math.isnan(value_65):
                                value_65 = 0
                            elif math.isinf(value_65):
                                value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                            else:
                                value_65 = int(value_65)
                            value_66 = int(value_65) & ((1 << 64) - 1)
                            if value_66 < 0 or value_66 >= len(value_63.cells):
                                raise PortableFault(1, None)
                            value_67 = value_63.cells[value_66].get()
                            value_68 = value_61 == value_67
                            value_55 = value_68
                        value_69 = value_55
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_69:
                        break
                    try:
                        try:
                            value_70 = local_t2p_l10309_9fde724776_24
                            if value_70 is None:
                                raise PortableFault(1, None)
                            value_71 = value_70.get()
                            value_72 = local_t2p_l10311_15174a0c83_39
                            value_73 = value_72
                            if math.isnan(value_73):
                                value_73 = 0
                            elif math.isinf(value_73):
                                value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                            else:
                                value_73 = int(value_73)
                            value_74 = int(value_73) & ((1 << 64) - 1)
                            if value_74 < 0 or value_74 >= len(value_71.cells):
                                raise PortableFault(1, None)
                            value_75 = value_71.cells[value_74].get()
                            local_t2p_l10313_4467832a38_48 = value_75
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_76 = local_t2p_l10311_15174a0c83_39
                            value_77 = value_76 - 1.0
                            local_t2p_l10311_15174a0c83_39 = value_77
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_78 = local_t2p_l10312_6fa9649048_46
                            value_79 = value_78 - 1.0
                            local_t2p_l10312_6fa9649048_46 = value_79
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
                value_80 = local_t2p_l10313_4467832a38_48
                value_81 = value_80 < 0.0
                if value_81:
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
                value_82 = local_t2p_l10311_15174a0c83_39
                value_83 = value_82 < 0.0
                if value_83:
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l10307_beb7d74b20_1.get()
                        _stmt_stack[-1].append(value_84)
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = (value_85._fields[1].get() if value_85._addressed & (1 << 1) else value_85._fields[1])
                        value_87 = local_t2p_l10306_0452c610c3_0.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l10313_4467832a38_48
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l10310_0aecc101fe_32
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l10312_6fa9649048_46
                        value_94 = value_93
                        if math.isnan(value_94):
                            value_94 = 0
                        elif math.isinf(value_94):
                            value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                        else:
                            value_94 = int(value_94)
                        value_95 = int(value_94) & ((1 << 64) - 1)
                        if value_95 < 0 or value_95 >= len(value_92.cells):
                            raise PortableFault(1, None)
                        value_96 = value_92.cells[value_95].get()
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, value_88, value_90, value_97)
                        value_99 = value_86 <= value_98
                        return value_99
                    except (_Return, _Thrown) as _stmt_error:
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
                value_100 = local_t2p_l10312_6fa9649048_46
                value_101 = value_100 < 0.0
                if value_101:
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l10306_0452c610c3_0.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l10313_4467832a38_48
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l10309_9fde724776_24
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106.get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l10311_15174a0c83_39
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
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, value_103, value_105, value_112)
                        value_114 = local_t2p_l10308_536db9b243_2.get()
                        _stmt_stack[-1].append(value_114)
                        if value_114 is None:
                            raise PortableFault(1, None)
                        value_115 = value_114.get()
                        _stmt_stack[-1].append(value_115)
                        value_116 = (value_115._fields[1].get() if value_115._addressed & (1 << 1) else value_115._fields[1])
                        value_117 = value_113 < value_116
                        return value_117
                    except (_Return, _Thrown) as _stmt_error:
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
                value_118 = local_t2p_l10306_0452c610c3_0.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l10313_4467832a38_48
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l10309_9fde724776_24
                if value_122 is None:
                    raise PortableFault(1, None)
                value_123 = value_122.get()
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l10311_15174a0c83_39
                value_125 = value_124
                if math.isnan(value_125):
                    value_125 = 0
                elif math.isinf(value_125):
                    value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                else:
                    value_125 = int(value_125)
                value_126 = int(value_125) & ((1 << 64) - 1)
                if value_126 < 0 or value_126 >= len(value_123.cells):
                    raise PortableFault(1, None)
                value_127 = value_123.cells[value_126].get()
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, value_119, value_121, value_128)
                value_130 = local_t2p_l10306_0452c610c3_0.get()
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l10313_4467832a38_48
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l10310_0aecc101fe_32
                if value_134 is None:
                    raise PortableFault(1, None)
                value_135 = value_134.get()
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l10312_6fa9649048_46
                value_137 = value_136
                if math.isnan(value_137):
                    value_137 = 0
                elif math.isinf(value_137):
                    value_137 = ((1 << 64) - 1) if value_137 > 0 else 0
                else:
                    value_137 = int(value_137)
                value_138 = int(value_137) & ((1 << 64) - 1)
                if value_138 < 0 or value_138 >= len(value_135.cells):
                    raise PortableFault(1, None)
                value_139 = value_135.cells[value_138].get()
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, value_131, value_133, value_140)
                value_142 = value_129 < value_141
                return value_142
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_editable_ts_adjusted_6206_4609d05757(state, local_t2p_l10314_52d66a6acb_0, local_t2p_l10315_23e31edc4b_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_adjusted_6206_4609d05757"
    with state._heap.frame(state, (local_t2p_l10314_52d66a6acb_0, local_t2p_l10315_23e31edc4b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10314_52d66a6acb_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = local_t2p_l10315_23e31edc4b_1.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                value_9 = value_5 == value_8
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l10315_23e31edc4b_1.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                        if value_12:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_13 = local_t2p_l10314_52d66a6acb_0.get()
                                        if value_13 is None:
                                            raise PortableFault(1, None)
                                        value_14 = value_13.get()
                                        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                                        value_16 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_15, 0.0)
                                        local_t2p_l10316_e014a62ff8_16 = _roots.bind(_Cell(value_16))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_18 = _roots.keep(local_t2p_l10316_e014a62ff8_16)
                                    value_19 = value_18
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
                        value_20 = local_t2p_l10314_52d66a6acb_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                        value_23 = local_t2p_l10315_23e31edc4b_1.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                        value_26 = value_22 <= value_25
                        if value_26:
                            try:
                                value_27 = local_t2p_l10314_52d66a6acb_0.get()
                                _roots.operands[0].append(value_27)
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
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l10314_52d66a6acb_0.get()
                        _stmt_stack[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                        value_31 = local_t2p_l10315_23e31edc4b_1.get()
                        _stmt_stack[-1].append(value_31)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                        value_34 = local_t2p_l10315_23e31edc4b_1.get()
                        _stmt_stack[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
                        value_37 = value_33 + value_36
                        value_38 = value_30 <= value_37
                        if value_38:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_39 = local_t2p_l10314_52d66a6acb_0.get()
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                                        value_42 = local_t2p_l10315_23e31edc4b_1.get()
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                                        value_45 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_41, value_44)
                                        local_t2p_l10317_ee14dadcb5_45 = _roots.bind(_Cell(value_45))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_47 = _roots.keep(local_t2p_l10317_ee14dadcb5_45)
                                    value_48 = value_47
                                _roots.operands[0].append(value_48)
                                return value_48
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_49 = local_t2p_l10314_52d66a6acb_0.get()
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49.get()
                                value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                value_52 = local_t2p_l10314_52d66a6acb_0.get()
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_53 = value_52.get()
                                value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                                value_55 = local_t2p_l10315_23e31edc4b_1.get()
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                                value_58 = value_54 - value_57
                                value_59 = local_t2p_l10315_23e31edc4b_1.get()
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                value_61 = (value_60._fields[4].get() if value_60._addressed & (1 << 4) else value_60._fields[4])
                                value_62 = value_58 + value_61
                                value_63 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_51, value_62)
                                local_t2p_l10318_a40cc606d6_63 = _roots.bind(_Cell(value_63))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_65 = _roots.keep(local_t2p_l10318_a40cc606d6_63)
                            value_66 = value_65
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
                    local_t2p_l10319_d8aa1b2c93_66 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_68 = local_t2p_l10319_d8aa1b2c93_66
                            value_69 = local_t2p_l10315_23e31edc4b_1.get()
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69.get()
                            value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            value_73 = len(value_72.cells)
                            value_74 = int(value_73) & ((1 << 64) - 1)
                            value_75 = float(value_74)
                            value_76 = value_68 < value_75
                            value_77 = value_76
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_77:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_78 = local_t2p_l10314_52d66a6acb_0.get()
                                _stmt_stack[-1].append(value_78)
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                _stmt_stack[-1].append(value_79)
                                value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                                value_81 = local_t2p_l10315_23e31edc4b_1.get()
                                _stmt_stack[-1].append(value_81)
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81.get()
                                _stmt_stack[-1].append(value_82)
                                value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
                                _stmt_stack[-1].append(value_83)
                                if value_83 is None:
                                    raise PortableFault(1, None)
                                value_84 = value_83.get()
                                _stmt_stack[-1].append(value_84)
                                value_85 = local_t2p_l10319_d8aa1b2c93_66
                                value_86 = value_85
                                if math.isnan(value_86):
                                    value_86 = 0
                                elif math.isinf(value_86):
                                    value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                                else:
                                    value_86 = int(value_86)
                                value_87 = int(value_86) & ((1 << 64) - 1)
                                if value_87 < 0 or value_87 >= len(value_84.cells):
                                    raise PortableFault(1, None)
                                value_88 = value_84.cells[value_87].get()
                                value_89 = value_80 == value_88
                                if value_89:
                                    with _roots.heap.statement_context:
                                        def value_90():
                                            nonlocal local_t2p_l10319_d8aa1b2c93_66
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_91 = local_t2p_l10315_23e31edc4b_1.get()
                                                    if value_91 is None:
                                                        raise PortableFault(1, None)
                                                    value_92 = value_91.get()
                                                    value_93 = (value_92._fields[0].get() if value_92._addressed & (1 << 0) else value_92._fields[0])
                                                    value_94 = local_t2p_l10315_23e31edc4b_1.get()
                                                    if value_94 is None:
                                                        raise PortableFault(1, None)
                                                    value_95 = value_94.get()
                                                    value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                                                    value_97 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_93, value_96)
                                                    local_t2p_l10320_723a821aff_97 = _roots.bind(_Cell(value_97))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_99 = _roots.keep(local_t2p_l10320_723a821aff_97)
                                                value_100 = value_99
                                            return value_100
                                        value_101 = _roots.keep(value_90())
                                        _roots.operands[0].append(value_101)
                                        return value_101
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_102 = local_t2p_l10319_d8aa1b2c93_66
                                value_103 = value_102 + 1.0
                                local_t2p_l10319_d8aa1b2c93_66 = value_103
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
                value_104 = local_t2p_l10314_52d66a6acb_0.get()
                _roots.operands[0].append(value_104)
                return value_104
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

_linked_fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb = False
def fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, local_t2p_l10321_34d233b779_0, local_t2p_l10322_c5470bf3cb_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb"
    global _linked_fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb = True
    with state._heap.frame(state, (local_t2p_l10321_34d233b779_0, local_t2p_l10322_c5470bf3cb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l10323_b190c2aa4a_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l10323_b190c2aa4a_3)
                    value_6 = value_5
                local_t2p_l10324_66df733f87_6 = value_6
                _roots.scopes[-1].append(local_t2p_l10324_66df733f87_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10322_c5470bf3cb_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l10321_34d233b779_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l10322_c5470bf3cb_1.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15.tag != 7:
                        raise PortableFault(1, None)
                    value_16 = value_15._read(0)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l10324_66df733f87_6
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
                    value_21 = local_t2p_l10324_66df733f87_6
                    value_11 = value_21
                local_t2p_l10325_c8d82e2917_21 = value_11
                _roots.scopes[-1].append(local_t2p_l10325_c8d82e2917_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l10325_c8d82e2917_21
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = len(value_24.cells)
                value_26 = int(value_25) & ((1 << 64) - 1)
                value_27 = float(value_26)
                value_28 = value_27 == 0.0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_29)
                        _stmt_stack[-1].append(value_30)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l10325_c8d82e2917_21
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = 0.0
                if math.isnan(value_33):
                    value_33 = 0
                elif math.isinf(value_33):
                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                else:
                    value_33 = int(value_33)
                value_34 = int(value_33) & ((1 << 64) - 1)
                if value_34 < 0 or value_34 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_35 = value_32.cells[value_34].get()
                local_t2p_l10326_88cc9910df_35 = value_35
                _roots.scopes[-1].append(local_t2p_l10326_88cc9910df_35)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l10326_88cc9910df_35
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                value_40 = not (value_39)
                if value_40:
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_41 = local_t2p_l10326_88cc9910df_35
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                value_43 = (value_42._fields[3].get() if value_42._addressed & (1 << 3) else value_42._fields[3])
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                value_47 = len(value_46.cells)
                                value_48 = int(value_47) & ((1 << 64) - 1)
                                value_49 = float(value_48)
                                value_50 = value_49 != 0.0
                                value_51 = value_50
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_51:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_52 = local_t2p_l10326_88cc9910df_35
                                        if value_52 is None:
                                            raise PortableFault(1, None)
                                        value_53 = value_52.get()
                                        value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
                                        if value_54 is None:
                                            raise PortableFault(1, None)
                                        value_55 = value_54.get()
                                        value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        value_58 = 0.0
                                        if math.isnan(value_58):
                                            value_58 = 0
                                        elif math.isinf(value_58):
                                            value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                        else:
                                            value_58 = int(value_58)
                                        value_59 = int(value_58) & ((1 << 64) - 1)
                                        if value_59 < 0 or value_59 >= len(value_57.cells):
                                            raise PortableFault(1, None)
                                        value_60 = value_57.cells[value_59].get()
                                        local_t2p_l10327_34f577bd1e_60 = value_60
                                        _roots.scopes[-1].append(local_t2p_l10327_34f577bd1e_60)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_62 = None
                                        try:
                                            value_64 = local_t2p_l10326_88cc9910df_35
                                            if value_64 is None:
                                                raise PortableFault(1, None)
                                            value_65 = value_64.get()
                                            _stmt_stack[-1].append(value_65)
                                            value_63 = value_65
                                        except PortableFault as value_66:
                                            value_62 = value_66
                                            value_63 = None
                                        value_67 = local_t2p_l10326_88cc9910df_35
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = local_t2p_l10327_34f577bd1e_60
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = fn_t2p_rt_browser_editable_ts_adjusted_6206_4609d05757(state, value_70, value_72)
                                        _stmt_stack[-1].append(value_73)
                                        if value_62 is not None:
                                            raise value_62
                                        value_63._cell(0).value = value_73
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_74 = None
                                        try:
                                            value_76 = local_t2p_l10326_88cc9910df_35
                                            if value_76 is None:
                                                raise PortableFault(1, None)
                                            value_77 = value_76.get()
                                            _stmt_stack[-1].append(value_77)
                                            value_75 = value_77
                                        except PortableFault as value_78:
                                            value_74 = value_78
                                            value_75 = None
                                        value_79 = local_t2p_l10326_88cc9910df_35
                                        if value_79 is None:
                                            raise PortableFault(1, None)
                                        value_80 = value_79.get()
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = local_t2p_l10327_34f577bd1e_60
                                        value_84 = _Cell(value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = fn_t2p_rt_browser_editable_ts_adjusted_6206_4609d05757(state, value_82, value_84)
                                        _stmt_stack[-1].append(value_85)
                                        if value_74 is not None:
                                            raise value_74
                                        value_75._cell(1).value = value_85
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_86 = None
                                        try:
                                            value_88 = local_t2p_l10326_88cc9910df_35
                                            if value_88 is None:
                                                raise PortableFault(1, None)
                                            value_89 = value_88.get()
                                            value_87 = value_89
                                        except PortableFault as value_90:
                                            value_86 = value_90
                                            value_87 = None
                                        value_91 = local_t2p_l10327_34f577bd1e_60
                                        if value_91 is None:
                                            raise PortableFault(1, None)
                                        value_92 = value_91.get()
                                        value_93 = (value_92._fields[6].get() if value_92._addressed & (1 << 6) else value_92._fields[6])
                                        if value_86 is not None:
                                            raise value_86
                                        value_87._cell(3).value = value_93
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
                value_94 = local_t2p_l10326_88cc9910df_35
                _roots.operands[0].append(value_94)
                return value_94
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

_linked_fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649 = False
def fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649(state, local_t2p_l10328_7a0913c5f2_0, local_t2p_l10329_15c42c5ef7_1) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649"
    global _linked_fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649 = True
    with state._heap.frame(state, (local_t2p_l10328_7a0913c5f2_0, local_t2p_l10329_15c42c5ef7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10328_7a0913c5f2_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[8].get() if value_4._addressed & (1 << 8) else value_4._fields[8])
                value_6 = not (value_5)
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l10329_15c42c5ef7_1.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                    value_11 = value_10 == "attributes"
                    value_7 = value_11
                if value_7:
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
                value_12 = local_t2p_l10329_15c42c5ef7_1.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                value_15 = value_14 == "characterData"
                local_t2p_l10330_109bf4a32f_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_17 = _Vector([], 0)
                        local_t2p_l10331_74767459bd_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l10331_74767459bd_17)
                    value_20 = value_19
                local_t2p_l10332_9da63603bf_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l10333_4d0ef49727_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l10333_4d0ef49727_21
                            value_24 = local_t2p_l10329_15c42c5ef7_1.get()
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_23 < value_30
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
                                value_33 = local_t2p_l10332_9da63603bf_20.get()
                                _stmt_stack[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l10329_15c42c5ef7_1.get()
                                _stmt_stack[-1].append(value_35)
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = (value_36._fields[5].get() if value_36._addressed & (1 << 5) else value_36._fields[5])
                                _stmt_stack[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l10333_4d0ef49727_21
                                value_40 = value_39
                                if math.isnan(value_40):
                                    value_40 = 0
                                elif math.isinf(value_40):
                                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                else:
                                    value_40 = int(value_40)
                                value_41 = int(value_40) & ((1 << 64) - 1)
                                if value_41 < 0 or value_41 >= len(value_38.cells):
                                    raise PortableFault(1, None)
                                value_42 = value_38.cells[value_41].get()
                                value_43 = value_34.capacity
                                try:
                                    value_34.cells.append(_Cell(value_42))
                                    value_44 = len(value_34.cells)
                                    value_34.capacity = value_43 if value_44 <= value_43 else max(value_44, max(1, value_43 * 2))
                                    if value_34.capacity != value_43:
                                        value_34.owner = object()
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
                                value_45 = local_t2p_l10333_4d0ef49727_21
                                value_46 = value_45 + 1.0
                                local_t2p_l10333_4d0ef49727_21 = value_46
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
                try:
                    local_t2p_l10334_c99d2857a2_46 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_48 = local_t2p_l10334_c99d2857a2_46
                            value_49 = local_t2p_l10332_9da63603bf_20.get()
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            value_51 = len(value_50.cells)
                            value_52 = int(value_51) & ((1 << 64) - 1)
                            value_53 = float(value_52)
                            value_54 = value_48 < value_53
                            value_55 = value_54
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_55:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l10328_7a0913c5f2_0.get()
                                    _stmt_stack[-1].append(value_56)
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                                    _stmt_stack[-1].append(value_58)
                                    if value_58 is None:
                                        raise PortableFault(1, None)
                                    value_59 = value_58.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l10332_9da63603bf_20.get()
                                    _stmt_stack[-1].append(value_62)
                                    if value_62 is None:
                                        raise PortableFault(1, None)
                                    value_63 = value_62.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = local_t2p_l10334_c99d2857a2_46
                                    value_65 = value_64
                                    if math.isnan(value_65):
                                        value_65 = 0
                                    elif math.isinf(value_65):
                                        value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                                    else:
                                        value_65 = int(value_65)
                                    value_66 = int(value_65) & ((1 << 64) - 1)
                                    if value_66 < 0 or value_66 >= len(value_63.cells):
                                        raise PortableFault(1, None)
                                    value_67 = value_63.cells[value_66].get()
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_61, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = (value_70._fields[6].get() if value_70._addressed & (1 << 6) else value_70._fields[6])
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l10335_2818e3be8e_71 = _roots.bind(_Cell(value_71))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l10336_268df3c2cc_72 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_74 = local_t2p_l10336_268df3c2cc_72
                                                value_75 = local_t2p_l10335_2818e3be8e_71.get()
                                                if value_75 is None:
                                                    raise PortableFault(1, None)
                                                value_76 = value_75.get()
                                                value_77 = len(value_76.cells)
                                                value_78 = int(value_77) & ((1 << 64) - 1)
                                                value_79 = float(value_78)
                                                value_80 = value_74 < value_79
                                                value_81 = value_80
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_81:
                                                break
                                            try:
                                                def value_82():
                                                    nonlocal local_t2p_l10330_109bf4a32f_15, local_t2p_l10334_c99d2857a2_46, local_t2p_l10336_268df3c2cc_72
                                                    with _roots.heap.statement_context:
                                                        value_83 = local_t2p_l10332_9da63603bf_20.get()
                                                        _stmt_stack[-1].append(value_83)
                                                        if value_83 is None:
                                                            raise PortableFault(1, None)
                                                        value_84 = value_83.get()
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = local_t2p_l10335_2818e3be8e_71.get()
                                                        _stmt_stack[-1].append(value_85)
                                                        if value_85 is None:
                                                            raise PortableFault(1, None)
                                                        value_86 = value_85.get()
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = local_t2p_l10336_268df3c2cc_72
                                                        value_88 = value_87
                                                        if math.isnan(value_88):
                                                            value_88 = 0
                                                        elif math.isinf(value_88):
                                                            value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                                                        else:
                                                            value_88 = int(value_88)
                                                        value_89 = int(value_88) & ((1 << 64) - 1)
                                                        if value_89 < 0 or value_89 >= len(value_86.cells):
                                                            raise PortableFault(1, None)
                                                        value_90 = value_86.cells[value_89].get()
                                                        value_91 = value_84.capacity
                                                        try:
                                                            value_84.cells.append(_Cell(value_90))
                                                            value_92 = len(value_84.cells)
                                                            value_84.capacity = value_91 if value_92 <= value_91 else max(value_92, max(1, value_91 * 2))
                                                            if value_84.capacity != value_91:
                                                                value_84.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_82()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_93():
                                                    nonlocal local_t2p_l10330_109bf4a32f_15, local_t2p_l10334_c99d2857a2_46, local_t2p_l10336_268df3c2cc_72
                                                    try:
                                                        value_94 = local_t2p_l10336_268df3c2cc_72
                                                        value_95 = value_94 + 1.0
                                                        local_t2p_l10336_268df3c2cc_72 = value_95
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_93()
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
                                value_96 = local_t2p_l10334_c99d2857a2_46
                                value_97 = value_96 + 1.0
                                local_t2p_l10334_c99d2857a2_46 = value_97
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_98 = _Vector([], 0)
                                local_t2p_l10337_0879cbe4af_98 = _roots.bind(_Cell(value_98))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_100 = _roots.keep(local_t2p_l10337_0879cbe4af_98)
                            value_101 = value_100
                        value_102 = _roots.keep(Type_t2p_rt_browser_editable_ts_HistoryCell_3_0eb0c8d965(value_101))
                        local_t2p_l10338_30e761df34_102 = _roots.bind(_Cell(value_102))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_104 = _roots.keep(local_t2p_l10338_30e761df34_102)
                    value_105 = value_104
                local_t2p_l10339_f99d48cce0_105 = value_105
                _roots.scopes[-1].append(local_t2p_l10339_f99d48cce0_105)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_107 = local_t2p_l10329_15c42c5ef7_1.get()
                _stmt_stack[-1].append(value_107)
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107.get()
                _stmt_stack[-1].append(value_108)
                value_109 = (value_108._fields[6].get() if value_108._addressed & (1 << 6) else value_108._fields[6])
                value_110 = value_109 < 0.0
                if value_110:
                    value_111 = 0.0
                else:
                    value_112 = local_t2p_l10328_7a0913c5f2_0.get()
                    _stmt_stack[-1].append(value_112)
                    if value_112 is None:
                        raise PortableFault(1, None)
                    value_113 = value_112.get()
                    _stmt_stack[-1].append(value_113)
                    value_114 = (value_113._fields[0].get() if value_113._addressed & (1 << 0) else value_113._fields[0])
                    _stmt_stack[-1].append(value_114)
                    value_115 = _Cell(value_114)
                    _stmt_stack[-1].append(value_115)
                    value_116 = local_t2p_l10329_15c42c5ef7_1.get()
                    _stmt_stack[-1].append(value_116)
                    if value_116 is None:
                        raise PortableFault(1, None)
                    value_117 = value_116.get()
                    _stmt_stack[-1].append(value_117)
                    value_118 = (value_117._fields[0].get() if value_117._addressed & (1 << 0) else value_117._fields[0])
                    value_119 = _Cell(value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = local_t2p_l10329_15c42c5ef7_1.get()
                    _stmt_stack[-1].append(value_120)
                    if value_120 is None:
                        raise PortableFault(1, None)
                    value_121 = value_120.get()
                    _stmt_stack[-1].append(value_121)
                    value_122 = (value_121._fields[6].get() if value_121._addressed & (1 << 6) else value_121._fields[6])
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, value_115, value_119, value_123)
                    value_125 = value_124 + 1.0
                    value_111 = value_125
                local_t2p_l10340_fc12f51408_125 = value_111
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_127 = local_t2p_l10329_15c42c5ef7_1.get()
                        if value_127 is None:
                            raise PortableFault(1, None)
                        value_128 = value_127.get()
                        value_129 = (value_128._fields[0].get() if value_128._addressed & (1 << 0) else value_128._fields[0])
                        value_130 = local_t2p_l10340_fc12f51408_125
                        value_131 = local_t2p_l10332_9da63603bf_20.get()
                        value_132 = local_t2p_l10329_15c42c5ef7_1.get()
                        if value_132 is None:
                            raise PortableFault(1, None)
                        value_133 = value_132.get()
                        value_134 = (value_133._fields[5].get() if value_133._addressed & (1 << 5) else value_133._fields[5])
                        if value_134 is None:
                            raise PortableFault(1, None)
                        value_135 = value_134.get()
                        value_136 = len(value_135.cells)
                        value_137 = int(value_136) & ((1 << 64) - 1)
                        value_138 = float(value_137)
                        value_139 = local_t2p_l10329_15c42c5ef7_1.get()
                        if value_139 is None:
                            raise PortableFault(1, None)
                        value_140 = value_139.get()
                        value_141 = (value_140._fields[4].get() if value_140._addressed & (1 << 4) else value_140._fields[4])
                        if value_141 is None:
                            raise PortableFault(1, None)
                        value_142 = value_141.get()
                        value_143 = len(value_142.cells)
                        value_144 = int(value_143) & ((1 << 64) - 1)
                        value_145 = float(value_144)
                        value_146 = local_t2p_l10330_109bf4a32f_15
                        value_147 = local_t2p_l10339_f99d48cce0_105
                        value_148 = Type_t2p_rt_browser_editable_ts_Edit_3836____f68bd52e96(value_129, value_130, value_131, value_138, value_145, value_146, value_147)
                        local_t2p_l10341_b908cb912e_148 = _roots.bind(_Cell(value_148))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_150 = _roots.keep(local_t2p_l10341_b908cb912e_148)
                    value_151 = value_150
                local_t2p_l10342_c92833b950_151 = value_151
                _roots.scopes[-1].append(local_t2p_l10342_c92833b950_151)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_153 = local_t2p_l10328_7a0913c5f2_0.get()
                _stmt_stack[-1].append(value_153)
                if value_153 is None:
                    raise PortableFault(1, None)
                value_154 = value_153.get()
                _stmt_stack[-1].append(value_154)
                value_155 = (value_154._fields[7].get() if value_154._addressed & (1 << 7) else value_154._fields[7])
                _stmt_stack[-1].append(value_155)
                if value_155 is None:
                    raise PortableFault(1, None)
                value_156 = value_155.get()
                _stmt_stack[-1].append(value_156)
                value_157 = (value_156._fields[0].get() if value_156._addressed & (1 << 0) else value_156._fields[0])
                _stmt_stack[-1].append(value_157)
                if value_157 is None:
                    raise PortableFault(1, None)
                value_158 = value_157.get()
                _stmt_stack[-1].append(value_158)
                value_159 = local_t2p_l10342_c92833b950_151
                value_160 = value_158.capacity
                try:
                    value_158.cells.append(_Cell(value_159))
                    value_161 = len(value_158.cells)
                    value_158.capacity = value_160 if value_161 <= value_160 else max(value_161, max(1, value_160 * 2))
                    if value_158.capacity != value_160:
                        value_158.owner = object()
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
                value_162 = None
                try:
                    value_164 = local_t2p_l10328_7a0913c5f2_0.get()
                    if value_164 is None:
                        raise PortableFault(1, None)
                    value_165 = value_164.get()
                    value_163 = value_165
                except PortableFault as value_166:
                    value_162 = value_166
                    value_163 = None
                value_167 = local_t2p_l10339_f99d48cce0_105
                if value_162 is not None:
                    raise value_162
                value_163._cell(7).value = value_167
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_168 = local_t2p_l10328_7a0913c5f2_0.get()
                _stmt_stack[-1].append(value_168)
                if value_168 is None:
                    raise PortableFault(1, None)
                value_169 = value_168.get()
                _stmt_stack[-1].append(value_169)
                value_170 = (value_169._fields[4].get() if value_169._addressed & (1 << 4) else value_169._fields[4])
                _stmt_stack[-1].append(value_170)
                value_171 = _storage._read_tag_722c8d56560652(value_170, _roots.operands[-1])
                value_172 = value_171 == 7
                if value_172:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_173 = _Vector([], 0)
                                    local_t2p_l10343_5b3c59b0dc_173 = _roots.bind(_Cell(value_173))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_175 = _roots.keep(local_t2p_l10343_5b3c59b0dc_173)
                                value_176 = value_175
                            local_t2p_l10344_4c8bc5a8b9_176 = value_176
                            _roots.scopes[-1].append(local_t2p_l10344_4c8bc5a8b9_176)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_178 = local_t2p_l10328_7a0913c5f2_0.get()
                            _stmt_stack[-1].append(value_178)
                            if value_178 is None:
                                raise PortableFault(1, None)
                            value_179 = value_178.get()
                            _stmt_stack[-1].append(value_179)
                            value_180 = (value_179._fields[3].get() if value_179._addressed & (1 << 3) else value_179._fields[3])
                            _stmt_stack[-1].append(value_180)
                            value_181 = local_t2p_l10328_7a0913c5f2_0.get()
                            _stmt_stack[-1].append(value_181)
                            if value_181 is None:
                                raise PortableFault(1, None)
                            value_182 = value_181.get()
                            _stmt_stack[-1].append(value_182)
                            value_183 = (value_182._fields[4].get() if value_182._addressed & (1 << 4) else value_182._fields[4])
                            _stmt_stack[-1].append(value_183)
                            if value_183.tag != 7:
                                raise PortableFault(1, None)
                            value_184 = value_183._read(0)
                            _stmt_stack[-1].append(value_184)
                            value_185 = local_t2p_l10344_4c8bc5a8b9_176
                            if not isinstance(value_180, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_180.check(state._heap, value_184, 1, "t2p: invalid weak-table handle")
                            value_186 = _roots.keep(value_180.entries.get(id(value_184)))
                            if value_186 is None:
                                value_187 = value_185
                            else:
                                value_187 = value_186[1]
                            value_188 = _roots.keep(value_187)
                            if value_188 is None:
                                raise PortableFault(1, None)
                            value_189 = value_188.get()
                            _stmt_stack[-1].append(value_189)
                            value_190 = 0.0
                            if math.isnan(value_190):
                                value_190 = 0
                            elif math.isinf(value_190):
                                value_190 = ((1 << 64) - 1) if value_190 > 0 else 0
                            else:
                                value_190 = int(value_190)
                            value_191 = int(value_190) & ((1 << 64) - 1)
                            if value_191 < 0 or value_191 >= len(value_189.cells):
                                raise PortableFault(1, None)
                            value_192 = value_189.cells[value_191].get()
                            _stmt_stack[-1].append(value_192)
                            local_t2p_l10345_38901f589e_192 = value_192
                            _roots.scopes[-1].append(local_t2p_l10345_38901f589e_192)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_194 = local_t2p_l10345_38901f589e_192
                            if value_194 is None:
                                raise PortableFault(1, None)
                            value_195 = value_194.get()
                            value_196 = (value_195._fields[0].get() if value_195._addressed & (1 << 0) else value_195._fields[0])
                            local_t2p_l10346_f5ec9054fc_196 = value_196
                            _roots.scopes[-1].append(local_t2p_l10346_f5ec9054fc_196)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_198 = local_t2p_l10345_38901f589e_192
                            if value_198 is None:
                                raise PortableFault(1, None)
                            value_199 = value_198.get()
                            value_200 = (value_199._fields[1].get() if value_199._addressed & (1 << 1) else value_199._fields[1])
                            local_t2p_l10347_8e0f3a3af0_200 = value_200
                            _roots.scopes[-1].append(local_t2p_l10347_8e0f3a3af0_200)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_202 = local_t2p_l10328_7a0913c5f2_0.get()
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = local_t2p_l10328_7a0913c5f2_0.get()
                            _stmt_stack[-1].append(value_204)
                            if value_204 is None:
                                raise PortableFault(1, None)
                            value_205 = value_204.get()
                            _stmt_stack[-1].append(value_205)
                            value_206 = (value_205._fields[4].get() if value_205._addressed & (1 << 4) else value_205._fields[4])
                            _stmt_stack[-1].append(value_206)
                            value_207 = _storage._copy_722c8d56560652(value_206, False)
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell(value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_203, value_208)
                            _stmt_stack[-1].append(value_209)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_210 = local_t2p_l10346_f5ec9054fc_196
                            value_211 = _Cell(value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = local_t2p_l10345_38901f589e_192
                            if value_212 is None:
                                raise PortableFault(1, None)
                            value_213 = value_212.get()
                            _stmt_stack[-1].append(value_213)
                            value_214 = (value_213._fields[0].get() if value_213._addressed & (1 << 0) else value_213._fields[0])
                            _stmt_stack[-1].append(value_214)
                            value_215 = _Cell(value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_211, value_215)
                            value_217 = not (value_216)
                            value_218 = value_217
                            if not value_217:
                                value_219 = local_t2p_l10347_8e0f3a3af0_200
                                value_220 = _Cell(value_219)
                                _stmt_stack[-1].append(value_220)
                                value_221 = local_t2p_l10345_38901f589e_192
                                if value_221 is None:
                                    raise PortableFault(1, None)
                                value_222 = value_221.get()
                                _stmt_stack[-1].append(value_222)
                                value_223 = (value_222._fields[1].get() if value_222._addressed & (1 << 1) else value_222._fields[1])
                                _stmt_stack[-1].append(value_223)
                                value_224 = _Cell(value_223)
                                _stmt_stack[-1].append(value_224)
                                value_225 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_220, value_224)
                                value_226 = not (value_225)
                                value_218 = value_226
                            if value_218:
                                try:
                                    value_227 = None
                                    try:
                                        value_229 = local_t2p_l10328_7a0913c5f2_0.get()
                                        if value_229 is None:
                                            raise PortableFault(1, None)
                                        value_230 = value_229.get()
                                        value_228 = value_230
                                    except PortableFault as value_231:
                                        value_227 = value_231
                                        value_228 = None
                                    if value_227 is not None:
                                        raise value_227
                                    value_228._cell(6).value = True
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e = False
def fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, local_t2p_l10348_d115d6b0a6_0, local_t2p_l10349_bc8eea4eae_1, local_t2p_l10350_5206cee900_2, local_t2p_l10351_ea4357e3b4_3):
    "Generated function: fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e"
    global _linked_fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e = True
    with state._heap.frame(state, (local_t2p_l10348_d115d6b0a6_0, local_t2p_l10349_bc8eea4eae_1, local_t2p_l10350_5206cee900_2, local_t2p_l10351_ea4357e3b4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10351_ea4357e3b4_3.get()
                if value_5:
                    value_7 = local_t2p_l10348_d115d6b0a6_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._copy_722c8d56560652(value_9, False)
                    _stmt_stack[-1].append(value_10)
                    value_6 = value_10
                else:
                    value_11 = local_t2p_l10348_d115d6b0a6_0.get()
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                    _stmt_stack[-1].append(value_13)
                    value_14 = _storage._copy_722c8d56560652(value_13, False)
                    _stmt_stack[-1].append(value_14)
                    value_6 = value_14
                value_15 = _Cell(value_6)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l10352_98c3829717_20 = value_20
                _roots.scopes[-1].append(local_t2p_l10352_98c3829717_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l10352_98c3829717_20
                value_23 = _storage._read_tag_722c8d56560652(value_22, _roots.operands[-1])
                value_24 = value_23 != 7
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("t2p: range wrapper expected")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_25)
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
                value_27 = local_t2p_l10351_ea4357e3b4_3.get()
                if value_27:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_29 = _Vector([], 0)
                                    local_t2p_l10353_fca45a4a25_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_31 = _roots.keep(local_t2p_l10353_fca45a4a25_29)
                                value_32 = value_31
                            value_33 = _roots.keep(Type_t2p_rt_browser_editable_ts_HistoryCell_3_0eb0c8d965(value_32))
                            local_t2p_l10354_a3042a4e90_33 = _roots.bind(_Cell(value_33))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l10354_a3042a4e90_33)
                        value_36 = value_35
                    value_28 = value_36
                else:
                    value_37 = local_t2p_l10348_d115d6b0a6_0.get()
                    _stmt_stack[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = (value_38._fields[7].get() if value_38._addressed & (1 << 7) else value_38._fields[7])
                    _stmt_stack[-1].append(value_39)
                    value_28 = value_39
                local_t2p_l10355_6ed1326749_39 = value_28
                _roots.scopes[-1].append(local_t2p_l10355_6ed1326749_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                                value_41 = local_t2p_l10349_bc8eea4eae_1.get()
                                value_42 = local_t2p_l10350_5206cee900_2.get()
                                value_43 = local_t2p_l10351_ea4357e3b4_3.get()
                                value_44 = local_t2p_l10355_6ed1326749_39
                                value_45 = Type_t2p_rt_browser_editable_ts_Span_3986____9992db6c9e(value_41, value_42, value_43, value_44)
                                local_t2p_l10356_08ef337d27_45 = _roots.bind(_Cell(value_45))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = _roots.keep(local_t2p_l10356_08ef337d27_45)
                            value_48 = value_47
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _roots.keep(_Vector([value_49], 1))
                        local_t2p_l10357_a9bafc0046_50 = _roots.bind(_Cell(value_50))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l10357_a9bafc0046_50)
                    value_53 = value_52
                local_t2p_l10358_e10aae27db_53 = value_53
                _roots.scopes[-1].append(local_t2p_l10358_e10aae27db_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l10351_ea4357e3b4_3.get()
                value_56 = not (value_55)
                if value_56:
                    try:
                        value_57 = None
                        try:
                            value_59 = local_t2p_l10348_d115d6b0a6_0.get()
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            value_58 = value_60
                        except PortableFault as value_61:
                            value_57 = value_61
                            value_58 = None
                        if value_57 is not None:
                            raise value_57
                        value_58._cell(8).value = True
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
                value_62 = None
                try:
                    value_64 = local_t2p_l10352_98c3829717_20
                    if value_64.tag != 7:
                        raise PortableFault(1, None)
                    value_65 = value_64._read(0)
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65.get()
                    value_63 = value_66
                except PortableFault as value_67:
                    value_62 = value_67
                    value_63 = None
                if value_62 is not None:
                    raise value_62
                value_63._cell(10).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l10348_d115d6b0a6_0.get()
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[3].get() if value_69._addressed & (1 << 3) else value_69._fields[3])
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l10352_98c3829717_20
                if value_71.tag != 7:
                    raise PortableFault(1, None)
                value_72 = value_71._read(0)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l10358_e10aae27db_53
                if not isinstance(value_70, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_70.check(state._heap, value_72, 1, "t2p: invalid weak-table handle")
                value_70.set_entry(value_72, value_73)
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l10352_98c3829717_20
                value_75 = _storage._copy_722c8d56560652(value_74, False)
                _roots.operands[0].append(value_75)
                return value_75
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

_linked_fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600 = False
def fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600(state, local_t2p_l10359_3920e7f4b2_0, local_t2p_l10360_d0d9ca0eb9_1, local_t2p_l10361_7a357dcb35_2, local_t2p_l10362_dde7c035fc_3) -> str:
    "Generated function: fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600"
    global _linked_fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600 = True
    with state._heap.frame(state, (local_t2p_l10359_3920e7f4b2_0, local_t2p_l10360_d0d9ca0eb9_1, local_t2p_l10361_7a357dcb35_2, local_t2p_l10362_dde7c035fc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10359_3920e7f4b2_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10360_d0d9ca0eb9_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l10363_38217d978e_11 = value_11
                _roots.scopes[-1].append(local_t2p_l10363_38217d978e_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l10363_38217d978e_11
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                value_16 = value_15 == "#text"
                if value_16:
                    with _roots.heap.scope_context:
                        try:
                            value_17 = local_t2p_l10363_38217d978e_11
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = (value_18._fields[4].get() if value_18._addressed & (1 << 4) else value_18._fields[4])
                            value_20 = len(value_19.encode('utf-16-le')) // 2
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            local_t2p_l10364_6470bd4245_22 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_24 = local_t2p_l10360_d0d9ca0eb9_1.get()
                                    value_25 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_24, 0.0)
                                    local_t2p_l10365_3bc07635c6_25 = _roots.bind(_Cell(value_25))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_27 = _roots.keep(local_t2p_l10365_3bc07635c6_25)
                                value_28 = value_27
                            local_t2p_l10366_f1d3219cd8_28 = value_28
                            _roots.scopes[-1].append(local_t2p_l10366_f1d3219cd8_28)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_30 = local_t2p_l10360_d0d9ca0eb9_1.get()
                                    value_31 = local_t2p_l10364_6470bd4245_22
                                    value_32 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_30, value_31)
                                    local_t2p_l10367_e26ae2a3ab_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l10367_e26ae2a3ab_32)
                                value_35 = value_34
                            local_t2p_l10368_ebdccdb847_35 = value_35
                            _roots.scopes[-1].append(local_t2p_l10368_ebdccdb847_35)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l10359_3920e7f4b2_0.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l10361_7a357dcb35_2.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l10368_ebdccdb847_35
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e(state, value_38, value_40, value_42)
                            value_44 = not (value_43)
                            value_45 = value_44
                            if not value_44:
                                value_46 = local_t2p_l10359_3920e7f4b2_0.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l10366_f1d3219cd8_28
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l10362_dde7c035fc_3.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e(state, value_47, value_49, value_51)
                                value_53 = not (value_52)
                                value_45 = value_53
                            if value_45:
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
                            with _roots.heap.scope_context:
                                try:
                                    value_54 = local_t2p_l10363_38217d978e_11
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    value_56 = (value_55._fields[4].get() if value_55._addressed & (1 << 4) else value_55._fields[4])
                                    value_57 = value_56.encode('utf-16-le')
                                    def value_58(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_59 = value_58(value_57)
                                    local_t2p_l10369_77dab7b207_59 = _roots.bind(_Cell(value_59))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_61 = _roots.keep(local_t2p_l10369_77dab7b207_59)
                                value_62 = value_61
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l10361_7a357dcb35_2.get()
                            _stmt_stack[-1].append(value_64)
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                            value_67 = local_t2p_l10360_d0d9ca0eb9_1.get()
                            value_68 = value_66 == value_67
                            if value_68:
                                value_70 = local_t2p_l10361_7a357dcb35_2.get()
                                _stmt_stack[-1].append(value_70)
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70.get()
                                _stmt_stack[-1].append(value_71)
                                value_72 = (value_71._fields[1].get() if value_71._addressed & (1 << 1) else value_71._fields[1])
                                value_69 = value_72
                            else:
                                value_69 = 0.0
                            value_73 = value_69
                            if math.isnan(value_73):
                                value_73 = 0
                            elif math.isinf(value_73):
                                value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                            else:
                                value_73 = int(value_73)
                            value_74 = int(value_73) & ((1 << 64) - 1)
                            value_75 = local_t2p_l10362_dde7c035fc_3.get()
                            _stmt_stack[-1].append(value_75)
                            if value_75 is None:
                                raise PortableFault(1, None)
                            value_76 = value_75.get()
                            _stmt_stack[-1].append(value_76)
                            value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                            value_78 = local_t2p_l10360_d0d9ca0eb9_1.get()
                            value_79 = value_77 == value_78
                            if value_79:
                                value_81 = local_t2p_l10362_dde7c035fc_3.get()
                                _stmt_stack[-1].append(value_81)
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81.get()
                                _stmt_stack[-1].append(value_82)
                                value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                                value_80 = value_83
                            else:
                                value_84 = local_t2p_l10364_6470bd4245_22
                                value_80 = value_84
                            value_85 = value_80
                            if math.isnan(value_85):
                                value_85 = 0
                            elif math.isinf(value_85):
                                value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                            else:
                                value_85 = int(value_85)
                            value_86 = int(value_85) & ((1 << 64) - 1)
                            if value_74 < 0 or value_86 < value_74 or value_86 > len(value_63.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_87 = _roots.keep(bytearray())
                            for value_88 in range(value_74, value_86):
                                value_89 = _roots.keep(value_63.cells[value_88].get())
                                if not (0 <= value_89 <= 65535) or int(value_89) != value_89:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_90 = int(value_89)
                                value_87.append(value_90 & 255)
                                value_87.append(value_90 >> 8)
                            try:
                                value_91 = value_87.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            return value_91
                        except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l10370_a216b5a24e_91 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l10371_d0103464df_92 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_94 = local_t2p_l10371_d0103464df_92
                            value_95 = local_t2p_l10363_38217d978e_11
                            if value_95 is None:
                                raise PortableFault(1, None)
                            value_96 = value_95.get()
                            value_97 = (value_96._fields[6].get() if value_96._addressed & (1 << 6) else value_96._fields[6])
                            if value_97 is None:
                                raise PortableFault(1, None)
                            value_98 = value_97.get()
                            value_99 = len(value_98.cells)
                            value_100 = int(value_99) & ((1 << 64) - 1)
                            value_101 = float(value_100)
                            value_102 = value_94 < value_101
                            value_103 = value_102
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_103:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_104 = local_t2p_l10370_a216b5a24e_91
                                value_105 = local_t2p_l10359_3920e7f4b2_0.get()
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = local_t2p_l10363_38217d978e_11
                                if value_107 is None:
                                    raise PortableFault(1, None)
                                value_108 = value_107.get()
                                _stmt_stack[-1].append(value_108)
                                value_109 = (value_108._fields[6].get() if value_108._addressed & (1 << 6) else value_108._fields[6])
                                _stmt_stack[-1].append(value_109)
                                if value_109 is None:
                                    raise PortableFault(1, None)
                                value_110 = value_109.get()
                                _stmt_stack[-1].append(value_110)
                                value_111 = local_t2p_l10371_d0103464df_92
                                value_112 = value_111
                                if math.isnan(value_112):
                                    value_112 = 0
                                elif math.isinf(value_112):
                                    value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                                else:
                                    value_112 = int(value_112)
                                value_113 = int(value_112) & ((1 << 64) - 1)
                                if value_113 < 0 or value_113 >= len(value_110.cells):
                                    raise PortableFault(1, None)
                                value_114 = value_110.cells[value_113].get()
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = local_t2p_l10361_7a357dcb35_2.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = local_t2p_l10362_dde7c035fc_3.get()
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600(state, value_106, value_115, value_117, value_119)
                                value_121 = value_104 + value_120
                                local_t2p_l10370_a216b5a24e_91 = value_121
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_122 = local_t2p_l10371_d0103464df_92
                                value_123 = value_122 + 1.0
                                local_t2p_l10371_d0103464df_92 = value_123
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
                value_124 = local_t2p_l10370_a216b5a24e_91
                return value_124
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

_linked_fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d = False
def fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d(state, local_t2p_l10372_4dcbcfd5da_0, local_t2p_l10373_b017488eb5_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d"
    global _linked_fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d = True
    with state._heap.frame(state, (local_t2p_l10372_4dcbcfd5da_0, local_t2p_l10373_b017488eb5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10373_b017488eb5_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10373_b017488eb5_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_6, value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        _roots.operands[0].append(value_13)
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
                value_14 = local_t2p_l10372_4dcbcfd5da_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10372_4dcbcfd5da_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10373_b017488eb5_1.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l10373_b017488eb5_1.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, value_21, value_25, value_29)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l10373_b017488eb5_1.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l10373_b017488eb5_1.get()
                _stmt_stack[-1].append(value_36)
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600(state, value_17, value_31, value_35, value_39)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_41)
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

_linked_fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e = False
def fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e(state, local_t2p_l10374_107d2000c1_0, local_t2p_l10375_ba6fc00f6e_1, local_t2p_l10376_00f16073b1_2) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e"
    global _linked_fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e = True
    with state._heap.frame(state, (local_t2p_l10374_107d2000c1_0, local_t2p_l10375_ba6fc00f6e_1, local_t2p_l10376_00f16073b1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10374_107d2000c1_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                if value_6:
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
                value_7 = local_t2p_l10375_ba6fc00f6e_1.get()
                value_8 = "get " + value_7
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10375_ba6fc00f6e_1.get()
                value_12 = "function get " + value_11
                value_13 = value_12 + "() { [native code] }"
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l10376_00f16073b1_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c3e90dd76(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = value_20.clone() if value_20 is not None else None
                        value_22 = _Cell(value_21)
                        return value_19(value_22)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c3e90dd76, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c3e90dd76), (state, capture0,))
                value_23 = _roots.keep(value_19(value_18))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_9, value_10, value_14, value_15, value_16, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l10377_b0e722334b_25 = value_25
                _roots.scopes[-1].append(local_t2p_l10377_b0e722334b_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l10374_107d2000c1_0.get()
                _stmt_stack[-1].append(value_27)
                if value_27.tag != 7:
                    raise PortableFault(1, None)
                value_28 = value_27._read(0)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l10375_ba6fc00f6e_1.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l10377_b0e722334b_25
                value_33 = _storage._copy_722c8d56560652(value_32, False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_29, value_31, value_34, value_36, value_37)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9 = False
def fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9(state, local_t2p_l10378_b3a2e39472_0, local_t2p_l10379_5775568c32_1, local_t2p_l10380_425e6a880e_2, local_t2p_l10381_a021c052f0_3) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9"
    global _linked_fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9 = True
    with state._heap.frame(state, (local_t2p_l10378_b3a2e39472_0, local_t2p_l10379_5775568c32_1, local_t2p_l10380_425e6a880e_2, local_t2p_l10381_a021c052f0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10378_b3a2e39472_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 != 7
                if value_7:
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
                value_8 = local_t2p_l10379_5775568c32_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10380_425e6a880e_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l10379_5775568c32_1.get()
                value_13 = "function " + value_12
                value_14 = value_13 + "() { [native code] }"
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10381_a021c052f0_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_3e86f206de(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = value_21.clone() if value_21 is not None else None
                        value_23 = _Cell(value_22)
                        return value_20(value_23)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_3e86f206de, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_3e86f206de), (state, capture0,))
                value_24 = _roots.keep(value_20(value_19))
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_9, value_11, value_15, value_16, value_17, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l10382_b0f2189af4_26 = value_26
                _roots.scopes[-1].append(local_t2p_l10382_b0f2189af4_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l10378_b3a2e39472_0.get()
                _stmt_stack[-1].append(value_28)
                if value_28.tag != 7:
                    raise PortableFault(1, None)
                value_29 = value_28._read(0)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10379_5775568c32_1.get()
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10382_b0f2189af4_26
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(True)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_30, value_32, value_35, value_36, value_37, value_38)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7 = False
def fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7(state, local_t2p_l10383_4f50515636_0, local_t2p_l10384_202df98f8c_1, local_t2p_l10385_45b9979a66_2, local_t2p_l10386_806d4c90e8_3) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7"
    global _linked_fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7 = True
    with state._heap.frame(state, (local_t2p_l10383_4f50515636_0, local_t2p_l10384_202df98f8c_1, local_t2p_l10385_45b9979a66_2, local_t2p_l10386_806d4c90e8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l10383_4f50515636_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                local_t2p_l10387_ff11721a47_8 = value_8
                _roots.scopes[-1].append(local_t2p_l10387_ff11721a47_8)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l10385_45b9979a66_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
                value_12 = value_11 != 7
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l10386_806d4c90e8_3.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                    value_16 = value_15 != 7
                    value_13 = value_16
                value_17 = value_13
                if not value_13:
                    value_18 = local_t2p_l10387_ff11721a47_8
                    value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                    value_20 = value_19 != 7
                    value_17 = value_20
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("t2p: missing selection interface")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_21)
                        _stmt_stack[-1].append(value_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l10388_222aa1981c_24 = value_24
                _roots.scopes[-1].append(local_t2p_l10388_222aa1981c_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l10385_45b9979a66_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l10388_222aa1981c_24
                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("toPrimitive")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _roots.keep(_Vector([value_31, value_34], 2))
                        local_t2p_l10389_100a23a11c_35 = _roots.bind(_Cell(value_35))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l10389_100a23a11c_35)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_28, value_39)
                _stmt_stack[-1].append(value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l10386_806d4c90e8_3.get()
                _stmt_stack[-1].append(value_41)
                if value_41.tag != 7:
                    raise PortableFault(1, None)
                value_42 = value_41._read(0)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("prototype")
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10385_45b9979a66_2.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _storage._copy_722c8d56560652(value_45, False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(False)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_43, value_44, value_47, value_48, value_49, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l10385_45b9979a66_2.get()
                _stmt_stack[-1].append(value_52)
                if value_52.tag != 7:
                    raise PortableFault(1, None)
                value_53 = value_52._read(0)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("constructor")
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l10386_806d4c90e8_3.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _storage._copy_722c8d56560652(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_54, value_55, value_58, value_59, value_60, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l10385_45b9979a66_2.get()
                _stmt_stack[-1].append(value_63)
                if value_63.tag != 7:
                    raise PortableFault(1, None)
                value_64 = value_63._read(0)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l10388_222aa1981c_24
                value_67 = _storage._copy_722c8d56560652(value_66, False)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l10384_202df98f8c_1.get()
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(False)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(False)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(True)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_65, value_68, value_72, value_73, value_74, value_75)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l10390_d06e644cbd_76 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_78 = local_t2p_l10390_d06e644cbd_76
                            value_79 = local_t2p_l10387_ff11721a47_8
                            if value_79.tag != 7:
                                raise PortableFault(1, None)
                            value_80 = value_79._read(0)
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            value_82 = (value_81._fields[3].get() if value_81._addressed & (1 << 3) else value_81._fields[3])
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            value_84 = len(value_83.cells)
                            value_85 = int(value_84) & ((1 << 64) - 1)
                            value_86 = float(value_85)
                            value_87 = value_78 < value_86
                            value_88 = value_87
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_88:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_89 = local_t2p_l10387_ff11721a47_8
                                    if value_89.tag != 7:
                                        raise PortableFault(1, None)
                                    value_90 = value_89._read(0)
                                    if value_90 is None:
                                        raise PortableFault(1, None)
                                    value_91 = value_90.get()
                                    value_92 = (value_91._fields[3].get() if value_91._addressed & (1 << 3) else value_91._fields[3])
                                    if value_92 is None:
                                        raise PortableFault(1, None)
                                    value_93 = value_92.get()
                                    value_94 = local_t2p_l10390_d06e644cbd_76
                                    value_95 = value_94
                                    if math.isnan(value_95):
                                        value_95 = 0
                                    elif math.isinf(value_95):
                                        value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                                    else:
                                        value_95 = int(value_95)
                                    value_96 = int(value_95) & ((1 << 64) - 1)
                                    if value_96 < 0 or value_96 >= len(value_93.cells):
                                        raise PortableFault(1, None)
                                    value_97 = value_93.cells[value_96].get()
                                    local_t2p_l10391_cbc2080e0f_97 = _roots.bind(_Cell(value_97))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_99 = local_t2p_l10391_cbc2080e0f_97.get()
                                    _stmt_stack[-1].append(value_99)
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _storage._read_tag_722c8d56560652(value_101, _roots.operands[-1])
                                    value_103 = value_102 == 4
                                    value_104 = value_103
                                    if value_103:
                                        value_105 = local_t2p_l10391_cbc2080e0f_97.get()
                                        _stmt_stack[-1].append(value_105)
                                        if value_105 is None:
                                            raise PortableFault(1, None)
                                        value_106 = value_105.get()
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = (value_106._fields[0].get() if value_106._addressed & (1 << 0) else value_106._fields[0])
                                        _stmt_stack[-1].append(value_107)
                                        if value_107.tag != 4:
                                            raise PortableFault(1, None)
                                        value_108 = value_107._read(0)
                                        value_109 = local_t2p_l10384_202df98f8c_1.get()
                                        value_110 = value_108 == value_109
                                        value_104 = value_110
                                    if value_104:
                                        def value_111():
                                            nonlocal local_t2p_l10390_d06e644cbd_76
                                            try:
                                                value_112 = None
                                                try:
                                                    value_114 = local_t2p_l10391_cbc2080e0f_97.get()
                                                    if value_114 is None:
                                                        raise PortableFault(1, None)
                                                    value_115 = value_114.get()
                                                    value_113 = value_115
                                                except PortableFault as value_116:
                                                    value_112 = value_116
                                                    value_113 = None
                                                value_117 = local_t2p_l10386_806d4c90e8_3.get()
                                                value_118 = _storage._copy_722c8d56560652(value_117, False)
                                                if value_112 is not None:
                                                    raise value_112
                                                value_113._cell(1).value = _storage._store_722c8d56560652(value_113._cell(1).value, value_118)
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_119 = None
                                                try:
                                                    value_121 = local_t2p_l10391_cbc2080e0f_97.get()
                                                    if value_121 is None:
                                                        raise PortableFault(1, None)
                                                    value_122 = value_121.get()
                                                    value_120 = value_122
                                                except PortableFault as value_123:
                                                    value_119 = value_123
                                                    value_120 = None
                                                if value_119 is not None:
                                                    raise value_119
                                                value_120._cell(8).value = ""
                                            finally:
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
                                        value_111()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_124 = local_t2p_l10390_d06e644cbd_76
                                value_125 = value_124 + 1.0
                                local_t2p_l10390_d06e644cbd_76 = value_125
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
                value_126 = local_t2p_l10384_202df98f8c_1.get()
                value_127 = "t2p: missing window interface " + value_126
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_128)
                _stmt_stack[-1].append(value_129)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a = False
def fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a(state, local_t2p_l10392_d00dc78fa0_0, local_t2p_l10393_0dd399d2e8_1, local_t2p_l10394_22d4c59665_2, local_t2p_l10395_37521400d4_3):
    "Generated function: fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a"
    global _linked_fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a, unit_4d89f1d7a209, unit_557cc4ea44b0, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a = True
    with state._heap.frame(state, (local_t2p_l10392_d00dc78fa0_0, local_t2p_l10393_0dd399d2e8_1, local_t2p_l10394_22d4c59665_2, local_t2p_l10395_37521400d4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l10392_d00dc78fa0_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                local_t2p_l10396_4651d2a6c7_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l10392_d00dc78fa0_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10393_0dd399d2e8_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l10397_4b145237dc_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("Range")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l10394_22d4c59665_2.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_16, value_18)
                local_t2p_l10398_ce2af3e115_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l10397_4b145237dc_14.get()
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        raise _Return(value_25)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l10397_4b145237dc_14.get()
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                local_t2p_l10399_15bfe9e827_28 = _roots.bind(_Cell(value_28))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_30 = local_t2p_l10397_4b145237dc_14.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                local_t2p_l10400_f74c212705_32 = _roots.bind(_Cell(value_32))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l10394_22d4c59665_2.get()
                value_35 = value_34 == "toString"
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l10392_d00dc78fa0_0.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l10397_4b145237dc_14.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d(state, value_37, value_39)
                        _stmt_stack[-1].append(value_40)
                        raise _Return(value_40)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l10394_22d4c59665_2.get()
                value_42 = value_41 == "cloneRange"
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l10392_d00dc78fa0_0.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l10399_15bfe9e827_28.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l10400_f74c212705_32.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(False)
                        _stmt_stack[-1].append(value_49)
                        value_50 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_44, value_46, value_48, value_49)
                        _stmt_stack[-1].append(value_50)
                        raise _Return(value_50)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l10394_22d4c59665_2.get()
                value_52 = value_51 == "collapse"
                if value_52:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_53 = local_t2p_l10395_37521400d4_3.get()
                            _stmt_stack[-1].append(value_53)
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = len(value_54.cells)
                            value_56 = int(value_55) & ((1 << 64) - 1)
                            value_57 = float(value_56)
                            value_58 = value_57 > 0.0
                            value_59 = value_58
                            if value_58:
                                value_60 = local_t2p_l10395_37521400d4_3.get()
                                _stmt_stack[-1].append(value_60)
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = 0.0
                                if math.isnan(value_62):
                                    value_62 = 0
                                elif math.isinf(value_62):
                                    value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                else:
                                    value_62 = int(value_62)
                                value_63 = int(value_62) & ((1 << 64) - 1)
                                if value_63 < 0 or value_63 >= len(value_61.cells):
                                    raise PortableFault(1, None)
                                value_64 = value_61.cells[value_63].get()
                                _stmt_stack[-1].append(value_64)
                                value_65 = _storage._copy_722c8d56560652(value_64, False)
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_66)
                                value_59 = value_67
                            if value_59:
                                value_69 = local_t2p_l10399_15bfe9e827_28.get()
                                _stmt_stack[-1].append(value_69)
                                value_68 = value_69
                            else:
                                value_70 = local_t2p_l10400_f74c212705_32.get()
                                _stmt_stack[-1].append(value_70)
                                value_68 = value_70
                            local_t2p_l10401_cc43266b27_70 = value_68
                            _roots.scopes[-1].append(local_t2p_l10401_cc43266b27_70)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_72 = None
                            try:
                                value_74 = local_t2p_l10397_4b145237dc_14.get()
                                if value_74 is None:
                                    raise PortableFault(1, None)
                                value_75 = value_74.get()
                                value_73 = value_75
                            except PortableFault as value_76:
                                value_72 = value_76
                                value_73 = None
                            value_77 = local_t2p_l10401_cc43266b27_70
                            if value_72 is not None:
                                raise value_72
                            value_73._cell(0).value = value_77
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_78 = None
                            try:
                                value_80 = local_t2p_l10397_4b145237dc_14.get()
                                if value_80 is None:
                                    raise PortableFault(1, None)
                                value_81 = value_80.get()
                                value_79 = value_81
                            except PortableFault as value_82:
                                value_78 = value_82
                                value_79 = None
                            value_83 = local_t2p_l10401_cc43266b27_70
                            if value_78 is not None:
                                raise value_78
                            value_79._cell(1).value = value_83
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    try:
                        value_84 = local_t2p_l10394_22d4c59665_2.get()
                        value_85 = value_84 == "setStart"
                        value_86 = value_85
                        if not value_85:
                            value_87 = local_t2p_l10394_22d4c59665_2.get()
                            value_88 = value_87 == "setEnd"
                            value_86 = value_88
                        local_t2p_l10402_b8098d392a_88 = value_86
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_90 = local_t2p_l10395_37521400d4_3.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l10402_b8098d392a_88
                        if value_92:
                            value_93 = 2.0
                        else:
                            value_93 = 1.0
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l10398_ce2af3e115_19
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_91, value_94, value_96)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l10396_4651d2a6c7_7.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l10395_37521400d4_3.get()
                        _stmt_stack[-1].append(value_100)
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = 0.0
                        if math.isnan(value_102):
                            value_102 = 0
                        elif math.isinf(value_102):
                            value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                        else:
                            value_102 = int(value_102)
                        value_103 = int(value_102) & ((1 << 64) - 1)
                        if value_103 < 0 or value_103 >= len(value_101.cells):
                            raise PortableFault(1, None)
                        value_104 = value_101.cells[value_103].get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _storage._copy_722c8d56560652(value_104, False)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell("Node")
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_99, value_106, value_107)
                        local_t2p_l10403_dd2f040a5b_108 = value_108
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_110 = local_t2p_l10402_b8098d392a_88
                        if value_110:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l10396_4651d2a6c7_7.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l10403_dd2f040a5b_108
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = local_t2p_l10395_37521400d4_3.get()
                                    _stmt_stack[-1].append(value_115)
                                    if value_115 is None:
                                        raise PortableFault(1, None)
                                    value_116 = value_115.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = 1.0
                                    if math.isnan(value_117):
                                        value_117 = 0
                                    elif math.isinf(value_117):
                                        value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
                                    else:
                                        value_117 = int(value_117)
                                    value_118 = int(value_117) & ((1 << 64) - 1)
                                    if value_118 < 0 or value_118 >= len(value_116.cells):
                                        raise PortableFault(1, None)
                                    value_119 = value_116.cells[value_118].get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _storage._copy_722c8d56560652(value_119, False)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_121)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = local_t2p_l10398_ce2af3e115_19
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531(state, value_112, value_114, value_123, value_125)
                                    _stmt_stack[-1].append(value_126)
                                    local_t2p_l10404_c0483294ba_126 = _roots.bind(_Cell(value_126))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_128 = local_t2p_l10394_22d4c59665_2.get()
                                    value_129 = value_128 == "setStart"
                                    if value_129:
                                        def value_130():
                                            nonlocal local_t2p_l10398_ce2af3e115_19, local_t2p_l10402_b8098d392a_88, local_t2p_l10403_dd2f040a5b_108
                                            with _roots.heap.statement_context:
                                                value_131 = local_t2p_l10396_4651d2a6c7_7.get()
                                                _stmt_stack[-1].append(value_131)
                                                value_132 = _Cell(value_131)
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = local_t2p_l10404_c0483294ba_126.get()
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = _Cell(value_133)
                                                _stmt_stack[-1].append(value_134)
                                                value_135 = local_t2p_l10400_f74c212705_32.get()
                                                _stmt_stack[-1].append(value_135)
                                                value_136 = _Cell(value_135)
                                                _stmt_stack[-1].append(value_136)
                                                value_137 = fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, value_132, value_134, value_136)
                                                value_138 = value_137 < 0.0
                                                value_139 = value_138
                                                if not value_138:
                                                    value_140 = local_t2p_l10396_4651d2a6c7_7.get()
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = _Cell(value_140)
                                                    _stmt_stack[-1].append(value_141)
                                                    value_142 = local_t2p_l10400_f74c212705_32.get()
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = _Cell(value_142)
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = local_t2p_l10404_c0483294ba_126.get()
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = _Cell(value_144)
                                                    _stmt_stack[-1].append(value_145)
                                                    value_146 = fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e(state, value_141, value_143, value_145)
                                                    value_139 = value_146
                                                if value_139:
                                                    try:
                                                        value_147 = None
                                                        try:
                                                            value_149 = local_t2p_l10397_4b145237dc_14.get()
                                                            if value_149 is None:
                                                                raise PortableFault(1, None)
                                                            value_150 = value_149.get()
                                                            value_148 = value_150
                                                        except PortableFault as value_151:
                                                            value_147 = value_151
                                                            value_148 = None
                                                        value_152 = local_t2p_l10404_c0483294ba_126.get()
                                                        if value_147 is not None:
                                                            raise value_147
                                                        value_148._cell(1).value = value_152
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            try:
                                                value_153 = None
                                                try:
                                                    value_155 = local_t2p_l10397_4b145237dc_14.get()
                                                    if value_155 is None:
                                                        raise PortableFault(1, None)
                                                    value_156 = value_155.get()
                                                    value_154 = value_156
                                                except PortableFault as value_157:
                                                    value_153 = value_157
                                                    value_154 = None
                                                value_158 = local_t2p_l10404_c0483294ba_126.get()
                                                if value_153 is not None:
                                                    raise value_153
                                                value_154._cell(0).value = value_158
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_130()
                                    else:
                                        def value_159():
                                            nonlocal local_t2p_l10398_ce2af3e115_19, local_t2p_l10402_b8098d392a_88, local_t2p_l10403_dd2f040a5b_108
                                            with _roots.heap.statement_context:
                                                value_160 = local_t2p_l10396_4651d2a6c7_7.get()
                                                _stmt_stack[-1].append(value_160)
                                                value_161 = _Cell(value_160)
                                                _stmt_stack[-1].append(value_161)
                                                value_162 = local_t2p_l10399_15bfe9e827_28.get()
                                                _stmt_stack[-1].append(value_162)
                                                value_163 = _Cell(value_162)
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = local_t2p_l10404_c0483294ba_126.get()
                                                _stmt_stack[-1].append(value_164)
                                                value_165 = _Cell(value_164)
                                                _stmt_stack[-1].append(value_165)
                                                value_166 = fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, value_161, value_163, value_165)
                                                value_167 = value_166 < 0.0
                                                value_168 = value_167
                                                if not value_167:
                                                    value_169 = local_t2p_l10396_4651d2a6c7_7.get()
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = _Cell(value_169)
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = local_t2p_l10404_c0483294ba_126.get()
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = _Cell(value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = local_t2p_l10399_15bfe9e827_28.get()
                                                    _stmt_stack[-1].append(value_173)
                                                    value_174 = _Cell(value_173)
                                                    _stmt_stack[-1].append(value_174)
                                                    value_175 = fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e(state, value_170, value_172, value_174)
                                                    value_168 = value_175
                                                if value_168:
                                                    try:
                                                        value_176 = None
                                                        try:
                                                            value_178 = local_t2p_l10397_4b145237dc_14.get()
                                                            if value_178 is None:
                                                                raise PortableFault(1, None)
                                                            value_179 = value_178.get()
                                                            value_177 = value_179
                                                        except PortableFault as value_180:
                                                            value_176 = value_180
                                                            value_177 = None
                                                        value_181 = local_t2p_l10404_c0483294ba_126.get()
                                                        if value_176 is not None:
                                                            raise value_176
                                                        value_177._cell(0).value = value_181
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            try:
                                                value_182 = None
                                                try:
                                                    value_184 = local_t2p_l10397_4b145237dc_14.get()
                                                    if value_184 is None:
                                                        raise PortableFault(1, None)
                                                    value_185 = value_184.get()
                                                    value_183 = value_185
                                                except PortableFault as value_186:
                                                    value_182 = value_186
                                                    value_183 = None
                                                value_187 = local_t2p_l10404_c0483294ba_126.get()
                                                if value_182 is not None:
                                                    raise value_182
                                                value_183._cell(1).value = value_187
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_159()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_188 = local_t2p_l10394_22d4c59665_2.get()
                                value_189 = value_188 == "selectNodeContents"
                                if value_189:
                                    _stmt_stack.append([])
                                    try:
                                        value_190 = None
                                        try:
                                            value_192 = local_t2p_l10397_4b145237dc_14.get()
                                            _stmt_stack[-1].append(value_192)
                                            if value_192 is None:
                                                raise PortableFault(1, None)
                                            value_193 = value_192.get()
                                            _stmt_stack[-1].append(value_193)
                                            value_191 = value_193
                                        except PortableFault as value_194:
                                            value_190 = value_194
                                            value_191 = None
                                        def value_195():
                                            nonlocal local_t2p_l10398_ce2af3e115_19, local_t2p_l10402_b8098d392a_88, local_t2p_l10403_dd2f040a5b_108
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_196 = local_t2p_l10403_dd2f040a5b_108
                                                    value_197 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_196, 0.0)
                                                    local_t2p_l10405_c358231cd5_197 = _roots.bind(_Cell(value_197))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_199 = _roots.keep(local_t2p_l10405_c358231cd5_197)
                                                value_200 = value_199
                                            return value_200
                                        value_201 = _roots.keep(value_195())
                                        if value_190 is not None:
                                            raise value_190
                                        value_191._cell(0).value = value_201
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_202 = None
                                        try:
                                            value_204 = local_t2p_l10397_4b145237dc_14.get()
                                            _stmt_stack[-1].append(value_204)
                                            if value_204 is None:
                                                raise PortableFault(1, None)
                                            value_205 = value_204.get()
                                            _stmt_stack[-1].append(value_205)
                                            value_203 = value_205
                                        except PortableFault as value_206:
                                            value_202 = value_206
                                            value_203 = None
                                        def value_207():
                                            nonlocal local_t2p_l10398_ce2af3e115_19, local_t2p_l10402_b8098d392a_88, local_t2p_l10403_dd2f040a5b_108
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_208 = local_t2p_l10403_dd2f040a5b_108
                                                    value_209 = local_t2p_l10396_4651d2a6c7_7.get()
                                                    _stmt_stack[-1].append(value_209)
                                                    value_210 = _Cell(value_209)
                                                    _stmt_stack[-1].append(value_210)
                                                    value_211 = local_t2p_l10403_dd2f040a5b_108
                                                    value_212 = _Cell(value_211)
                                                    _stmt_stack[-1].append(value_212)
                                                    value_213 = fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59(state, value_210, value_212)
                                                    value_214 = _roots.keep(Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_208, value_213))
                                                    local_t2p_l10406_02e259d711_214 = _roots.bind(_Cell(value_214))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_216 = _roots.keep(local_t2p_l10406_02e259d711_214)
                                                value_217 = value_216
                                            return value_217
                                        value_218 = _roots.keep(value_207())
                                        if value_202 is not None:
                                            raise value_202
                                        value_203._cell(1).value = value_218
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_219 = local_t2p_l10396_4651d2a6c7_7.get()
                                        _stmt_stack[-1].append(value_219)
                                        if value_219 is None:
                                            raise PortableFault(1, None)
                                        value_220 = value_219.get()
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = (value_220._fields[0].get() if value_220._addressed & (1 << 0) else value_220._fields[0])
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = _Cell(value_221)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = local_t2p_l10403_dd2f040a5b_108
                                        value_224 = _Cell(value_223)
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_222, value_224)
                                        _stmt_stack[-1].append(value_225)
                                        if value_225 is None:
                                            raise PortableFault(1, None)
                                        value_226 = value_225.get()
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = (value_226._fields[5].get() if value_226._addressed & (1 << 5) else value_226._fields[5])
                                        local_t2p_l10407_6fd7b3f2a8_227 = value_227
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_229 = local_t2p_l10407_6fd7b3f2a8_227
                                        value_230 = value_229 < 0.0
                                        if value_230:
                                            def value_231():
                                                nonlocal local_t2p_l10398_ce2af3e115_19, local_t2p_l10402_b8098d392a_88, local_t2p_l10403_dd2f040a5b_108, local_t2p_l10407_6fd7b3f2a8_227
                                                _stmt_stack.append([])
                                                try:
                                                    value_232 = local_t2p_l10396_4651d2a6c7_7.get()
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = _Cell(value_232)
                                                    _stmt_stack[-1].append(value_233)
                                                    value_234 = _Cell("InvalidStateError")
                                                    _stmt_stack[-1].append(value_234)
                                                    value_235 = local_t2p_l10398_ce2af3e115_19
                                                    value_236 = value_235 + "The given Node has no parent."
                                                    value_237 = _Cell(value_236)
                                                    _stmt_stack[-1].append(value_237)
                                                    value_238 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_233, value_234, value_237)
                                                    _stmt_stack[-1].append(value_238)
                                                    raise _Thrown("_exception_722c8d56560652", value_238, True)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_231()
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
                                        value_239 = local_t2p_l10396_4651d2a6c7_7.get()
                                        _stmt_stack[-1].append(value_239)
                                        value_240 = _Cell(value_239)
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = local_t2p_l10407_6fd7b3f2a8_227
                                        value_242 = _Cell(value_241)
                                        _stmt_stack[-1].append(value_242)
                                        value_243 = local_t2p_l10403_dd2f040a5b_108
                                        value_244 = _Cell(value_243)
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, value_240, value_242, value_244)
                                        local_t2p_l10408_ed0d9dc26c_245 = value_245
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_247 = None
                                        try:
                                            value_249 = local_t2p_l10397_4b145237dc_14.get()
                                            _stmt_stack[-1].append(value_249)
                                            if value_249 is None:
                                                raise PortableFault(1, None)
                                            value_250 = value_249.get()
                                            _stmt_stack[-1].append(value_250)
                                            value_248 = value_250
                                        except PortableFault as value_251:
                                            value_247 = value_251
                                            value_248 = None
                                        def value_252():
                                            nonlocal local_t2p_l10398_ce2af3e115_19, local_t2p_l10402_b8098d392a_88, local_t2p_l10403_dd2f040a5b_108, local_t2p_l10407_6fd7b3f2a8_227, local_t2p_l10408_ed0d9dc26c_245
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_253 = local_t2p_l10407_6fd7b3f2a8_227
                                                    value_254 = local_t2p_l10408_ed0d9dc26c_245
                                                    value_255 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_253, value_254)
                                                    local_t2p_l10409_4ba10ebdfd_255 = _roots.bind(_Cell(value_255))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_257 = _roots.keep(local_t2p_l10409_4ba10ebdfd_255)
                                                value_258 = value_257
                                            return value_258
                                        value_259 = _roots.keep(value_252())
                                        if value_247 is not None:
                                            raise value_247
                                        value_248._cell(0).value = value_259
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_260 = None
                                        try:
                                            value_262 = local_t2p_l10397_4b145237dc_14.get()
                                            _stmt_stack[-1].append(value_262)
                                            if value_262 is None:
                                                raise PortableFault(1, None)
                                            value_263 = value_262.get()
                                            _stmt_stack[-1].append(value_263)
                                            value_261 = value_263
                                        except PortableFault as value_264:
                                            value_260 = value_264
                                            value_261 = None
                                        def value_265():
                                            nonlocal local_t2p_l10398_ce2af3e115_19, local_t2p_l10402_b8098d392a_88, local_t2p_l10403_dd2f040a5b_108, local_t2p_l10407_6fd7b3f2a8_227, local_t2p_l10408_ed0d9dc26c_245
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_266 = local_t2p_l10407_6fd7b3f2a8_227
                                                    value_267 = local_t2p_l10408_ed0d9dc26c_245
                                                    value_268 = value_267 + 1.0
                                                    value_269 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_266, value_268)
                                                    local_t2p_l10410_6ee3a07730_269 = _roots.bind(_Cell(value_269))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_271 = _roots.keep(local_t2p_l10410_6ee3a07730_269)
                                                value_272 = value_271
                                            return value_272
                                        value_273 = _roots.keep(value_265())
                                        if value_260 is not None:
                                            raise value_260
                                        value_261._cell(1).value = value_273
                                    except (_Return, _Thrown) as _stmt_error:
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
                value_274 = local_t2p_l10393_0dd399d2e8_1.get()
                _stmt_stack[-1].append(value_274)
                value_275 = _storage._copy_722c8d56560652(value_274, False)
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = local_t2p_l10392_d00dc78fa0_0.get()
                _stmt_stack[-1].append(value_277)
                if value_277 is None:
                    raise PortableFault(1, None)
                value_278 = value_277.get()
                _stmt_stack[-1].append(value_278)
                value_279 = (value_278._fields[4].get() if value_278._addressed & (1 << 4) else value_278._fields[4])
                _stmt_stack[-1].append(value_279)
                value_280 = _storage._copy_722c8d56560652(value_279, False)
                _stmt_stack[-1].append(value_280)
                value_281 = _Cell(value_280)
                _stmt_stack[-1].append(value_281)
                value_282 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_276, value_281)
                if value_282:
                    try:
                        value_283 = None
                        try:
                            value_285 = local_t2p_l10392_d00dc78fa0_0.get()
                            if value_285 is None:
                                raise PortableFault(1, None)
                            value_286 = value_285.get()
                            value_284 = value_286
                        except PortableFault as value_287:
                            value_283 = value_287
                            value_284 = None
                        if value_283 is not None:
                            raise value_283
                        value_284._cell(6).value = True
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
                value_288 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_288)
                raise _Return(value_288)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d = False
def fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d(state, local_t2p_l10411_4c44d386e7_0, local_t2p_l10412_5f43685bd9_1) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d"
    global _linked_fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d, unit_1b146fe98089, unit_557cc4ea44b0, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d = True
    with state._heap.frame(state, (local_t2p_l10411_4c44d386e7_0, local_t2p_l10412_5f43685bd9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l10411_4c44d386e7_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                local_t2p_l10413_e02c12ac4a_5 = value_5
                _roots.scopes[-1].append(local_t2p_l10413_e02c12ac4a_5)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Cell("AbstractRange")
                        value_8 = _Cell("Range")
                        value_9 = _Cell("StaticRange")
                        value_10 = _Vector([value_7, value_8, value_9], 3)
                        local_t2p_l10414_31c774f799_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l10414_31c774f799_10)
                    value_13 = value_12
                local_t2p_l10415_077874bbf4_13 = value_13
                _roots.scopes[-1].append(local_t2p_l10415_077874bbf4_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l10416_5f695f13c1_14 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l10416_5f695f13c1_14
                            value_17 = local_t2p_l10415_077874bbf4_13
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
                            with _roots.heap.scope_context:
                                try:
                                    value_24 = local_t2p_l10415_077874bbf4_13
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = local_t2p_l10416_5f695f13c1_14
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
                                    local_t2p_l10417_14b2db633b_29 = value_29
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l10417_14b2db633b_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l10416_5f695f13c1_14
                                    value_34 = value_33 == 2.0
                                    if value_34:
                                        value_35 = 1.0
                                    else:
                                        value_35 = 0.0
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    def value_37():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_37()
                                        return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e), (state, ))
                                    value_38 = _roots.keep(value_37())
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l10411_4c44d386e7_0.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l10413_e02c12ac4a_5
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = local_t2p_l10417_14b2db633b_29
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    def value_46(capture0, capture1, capture2):
                                        def invoke(argument3, argument4):
                                            return fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_47 = capture0.get()
                                            value_48 = _Cell(value_47)
                                            value_49 = capture1.get()
                                            value_50 = _Cell(value_49)
                                            value_51 = capture2.get()
                                            value_52 = _Cell(value_51)
                                            return value_46(value_48, value_50, value_52)
                                        return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37), (state, capture0, capture1, capture2,))
                                    value_53 = _roots.keep(value_46(value_41, value_43, value_45))
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l10417_14b2db633b_29
                                    value_56 = "function " + value_55
                                    value_57 = value_56 + "() { [native code] }"
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_32, value_36, value_39, value_54, value_58)
                                    _stmt_stack[-1].append(value_59)
                                    local_t2p_l10418_ec4ad75681_59 = value_59
                                    _roots.scopes[-1].append(local_t2p_l10418_ec4ad75681_59)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_61 = local_t2p_l10413_e02c12ac4a_5
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = local_t2p_l10417_14b2db633b_29
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l10416_5f695f13c1_14
                                    value_66 = value_65 == 0.0
                                    if value_66:
                                        value_68 = local_t2p_l10412_5f43685bd9_1.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _storage._copy_722c8d56560652(value_68, False)
                                        _stmt_stack[-1].append(value_69)
                                        value_67 = value_69
                                    else:
                                        value_70 = local_t2p_l10416_5f695f13c1_14
                                        value_71 = value_70 == 1.0
                                        if value_71:
                                            value_73 = local_t2p_l10411_4c44d386e7_0.get()
                                            _stmt_stack[-1].append(value_73)
                                            if value_73 is None:
                                                raise PortableFault(1, None)
                                            value_74 = value_73.get()
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _storage._copy_722c8d56560652(value_75, False)
                                            _stmt_stack[-1].append(value_76)
                                            value_72 = value_76
                                        else:
                                            value_77 = local_t2p_l10411_4c44d386e7_0.get()
                                            _stmt_stack[-1].append(value_77)
                                            if value_77 is None:
                                                raise PortableFault(1, None)
                                            value_78 = value_77.get()
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = (value_78._fields[2].get() if value_78._addressed & (1 << 2) else value_78._fields[2])
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _storage._copy_722c8d56560652(value_79, False)
                                            _stmt_stack[-1].append(value_80)
                                            value_72 = value_80
                                        value_67 = value_72
                                    value_81 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l10418_ec4ad75681_59
                                    value_83 = _storage._copy_722c8d56560652(value_82, False)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7(state, value_62, value_64, value_81, value_84)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_86 = local_t2p_l10416_5f695f13c1_14
                                value_87 = value_86 + 1.0
                                local_t2p_l10416_5f695f13c1_14 = value_87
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
                    try:
                        value_88 = [_Cell(item) for item in ("startContainer", "startOffset", "endContainer", "endOffset", "collapsed",)]
                        value_89 = _Vector(value_88, 5)
                        local_t2p_l10419_5a3491dcdd_89 = _roots.bind(_Cell(value_89))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_91 = _roots.keep(local_t2p_l10419_5a3491dcdd_89)
                    value_92 = value_91
                local_t2p_l10420_e6ff0cb48c_92 = value_92
                _roots.scopes[-1].append(local_t2p_l10420_e6ff0cb48c_92)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l10421_701c3cd68c_93 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_95 = local_t2p_l10421_701c3cd68c_93
                            value_96 = local_t2p_l10420_e6ff0cb48c_92
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.get()
                            value_98 = len(value_97.cells)
                            value_99 = int(value_98) & ((1 << 64) - 1)
                            value_100 = float(value_99)
                            value_101 = value_95 < value_100
                            value_102 = value_101
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_102:
                            break
                        try:
                            try:
                                value_103 = local_t2p_l10420_e6ff0cb48c_92
                                if value_103 is None:
                                    raise PortableFault(1, None)
                                value_104 = value_103.get()
                                value_105 = local_t2p_l10421_701c3cd68c_93
                                value_106 = value_105
                                if math.isnan(value_106):
                                    value_106 = 0
                                elif math.isinf(value_106):
                                    value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                                else:
                                    value_106 = int(value_106)
                                value_107 = int(value_106) & ((1 << 64) - 1)
                                if value_107 < 0 or value_107 >= len(value_104.cells):
                                    raise PortableFault(1, None)
                                value_108 = value_104.cells[value_107].get()
                                local_t2p_l10422_6df1682e16_108 = value_108
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_110 = local_t2p_l10412_5f43685bd9_1.get()
                                _stmt_stack[-1].append(value_110)
                                value_111 = _storage._copy_722c8d56560652(value_110, False)
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = local_t2p_l10422_6df1682e16_108
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l10411_4c44d386e7_0.get()
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l10413_e02c12ac4a_5
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l10422_6df1682e16_108
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                def value_121(capture0, capture1, capture2):
                                    def invoke(argument3):
                                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5(state, capture0, capture1, capture2, _Cell(argument3))
                                    def clone():
                                        value_122 = capture0.get()
                                        value_123 = _Cell(value_122)
                                        value_124 = capture1.get()
                                        value_125 = _Cell(value_124)
                                        value_126 = capture2.get()
                                        value_127 = _Cell(value_126)
                                        return value_121(value_123, value_125, value_127)
                                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5), (state, capture0, capture1, capture2,))
                                value_128 = _roots.keep(value_121(value_116, value_118, value_120))
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e(state, value_112, value_114, value_129)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_131 = local_t2p_l10421_701c3cd68c_93
                                value_132 = value_131 + 1.0
                                local_t2p_l10421_701c3cd68c_93 = value_132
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
                value_133 = local_t2p_l10411_4c44d386e7_0.get()
                _stmt_stack[-1].append(value_133)
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133.get()
                _stmt_stack[-1].append(value_134)
                value_135 = (value_134._fields[1].get() if value_134._addressed & (1 << 1) else value_134._fields[1])
                _stmt_stack[-1].append(value_135)
                value_136 = _storage._copy_722c8d56560652(value_135, False)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell("commonAncestorContainer")
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l10411_4c44d386e7_0.get()
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = local_t2p_l10413_e02c12ac4a_5
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                def value_143(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_144 = capture0.get()
                        value_145 = _Cell(value_144)
                        value_146 = capture1.get()
                        value_147 = _Cell(value_146)
                        return value_143(value_145, value_147)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900), (state, capture0, capture1,))
                value_148 = _roots.keep(value_143(value_140, value_142))
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e(state, value_137, value_138, value_149)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_151 = [_Cell(item) for item in ("setStart", "setEnd", "selectNode", "selectNodeContents", "collapse", "cloneRange", "toString",)]
                        value_152 = _Vector(value_151, 7)
                        local_t2p_l10423_f90c00af34_152 = _roots.bind(_Cell(value_152))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_154 = _roots.keep(local_t2p_l10423_f90c00af34_152)
                    value_155 = value_154
                local_t2p_l10424_3e78e14657_155 = value_155
                _roots.scopes[-1].append(local_t2p_l10424_3e78e14657_155)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l10425_848d5c9601_156 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_158 = local_t2p_l10425_848d5c9601_156
                            value_159 = local_t2p_l10424_3e78e14657_155
                            if value_159 is None:
                                raise PortableFault(1, None)
                            value_160 = value_159.get()
                            value_161 = len(value_160.cells)
                            value_162 = int(value_161) & ((1 << 64) - 1)
                            value_163 = float(value_162)
                            value_164 = value_158 < value_163
                            value_165 = value_164
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_165:
                            break
                        try:
                            try:
                                value_166 = local_t2p_l10424_3e78e14657_155
                                if value_166 is None:
                                    raise PortableFault(1, None)
                                value_167 = value_166.get()
                                value_168 = local_t2p_l10425_848d5c9601_156
                                value_169 = value_168
                                if math.isnan(value_169):
                                    value_169 = 0
                                elif math.isinf(value_169):
                                    value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                                else:
                                    value_169 = int(value_169)
                                value_170 = int(value_169) & ((1 << 64) - 1)
                                if value_170 < 0 or value_170 >= len(value_167.cells):
                                    raise PortableFault(1, None)
                                value_171 = value_167.cells[value_170].get()
                                local_t2p_l10426_509dc4bf1b_171 = value_171
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_173 = local_t2p_l10411_4c44d386e7_0.get()
                                _stmt_stack[-1].append(value_173)
                                if value_173 is None:
                                    raise PortableFault(1, None)
                                value_174 = value_173.get()
                                _stmt_stack[-1].append(value_174)
                                value_175 = (value_174._fields[1].get() if value_174._addressed & (1 << 1) else value_174._fields[1])
                                _stmt_stack[-1].append(value_175)
                                value_176 = _storage._copy_722c8d56560652(value_175, False)
                                _stmt_stack[-1].append(value_176)
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = local_t2p_l10426_509dc4bf1b_171
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = local_t2p_l10425_848d5c9601_156
                                value_181 = value_180 < 2.0
                                if value_181:
                                    value_182 = 2.0
                                else:
                                    value_183 = local_t2p_l10425_848d5c9601_156
                                    value_184 = value_183 < 4.0
                                    if value_184:
                                        value_185 = 1.0
                                    else:
                                        value_185 = 0.0
                                    value_182 = value_185
                                value_186 = _Cell(value_182)
                                _stmt_stack[-1].append(value_186)
                                value_187 = local_t2p_l10411_4c44d386e7_0.get()
                                _stmt_stack[-1].append(value_187)
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = local_t2p_l10426_509dc4bf1b_171
                                value_190 = _Cell(value_189)
                                _stmt_stack[-1].append(value_190)
                                def value_191(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_6a8dd33f3a(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_192 = capture0.get()
                                        value_193 = _Cell(value_192)
                                        value_194 = capture1.get()
                                        value_195 = _Cell(value_194)
                                        return value_191(value_193, value_195)
                                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_6a8dd33f3a, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_6a8dd33f3a), (state, capture0, capture1,))
                                value_196 = _roots.keep(value_191(value_188, value_190))
                                value_197 = _Cell(value_196)
                                _stmt_stack[-1].append(value_197)
                                value_198 = fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9(state, value_177, value_179, value_186, value_197)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_199 = local_t2p_l10425_848d5c9601_156
                                value_200 = value_199 + 1.0
                                local_t2p_l10425_848d5c9601_156 = value_200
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
                value_201 = local_t2p_l10413_e02c12ac4a_5
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell("Document")
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(True)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_202, value_203, value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("createRange")
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell("value")
                _stmt_stack[-1].append(value_209)
                value_210 = local_t2p_l10411_4c44d386e7_0.get()
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = local_t2p_l10413_e02c12ac4a_5
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                def value_214(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_215 = capture0.get()
                        value_216 = _Cell(value_215)
                        value_217 = capture1.get()
                        value_218 = _Cell(value_217)
                        return value_214(value_216, value_218)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708), (state, capture0, capture1,))
                value_219 = _roots.keep(value_214(value_211, value_213))
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_206, value_207, value_208, value_209, value_220)
                _stmt_stack[-1].append(value_221)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2 = False
def fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2(state, local_t2p_l10427_8bea8a8736_0) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2"
    global _linked_fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2 = True
    with state._heap.frame(state, (local_t2p_l10427_8bea8a8736_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l10427_8bea8a8736_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 7
                if value_6:
                    try:
                        value_7 = None
                        try:
                            value_9 = local_t2p_l10427_8bea8a8736_0.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_8 = value_10
                        except PortableFault as value_11:
                            value_7 = value_11
                            value_8 = None
                        if value_7 is not None:
                            raise value_7
                        value_8._cell(6).value = True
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
                value_12 = None
                try:
                    value_14 = local_t2p_l10427_8bea8a8736_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_13 = value_15
                except PortableFault as value_16:
                    value_12 = value_16
                    value_13 = None
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                _stmt_stack[-1].append(value_17)
                if value_12 is not None:
                    raise value_12
                value_13._cell(4).value = _storage._store_722c8d56560652(value_13._cell(4).value, value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = None
                try:
                    value_20 = local_t2p_l10427_8bea8a8736_0.get()
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    value_19 = value_21
                except PortableFault as value_22:
                    value_18 = value_22
                    value_19 = None
                if value_18 is not None:
                    raise value_18
                value_19._cell(5).value = "none"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91 = False
def fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, local_t2p_l10428_93b826fedc_0, local_t2p_l10429_d9875622af_1, local_t2p_l10430_29e97db412_2, local_t2p_l10431_d7da1daef8_3) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91"
    global _linked_fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91 = True
    with state._heap.frame(state, (local_t2p_l10428_93b826fedc_0, local_t2p_l10429_d9875622af_1, local_t2p_l10430_29e97db412_2, local_t2p_l10431_d7da1daef8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l10428_93b826fedc_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                local_t2p_l10432_d85bbf9dbf_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l10432_d85bbf9dbf_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10429_d9875622af_1.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_10, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l10433_dd24081c9d_15 = value_15
                _roots.scopes[-1].append(local_t2p_l10433_dd24081c9d_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l10433_dd24081c9d_15
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l10433_dd24081c9d_15
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_23 - 1.0
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_27 = value_18.cells[value_26].get()
                value_28 = value_27 != 0.0
                if value_28:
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
                value_29 = local_t2p_l10432_d85bbf9dbf_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10430_29e97db412_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10429_d9875622af_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e(state, value_30, value_32, value_34)
                local_t2p_l10434_446a428019_35 = value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = None
                try:
                    value_39 = local_t2p_l10428_93b826fedc_0.get()
                    _stmt_stack[-1].append(value_39)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _stmt_stack[-1].append(value_40)
                    value_38 = value_40
                except PortableFault as value_41:
                    value_37 = value_41
                    value_38 = None
                value_42 = local_t2p_l10428_93b826fedc_0.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l10434_446a428019_35
                if value_44:
                    value_46 = local_t2p_l10430_29e97db412_2.get()
                    _stmt_stack[-1].append(value_46)
                    value_45 = value_46
                else:
                    value_47 = local_t2p_l10429_d9875622af_1.get()
                    _stmt_stack[-1].append(value_47)
                    value_45 = value_47
                value_48 = _Cell(value_45)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10434_446a428019_35
                if value_49:
                    value_51 = local_t2p_l10429_d9875622af_1.get()
                    _stmt_stack[-1].append(value_51)
                    value_50 = value_51
                else:
                    value_52 = local_t2p_l10430_29e97db412_2.get()
                    _stmt_stack[-1].append(value_52)
                    value_50 = value_52
                value_53 = _Cell(value_50)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(False)
                _stmt_stack[-1].append(value_54)
                value_55 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_43, value_48, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                if value_37 is not None:
                    raise value_37
                value_38._cell(4).value = _storage._store_722c8d56560652(value_38._cell(4).value, value_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = None
                try:
                    value_58 = local_t2p_l10428_93b826fedc_0.get()
                    _stmt_stack[-1].append(value_58)
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58.get()
                    _stmt_stack[-1].append(value_59)
                    value_57 = value_59
                except PortableFault as value_60:
                    value_56 = value_60
                    value_57 = None
                value_61 = local_t2p_l10431_d7da1daef8_3.get()
                value_62 = value_61
                if value_61:
                    value_63 = local_t2p_l10429_d9875622af_1.get()
                    _stmt_stack[-1].append(value_63)
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l10430_29e97db412_2.get()
                    _stmt_stack[-1].append(value_65)
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_64, value_66)
                    value_68 = not (value_67)
                    value_62 = value_68
                if value_62:
                    value_70 = local_t2p_l10434_446a428019_35
                    if value_70:
                        value_71 = "backward"
                    else:
                        value_71 = "forward"
                    value_69 = value_71
                else:
                    value_69 = "none"
                if value_56 is not None:
                    raise value_56
                value_57._cell(5).value = value_69
            except (_Return, _Thrown) as _stmt_error:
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
                value_72 = None
                try:
                    value_74 = local_t2p_l10428_93b826fedc_0.get()
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74.get()
                    value_73 = value_75
                except PortableFault as value_76:
                    value_72 = value_76
                    value_73 = None
                if value_72 is not None:
                    raise value_72
                value_73._cell(6).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10435_8b146248e8_76 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_78 = local_t2p_l10435_8b146248e8_76
                            value_79 = local_t2p_l10433_dd24081c9d_15
                            if value_79 is None:
                                raise PortableFault(1, None)
                            value_80 = value_79.get()
                            value_81 = len(value_80.cells)
                            value_82 = int(value_81) & ((1 << 64) - 1)
                            value_83 = float(value_82)
                            value_84 = value_78 < value_83
                            value_85 = value_84
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_85:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_86 = local_t2p_l10432_d85bbf9dbf_7.get()
                                    _stmt_stack[-1].append(value_86)
                                    if value_86 is None:
                                        raise PortableFault(1, None)
                                    value_87 = value_86.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = (value_87._fields[0].get() if value_87._addressed & (1 << 0) else value_87._fields[0])
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l10433_dd24081c9d_15
                                    if value_90 is None:
                                        raise PortableFault(1, None)
                                    value_91 = value_90.get()
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = local_t2p_l10435_8b146248e8_76
                                    value_93 = value_92
                                    if math.isnan(value_93):
                                        value_93 = 0
                                    elif math.isinf(value_93):
                                        value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                    else:
                                        value_93 = int(value_93)
                                    value_94 = int(value_93) & ((1 << 64) - 1)
                                    if value_94 < 0 or value_94 >= len(value_91.cells):
                                        raise PortableFault(1, None)
                                    value_95 = value_91.cells[value_94].get()
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_89, value_96)
                                    _stmt_stack[-1].append(value_97)
                                    local_t2p_l10436_0fd0454e95_97 = _roots.bind(_Cell(value_97))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_99 = local_t2p_l10436_0fd0454e95_97.get()
                                    _stmt_stack[-1].append(value_99)
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = (value_100._fields[2].get() if value_100._addressed & (1 << 2) else value_100._fields[2])
                                    value_102 = value_101 != ""
                                    if value_102:
                                        def value_103():
                                            nonlocal local_t2p_l10434_446a428019_35, local_t2p_l10435_8b146248e8_76
                                            _stmt_stack.append([])
                                            try:
                                                value_104 = local_t2p_l10432_d85bbf9dbf_7.get()
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = _Cell(value_104)
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = local_t2p_l10436_0fd0454e95_97.get()
                                                _stmt_stack[-1].append(value_106)
                                                if value_106 is None:
                                                    raise PortableFault(1, None)
                                                value_107 = value_106.get()
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = (value_107._fields[0].get() if value_107._addressed & (1 << 0) else value_107._fields[0])
                                                value_109 = _Cell(value_108)
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7(state, value_105, value_109)
                                                local_t2p_l10437_5bddddbb0f_110 = value_110
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_112 = local_t2p_l10437_5bddddbb0f_110
                                                value_113 = value_112 == "false"
                                                if value_113:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_114 = local_t2p_l10437_5bddddbb0f_110
                                                value_115 = value_114 == "true"
                                                value_116 = value_115
                                                if not value_115:
                                                    value_117 = local_t2p_l10437_5bddddbb0f_110
                                                    value_118 = value_117 == "plaintext-only"
                                                    value_116 = value_118
                                                if value_116:
                                                    with _roots.heap.statement_context:
                                                        value_119 = local_t2p_l10428_93b826fedc_0.get()
                                                        _stmt_stack[-1].append(value_119)
                                                        if value_119 is None:
                                                            raise PortableFault(1, None)
                                                        value_120 = value_119.get()
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = (value_120._fields[9].get() if value_120._addressed & (1 << 9) else value_120._fields[9])
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = local_t2p_l10436_0fd0454e95_97.get()
                                                        _stmt_stack[-1].append(value_122)
                                                        if value_122 is None:
                                                            raise PortableFault(1, None)
                                                        value_123 = value_122.get()
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = (value_123._fields[0].get() if value_123._addressed & (1 << 0) else value_123._fields[0])
                                                        if value_121 is None:
                                                            raise PortableFault(1, None)
                                                        value_125 = value_121.invoke(value_124)
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                else:
                                                    pass
                                        value_103()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_126 = local_t2p_l10435_8b146248e8_76
                                value_127 = value_126 + 1.0
                                local_t2p_l10435_8b146248e8_76 = value_127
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

_linked_fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516 = False
def fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516(state, local_t2p_l10438_9801f83fdf_0, local_t2p_l10439_de79d802e3_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516"
    global _linked_fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516, unit_557cc4ea44b0, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516 = True
    with state._heap.frame(state, (local_t2p_l10438_9801f83fdf_0, local_t2p_l10439_de79d802e3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10439_de79d802e3_1.get()
                value_4 = value_3 == "rangeCount"
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l10438_9801f83fdf_0.get()
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = (value_6._fields[4].get() if value_6._addressed & (1 << 4) else value_6._fields[4])
                        _stmt_stack[-1].append(value_7)
                        value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                        value_9 = value_8 == 7
                        if value_9:
                            value_10 = 1.0
                        else:
                            value_10 = 0.0
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_11)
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
                value_13 = local_t2p_l10439_de79d802e3_1.get()
                value_14 = value_13 == "anchorOffset"
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l10439_de79d802e3_1.get()
                    value_17 = value_16 == "baseOffset"
                    value_15 = value_17
                value_18 = value_15
                if not value_15:
                    value_19 = local_t2p_l10439_de79d802e3_1.get()
                    value_20 = value_19 == "anchorNode"
                    value_18 = value_20
                value_21 = value_18
                if not value_18:
                    value_22 = local_t2p_l10439_de79d802e3_1.get()
                    value_23 = value_22 == "baseNode"
                    value_21 = value_23
                local_t2p_l10440_f0a247f8f1_23 = value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = local_t2p_l10439_de79d802e3_1.get()
                value_26 = value_25 == "anchorNode"
                value_27 = value_26
                if not value_26:
                    value_28 = local_t2p_l10439_de79d802e3_1.get()
                    value_29 = value_28 == "focusNode"
                    value_27 = value_29
                value_30 = value_27
                if not value_27:
                    value_31 = local_t2p_l10439_de79d802e3_1.get()
                    value_32 = value_31 == "baseNode"
                    value_30 = value_32
                value_33 = value_30
                if not value_30:
                    value_34 = local_t2p_l10439_de79d802e3_1.get()
                    value_35 = value_34 == "extentNode"
                    value_33 = value_35
                local_t2p_l10441_59aad3ba4e_35 = value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l10438_9801f83fdf_0.get()
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = (value_38._fields[4].get() if value_38._addressed & (1 << 4) else value_38._fields[4])
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                value_41 = value_40 != 7
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l10439_de79d802e3_1.get()
                        value_43 = value_42 == "isCollapsed"
                        if value_43:
                            _stmt_stack.append([])
                            try:
                                value_44 = _Cell(True)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_44)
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
                        value_46 = local_t2p_l10439_de79d802e3_1.get()
                        value_47 = value_46 == "direction"
                        if value_47:
                            _stmt_stack.append([])
                            try:
                                value_48 = _Cell("none")
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_48)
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
                        value_50 = local_t2p_l10439_de79d802e3_1.get()
                        value_51 = value_50 == "type"
                        if value_51:
                            _stmt_stack.append([])
                            try:
                                value_52 = _Cell("None")
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_52)
                                _stmt_stack[-1].append(value_53)
                                _roots.operands[0].append(value_53)
                                return value_53
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = local_t2p_l10441_59aad3ba4e_35
                        if value_54:
                            value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                            _stmt_stack[-1].append(value_56)
                            value_55 = value_56
                        else:
                            value_57 = _Cell(0.0)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_55 = value_58
                        _roots.operands[0].append(value_55)
                        return value_55
                    except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l10438_9801f83fdf_0.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l10438_9801f83fdf_0.get()
                _stmt_stack[-1].append(value_61)
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                _stmt_stack[-1].append(value_62)
                value_63 = (value_62._fields[4].get() if value_62._addressed & (1 << 4) else value_62._fields[4])
                _stmt_stack[-1].append(value_63)
                value_64 = _storage._copy_722c8d56560652(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_60, value_65)
                _stmt_stack[-1].append(value_66)
                local_t2p_l10442_fb253ba99b_66 = value_66
                _roots.scopes[-1].append(local_t2p_l10442_fb253ba99b_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l10442_fb253ba99b_66
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l10442_fb253ba99b_66
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_71, value_75)
                local_t2p_l10443_9580d2c07c_76 = value_76
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_78 = local_t2p_l10439_de79d802e3_1.get()
                value_79 = value_78 == "direction"
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l10443_9580d2c07c_76
                        if value_80:
                            value_81 = "none"
                        else:
                            value_82 = local_t2p_l10438_9801f83fdf_0.get()
                            _stmt_stack[-1].append(value_82)
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = (value_83._fields[5].get() if value_83._addressed & (1 << 5) else value_83._fields[5])
                            value_81 = value_84
                        value_85 = _Cell(value_81)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_85)
                        _stmt_stack[-1].append(value_86)
                        _roots.operands[0].append(value_86)
                        return value_86
                    except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l10439_de79d802e3_1.get()
                value_88 = value_87 == "type"
                if value_88:
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l10443_9580d2c07c_76
                        if value_89:
                            value_90 = "Caret"
                        else:
                            value_90 = "Range"
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_91)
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
                value_93 = local_t2p_l10439_de79d802e3_1.get()
                value_94 = value_93 == "isCollapsed"
                if value_94:
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l10443_9580d2c07c_76
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_96)
                        _stmt_stack[-1].append(value_97)
                        _roots.operands[0].append(value_97)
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
                value_98 = local_t2p_l10440_f0a247f8f1_23
                value_99 = local_t2p_l10438_9801f83fdf_0.get()
                _stmt_stack[-1].append(value_99)
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99.get()
                _stmt_stack[-1].append(value_100)
                value_101 = (value_100._fields[5].get() if value_100._addressed & (1 << 5) else value_100._fields[5])
                value_102 = value_101 == "backward"
                value_103 = value_98 == value_102
                if value_103:
                    value_105 = local_t2p_l10442_fb253ba99b_66
                    if value_105 is None:
                        raise PortableFault(1, None)
                    value_106 = value_105.get()
                    _stmt_stack[-1].append(value_106)
                    value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                    _stmt_stack[-1].append(value_107)
                    value_104 = value_107
                else:
                    value_108 = local_t2p_l10442_fb253ba99b_66
                    if value_108 is None:
                        raise PortableFault(1, None)
                    value_109 = value_108.get()
                    _stmt_stack[-1].append(value_109)
                    value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                    _stmt_stack[-1].append(value_110)
                    value_104 = value_110
                local_t2p_l10444_2aa8107aae_110 = value_104
                _roots.scopes[-1].append(local_t2p_l10444_2aa8107aae_110)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_112 = local_t2p_l10441_59aad3ba4e_35
                if value_112:
                    value_114 = local_t2p_l10438_9801f83fdf_0.get()
                    _stmt_stack[-1].append(value_114)
                    if value_114 is None:
                        raise PortableFault(1, None)
                    value_115 = value_114.get()
                    _stmt_stack[-1].append(value_115)
                    value_116 = (value_115._fields[0].get() if value_115._addressed & (1 << 0) else value_115._fields[0])
                    _stmt_stack[-1].append(value_116)
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = local_t2p_l10444_2aa8107aae_110
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118.get()
                    _stmt_stack[-1].append(value_119)
                    value_120 = (value_119._fields[0].get() if value_119._addressed & (1 << 0) else value_119._fields[0])
                    value_121 = _Cell(value_120)
                    _stmt_stack[-1].append(value_121)
                    value_122 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_117, value_121)
                    _stmt_stack[-1].append(value_122)
                    value_113 = value_122
                else:
                    value_123 = local_t2p_l10444_2aa8107aae_110
                    if value_123 is None:
                        raise PortableFault(1, None)
                    value_124 = value_123.get()
                    _stmt_stack[-1].append(value_124)
                    value_125 = (value_124._fields[1].get() if value_124._addressed & (1 << 1) else value_124._fields[1])
                    value_126 = _Cell(value_125)
                    _stmt_stack[-1].append(value_126)
                    value_127 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_126)
                    _stmt_stack[-1].append(value_127)
                    value_113 = value_127
                _roots.operands[0].append(value_113)
                return value_113
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4 = False
def fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4(state, local_t2p_l10445_7ade5e4f0f_0, local_t2p_l10446_246deb47fa_1, local_t2p_l10447_1f8733cc0c_2, local_t2p_l10448_1352be459e_3):
    "Generated function: fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4"
    global _linked_fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4, unit_4d89f1d7a209, unit_51fda80c043a, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4 = True
    with state._heap.frame(state, (local_t2p_l10445_7ade5e4f0f_0, local_t2p_l10446_246deb47fa_1, local_t2p_l10447_1f8733cc0c_2, local_t2p_l10448_1352be459e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l10445_7ade5e4f0f_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                local_t2p_l10449_a454857ba6_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("Selection")
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10446_246deb47fa_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_9, value_11)
                local_t2p_l10450_13c8517661_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l10448_1352be459e_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l10447_1f8733cc0c_2.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10450_13c8517661_12
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_15, value_17, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l10446_246deb47fa_1.get()
                value_22 = value_21 == "getRangeAt"
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l10448_1352be459e_3.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = 0.0
                        if math.isnan(value_25):
                            value_25 = 0
                        elif math.isinf(value_25):
                            value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                        else:
                            value_25 = int(value_25)
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        if value_26 < 0 or value_26 >= len(value_24.cells):
                            raise PortableFault(1, None)
                        value_27 = value_24.cells[value_26].get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_29)
                        local_t2p_l10451_8a9a73f646_30 = value_30
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l10451_8a9a73f646_30
                        value_33 = value_32 == 0.0
                        value_34 = value_33
                        if value_33:
                            value_35 = local_t2p_l10445_7ade5e4f0f_0.get()
                            _stmt_stack[-1].append(value_35)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
                            _stmt_stack[-1].append(value_37)
                            value_38 = _storage._read_tag_722c8d56560652(value_37, _roots.operands[-1])
                            value_39 = value_38 == 7
                            value_34 = value_39
                        if value_34:
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l10445_7ade5e4f0f_0.get()
                                _stmt_stack[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = (value_41._fields[4].get() if value_41._addressed & (1 << 4) else value_41._fields[4])
                                _stmt_stack[-1].append(value_42)
                                value_43 = _storage._copy_722c8d56560652(value_42, False)
                                _stmt_stack[-1].append(value_43)
                                raise _Return(value_43)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_44 = local_t2p_l10449_a454857ba6_7.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("IndexSizeError")
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l10450_13c8517661_12
                        with _roots.heap.scope_context:
                            try:
                                value_48 = local_t2p_l10451_8a9a73f646_30
                                local_t2p_l10452_2b9e9ccf4c_48 = value_48
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_50 = local_t2p_l10452_2b9e9ccf4c_48
                            value_51 = value_50 == 0.0
                            if value_51:
                                value_52 = "0"
                            else:
                                value_53 = local_t2p_l10452_2b9e9ccf4c_48
                                value_54 = _roots.keep(_t2p_float_text(value_53, 64, "Decimal"))
                                value_52 = value_54
                            value_55 = _roots.keep(value_52)
                        value_56 = value_47 + value_55
                        value_57 = value_56 + " is not a valid index."
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_45, value_46, value_58)
                        _stmt_stack[-1].append(value_59)
                        raise _Thrown("_exception_722c8d56560652", value_59, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l10446_246deb47fa_1.get()
                value_61 = value_60 == "toString"
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l10445_7ade5e4f0f_0.get()
                        _stmt_stack[-1].append(value_62)
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = (value_63._fields[4].get() if value_63._addressed & (1 << 4) else value_63._fields[4])
                        _stmt_stack[-1].append(value_64)
                        value_65 = _storage._read_tag_722c8d56560652(value_64, _roots.operands[-1])
                        value_66 = value_65 == 7
                        if value_66:
                            value_68 = local_t2p_l10445_7ade5e4f0f_0.get()
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l10445_7ade5e4f0f_0.get()
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l10445_7ade5e4f0f_0.get()
                            _stmt_stack[-1].append(value_72)
                            if value_72 is None:
                                raise PortableFault(1, None)
                            value_73 = value_72.get()
                            _stmt_stack[-1].append(value_73)
                            value_74 = (value_73._fields[4].get() if value_73._addressed & (1 << 4) else value_73._fields[4])
                            _stmt_stack[-1].append(value_74)
                            value_75 = _storage._copy_722c8d56560652(value_74, False)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_71, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d(state, value_69, value_78)
                            _stmt_stack[-1].append(value_79)
                            value_67 = value_79
                        else:
                            value_80 = _Cell("")
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_67 = value_81
                        raise _Return(value_67)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_82 = local_t2p_l10446_246deb47fa_1.get()
                value_83 = value_82 == "getComposedRanges"
                if value_83:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_84 = _Vector([], 0)
                                    local_t2p_l10453_15e04c6d3a_84 = _roots.bind(_Cell(value_84))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_86 = _roots.keep(local_t2p_l10453_15e04c6d3a_84)
                                value_87 = value_86
                            local_t2p_l10454_898db58499_87 = value_87
                            _roots.scopes[-1].append(local_t2p_l10454_898db58499_87)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_89 = local_t2p_l10445_7ade5e4f0f_0.get()
                            _stmt_stack[-1].append(value_89)
                            if value_89 is None:
                                raise PortableFault(1, None)
                            value_90 = value_89.get()
                            _stmt_stack[-1].append(value_90)
                            value_91 = (value_90._fields[4].get() if value_90._addressed & (1 << 4) else value_90._fields[4])
                            _stmt_stack[-1].append(value_91)
                            value_92 = _storage._read_tag_722c8d56560652(value_91, _roots.operands[-1])
                            value_93 = value_92 == 7
                            if value_93:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_94 = local_t2p_l10445_7ade5e4f0f_0.get()
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = local_t2p_l10445_7ade5e4f0f_0.get()
                                        _stmt_stack[-1].append(value_96)
                                        if value_96 is None:
                                            raise PortableFault(1, None)
                                        value_97 = value_96.get()
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = (value_97._fields[4].get() if value_97._addressed & (1 << 4) else value_97._fields[4])
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = _storage._copy_722c8d56560652(value_98, False)
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_95, value_100)
                                        _stmt_stack[-1].append(value_101)
                                        local_t2p_l10455_c3eaab14d5_101 = value_101
                                        _roots.scopes[-1].append(local_t2p_l10455_c3eaab14d5_101)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_103 = local_t2p_l10454_898db58499_87
                                        if value_103 is None:
                                            raise PortableFault(1, None)
                                        value_104 = value_103.get()
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l10445_7ade5e4f0f_0.get()
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = local_t2p_l10455_c3eaab14d5_101
                                        if value_107 is None:
                                            raise PortableFault(1, None)
                                        value_108 = value_107.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = local_t2p_l10455_c3eaab14d5_101
                                        if value_111 is None:
                                            raise PortableFault(1, None)
                                        value_112 = value_111.get()
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = (value_112._fields[1].get() if value_112._addressed & (1 << 1) else value_112._fields[1])
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = _Cell(True)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_106, value_110, value_114, value_115)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = value_104.capacity
                                        try:
                                            value_104.cells.append(_Cell(value_116))
                                            value_118 = len(value_104.cells)
                                            value_104.capacity = value_117 if value_118 <= value_117 else max(value_118, max(1, value_117 * 2))
                                            if value_104.capacity != value_117:
                                                value_104.owner = object()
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
                        _stmt_stack.append([])
                        try:
                            value_119 = local_t2p_l10454_898db58499_87
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_120)
                            _stmt_stack[-1].append(value_121)
                            raise _Return(value_121)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_122 = local_t2p_l10446_246deb47fa_1.get()
                value_123 = value_122 == "empty"
                value_124 = value_123
                if not value_123:
                    value_125 = local_t2p_l10446_246deb47fa_1.get()
                    value_126 = value_125 == "removeAllRanges"
                    value_124 = value_126
                if value_124:
                    _stmt_stack.append([])
                    try:
                        value_127 = local_t2p_l10445_7ade5e4f0f_0.get()
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2(state, value_128)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_130)
                        raise _Return(value_130)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_131 = local_t2p_l10446_246deb47fa_1.get()
                value_132 = value_131 == "addRange"
                value_133 = value_132
                if not value_132:
                    value_134 = local_t2p_l10446_246deb47fa_1.get()
                    value_135 = value_134 == "removeRange"
                    value_133 = value_135
                if value_133:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_136 = local_t2p_l10445_7ade5e4f0f_0.get()
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l10448_1352be459e_3.get()
                            _stmt_stack[-1].append(value_138)
                            if value_138 is None:
                                raise PortableFault(1, None)
                            value_139 = value_138.get()
                            _stmt_stack[-1].append(value_139)
                            value_140 = 0.0
                            if math.isnan(value_140):
                                value_140 = 0
                            elif math.isinf(value_140):
                                value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                            else:
                                value_140 = int(value_140)
                            value_141 = int(value_140) & ((1 << 64) - 1)
                            if value_141 < 0 or value_141 >= len(value_139.cells):
                                raise PortableFault(1, None)
                            value_142 = value_139.cells[value_141].get()
                            _stmt_stack[-1].append(value_142)
                            value_143 = _storage._copy_722c8d56560652(value_142, False)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_137, value_144)
                            _stmt_stack[-1].append(value_145)
                            local_t2p_l10456_6886d27633_145 = _roots.bind(_Cell(value_145))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_147 = local_t2p_l10456_6886d27633_145.get()
                            _stmt_stack[-1].append(value_147)
                            if value_147 is None:
                                raise PortableFault(1, None)
                            value_148 = value_147.get()
                            _stmt_stack[-1].append(value_148)
                            value_149 = (value_148._fields[2].get() if value_148._addressed & (1 << 2) else value_148._fields[2])
                            if value_149:
                                _stmt_stack.append([])
                                try:
                                    value_150 = local_t2p_l10450_13c8517661_12
                                    value_151 = value_150 + "parameter 1 is not of type 'Range'."
                                    value_152 = _Cell(value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_152)
                                    _stmt_stack[-1].append(value_153)
                                    raise _Return(value_153)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_154 = local_t2p_l10446_246deb47fa_1.get()
                            value_155 = value_154 == "removeRange"
                            if value_155:
                                _stmt_stack.append([])
                                try:
                                    value_156 = local_t2p_l10445_7ade5e4f0f_0.get()
                                    _stmt_stack[-1].append(value_156)
                                    if value_156 is None:
                                        raise PortableFault(1, None)
                                    value_157 = value_156.get()
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = (value_157._fields[4].get() if value_157._addressed & (1 << 4) else value_157._fields[4])
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _storage._copy_722c8d56560652(value_158, False)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = local_t2p_l10448_1352be459e_3.get()
                                    _stmt_stack[-1].append(value_161)
                                    if value_161 is None:
                                        raise PortableFault(1, None)
                                    value_162 = value_161.get()
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = 0.0
                                    if math.isnan(value_163):
                                        value_163 = 0
                                    elif math.isinf(value_163):
                                        value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                                    else:
                                        value_163 = int(value_163)
                                    value_164 = int(value_163) & ((1 << 64) - 1)
                                    if value_164 < 0 or value_164 >= len(value_162.cells):
                                        raise PortableFault(1, None)
                                    value_165 = value_162.cells[value_164].get()
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _storage._copy_722c8d56560652(value_165, False)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_160, value_167)
                                    value_169 = not (value_168)
                                    if value_169:
                                        def value_170():
                                            nonlocal local_t2p_l10450_13c8517661_12
                                            _stmt_stack.append([])
                                            try:
                                                value_171 = local_t2p_l10449_a454857ba6_7.get()
                                                _stmt_stack[-1].append(value_171)
                                                value_172 = _Cell(value_171)
                                                _stmt_stack[-1].append(value_172)
                                                value_173 = _Cell("NotFoundError")
                                                _stmt_stack[-1].append(value_173)
                                                value_174 = local_t2p_l10450_13c8517661_12
                                                value_175 = value_174 + "The given range is not in selection."
                                                value_176 = _Cell(value_175)
                                                _stmt_stack[-1].append(value_176)
                                                value_177 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_172, value_173, value_176)
                                                _stmt_stack[-1].append(value_177)
                                                raise _Thrown("_exception_722c8d56560652", value_177, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_170()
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
                                    value_178 = local_t2p_l10445_7ade5e4f0f_0.get()
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell(value_178)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2(state, value_179)
                                except (_Return, _Thrown) as _stmt_error:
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
                                with _roots.heap.statement_context:
                                    value_181 = local_t2p_l10445_7ade5e4f0f_0.get()
                                    _stmt_stack[-1].append(value_181)
                                    if value_181 is None:
                                        raise PortableFault(1, None)
                                    value_182 = value_181.get()
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = (value_182._fields[4].get() if value_182._addressed & (1 << 4) else value_182._fields[4])
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _storage._read_tag_722c8d56560652(value_183, _roots.operands[-1])
                                    value_185 = value_184 != 7
                                    if value_185:
                                        def value_186():
                                            nonlocal local_t2p_l10450_13c8517661_12
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_187 = local_t2p_l10449_a454857ba6_7.get()
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = _Cell(value_187)
                                                    _stmt_stack[-1].append(value_188)
                                                    value_189 = local_t2p_l10456_6886d27633_145.get()
                                                    _stmt_stack[-1].append(value_189)
                                                    if value_189 is None:
                                                        raise PortableFault(1, None)
                                                    value_190 = value_189.get()
                                                    _stmt_stack[-1].append(value_190)
                                                    value_191 = (value_190._fields[0].get() if value_190._addressed & (1 << 0) else value_190._fields[0])
                                                    _stmt_stack[-1].append(value_191)
                                                    if value_191 is None:
                                                        raise PortableFault(1, None)
                                                    value_192 = value_191.get()
                                                    _stmt_stack[-1].append(value_192)
                                                    value_193 = (value_192._fields[0].get() if value_192._addressed & (1 << 0) else value_192._fields[0])
                                                    value_194 = _Cell(value_193)
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_188, value_194)
                                                    _stmt_stack[-1].append(value_195)
                                                    local_t2p_l10457_b4dab7c819_195 = value_195
                                                    _roots.scopes[-1].append(local_t2p_l10457_b4dab7c819_195)
                                                with _roots.heap.statement_context:
                                                    value_197 = local_t2p_l10457_b4dab7c819_195
                                                    if value_197 is None:
                                                        raise PortableFault(1, None)
                                                    value_198 = value_197.get()
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = local_t2p_l10457_b4dab7c819_195
                                                    if value_199 is None:
                                                        raise PortableFault(1, None)
                                                    value_200 = value_199.get()
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = len(value_200.cells)
                                                    value_202 = int(value_201) & ((1 << 64) - 1)
                                                    value_203 = float(value_202)
                                                    value_204 = value_203 - 1.0
                                                    value_205 = value_204
                                                    if math.isnan(value_205):
                                                        value_205 = 0
                                                    elif math.isinf(value_205):
                                                        value_205 = ((1 << 64) - 1) if value_205 > 0 else 0
                                                    else:
                                                        value_205 = int(value_205)
                                                    value_206 = int(value_205) & ((1 << 64) - 1)
                                                    if value_206 < 0 or value_206 >= len(value_198.cells):
                                                        raise PortableFault(1, None)
                                                    value_207 = value_198.cells[value_206].get()
                                                    value_208 = value_207 == 0.0
                                                    if value_208:
                                                        try:
                                                            value_209 = None
                                                            try:
                                                                value_211 = local_t2p_l10445_7ade5e4f0f_0.get()
                                                                if value_211 is None:
                                                                    raise PortableFault(1, None)
                                                                value_212 = value_211.get()
                                                                value_210 = value_212
                                                            except PortableFault as value_213:
                                                                value_209 = value_213
                                                                value_210 = None
                                                            value_214 = local_t2p_l10448_1352be459e_3.get()
                                                            if value_214 is None:
                                                                raise PortableFault(1, None)
                                                            value_215 = value_214.get()
                                                            value_216 = 0.0
                                                            if math.isnan(value_216):
                                                                value_216 = 0
                                                            elif math.isinf(value_216):
                                                                value_216 = ((1 << 64) - 1) if value_216 > 0 else 0
                                                            else:
                                                                value_216 = int(value_216)
                                                            value_217 = int(value_216) & ((1 << 64) - 1)
                                                            if value_217 < 0 or value_217 >= len(value_215.cells):
                                                                raise PortableFault(1, None)
                                                            value_218 = value_215.cells[value_217].get()
                                                            value_219 = _storage._copy_722c8d56560652(value_218, False)
                                                            if value_209 is not None:
                                                                raise value_209
                                                            value_210._cell(4).value = _storage._store_722c8d56560652(value_210._cell(4).value, value_219)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_220 = None
                                                            try:
                                                                value_222 = local_t2p_l10445_7ade5e4f0f_0.get()
                                                                if value_222 is None:
                                                                    raise PortableFault(1, None)
                                                                value_223 = value_222.get()
                                                                value_221 = value_223
                                                            except PortableFault as value_224:
                                                                value_220 = value_224
                                                                value_221 = None
                                                            if value_220 is not None:
                                                                raise value_220
                                                            value_221._cell(6).value = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_225 = None
                                                            try:
                                                                value_227 = local_t2p_l10445_7ade5e4f0f_0.get()
                                                                if value_227 is None:
                                                                    raise PortableFault(1, None)
                                                                value_228 = value_227.get()
                                                                value_226 = value_228
                                                            except PortableFault as value_229:
                                                                value_225 = value_229
                                                                value_226 = None
                                                            if value_225 is not None:
                                                                raise value_225
                                                            value_226._cell(5).value = "none"
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                        value_186()
                                    else:
                                        pass
                        _stmt_stack.append([])
                        try:
                            value_230 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                            _stmt_stack[-1].append(value_230)
                            raise _Return(value_230)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_231 = local_t2p_l10446_246deb47fa_1.get()
                value_232 = value_231 == "collapseToStart"
                value_233 = value_232
                if not value_232:
                    value_234 = local_t2p_l10446_246deb47fa_1.get()
                    value_235 = value_234 == "collapseToEnd"
                    value_233 = value_235
                if value_233:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_236 = local_t2p_l10445_7ade5e4f0f_0.get()
                            _stmt_stack[-1].append(value_236)
                            if value_236 is None:
                                raise PortableFault(1, None)
                            value_237 = value_236.get()
                            _stmt_stack[-1].append(value_237)
                            value_238 = (value_237._fields[4].get() if value_237._addressed & (1 << 4) else value_237._fields[4])
                            _stmt_stack[-1].append(value_238)
                            value_239 = _storage._read_tag_722c8d56560652(value_238, _roots.operands[-1])
                            value_240 = value_239 != 7
                            if value_240:
                                _stmt_stack.append([])
                                try:
                                    value_241 = local_t2p_l10449_a454857ba6_7.get()
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = _Cell(value_241)
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = _Cell("InvalidStateError")
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = local_t2p_l10450_13c8517661_12
                                    value_245 = value_244 + "There is no selection."
                                    value_246 = _Cell(value_245)
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_242, value_243, value_246)
                                    _stmt_stack[-1].append(value_247)
                                    raise _Thrown("_exception_722c8d56560652", value_247, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_248 = local_t2p_l10445_7ade5e4f0f_0.get()
                            _stmt_stack[-1].append(value_248)
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = local_t2p_l10445_7ade5e4f0f_0.get()
                            _stmt_stack[-1].append(value_250)
                            if value_250 is None:
                                raise PortableFault(1, None)
                            value_251 = value_250.get()
                            _stmt_stack[-1].append(value_251)
                            value_252 = (value_251._fields[4].get() if value_251._addressed & (1 << 4) else value_251._fields[4])
                            _stmt_stack[-1].append(value_252)
                            value_253 = _storage._copy_722c8d56560652(value_252, False)
                            _stmt_stack[-1].append(value_253)
                            value_254 = _Cell(value_253)
                            _stmt_stack[-1].append(value_254)
                            value_255 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_249, value_254)
                            _stmt_stack[-1].append(value_255)
                            local_t2p_l10458_093641edac_255 = value_255
                            _roots.scopes[-1].append(local_t2p_l10458_093641edac_255)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_257 = local_t2p_l10446_246deb47fa_1.get()
                            value_258 = value_257 == "collapseToStart"
                            if value_258:
                                value_260 = local_t2p_l10458_093641edac_255
                                if value_260 is None:
                                    raise PortableFault(1, None)
                                value_261 = value_260.get()
                                _stmt_stack[-1].append(value_261)
                                value_262 = (value_261._fields[0].get() if value_261._addressed & (1 << 0) else value_261._fields[0])
                                _stmt_stack[-1].append(value_262)
                                value_259 = value_262
                            else:
                                value_263 = local_t2p_l10458_093641edac_255
                                if value_263 is None:
                                    raise PortableFault(1, None)
                                value_264 = value_263.get()
                                _stmt_stack[-1].append(value_264)
                                value_265 = (value_264._fields[1].get() if value_264._addressed & (1 << 1) else value_264._fields[1])
                                _stmt_stack[-1].append(value_265)
                                value_259 = value_265
                            local_t2p_l10459_9f14ab65d1_265 = value_259
                            _roots.scopes[-1].append(local_t2p_l10459_9f14ab65d1_265)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_267 = local_t2p_l10445_7ade5e4f0f_0.get()
                            _stmt_stack[-1].append(value_267)
                            value_268 = _Cell(value_267)
                            _stmt_stack[-1].append(value_268)
                            value_269 = local_t2p_l10459_9f14ab65d1_265
                            value_270 = _Cell(value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = local_t2p_l10459_9f14ab65d1_265
                            value_272 = _Cell(value_271)
                            _stmt_stack[-1].append(value_272)
                            value_273 = _Cell(False)
                            _stmt_stack[-1].append(value_273)
                            value_274 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_268, value_270, value_272, value_273)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_275 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                            _stmt_stack[-1].append(value_275)
                            raise _Return(value_275)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_276 = local_t2p_l10446_246deb47fa_1.get()
                value_277 = value_276 == "collapse"
                value_278 = value_277
                if not value_277:
                    value_279 = local_t2p_l10446_246deb47fa_1.get()
                    value_280 = value_279 == "setPosition"
                    value_278 = value_280
                value_281 = value_278
                if value_278:
                    value_282 = local_t2p_l10448_1352be459e_3.get()
                    _stmt_stack[-1].append(value_282)
                    if value_282 is None:
                        raise PortableFault(1, None)
                    value_283 = value_282.get()
                    _stmt_stack[-1].append(value_283)
                    value_284 = 0.0
                    if math.isnan(value_284):
                        value_284 = 0
                    elif math.isinf(value_284):
                        value_284 = ((1 << 64) - 1) if value_284 > 0 else 0
                    else:
                        value_284 = int(value_284)
                    value_285 = int(value_284) & ((1 << 64) - 1)
                    if value_285 < 0 or value_285 >= len(value_283.cells):
                        raise PortableFault(1, None)
                    value_286 = value_283.cells[value_285].get()
                    _stmt_stack[-1].append(value_286)
                    value_287 = _storage._read_tag_722c8d56560652(value_286, _roots.operands[-1])
                    value_288 = value_287 == 1
                    value_289 = value_288
                    if not value_288:
                        value_290 = local_t2p_l10448_1352be459e_3.get()
                        _stmt_stack[-1].append(value_290)
                        if value_290 is None:
                            raise PortableFault(1, None)
                        value_291 = value_290.get()
                        _stmt_stack[-1].append(value_291)
                        value_292 = 0.0
                        if math.isnan(value_292):
                            value_292 = 0
                        elif math.isinf(value_292):
                            value_292 = ((1 << 64) - 1) if value_292 > 0 else 0
                        else:
                            value_292 = int(value_292)
                        value_293 = int(value_292) & ((1 << 64) - 1)
                        if value_293 < 0 or value_293 >= len(value_291.cells):
                            raise PortableFault(1, None)
                        value_294 = value_291.cells[value_293].get()
                        _stmt_stack[-1].append(value_294)
                        value_295 = _storage._read_tag_722c8d56560652(value_294, _roots.operands[-1])
                        value_296 = value_295 == 0
                        value_289 = value_296
                    value_281 = value_289
                if value_281:
                    _stmt_stack.append([])
                    try:
                        value_297 = local_t2p_l10445_7ade5e4f0f_0.get()
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2(state, value_298)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_300 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_300)
                        raise _Return(value_300)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_301 = local_t2p_l10449_a454857ba6_7.get()
                _stmt_stack[-1].append(value_301)
                value_302 = _Cell(value_301)
                _stmt_stack[-1].append(value_302)
                value_303 = local_t2p_l10448_1352be459e_3.get()
                _stmt_stack[-1].append(value_303)
                if value_303 is None:
                    raise PortableFault(1, None)
                value_304 = value_303.get()
                _stmt_stack[-1].append(value_304)
                value_305 = 0.0
                if math.isnan(value_305):
                    value_305 = 0
                elif math.isinf(value_305):
                    value_305 = ((1 << 64) - 1) if value_305 > 0 else 0
                else:
                    value_305 = int(value_305)
                value_306 = int(value_305) & ((1 << 64) - 1)
                if value_306 < 0 or value_306 >= len(value_304.cells):
                    raise PortableFault(1, None)
                value_307 = value_304.cells[value_306].get()
                _stmt_stack[-1].append(value_307)
                value_308 = _storage._copy_722c8d56560652(value_307, False)
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell("Node")
                _stmt_stack[-1].append(value_310)
                value_311 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_302, value_309, value_310)
                local_t2p_l10460_9130827650_311 = value_311
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_313 = local_t2p_l10449_a454857ba6_7.get()
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell(value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = local_t2p_l10460_9130827650_311
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = local_t2p_l10448_1352be459e_3.get()
                _stmt_stack[-1].append(value_317)
                if value_317 is None:
                    raise PortableFault(1, None)
                value_318 = value_317.get()
                _stmt_stack[-1].append(value_318)
                value_319 = len(value_318.cells)
                value_320 = int(value_319) & ((1 << 64) - 1)
                value_321 = float(value_320)
                value_322 = value_321 < 2.0
                if value_322:
                    value_323 = 0.0
                else:
                    value_324 = local_t2p_l10448_1352be459e_3.get()
                    _stmt_stack[-1].append(value_324)
                    if value_324 is None:
                        raise PortableFault(1, None)
                    value_325 = value_324.get()
                    _stmt_stack[-1].append(value_325)
                    value_326 = 1.0
                    if math.isnan(value_326):
                        value_326 = 0
                    elif math.isinf(value_326):
                        value_326 = ((1 << 64) - 1) if value_326 > 0 else 0
                    else:
                        value_326 = int(value_326)
                    value_327 = int(value_326) & ((1 << 64) - 1)
                    if value_327 < 0 or value_327 >= len(value_325.cells):
                        raise PortableFault(1, None)
                    value_328 = value_325.cells[value_327].get()
                    _stmt_stack[-1].append(value_328)
                    value_329 = _storage._copy_722c8d56560652(value_328, False)
                    _stmt_stack[-1].append(value_329)
                    value_330 = _Cell(value_329)
                    _stmt_stack[-1].append(value_330)
                    value_331 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_330)
                    value_323 = value_331
                value_332 = _Cell(value_323)
                _stmt_stack[-1].append(value_332)
                value_333 = local_t2p_l10450_13c8517661_12
                value_334 = _Cell(value_333)
                _stmt_stack[-1].append(value_334)
                value_335 = fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531(state, value_314, value_316, value_332, value_334)
                _stmt_stack[-1].append(value_335)
                local_t2p_l10461_29db678c5d_335 = _roots.bind(_Cell(value_335))
            except (_Return, _Thrown) as _stmt_error:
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
                value_337 = local_t2p_l10446_246deb47fa_1.get()
                value_338 = value_337 == "setBaseAndExtent"
                if value_338:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_339 = local_t2p_l10449_a454857ba6_7.get()
                            _stmt_stack[-1].append(value_339)
                            value_340 = _Cell(value_339)
                            _stmt_stack[-1].append(value_340)
                            value_341 = local_t2p_l10449_a454857ba6_7.get()
                            _stmt_stack[-1].append(value_341)
                            value_342 = _Cell(value_341)
                            _stmt_stack[-1].append(value_342)
                            value_343 = local_t2p_l10448_1352be459e_3.get()
                            _stmt_stack[-1].append(value_343)
                            if value_343 is None:
                                raise PortableFault(1, None)
                            value_344 = value_343.get()
                            _stmt_stack[-1].append(value_344)
                            value_345 = 2.0
                            if math.isnan(value_345):
                                value_345 = 0
                            elif math.isinf(value_345):
                                value_345 = ((1 << 64) - 1) if value_345 > 0 else 0
                            else:
                                value_345 = int(value_345)
                            value_346 = int(value_345) & ((1 << 64) - 1)
                            if value_346 < 0 or value_346 >= len(value_344.cells):
                                raise PortableFault(1, None)
                            value_347 = value_344.cells[value_346].get()
                            _stmt_stack[-1].append(value_347)
                            value_348 = _storage._copy_722c8d56560652(value_347, False)
                            _stmt_stack[-1].append(value_348)
                            value_349 = _Cell(value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = _Cell("Node")
                            _stmt_stack[-1].append(value_350)
                            value_351 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_342, value_349, value_350)
                            value_352 = _Cell(value_351)
                            _stmt_stack[-1].append(value_352)
                            value_353 = local_t2p_l10448_1352be459e_3.get()
                            _stmt_stack[-1].append(value_353)
                            if value_353 is None:
                                raise PortableFault(1, None)
                            value_354 = value_353.get()
                            _stmt_stack[-1].append(value_354)
                            value_355 = 3.0
                            if math.isnan(value_355):
                                value_355 = 0
                            elif math.isinf(value_355):
                                value_355 = ((1 << 64) - 1) if value_355 > 0 else 0
                            else:
                                value_355 = int(value_355)
                            value_356 = int(value_355) & ((1 << 64) - 1)
                            if value_356 < 0 or value_356 >= len(value_354.cells):
                                raise PortableFault(1, None)
                            value_357 = value_354.cells[value_356].get()
                            _stmt_stack[-1].append(value_357)
                            value_358 = _storage._copy_722c8d56560652(value_357, False)
                            _stmt_stack[-1].append(value_358)
                            value_359 = _Cell(value_358)
                            _stmt_stack[-1].append(value_359)
                            value_360 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_359)
                            value_361 = _Cell(value_360)
                            _stmt_stack[-1].append(value_361)
                            value_362 = local_t2p_l10450_13c8517661_12
                            value_363 = _Cell(value_362)
                            _stmt_stack[-1].append(value_363)
                            value_364 = fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531(state, value_340, value_352, value_361, value_363)
                            _stmt_stack[-1].append(value_364)
                            local_t2p_l10462_3c7054bb9a_364 = value_364
                            _roots.scopes[-1].append(local_t2p_l10462_3c7054bb9a_364)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_366 = local_t2p_l10449_a454857ba6_7.get()
                            _stmt_stack[-1].append(value_366)
                            value_367 = _Cell(value_366)
                            _stmt_stack[-1].append(value_367)
                            value_368 = local_t2p_l10461_29db678c5d_335.get()
                            _stmt_stack[-1].append(value_368)
                            value_369 = _Cell(value_368)
                            _stmt_stack[-1].append(value_369)
                            value_370 = local_t2p_l10462_3c7054bb9a_364
                            value_371 = _Cell(value_370)
                            _stmt_stack[-1].append(value_371)
                            value_372 = fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, value_367, value_369, value_371)
                            value_373 = value_372 >= 0.0
                            if value_373:
                                _stmt_stack.append([])
                                try:
                                    value_374 = local_t2p_l10445_7ade5e4f0f_0.get()
                                    _stmt_stack[-1].append(value_374)
                                    value_375 = _Cell(value_374)
                                    _stmt_stack[-1].append(value_375)
                                    value_376 = local_t2p_l10461_29db678c5d_335.get()
                                    _stmt_stack[-1].append(value_376)
                                    value_377 = _Cell(value_376)
                                    _stmt_stack[-1].append(value_377)
                                    value_378 = local_t2p_l10462_3c7054bb9a_364
                                    value_379 = _Cell(value_378)
                                    _stmt_stack[-1].append(value_379)
                                    value_380 = _Cell(True)
                                    _stmt_stack[-1].append(value_380)
                                    value_381 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_375, value_377, value_379, value_380)
                                except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        value_382 = local_t2p_l10446_246deb47fa_1.get()
                        value_383 = value_382 == "selectAllChildren"
                        if value_383:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_384 = local_t2p_l10460_9130827650_311
                                            value_385 = local_t2p_l10449_a454857ba6_7.get()
                                            _stmt_stack[-1].append(value_385)
                                            value_386 = _Cell(value_385)
                                            _stmt_stack[-1].append(value_386)
                                            value_387 = local_t2p_l10460_9130827650_311
                                            value_388 = _Cell(value_387)
                                            _stmt_stack[-1].append(value_388)
                                            value_389 = fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59(state, value_386, value_388)
                                            value_390 = _roots.keep(Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_384, value_389))
                                            local_t2p_l10463_65522fabb4_390 = _roots.bind(_Cell(value_390))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_392 = _roots.keep(local_t2p_l10463_65522fabb4_390)
                                        value_393 = value_392
                                    local_t2p_l10464_6d1fe83d8b_393 = value_393
                                    _roots.scopes[-1].append(local_t2p_l10464_6d1fe83d8b_393)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_395 = local_t2p_l10445_7ade5e4f0f_0.get()
                                    _stmt_stack[-1].append(value_395)
                                    value_396 = _Cell(value_395)
                                    _stmt_stack[-1].append(value_396)
                                    value_397 = local_t2p_l10461_29db678c5d_335.get()
                                    _stmt_stack[-1].append(value_397)
                                    value_398 = _Cell(value_397)
                                    _stmt_stack[-1].append(value_398)
                                    value_399 = local_t2p_l10464_6d1fe83d8b_393
                                    value_400 = _Cell(value_399)
                                    _stmt_stack[-1].append(value_400)
                                    value_401 = _Cell(True)
                                    _stmt_stack[-1].append(value_401)
                                    value_402 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_396, value_398, value_400, value_401)
                                except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.statement_context:
                                value_403 = local_t2p_l10446_246deb47fa_1.get()
                                value_404 = value_403 == "extend"
                                if value_404:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_405 = local_t2p_l10445_7ade5e4f0f_0.get()
                                            _stmt_stack[-1].append(value_405)
                                            if value_405 is None:
                                                raise PortableFault(1, None)
                                            value_406 = value_405.get()
                                            _stmt_stack[-1].append(value_406)
                                            value_407 = (value_406._fields[4].get() if value_406._addressed & (1 << 4) else value_406._fields[4])
                                            _stmt_stack[-1].append(value_407)
                                            value_408 = _storage._read_tag_722c8d56560652(value_407, _roots.operands[-1])
                                            value_409 = value_408 != 7
                                            if value_409:
                                                def value_410():
                                                    nonlocal local_t2p_l10450_13c8517661_12, local_t2p_l10460_9130827650_311
                                                    with _roots.heap.statement_context:
                                                        value_411 = local_t2p_l10449_a454857ba6_7.get()
                                                        _stmt_stack[-1].append(value_411)
                                                        value_412 = _Cell(value_411)
                                                        _stmt_stack[-1].append(value_412)
                                                        value_413 = _Cell("InvalidStateError")
                                                        _stmt_stack[-1].append(value_413)
                                                        value_414 = local_t2p_l10450_13c8517661_12
                                                        value_415 = value_414 + "There is no selection."
                                                        value_416 = _Cell(value_415)
                                                        _stmt_stack[-1].append(value_416)
                                                        value_417 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_412, value_413, value_416)
                                                        _stmt_stack[-1].append(value_417)
                                                        raise _Thrown("_exception_722c8d56560652", value_417, True)
                                                value_410()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_418 = local_t2p_l10445_7ade5e4f0f_0.get()
                                            _stmt_stack[-1].append(value_418)
                                            value_419 = _Cell(value_418)
                                            _stmt_stack[-1].append(value_419)
                                            value_420 = local_t2p_l10445_7ade5e4f0f_0.get()
                                            _stmt_stack[-1].append(value_420)
                                            if value_420 is None:
                                                raise PortableFault(1, None)
                                            value_421 = value_420.get()
                                            _stmt_stack[-1].append(value_421)
                                            value_422 = (value_421._fields[4].get() if value_421._addressed & (1 << 4) else value_421._fields[4])
                                            _stmt_stack[-1].append(value_422)
                                            value_423 = _storage._copy_722c8d56560652(value_422, False)
                                            _stmt_stack[-1].append(value_423)
                                            value_424 = _Cell(value_423)
                                            _stmt_stack[-1].append(value_424)
                                            value_425 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_419, value_424)
                                            _stmt_stack[-1].append(value_425)
                                            local_t2p_l10465_4c76654747_425 = value_425
                                            _roots.scopes[-1].append(local_t2p_l10465_4c76654747_425)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_427 = local_t2p_l10445_7ade5e4f0f_0.get()
                                            _stmt_stack[-1].append(value_427)
                                            if value_427 is None:
                                                raise PortableFault(1, None)
                                            value_428 = value_427.get()
                                            _stmt_stack[-1].append(value_428)
                                            value_429 = (value_428._fields[5].get() if value_428._addressed & (1 << 5) else value_428._fields[5])
                                            value_430 = value_429 == "backward"
                                            if value_430:
                                                value_432 = local_t2p_l10465_4c76654747_425
                                                if value_432 is None:
                                                    raise PortableFault(1, None)
                                                value_433 = value_432.get()
                                                _stmt_stack[-1].append(value_433)
                                                value_434 = (value_433._fields[1].get() if value_433._addressed & (1 << 1) else value_433._fields[1])
                                                _stmt_stack[-1].append(value_434)
                                                value_431 = value_434
                                            else:
                                                value_435 = local_t2p_l10465_4c76654747_425
                                                if value_435 is None:
                                                    raise PortableFault(1, None)
                                                value_436 = value_435.get()
                                                _stmt_stack[-1].append(value_436)
                                                value_437 = (value_436._fields[0].get() if value_436._addressed & (1 << 0) else value_436._fields[0])
                                                _stmt_stack[-1].append(value_437)
                                                value_431 = value_437
                                            local_t2p_l10466_012b937c30_437 = _roots.bind(_Cell(value_431))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_439 = local_t2p_l10449_a454857ba6_7.get()
                                            _stmt_stack[-1].append(value_439)
                                            value_440 = _Cell(value_439)
                                            _stmt_stack[-1].append(value_440)
                                            value_441 = local_t2p_l10461_29db678c5d_335.get()
                                            _stmt_stack[-1].append(value_441)
                                            value_442 = _Cell(value_441)
                                            _stmt_stack[-1].append(value_442)
                                            value_443 = local_t2p_l10466_012b937c30_437.get()
                                            _stmt_stack[-1].append(value_443)
                                            value_444 = _Cell(value_443)
                                            _stmt_stack[-1].append(value_444)
                                            value_445 = fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, value_440, value_442, value_444)
                                            value_446 = value_445 >= 0.0
                                            if value_446:
                                                def value_447():
                                                    nonlocal local_t2p_l10450_13c8517661_12, local_t2p_l10460_9130827650_311
                                                    with _roots.heap.statement_context:
                                                        value_448 = local_t2p_l10445_7ade5e4f0f_0.get()
                                                        _stmt_stack[-1].append(value_448)
                                                        value_449 = _Cell(value_448)
                                                        _stmt_stack[-1].append(value_449)
                                                        value_450 = local_t2p_l10466_012b937c30_437.get()
                                                        _stmt_stack[-1].append(value_450)
                                                        value_451 = _Cell(value_450)
                                                        _stmt_stack[-1].append(value_451)
                                                        value_452 = local_t2p_l10461_29db678c5d_335.get()
                                                        _stmt_stack[-1].append(value_452)
                                                        value_453 = _Cell(value_452)
                                                        _stmt_stack[-1].append(value_453)
                                                        value_454 = _Cell(True)
                                                        _stmt_stack[-1].append(value_454)
                                                        value_455 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_449, value_451, value_453, value_454)
                                                value_447()
                                            else:
                                                pass
                                else:
                                    _stmt_stack.append([])
                                    try:
                                        value_456 = local_t2p_l10445_7ade5e4f0f_0.get()
                                        _stmt_stack[-1].append(value_456)
                                        value_457 = _Cell(value_456)
                                        _stmt_stack[-1].append(value_457)
                                        value_458 = local_t2p_l10461_29db678c5d_335.get()
                                        _stmt_stack[-1].append(value_458)
                                        value_459 = _Cell(value_458)
                                        _stmt_stack[-1].append(value_459)
                                        value_460 = local_t2p_l10461_29db678c5d_335.get()
                                        _stmt_stack[-1].append(value_460)
                                        value_461 = _Cell(value_460)
                                        _stmt_stack[-1].append(value_461)
                                        value_462 = _Cell(False)
                                        _stmt_stack[-1].append(value_462)
                                        value_463 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_457, value_459, value_461, value_462)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_464 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_464)
                raise _Return(value_464)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa = False
def fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa(state, local_t2p_l10467_ce98dfb9c9_0, local_t2p_l10468_b8e9e645be_1) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa"
    global _linked_fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa, unit_1b146fe98089, unit_51fda80c043a, unit_557cc4ea44b0, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa = True
    with state._heap.frame(state, (local_t2p_l10467_ce98dfb9c9_0, local_t2p_l10468_b8e9e645be_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("AbstractRange.prototype")
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Vector([], 0)
                        local_t2p_l10469_ddaa83f29b_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l10469_ddaa83f29b_8)
                    value_11 = value_10
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_6, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l10470_2c1c084b67_13 = value_13
                _roots.scopes[-1].append(local_t2p_l10470_2c1c084b67_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l10470_2c1c084b67_13
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("Range.prototype")
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = [_Cell(item) for item in ("getClientRects", "setStartAfter", "setStartBefore", "setEndAfter", "setEndBefore", "compareBoundaryPoints", "comparePoint", "cloneContents", "deleteContents", "extractContents", "insertNode", "intersectsNode", "createContextualFragment", "isPointInRange", "surroundContents", "expand",)]
                        value_20 = _Vector(value_19, 16)
                        local_t2p_l10471_46c0e9face_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l10471_46c0e9face_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_17, value_18, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l10472_8ca54a38a3_25 = value_25
                _roots.scopes[-1].append(local_t2p_l10472_8ca54a38a3_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l10470_2c1c084b67_13
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("StaticRange.prototype")
                _stmt_stack[-1].append(value_30)
                with _roots.heap.scope_context:
                    try:
                        value_31 = _Vector([], 0)
                        local_t2p_l10473_03a29ead58_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l10473_03a29ead58_31)
                    value_34 = value_33
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_29, value_30, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l10474_7167646df5_36 = value_36
                _roots.scopes[-1].append(local_t2p_l10474_7167646df5_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_38 = local_t2p_l10467_ce98dfb9c9_0.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l10472_8ca54a38a3_25
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l10474_7167646df5_36
                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _roots.keep(_WeakMap(state._heap))
                        value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_44)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_45 = _Vector([], 0)
                                        local_t2p_l10475_d9e6825088_45 = _roots.bind(_Cell(value_45))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_47 = _roots.keep(local_t2p_l10475_d9e6825088_45)
                                    value_48 = value_47
                                value_49 = _roots.keep(Type_t2p_rt_browser_editable_ts_HistoryCell_3_0eb0c8d965(value_48))
                                local_t2p_l10476_43c7a93d8f_49 = _roots.bind(_Cell(value_49))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_51 = _roots.keep(local_t2p_l10476_43c7a93d8f_49)
                            value_52 = value_51
                        value_53 = local_t2p_l10468_b8e9e645be_1.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _roots.keep(Type_t2p_rt_browser_editable_ts_SelectionStat_46bc2071fd(value_38, value_40, value_42, value_43, value_44, "none", False, value_52, False, value_53))
                        local_t2p_l10477_b631e29653_54 = _roots.bind(_Cell(value_54))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l10477_b631e29653_54)
                    value_57 = value_56
                local_t2p_l10478_91d64432a4_57 = value_57
                _roots.scopes[-1].append(local_t2p_l10478_91d64432a4_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_59 = local_t2p_l10478_91d64432a4_57
                        value_60 = _Cell(value_59)
                        value_61 = _Vector([value_60], 1)
                        local_t2p_l10479_d95913a9cc_61 = _roots.bind(_Cell(value_61))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l10479_d95913a9cc_61)
                    value_64 = value_63
                local_t2p_l10480_5cf1be6cb5_64 = value_64
                _roots.scopes[-1].append(local_t2p_l10480_5cf1be6cb5_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = state.global_t2p_rt_browser_editable_ts_realms_4272___a75663de0d.get()
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l10467_ce98dfb9c9_0.get()
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l10480_5cf1be6cb5_64
                if not isinstance(value_66, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_66.check(state._heap, value_67, 1, "t2p: invalid weak-table handle")
                value_66.set_entry(value_67, value_68)
            except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l10467_ce98dfb9c9_0.get()
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                local_t2p_l10481_aa2f3829f0_73 = value_73
                _roots.scopes[-1].append(local_t2p_l10481_aa2f3829f0_73)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = None
                try:
                    value_77 = local_t2p_l10467_ce98dfb9c9_0.get()
                    _stmt_stack[-1].append(value_77)
                    if value_77 is None:
                        raise PortableFault(1, None)
                    value_78 = value_77.get()
                    _stmt_stack[-1].append(value_78)
                    value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                    _stmt_stack[-1].append(value_79)
                    if value_79 is None:
                        raise PortableFault(1, None)
                    value_80 = value_79.get()
                    _stmt_stack[-1].append(value_80)
                    value_76 = value_80
                except PortableFault as value_81:
                    value_75 = value_81
                    value_76 = None
                value_82 = local_t2p_l10478_91d64432a4_57
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l10481_aa2f3829f0_73
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                def value_86(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_2ec11233b7(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_87 = capture0.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture1.get()
                        value_90 = value_89.clone() if value_89 is not None else None
                        value_91 = _Cell(value_90)
                        return value_86(value_88, value_91)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2ec11233b7, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2ec11233b7), (state, capture0, capture1,))
                value_92 = _roots.keep(value_86(value_83, value_85))
                if value_75 is not None:
                    raise value_75
                value_76._cell(0).value = value_92
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l10478_91d64432a4_57
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l10470_2c1c084b67_13
                value_96 = _storage._copy_722c8d56560652(value_95, False)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d(state, value_94, value_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_99 = _Cell("Selection")
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(0.0)
                _stmt_stack[-1].append(value_100)
                def value_101():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_101()
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890), (state, ))
                value_102 = _roots.keep(value_101())
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                def value_104():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_104()
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6), (state, ))
                value_105 = _roots.keep(value_104())
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("function Selection() { [native code] }")
                _stmt_stack[-1].append(value_107)
                value_108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_99, value_100, value_103, value_106, value_107)
                _stmt_stack[-1].append(value_108)
                local_t2p_l10482_6e48f23129_108 = value_108
                _roots.scopes[-1].append(local_t2p_l10482_6e48f23129_108)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_110 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell("Selection.prototype")
                _stmt_stack[-1].append(value_114)
                with _roots.heap.scope_context:
                    try:
                        value_115 = _Cell("containsNode")
                        value_116 = _Cell("deleteFromDocument")
                        value_117 = _Cell("modify")
                        value_118 = _Vector([value_115, value_116, value_117], 3)
                        local_t2p_l10483_9e4e1542a6_118 = _roots.bind(_Cell(value_118))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_120 = _roots.keep(local_t2p_l10483_9e4e1542a6_118)
                    value_121 = value_120
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_113, value_114, value_122)
                _stmt_stack[-1].append(value_123)
                local_t2p_l10484_8d732797d8_123 = value_123
                _roots.scopes[-1].append(local_t2p_l10484_8d732797d8_123)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_125 = local_t2p_l10484_8d732797d8_123
                value_126 = _storage._copy_722c8d56560652(value_125, False)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("Selection")
                _stmt_stack[-1].append(value_128)
                with _roots.heap.scope_context:
                    try:
                        value_129 = _Vector([], 0)
                        local_t2p_l10485_bab8e11206_129 = _roots.bind(_Cell(value_129))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_131 = _roots.keep(local_t2p_l10485_bab8e11206_129)
                    value_132 = value_131
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_127, value_128, value_133)
                _stmt_stack[-1].append(value_134)
                local_t2p_l10486_eabe0ebb8c_134 = value_134
                _roots.scopes[-1].append(local_t2p_l10486_eabe0ebb8c_134)
            except (_Return, _Thrown) as _stmt_error:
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
                value_136 = local_t2p_l10467_ce98dfb9c9_0.get()
                if value_136 is None:
                    raise PortableFault(1, None)
                value_137 = value_136.get()
                value_138 = (value_137._fields[6].get() if value_137._addressed & (1 << 6) else value_137._fields[6])
                value_139 = _storage._copy_722c8d56560652(value_138, False)
                local_t2p_l10487_fc46e847cd_139 = value_139
                _roots.scopes[-1].append(local_t2p_l10487_fc46e847cd_139)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_141 = local_t2p_l10486_eabe0ebb8c_134
                value_142 = _storage._read_tag_722c8d56560652(value_141, _roots.operands[-1])
                value_143 = value_142 != 7
                value_144 = value_143
                if not value_143:
                    value_145 = local_t2p_l10487_fc46e847cd_139
                    value_146 = _storage._read_tag_722c8d56560652(value_145, _roots.operands[-1])
                    value_147 = value_146 != 7
                    value_144 = value_147
                if value_144:
                    _stmt_stack.append([])
                    try:
                        value_148 = _Cell("t2p: selection requires its document window")
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_148)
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
                value_150 = local_t2p_l10467_ce98dfb9c9_0.get()
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell("Selection")
                _stmt_stack[-1].append(value_152)
                value_153 = local_t2p_l10484_8d732797d8_123
                value_154 = _storage._copy_722c8d56560652(value_153, False)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = local_t2p_l10482_6e48f23129_108
                value_157 = _storage._copy_722c8d56560652(value_156, False)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7(state, value_151, value_152, value_155, value_158)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_160 = local_t2p_l10486_eabe0ebb8c_134
                value_161 = _storage._copy_722c8d56560652(value_160, False)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_163 = _Cell("toStringTag")
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell("toPrimitive")
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = _roots.keep(_Vector([value_165, value_168], 2))
                        local_t2p_l10488_d1c9d47c07_169 = _roots.bind(_Cell(value_169))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_171 = _roots.keep(local_t2p_l10488_d1c9d47c07_169)
                    value_172 = value_171
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_162, value_173)
                _stmt_stack[-1].append(value_174)
            except (_Return, _Thrown) as _stmt_error:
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
                value_175 = None
                try:
                    value_177 = local_t2p_l10486_eabe0ebb8c_134
                    if value_177.tag != 7:
                        raise PortableFault(1, None)
                    value_178 = value_177._read(0)
                    if value_178 is None:
                        raise PortableFault(1, None)
                    value_179 = value_178.get()
                    value_176 = value_179
                except PortableFault as value_180:
                    value_175 = value_180
                    value_176 = None
                if value_175 is not None:
                    raise value_175
                value_176._cell(10).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_181 = [_Cell(item) for item in ("anchorNode", "anchorOffset", "focusNode", "focusOffset", "baseNode", "baseOffset", "extentNode", "extentOffset", "isCollapsed", "rangeCount", "type", "direction",)]
                        value_182 = _Vector(value_181, 12)
                        local_t2p_l10489_1bcce66379_182 = _roots.bind(_Cell(value_182))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_184 = _roots.keep(local_t2p_l10489_1bcce66379_182)
                    value_185 = value_184
                local_t2p_l10490_505c28f1fc_185 = value_185
                _roots.scopes[-1].append(local_t2p_l10490_505c28f1fc_185)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l10491_c978586f2e_186 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_188 = local_t2p_l10491_c978586f2e_186
                            value_189 = local_t2p_l10490_505c28f1fc_185
                            if value_189 is None:
                                raise PortableFault(1, None)
                            value_190 = value_189.get()
                            value_191 = len(value_190.cells)
                            value_192 = int(value_191) & ((1 << 64) - 1)
                            value_193 = float(value_192)
                            value_194 = value_188 < value_193
                            value_195 = value_194
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_195:
                            break
                        try:
                            try:
                                value_196 = local_t2p_l10490_505c28f1fc_185
                                if value_196 is None:
                                    raise PortableFault(1, None)
                                value_197 = value_196.get()
                                value_198 = local_t2p_l10491_c978586f2e_186
                                value_199 = value_198
                                if math.isnan(value_199):
                                    value_199 = 0
                                elif math.isinf(value_199):
                                    value_199 = ((1 << 64) - 1) if value_199 > 0 else 0
                                else:
                                    value_199 = int(value_199)
                                value_200 = int(value_199) & ((1 << 64) - 1)
                                if value_200 < 0 or value_200 >= len(value_197.cells):
                                    raise PortableFault(1, None)
                                value_201 = value_197.cells[value_200].get()
                                local_t2p_l10492_64768c1a97_201 = value_201
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_203 = local_t2p_l10484_8d732797d8_123
                                value_204 = _storage._copy_722c8d56560652(value_203, False)
                                _stmt_stack[-1].append(value_204)
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = local_t2p_l10492_64768c1a97_201
                                value_207 = _Cell(value_206)
                                _stmt_stack[-1].append(value_207)
                                value_208 = local_t2p_l10478_91d64432a4_57
                                value_209 = _Cell(value_208)
                                _stmt_stack[-1].append(value_209)
                                value_210 = local_t2p_l10486_eabe0ebb8c_134
                                value_211 = _storage._copy_722c8d56560652(value_210, False)
                                _stmt_stack[-1].append(value_211)
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = local_t2p_l10492_64768c1a97_201
                                value_214 = _Cell(value_213)
                                _stmt_stack[-1].append(value_214)
                                def value_215(capture0, capture1, capture2):
                                    def invoke(argument3):
                                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b(state, capture0, capture1, capture2, _Cell(argument3))
                                    def clone():
                                        value_216 = capture0.get()
                                        value_217 = _Cell(value_216)
                                        value_218 = capture1.get()
                                        value_219 = _storage._copy_722c8d56560652(value_218, True)
                                        value_220 = _Cell(value_219)
                                        value_221 = capture2.get()
                                        value_222 = _Cell(value_221)
                                        return value_215(value_217, value_220, value_222)
                                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b), (state, capture0, capture1, capture2,))
                                value_223 = _roots.keep(value_215(value_209, value_212, value_214))
                                value_224 = _Cell(value_223)
                                _stmt_stack[-1].append(value_224)
                                value_225 = fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e(state, value_205, value_207, value_224)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_226 = local_t2p_l10491_c978586f2e_186
                                value_227 = value_226 + 1.0
                                local_t2p_l10491_c978586f2e_186 = value_227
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
                    try:
                        value_228 = [_Cell(item) for item in ("getRangeAt", "removeRange", "addRange", "collapse", "setPosition", "extend", "selectAllChildren", "setBaseAndExtent", "collapseToStart", "collapseToEnd", "removeAllRanges", "empty", "getComposedRanges", "toString",)]
                        value_229 = _Vector(value_228, 14)
                        local_t2p_l10493_9ebc57710c_229 = _roots.bind(_Cell(value_229))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_231 = _roots.keep(local_t2p_l10493_9ebc57710c_229)
                    value_232 = value_231
                local_t2p_l10494_491b389134_232 = value_232
                _roots.scopes[-1].append(local_t2p_l10494_491b389134_232)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l10495_1eefd01ca3_233 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_235 = local_t2p_l10495_1eefd01ca3_233
                            value_236 = local_t2p_l10494_491b389134_232
                            if value_236 is None:
                                raise PortableFault(1, None)
                            value_237 = value_236.get()
                            value_238 = len(value_237.cells)
                            value_239 = int(value_238) & ((1 << 64) - 1)
                            value_240 = float(value_239)
                            value_241 = value_235 < value_240
                            value_242 = value_241
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_242:
                            break
                        try:
                            try:
                                value_243 = local_t2p_l10494_491b389134_232
                                if value_243 is None:
                                    raise PortableFault(1, None)
                                value_244 = value_243.get()
                                value_245 = local_t2p_l10495_1eefd01ca3_233
                                value_246 = value_245
                                if math.isnan(value_246):
                                    value_246 = 0
                                elif math.isinf(value_246):
                                    value_246 = ((1 << 64) - 1) if value_246 > 0 else 0
                                else:
                                    value_246 = int(value_246)
                                value_247 = int(value_246) & ((1 << 64) - 1)
                                if value_247 < 0 or value_247 >= len(value_244.cells):
                                    raise PortableFault(1, None)
                                value_248 = value_244.cells[value_247].get()
                                local_t2p_l10496_975e277d51_248 = value_248
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_250 = local_t2p_l10495_1eefd01ca3_233
                                value_251 = value_250 < 7.0
                                if value_251:
                                    value_252 = 1.0
                                else:
                                    value_253 = local_t2p_l10495_1eefd01ca3_233
                                    value_254 = value_253 == 7.0
                                    if value_254:
                                        value_255 = 4.0
                                    else:
                                        value_255 = 0.0
                                    value_252 = value_255
                                local_t2p_l10497_1d3834886a_255 = value_252
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_257 = local_t2p_l10484_8d732797d8_123
                                value_258 = _storage._copy_722c8d56560652(value_257, False)
                                _stmt_stack[-1].append(value_258)
                                value_259 = _Cell(value_258)
                                _stmt_stack[-1].append(value_259)
                                value_260 = local_t2p_l10496_975e277d51_248
                                value_261 = _Cell(value_260)
                                _stmt_stack[-1].append(value_261)
                                value_262 = local_t2p_l10497_1d3834886a_255
                                value_263 = _Cell(value_262)
                                _stmt_stack[-1].append(value_263)
                                value_264 = local_t2p_l10478_91d64432a4_57
                                value_265 = _Cell(value_264)
                                _stmt_stack[-1].append(value_265)
                                value_266 = local_t2p_l10486_eabe0ebb8c_134
                                value_267 = _storage._copy_722c8d56560652(value_266, False)
                                _stmt_stack[-1].append(value_267)
                                value_268 = _Cell(value_267)
                                _stmt_stack[-1].append(value_268)
                                value_269 = local_t2p_l10496_975e277d51_248
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = local_t2p_l10497_1d3834886a_255
                                value_272 = _Cell(value_271)
                                _stmt_stack[-1].append(value_272)
                                def value_273(capture0, capture1, capture2, capture3):
                                    def invoke(argument4, argument5):
                                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                    def clone():
                                        value_274 = capture0.get()
                                        value_275 = _Cell(value_274)
                                        value_276 = capture1.get()
                                        value_277 = _storage._copy_722c8d56560652(value_276, True)
                                        value_278 = _Cell(value_277)
                                        value_279 = capture2.get()
                                        value_280 = _Cell(value_279)
                                        value_281 = capture3.get()
                                        value_282 = _Cell(value_281)
                                        return value_273(value_275, value_278, value_280, value_282)
                                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959), (state, capture0, capture1, capture2, capture3,))
                                value_283 = _roots.keep(value_273(value_265, value_268, value_270, value_272))
                                value_284 = _Cell(value_283)
                                _stmt_stack[-1].append(value_284)
                                value_285 = fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9(state, value_259, value_261, value_263, value_284)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_286 = local_t2p_l10495_1eefd01ca3_233
                                value_287 = value_286 + 1.0
                                local_t2p_l10495_1eefd01ca3_233 = value_287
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
                value_288 = _Cell("getSelection")
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell(0.0)
                _stmt_stack[-1].append(value_289)
                value_290 = _Cell("function getSelection() { [native code] }")
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell(False)
                _stmt_stack[-1].append(value_291)
                value_292 = _Cell(True)
                _stmt_stack[-1].append(value_292)
                value_293 = local_t2p_l10486_eabe0ebb8c_134
                value_294 = _storage._copy_722c8d56560652(value_293, False)
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = local_t2p_l10487_fc46e847cd_139
                value_297 = _storage._copy_722c8d56560652(value_296, False)
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                def value_299(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_300 = capture0.get()
                        value_301 = _storage._copy_722c8d56560652(value_300, True)
                        value_302 = _Cell(value_301)
                        value_303 = capture1.get()
                        value_304 = _storage._copy_722c8d56560652(value_303, True)
                        value_305 = _Cell(value_304)
                        return value_299(value_302, value_305)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673), (state, capture0, capture1,))
                value_306 = _roots.keep(value_299(value_295, value_298))
                value_307 = _Cell(value_306)
                _stmt_stack[-1].append(value_307)
                value_308 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_288, value_289, value_290, value_291, value_292, value_307)
                _stmt_stack[-1].append(value_308)
                local_t2p_l10498_1bb11c5cd9_308 = _roots.bind(_Cell(value_308))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_310 = local_t2p_l10467_ce98dfb9c9_0.get()
                _stmt_stack[-1].append(value_310)
                value_311 = _Cell(value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell("Document")
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(True)
                _stmt_stack[-1].append(value_313)
                value_314 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_311, value_312, value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_316)
                value_317 = _Cell("getSelection")
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell("value")
                _stmt_stack[-1].append(value_318)
                value_319 = local_t2p_l10467_ce98dfb9c9_0.get()
                _stmt_stack[-1].append(value_319)
                value_320 = _Cell(value_319)
                _stmt_stack[-1].append(value_320)
                value_321 = local_t2p_l10486_eabe0ebb8c_134
                value_322 = _storage._copy_722c8d56560652(value_321, False)
                _stmt_stack[-1].append(value_322)
                value_323 = _Cell(value_322)
                _stmt_stack[-1].append(value_323)
                def value_324(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_325 = capture0.get()
                        value_326 = _Cell(value_325)
                        value_327 = capture1.get()
                        value_328 = _storage._copy_722c8d56560652(value_327, True)
                        value_329 = _Cell(value_328)
                        return value_324(value_326, value_329)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a), (state, capture0, capture1,))
                value_330 = _roots.keep(value_324(value_320, value_323))
                value_331 = _Cell(value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_315, value_316, value_317, value_318, value_331)
                _stmt_stack[-1].append(value_332)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l10499_21820eee0b_332 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_334 = local_t2p_l10499_21820eee0b_332
                            value_335 = local_t2p_l10487_fc46e847cd_139
                            if value_335.tag != 7:
                                raise PortableFault(1, None)
                            value_336 = value_335._read(0)
                            if value_336 is None:
                                raise PortableFault(1, None)
                            value_337 = value_336.get()
                            value_338 = (value_337._fields[3].get() if value_337._addressed & (1 << 3) else value_337._fields[3])
                            if value_338 is None:
                                raise PortableFault(1, None)
                            value_339 = value_338.get()
                            value_340 = len(value_339.cells)
                            value_341 = int(value_340) & ((1 << 64) - 1)
                            value_342 = float(value_341)
                            value_343 = value_334 < value_342
                            value_344 = value_343
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_344:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_345 = local_t2p_l10487_fc46e847cd_139
                                    if value_345.tag != 7:
                                        raise PortableFault(1, None)
                                    value_346 = value_345._read(0)
                                    if value_346 is None:
                                        raise PortableFault(1, None)
                                    value_347 = value_346.get()
                                    value_348 = (value_347._fields[3].get() if value_347._addressed & (1 << 3) else value_347._fields[3])
                                    if value_348 is None:
                                        raise PortableFault(1, None)
                                    value_349 = value_348.get()
                                    value_350 = local_t2p_l10499_21820eee0b_332
                                    value_351 = value_350
                                    if math.isnan(value_351):
                                        value_351 = 0
                                    elif math.isinf(value_351):
                                        value_351 = ((1 << 64) - 1) if value_351 > 0 else 0
                                    else:
                                        value_351 = int(value_351)
                                    value_352 = int(value_351) & ((1 << 64) - 1)
                                    if value_352 < 0 or value_352 >= len(value_349.cells):
                                        raise PortableFault(1, None)
                                    value_353 = value_349.cells[value_352].get()
                                    local_t2p_l10500_499e301e2c_353 = _roots.bind(_Cell(value_353))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_355 = local_t2p_l10500_499e301e2c_353.get()
                                    _stmt_stack[-1].append(value_355)
                                    if value_355 is None:
                                        raise PortableFault(1, None)
                                    value_356 = value_355.get()
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = (value_356._fields[0].get() if value_356._addressed & (1 << 0) else value_356._fields[0])
                                    _stmt_stack[-1].append(value_357)
                                    value_358 = _storage._read_tag_722c8d56560652(value_357, _roots.operands[-1])
                                    value_359 = value_358 == 4
                                    value_360 = value_359
                                    if value_359:
                                        value_361 = local_t2p_l10500_499e301e2c_353.get()
                                        _stmt_stack[-1].append(value_361)
                                        if value_361 is None:
                                            raise PortableFault(1, None)
                                        value_362 = value_361.get()
                                        _stmt_stack[-1].append(value_362)
                                        value_363 = (value_362._fields[0].get() if value_362._addressed & (1 << 0) else value_362._fields[0])
                                        _stmt_stack[-1].append(value_363)
                                        if value_363.tag != 4:
                                            raise PortableFault(1, None)
                                        value_364 = value_363._read(0)
                                        value_365 = value_364 == "getSelection"
                                        value_360 = value_365
                                    if value_360:
                                        def value_366():
                                            nonlocal local_t2p_l10499_21820eee0b_332
                                            try:
                                                value_367 = None
                                                try:
                                                    value_369 = local_t2p_l10500_499e301e2c_353.get()
                                                    if value_369 is None:
                                                        raise PortableFault(1, None)
                                                    value_370 = value_369.get()
                                                    value_368 = value_370
                                                except PortableFault as value_371:
                                                    value_367 = value_371
                                                    value_368 = None
                                                value_372 = local_t2p_l10498_1bb11c5cd9_308.get()
                                                value_373 = _storage._copy_722c8d56560652(value_372, False)
                                                if value_367 is not None:
                                                    raise value_367
                                                value_368._cell(1).value = _storage._store_722c8d56560652(value_368._cell(1).value, value_373)
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_374 = None
                                                try:
                                                    value_376 = local_t2p_l10500_499e301e2c_353.get()
                                                    if value_376 is None:
                                                        raise PortableFault(1, None)
                                                    value_377 = value_376.get()
                                                    value_375 = value_377
                                                except PortableFault as value_378:
                                                    value_374 = value_378
                                                    value_375 = None
                                                if value_374 is not None:
                                                    raise value_374
                                                value_375._cell(8).value = ""
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_366()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_379 = local_t2p_l10499_21820eee0b_332
                                value_380 = value_379 + 1.0
                                local_t2p_l10499_21820eee0b_332 = value_380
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

def fn_t2p_rt_browser_editable_ts_jsBrowserTake_d682e2d5a5(state, local_t2p_l10501_893436b0d5_0) -> bool:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserTake_d682e2d5a5"
    with state._heap.frame(state, (local_t2p_l10501_893436b0d5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l10501_893436b0d5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l10502_60ddea0da2_4 = value_4
                _roots.scopes[-1].append(local_t2p_l10502_60ddea0da2_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l10502_60ddea0da2_4
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                value_9 = not (value_8)
                if value_9:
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
                value_10 = None
                try:
                    value_12 = local_t2p_l10502_60ddea0da2_4
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                if value_10 is not None:
                    raise value_10
                value_11._cell(6).value = False
            finally:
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

def fn_t2p_rt_browser_editable_ts_jsBrowserStat_b382cbd6eb(state, local_t2p_l10503_881b1439aa_0):
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserStat_b382cbd6eb"
    with state._heap.frame(state, (local_t2p_l10503_881b1439aa_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l10503_881b1439aa_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l10504_a39a074ce6_4 = value_4
                _roots.scopes[-1].append(local_t2p_l10504_a39a074ce6_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_6 = _Vector([], 0)
                        local_t2p_l10505_4bcc94725e_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l10505_4bcc94725e_6)
                    value_9 = value_8
                local_t2p_l10506_f7779a7027_9 = value_9
                _roots.scopes[-1].append(local_t2p_l10506_f7779a7027_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l10504_a39a074ce6_4
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[4].get() if value_12._addressed & (1 << 4) else value_12._fields[4])
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 == 7
                if value_15:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l10504_a39a074ce6_4
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l10504_a39a074ce6_4
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
                            _stmt_stack[-1].append(value_20)
                            value_21 = _storage._copy_722c8d56560652(value_20, False)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_17, value_22)
                            _stmt_stack[-1].append(value_23)
                            local_t2p_l10507_343330d947_23 = value_23
                            _roots.scopes[-1].append(local_t2p_l10507_343330d947_23)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_25 = local_t2p_l10506_f7779a7027_9
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l10504_a39a074ce6_4
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l10507_343330d947_23
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l10507_343330d947_23
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(True)
                            _stmt_stack[-1].append(value_37)
                            value_38 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_28, value_32, value_36, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = value_26.capacity
                            try:
                                value_26.cells.append(_Cell(value_38))
                                value_40 = len(value_26.cells)
                                value_26.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                                if value_26.capacity != value_39:
                                    value_26.owner = object()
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
            try:
                value_41 = local_t2p_l10506_f7779a7027_9
                _roots.operands[0].append(value_41)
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

_linked_fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314 = False
def fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314(state, local_t2p_l10508_7b2f8e0899_0, local_t2p_l10509_5751fe3ba9_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314"
    global _linked_fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314 = True
    with state._heap.frame(state, (local_t2p_l10508_7b2f8e0899_0, local_t2p_l10509_5751fe3ba9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10508_7b2f8e0899_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l10510_3d3d5375e8_5 = value_5
                _roots.scopes[-1].append(local_t2p_l10510_3d3d5375e8_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l10510_3d3d5375e8_5
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10509_5751fe3ba9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l10511_6e8f6d69c0_12 = value_12
                _roots.scopes[-1].append(local_t2p_l10511_6e8f6d69c0_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l10511_6e8f6d69c0_12
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                value_17 = not (value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("Expected a 'StaticRange'.")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_18)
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
                value_20 = local_t2p_l10510_3d3d5375e8_5
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10511_6e8f6d69c0_12
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l10511_6e8f6d69c0_12
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_21, value_25, value_29, value_30)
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

def fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, local_t2p_l10512_27783d2fc9_0, local_t2p_l10513_a61038d67f_1) -> bool:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e"
    with state._heap.frame(state, (local_t2p_l10512_27783d2fc9_0, local_t2p_l10513_a61038d67f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10513_a61038d67f_1.get()
                value_4 = value_3 < 0.0
                if value_4:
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
                value_5 = local_t2p_l10512_27783d2fc9_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10513_a61038d67f_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7(state, value_6, value_8)
                local_t2p_l10514_bdf0a7134b_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l10514_bdf0a7134b_9
                value_12 = value_11 == "true"
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l10514_bdf0a7134b_9
                    value_15 = value_14 == "plaintext-only"
                    value_13 = value_15
                return value_13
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

_linked_fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea = False
def fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea(state, local_t2p_l10515_54768d24f9_0, local_t2p_l10516_c68a9419cc_1, local_t2p_l10517_1917855931_2) -> bool:
    "Generated function: fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea"
    global _linked_fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea = True
    with state._heap.frame(state, (local_t2p_l10515_54768d24f9_0, local_t2p_l10516_c68a9419cc_1, local_t2p_l10517_1917855931_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l10517_1917855931_2.get()
                local_t2p_l10518_9073acafd8_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_6 = local_t2p_l10518_9073acafd8_4
                        value_7 = value_6 >= 0.0
                        value_8 = value_7
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_8:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l10518_9073acafd8_4
                                value_10 = local_t2p_l10516_c68a9419cc_1.get()
                                value_11 = value_9 == value_10
                                if value_11:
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
                                value_12 = local_t2p_l10515_54768d24f9_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l10518_9073acafd8_4
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_15, value_17)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l10519_986687b7f1_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l10519_986687b7f1_18)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l10519_986687b7f1_18
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = (value_21._fields[2].get() if value_21._addressed & (1 << 2) else value_21._fields[2])
                                value_23 = value_22 != ""
                                value_24 = value_23
                                if value_23:
                                    value_25 = local_t2p_l10515_54768d24f9_0.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l10518_9073acafd8_4
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7(state, value_26, value_28)
                                    value_30 = value_29 == "false"
                                    value_24 = value_30
                                if value_24:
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
                                value_31 = local_t2p_l10519_986687b7f1_18
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                value_33 = (value_32._fields[5].get() if value_32._addressed & (1 << 5) else value_32._fields[5])
                                local_t2p_l10518_9073acafd8_4 = value_33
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

_linked_fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8 = False
def fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8(state, local_t2p_l10520_57cd343f28_0, local_t2p_l10521_b3523e8616_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8"
    global _linked_fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8 = True
    with state._heap.frame(state, (local_t2p_l10520_57cd343f28_0, local_t2p_l10521_b3523e8616_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l10522_5cb40ab0b5_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l10522_5cb40ab0b5_3)
                    value_6 = value_5
                local_t2p_l10523_12aba5306d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l10523_12aba5306d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10520_57cd343f28_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10521_b3523e8616_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, value_9, value_11)
                value_13 = not (value_12)
                if value_13:
                    try:
                        value_14 = local_t2p_l10523_12aba5306d_6
                        _roots.operands[0].append(value_14)
                        return value_14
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
                value_15 = local_t2p_l10520_57cd343f28_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l10524_28004aab48_17 = value_17
                _roots.scopes[-1].append(local_t2p_l10524_28004aab48_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10524_28004aab48_17
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._read_tag_722c8d56560652(value_21, _roots.operands[-1])
                value_23 = value_22 != 7
                if value_23:
                    try:
                        value_24 = local_t2p_l10523_12aba5306d_6
                        _roots.operands[0].append(value_24)
                        return value_24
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
                value_25 = local_t2p_l10524_28004aab48_17
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l10524_28004aab48_17
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[4].get() if value_28._addressed & (1 << 4) else value_28._fields[4])
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_26, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l10525_cfdbe714b1_32 = value_32
                _roots.scopes[-1].append(local_t2p_l10525_cfdbe714b1_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l10525_cfdbe714b1_32
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l10525_cfdbe714b1_32
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _stmt_stack[-1].append(value_39)
                value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_37, value_41)
                value_43 = not (value_42)
                value_44 = value_43
                if not value_43:
                    value_45 = local_t2p_l10520_57cd343f28_0.get()
                    _stmt_stack[-1].append(value_45)
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = local_t2p_l10521_b3523e8616_1.get()
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l10525_cfdbe714b1_32
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49.get()
                    _stmt_stack[-1].append(value_50)
                    value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                    _stmt_stack[-1].append(value_51)
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    _stmt_stack[-1].append(value_52)
                    value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea(state, value_46, value_48, value_54)
                    value_56 = not (value_55)
                    value_44 = value_56
                if value_44:
                    try:
                        value_57 = local_t2p_l10523_12aba5306d_6
                        _roots.operands[0].append(value_57)
                        return value_57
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
                value_58 = local_t2p_l10520_57cd343f28_0.get()
                _stmt_stack[-1].append(value_58)
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _stmt_stack[-1].append(value_59)
                value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l10525_cfdbe714b1_32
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
                value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_61, value_67)
                _stmt_stack[-1].append(value_68)
                local_t2p_l10526_18483e2695_68 = value_68
                _roots.scopes[-1].append(local_t2p_l10526_18483e2695_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l10526_18483e2695_68
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                _stmt_stack[-1].append(value_71)
                value_72 = (value_71._fields[1].get() if value_71._addressed & (1 << 1) else value_71._fields[1])
                value_73 = value_72 != "#text"
                value_74 = value_73
                if value_73:
                    value_75 = local_t2p_l10526_18483e2695_68
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    _stmt_stack[-1].append(value_76)
                    value_77 = (value_76._fields[2].get() if value_76._addressed & (1 << 2) else value_76._fields[2])
                    value_78 = value_77 == ""
                    value_74 = value_78
                if value_74:
                    try:
                        value_79 = local_t2p_l10523_12aba5306d_6
                        _roots.operands[0].append(value_79)
                        return value_79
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
                value_80 = local_t2p_l10525_cfdbe714b1_32
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                _stmt_stack[-1].append(value_82)
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                _stmt_stack[-1].append(value_83)
                value_84 = (value_83._fields[1].get() if value_83._addressed & (1 << 1) else value_83._fields[1])
                value_85 = value_84 < 0.0
                value_86 = value_85
                if not value_85:
                    value_87 = local_t2p_l10525_cfdbe714b1_32
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87.get()
                    _stmt_stack[-1].append(value_88)
                    value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
                    _stmt_stack[-1].append(value_89)
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89.get()
                    _stmt_stack[-1].append(value_90)
                    value_91 = (value_90._fields[1].get() if value_90._addressed & (1 << 1) else value_90._fields[1])
                    value_92 = local_t2p_l10520_57cd343f28_0.get()
                    _stmt_stack[-1].append(value_92)
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = local_t2p_l10526_18483e2695_68
                    if value_94 is None:
                        raise PortableFault(1, None)
                    value_95 = value_94.get()
                    _stmt_stack[-1].append(value_95)
                    value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59(state, value_93, value_97)
                    value_99 = value_91 > value_98
                    value_86 = value_99
                if value_86:
                    try:
                        value_100 = local_t2p_l10523_12aba5306d_6
                        _roots.operands[0].append(value_100)
                        return value_100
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
                value_101 = local_t2p_l10523_12aba5306d_6
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101.get()
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l10526_18483e2695_68
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103.get()
                _stmt_stack[-1].append(value_104)
                value_105 = (value_104._fields[0].get() if value_104._addressed & (1 << 0) else value_104._fields[0])
                value_106 = value_102.capacity
                try:
                    value_102.cells.append(_Cell(value_105))
                    value_107 = len(value_102.cells)
                    value_102.capacity = value_106 if value_107 <= value_106 else max(value_107, max(1, value_106 * 2))
                    if value_102.capacity != value_106:
                        value_102.owner = object()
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
                value_108 = local_t2p_l10523_12aba5306d_6
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108.get()
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l10525_cfdbe714b1_32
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
                value_115 = value_109.capacity
                try:
                    value_109.cells.append(_Cell(value_114))
                    value_116 = len(value_109.cells)
                    value_109.capacity = value_115 if value_116 <= value_115 else max(value_116, max(1, value_115 * 2))
                    if value_109.capacity != value_115:
                        value_109.owner = object()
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
                value_117 = local_t2p_l10523_12aba5306d_6
                _roots.operands[0].append(value_117)
                return value_117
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

def fn_t2p_rt_browser_editable_ts_jsBrowserEnsu_cc9314c58d(state, local_t2p_l10527_8675f18804_0, local_t2p_l10528_b23c3bc63f_1) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserEnsu_cc9314c58d"
    with state._heap.frame(state, (local_t2p_l10527_8675f18804_0, local_t2p_l10528_b23c3bc63f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10527_8675f18804_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l10528_b23c3bc63f_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, value_4, value_6)
                value_8 = not (value_7)
                if value_8:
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
                value_9 = local_t2p_l10527_8675f18804_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l10529_812567f7c5_11 = value_11
                _roots.scopes[-1].append(local_t2p_l10529_812567f7c5_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l10529_812567f7c5_11
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[4].get() if value_14._addressed & (1 << 4) else value_14._fields[4])
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                value_17 = value_16 == 7
                if value_17:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l10529_812567f7c5_11
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l10529_812567f7c5_11
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = (value_21._fields[4].get() if value_21._addressed & (1 << 4) else value_21._fields[4])
                            _stmt_stack[-1].append(value_22)
                            value_23 = _storage._copy_722c8d56560652(value_22, False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_19, value_24)
                            _stmt_stack[-1].append(value_25)
                            local_t2p_l10530_ce8b7464ae_25 = value_25
                            _roots.scopes[-1].append(local_t2p_l10530_ce8b7464ae_25)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_27 = local_t2p_l10527_8675f18804_0.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l10528_b23c3bc63f_1.get()
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l10530_ce8b7464ae_25
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                            _stmt_stack[-1].append(value_33)
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea(state, value_28, value_30, value_36)
                            value_38 = value_37
                            if value_37:
                                value_39 = local_t2p_l10527_8675f18804_0.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l10528_b23c3bc63f_1.get()
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l10530_ce8b7464ae_25
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                                _stmt_stack[-1].append(value_45)
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea(state, value_40, value_42, value_48)
                                value_38 = value_49
                            if value_38:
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
                        value_50 = local_t2p_l10528_b23c3bc63f_1.get()
                        value_51 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_50, 0.0)
                        local_t2p_l10531_cf2152e685_51 = _roots.bind(_Cell(value_51))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l10531_cf2152e685_51)
                    value_54 = value_53
                local_t2p_l10532_0feb68b0b5_54 = value_54
                _roots.scopes[-1].append(local_t2p_l10532_0feb68b0b5_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l10529_812567f7c5_11
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l10532_0feb68b0b5_54
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l10532_0feb68b0b5_54
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(False)
                _stmt_stack[-1].append(value_62)
                value_63 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_57, value_59, value_61, value_62)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c = False
def fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c(state, local_t2p_l10533_ccf4e36d76_0, local_t2p_l10534_63379f1444_1, local_t2p_l10535_b67ffffe53_2, local_t2p_l10536_25829fea96_3) -> bool:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c"
    global _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c, unit_557cc4ea44b0, unit_978244ecfe9e, unit_aae94d9c4648, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c = True
    with state._heap.frame(state, (local_t2p_l10533_ccf4e36d76_0, local_t2p_l10534_63379f1444_1, local_t2p_l10535_b67ffffe53_2, local_t2p_l10536_25829fea96_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10533_ccf4e36d76_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l10537_bfd0bb5d55_7 = value_7
                _roots.scopes[-1].append(local_t2p_l10537_bfd0bb5d55_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l10533_ccf4e36d76_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10534_63379f1444_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, value_10, value_12)
                value_14 = not (value_13)
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l10537_bfd0bb5d55_7
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[4].get() if value_17._addressed & (1 << 4) else value_17._fields[4])
                    _stmt_stack[-1].append(value_18)
                    value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                    value_20 = value_19 != 7
                    value_15 = value_20
                if value_15:
                    _stmt_stack.append([])
                    try:
                        raise _Return(False)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l10537_bfd0bb5d55_7
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l10537_bfd0bb5d55_7
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l10538_633bee3e93_28 = value_28
                _roots.scopes[-1].append(local_t2p_l10538_633bee3e93_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l10538_633bee3e93_28
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                local_t2p_l10539_27f4ec419a_32 = value_32
                _roots.scopes[-1].append(local_t2p_l10539_27f4ec419a_32)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_34 = local_t2p_l10538_633bee3e93_28
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                local_t2p_l10540_debc100ab3_36 = value_36
                _roots.scopes[-1].append(local_t2p_l10540_debc100ab3_36)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l10533_ccf4e36d76_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l10534_63379f1444_1.get()
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l10539_27f4ec419a_32
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea(state, value_39, value_41, value_45)
                value_47 = not (value_46)
                value_48 = value_47
                if not value_47:
                    value_49 = local_t2p_l10533_ccf4e36d76_0.get()
                    _stmt_stack[-1].append(value_49)
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l10534_63379f1444_1.get()
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = local_t2p_l10540_debc100ab3_36
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53.get()
                    _stmt_stack[-1].append(value_54)
                    value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea(state, value_50, value_52, value_56)
                    value_58 = not (value_57)
                    value_48 = value_58
                if value_48:
                    _stmt_stack.append([])
                    try:
                        raise _Return(False)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l10539_27f4ec419a_32
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                _stmt_stack[-1].append(value_60)
                value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                value_62 = local_t2p_l10540_debc100ab3_36
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                value_65 = value_61 != value_64
                if value_65:
                    _stmt_stack.append([])
                    try:
                        value_66 = _Cell("t2p: editing across text containers requires range deletion")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_66)
                        _stmt_stack[-1].append(value_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        raise _Return(False)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_68 = local_t2p_l10533_ccf4e36d76_0.get()
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l10539_27f4ec419a_32
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_71, value_75)
                _stmt_stack[-1].append(value_76)
                local_t2p_l10541_1d4782743c_76 = value_76
                _roots.scopes[-1].append(local_t2p_l10541_1d4782743c_76)
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l10541_1d4782743c_76
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                local_t2p_l10542_4f9fbdf6bc_80 = value_80
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_82 = local_t2p_l10539_27f4ec419a_32
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                value_84 = (value_83._fields[1].get() if value_83._addressed & (1 << 1) else value_83._fields[1])
                local_t2p_l10543_199b3e4f10_84 = value_84
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_86 = local_t2p_l10535_b67ffffe53_2.get()
                value_87 = value_86 != "insertText"
                value_88 = value_87
                if value_87:
                    value_89 = local_t2p_l10535_b67ffffe53_2.get()
                    value_90 = value_89 != "deleteContentBackward"
                    value_88 = value_90
                if value_88:
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l10535_b67ffffe53_2.get()
                        value_92 = "t2p: unhandled default editing operation " + value_91
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_93)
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
                    _stmt_stack.append([])
                    try:
                        raise _Return(False)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_95 = local_t2p_l10541_1d4782743c_76
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95.get()
                _stmt_stack[-1].append(value_96)
                value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                value_98 = value_97 == "#text"
                if value_98:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_99 = local_t2p_l10541_1d4782743c_76
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    value_101 = (value_100._fields[4].get() if value_100._addressed & (1 << 4) else value_100._fields[4])
                                    value_102 = value_101.encode('utf-16-le')
                                    def value_103(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_104 = value_103(value_102)
                                    local_t2p_l10544_16717df9ac_104 = _roots.bind(_Cell(value_104))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_106 = _roots.keep(local_t2p_l10544_16717df9ac_104)
                                value_107 = value_106
                            local_t2p_l10545_361f97eaa4_107 = value_107
                            _roots.scopes[-1].append(local_t2p_l10545_361f97eaa4_107)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_109 = local_t2p_l10535_b67ffffe53_2.get()
                            value_110 = value_109 == "deleteContentBackward"
                            value_111 = value_110
                            if value_110:
                                value_112 = local_t2p_l10543_199b3e4f10_84
                                value_113 = local_t2p_l10540_debc100ab3_36
                                if value_113 is None:
                                    raise PortableFault(1, None)
                                value_114 = value_113.get()
                                _stmt_stack[-1].append(value_114)
                                value_115 = (value_114._fields[1].get() if value_114._addressed & (1 << 1) else value_114._fields[1])
                                value_116 = value_112 == value_115
                                value_111 = value_116
                            if value_111:
                                _stmt_stack.append([])
                                try:
                                    value_117 = local_t2p_l10543_199b3e4f10_84
                                    value_118 = value_117 == 0.0
                                    if value_118:
                                        def value_119():
                                            nonlocal local_t2p_l10542_4f9fbdf6bc_80, local_t2p_l10543_199b3e4f10_84
                                            with _roots.heap.statement_context:
                                                raise _Return(False)
                                        value_119()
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
                                    value_120 = local_t2p_l10543_199b3e4f10_84
                                    value_121 = value_120 - 1.0
                                    local_t2p_l10543_199b3e4f10_84 = value_121
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_122 = local_t2p_l10543_199b3e4f10_84
                                    value_123 = value_122 > 0.0
                                    value_124 = value_123
                                    if value_123:
                                        value_125 = local_t2p_l10545_361f97eaa4_107
                                        if value_125 is None:
                                            raise PortableFault(1, None)
                                        value_126 = value_125.get()
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = local_t2p_l10543_199b3e4f10_84
                                        value_128 = value_127
                                        if math.isnan(value_128):
                                            value_128 = 0
                                        elif math.isinf(value_128):
                                            value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                                        else:
                                            value_128 = int(value_128)
                                        value_129 = int(value_128) & ((1 << 64) - 1)
                                        if value_129 < 0 or value_129 >= len(value_126.cells):
                                            raise PortableFault(1, None)
                                        value_130 = value_126.cells[value_129].get()
                                        value_131 = value_130 >= 56320.0
                                        value_124 = value_131
                                    value_132 = value_124
                                    if value_124:
                                        value_133 = local_t2p_l10545_361f97eaa4_107
                                        if value_133 is None:
                                            raise PortableFault(1, None)
                                        value_134 = value_133.get()
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = local_t2p_l10543_199b3e4f10_84
                                        value_136 = value_135
                                        if math.isnan(value_136):
                                            value_136 = 0
                                        elif math.isinf(value_136):
                                            value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                                        else:
                                            value_136 = int(value_136)
                                        value_137 = int(value_136) & ((1 << 64) - 1)
                                        if value_137 < 0 or value_137 >= len(value_134.cells):
                                            raise PortableFault(1, None)
                                        value_138 = value_134.cells[value_137].get()
                                        value_139 = value_138 <= 57343.0
                                        value_132 = value_139
                                    value_140 = value_132
                                    if value_132:
                                        value_141 = local_t2p_l10545_361f97eaa4_107
                                        if value_141 is None:
                                            raise PortableFault(1, None)
                                        value_142 = value_141.get()
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = local_t2p_l10543_199b3e4f10_84
                                        value_144 = value_143 - 1.0
                                        value_145 = value_144
                                        if math.isnan(value_145):
                                            value_145 = 0
                                        elif math.isinf(value_145):
                                            value_145 = ((1 << 64) - 1) if value_145 > 0 else 0
                                        else:
                                            value_145 = int(value_145)
                                        value_146 = int(value_145) & ((1 << 64) - 1)
                                        if value_146 < 0 or value_146 >= len(value_142.cells):
                                            raise PortableFault(1, None)
                                        value_147 = value_142.cells[value_146].get()
                                        value_148 = value_147 >= 55296.0
                                        value_140 = value_148
                                    value_149 = value_140
                                    if value_140:
                                        value_150 = local_t2p_l10545_361f97eaa4_107
                                        if value_150 is None:
                                            raise PortableFault(1, None)
                                        value_151 = value_150.get()
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = local_t2p_l10543_199b3e4f10_84
                                        value_153 = value_152 - 1.0
                                        value_154 = value_153
                                        if math.isnan(value_154):
                                            value_154 = 0
                                        elif math.isinf(value_154):
                                            value_154 = ((1 << 64) - 1) if value_154 > 0 else 0
                                        else:
                                            value_154 = int(value_154)
                                        value_155 = int(value_154) & ((1 << 64) - 1)
                                        if value_155 < 0 or value_155 >= len(value_151.cells):
                                            raise PortableFault(1, None)
                                        value_156 = value_151.cells[value_155].get()
                                        value_157 = value_156 <= 56319.0
                                        value_149 = value_157
                                    if value_149:
                                        def value_158():
                                            nonlocal local_t2p_l10542_4f9fbdf6bc_80, local_t2p_l10543_199b3e4f10_84
                                            try:
                                                value_159 = local_t2p_l10543_199b3e4f10_84
                                                value_160 = value_159 - 1.0
                                                local_t2p_l10543_199b3e4f10_84 = value_160
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_158()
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
                            value_161 = local_t2p_l10533_ccf4e36d76_0.get()
                            _stmt_stack[-1].append(value_161)
                            if value_161 is None:
                                raise PortableFault(1, None)
                            value_162 = value_161.get()
                            _stmt_stack[-1].append(value_162)
                            value_163 = (value_162._fields[0].get() if value_162._addressed & (1 << 0) else value_162._fields[0])
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = local_t2p_l10542_4f9fbdf6bc_80
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = local_t2p_l10545_361f97eaa4_107
                            if value_167 is None:
                                raise PortableFault(1, None)
                            value_168 = value_167.get()
                            _stmt_stack[-1].append(value_168)
                            value_169 = 0.0
                            if math.isnan(value_169):
                                value_169 = 0
                            elif math.isinf(value_169):
                                value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                            else:
                                value_169 = int(value_169)
                            value_170 = int(value_169) & ((1 << 64) - 1)
                            value_171 = local_t2p_l10543_199b3e4f10_84
                            value_172 = value_171
                            if math.isnan(value_172):
                                value_172 = 0
                            elif math.isinf(value_172):
                                value_172 = ((1 << 64) - 1) if value_172 > 0 else 0
                            else:
                                value_172 = int(value_172)
                            value_173 = int(value_172) & ((1 << 64) - 1)
                            if value_170 < 0 or value_173 < value_170 or value_173 > len(value_168.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_174 = _roots.keep(bytearray())
                            for value_175 in range(value_170, value_173):
                                value_176 = _roots.keep(value_168.cells[value_175].get())
                                if not (0 <= value_176 <= 65535) or int(value_176) != value_176:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_177 = int(value_176)
                                value_174.append(value_177 & 255)
                                value_174.append(value_177 >> 8)
                            try:
                                value_178 = value_174.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_179 = local_t2p_l10536_25829fea96_3.get()
                            value_180 = value_178 + value_179
                            value_181 = local_t2p_l10545_361f97eaa4_107
                            if value_181 is None:
                                raise PortableFault(1, None)
                            value_182 = value_181.get()
                            _stmt_stack[-1].append(value_182)
                            value_183 = local_t2p_l10540_debc100ab3_36
                            if value_183 is None:
                                raise PortableFault(1, None)
                            value_184 = value_183.get()
                            _stmt_stack[-1].append(value_184)
                            value_185 = (value_184._fields[1].get() if value_184._addressed & (1 << 1) else value_184._fields[1])
                            value_186 = value_185
                            if math.isnan(value_186):
                                value_186 = 0
                            elif math.isinf(value_186):
                                value_186 = ((1 << 64) - 1) if value_186 > 0 else 0
                            else:
                                value_186 = int(value_186)
                            value_187 = int(value_186) & ((1 << 64) - 1)
                            value_188 = local_t2p_l10545_361f97eaa4_107
                            if value_188 is None:
                                raise PortableFault(1, None)
                            value_189 = value_188.get()
                            _stmt_stack[-1].append(value_189)
                            value_190 = len(value_189.cells)
                            value_191 = int(value_190) & ((1 << 64) - 1)
                            value_192 = float(value_191)
                            value_193 = value_192
                            if math.isnan(value_193):
                                value_193 = 0
                            elif math.isinf(value_193):
                                value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
                            else:
                                value_193 = int(value_193)
                            value_194 = int(value_193) & ((1 << 64) - 1)
                            if value_187 < 0 or value_194 < value_187 or value_194 > len(value_182.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_195 = _roots.keep(bytearray())
                            for value_196 in range(value_187, value_194):
                                value_197 = _roots.keep(value_182.cells[value_196].get())
                                if not (0 <= value_197 <= 65535) or int(value_197) != value_197:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_198 = int(value_197)
                                value_195.append(value_198 & 255)
                                value_195.append(value_198 >> 8)
                            try:
                                value_199 = value_195.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_200 = value_180 + value_199
                            value_201 = _Cell(value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de(state, value_164, value_166, value_201)
                        except (_Return, _Thrown) as _stmt_error:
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
                        value_203 = local_t2p_l10539_27f4ec419a_32
                        if value_203 is None:
                            raise PortableFault(1, None)
                        value_204 = value_203.get()
                        _stmt_stack[-1].append(value_204)
                        value_205 = (value_204._fields[1].get() if value_204._addressed & (1 << 1) else value_204._fields[1])
                        value_206 = local_t2p_l10540_debc100ab3_36
                        if value_206 is None:
                            raise PortableFault(1, None)
                        value_207 = value_206.get()
                        _stmt_stack[-1].append(value_207)
                        value_208 = (value_207._fields[1].get() if value_207._addressed & (1 << 1) else value_207._fields[1])
                        value_209 = value_205 != value_208
                        if value_209:
                            _stmt_stack.append([])
                            try:
                                value_210 = _Cell("t2p: default child selection replacement requires its range owner")
                                _stmt_stack[-1].append(value_210)
                                value_211 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_210)
                                _stmt_stack[-1].append(value_211)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                raise _Return(False)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_212 = local_t2p_l10535_b67ffffe53_2.get()
                        value_213 = value_212 == "deleteContentBackward"
                        if value_213:
                            _stmt_stack.append([])
                            try:
                                raise _Return(False)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_214 = local_t2p_l10533_ccf4e36d76_0.get()
                        _stmt_stack[-1].append(value_214)
                        if value_214 is None:
                            raise PortableFault(1, None)
                        value_215 = value_214.get()
                        _stmt_stack[-1].append(value_215)
                        value_216 = (value_215._fields[0].get() if value_215._addressed & (1 << 0) else value_215._fields[0])
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = local_t2p_l10536_25829fea96_3.get()
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateText_1782__76331ba5d6(state, value_217, value_219)
                        local_t2p_l10542_4f9fbdf6bc_80 = value_220
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_221 = local_t2p_l10543_199b3e4f10_84
                        value_222 = local_t2p_l10541_1d4782743c_76
                        if value_222 is None:
                            raise PortableFault(1, None)
                        value_223 = value_222.get()
                        _stmt_stack[-1].append(value_223)
                        value_224 = (value_223._fields[6].get() if value_223._addressed & (1 << 6) else value_223._fields[6])
                        _stmt_stack[-1].append(value_224)
                        if value_224 is None:
                            raise PortableFault(1, None)
                        value_225 = value_224.get()
                        _stmt_stack[-1].append(value_225)
                        value_226 = len(value_225.cells)
                        value_227 = int(value_226) & ((1 << 64) - 1)
                        value_228 = float(value_227)
                        value_229 = value_221 == value_228
                        if value_229:
                            value_231 = -(1.0)
                            value_230 = value_231
                        else:
                            value_232 = local_t2p_l10541_1d4782743c_76
                            if value_232 is None:
                                raise PortableFault(1, None)
                            value_233 = value_232.get()
                            _stmt_stack[-1].append(value_233)
                            value_234 = (value_233._fields[6].get() if value_233._addressed & (1 << 6) else value_233._fields[6])
                            _stmt_stack[-1].append(value_234)
                            if value_234 is None:
                                raise PortableFault(1, None)
                            value_235 = value_234.get()
                            _stmt_stack[-1].append(value_235)
                            value_236 = local_t2p_l10543_199b3e4f10_84
                            value_237 = value_236
                            if math.isnan(value_237):
                                value_237 = 0
                            elif math.isinf(value_237):
                                value_237 = ((1 << 64) - 1) if value_237 > 0 else 0
                            else:
                                value_237 = int(value_237)
                            value_238 = int(value_237) & ((1 << 64) - 1)
                            if value_238 < 0 or value_238 >= len(value_235.cells):
                                raise PortableFault(1, None)
                            value_239 = value_235.cells[value_238].get()
                            value_230 = value_239
                        local_t2p_l10546_0066565ff4_239 = value_230
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_241 = local_t2p_l10533_ccf4e36d76_0.get()
                        _stmt_stack[-1].append(value_241)
                        if value_241 is None:
                            raise PortableFault(1, None)
                        value_242 = value_241.get()
                        _stmt_stack[-1].append(value_242)
                        value_243 = (value_242._fields[0].get() if value_242._addressed & (1 << 0) else value_242._fields[0])
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = local_t2p_l10541_1d4782743c_76
                        if value_245 is None:
                            raise PortableFault(1, None)
                        value_246 = value_245.get()
                        _stmt_stack[-1].append(value_246)
                        value_247 = (value_246._fields[0].get() if value_246._addressed & (1 << 0) else value_246._fields[0])
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = local_t2p_l10542_4f9fbdf6bc_80
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = local_t2p_l10546_0066565ff4_239
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf(state, value_244, value_248, value_250, value_252)
                        local_t2p_l10547_0f1a8aea13_253 = value_253
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_255 = local_t2p_l10547_0f1a8aea13_253
                        value_256 = value_255 != ""
                        if value_256:
                            _stmt_stack.append([])
                            try:
                                value_257 = local_t2p_l10533_ccf4e36d76_0.get()
                                _stmt_stack[-1].append(value_257)
                                value_258 = _Cell(value_257)
                                _stmt_stack[-1].append(value_258)
                                value_259 = local_t2p_l10547_0f1a8aea13_253
                                value_260 = _Cell(value_259)
                                _stmt_stack[-1].append(value_260)
                                value_261 = _Cell("Text insertion failed.")
                                _stmt_stack[-1].append(value_261)
                                value_262 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_258, value_260, value_261)
                                _stmt_stack[-1].append(value_262)
                                raise _Thrown("_exception_722c8d56560652", value_262, True)
                            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l10543_199b3e4f10_84 = 0.0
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_263 = local_t2p_l10542_4f9fbdf6bc_80
                        value_264 = local_t2p_l10543_199b3e4f10_84
                        value_265 = local_t2p_l10536_25829fea96_3.get()
                        value_266 = len(value_265.encode('utf-16-le')) // 2
                        value_267 = int(value_266) & ((1 << 64) - 1)
                        value_268 = float(value_267)
                        value_269 = value_264 + value_268
                        value_270 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_263, value_269)
                        local_t2p_l10548_5823220a7c_270 = _roots.bind(_Cell(value_270))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_272 = _roots.keep(local_t2p_l10548_5823220a7c_270)
                    value_273 = value_272
                local_t2p_l10549_34cd64380d_273 = value_273
                _roots.scopes[-1].append(local_t2p_l10549_34cd64380d_273)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_275 = local_t2p_l10537_bfd0bb5d55_7
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = local_t2p_l10549_34cd64380d_273
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = local_t2p_l10549_34cd64380d_273
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                value_281 = _Cell(False)
                _stmt_stack[-1].append(value_281)
                value_282 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_276, value_278, value_280, value_281)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise _Return(True)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_editable_ts_jsBrowserRang_a3945ee1cc(state, local_t2p_l10550_55c18bd172_0, local_t2p_l10551_99d1776252_1) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserRang_a3945ee1cc"
    with state._heap.frame(state, (local_t2p_l10550_55c18bd172_0, local_t2p_l10551_99d1776252_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10550_55c18bd172_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l10552_91d2722c0c_5 = value_5
                _roots.scopes[-1].append(local_t2p_l10552_91d2722c0c_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l10552_91d2722c0c_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("getBoundingClientRect")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l10550_55c18bd172_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l10551_99d1776252_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10552_91d2722c0c_5
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = value_23.clone() if value_23 is not None else None
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_20(value_22, value_25, value_27)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_20(value_15, value_17, value_19))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9(state, value_11, value_12, value_13, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d(state, local_t2p_l10553_e7b032d296_0, local_t2p_l10554_fbf510e357_1, local_t2p_l10555_3aeccb7792_2):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d = True
    with state._heap.frame(state, (local_t2p_l10553_e7b032d296_0, local_t2p_l10554_fbf510e357_1, local_t2p_l10555_3aeccb7792_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10553_e7b032d296_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10553_e7b032d296_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l10554_fbf510e357_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_editable_ts_index_1054____5590998590(state, value_7, value_10)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7(state, value_5, value_12)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_14)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e(state, local_t2p_l10556_8415dae0f6_0, local_t2p_l10557_43c8042fc8_1, local_t2p_l10558_09fc2a22da_2):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e, unit_557cc4ea44b0, unit_978244ecfe9e, unit_bc6bfd611a40, unit_d4a918f8e741, unit_eb89fb697373, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e = True
    with state._heap.frame(state, (local_t2p_l10556_8415dae0f6_0, local_t2p_l10557_43c8042fc8_1, local_t2p_l10558_09fc2a22da_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10556_8415dae0f6_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10557_43c8042fc8_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_editable_ts_index_1054____5590998590(state, value_5, value_8)
                local_t2p_l10559_c97109cc81_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l10560_3c2c79b8f2_10 = "Failed to set the 'contentEditable' property on 'HTMLElement': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l10558_09fc2a22da_2.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 == 0.0
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: direct contentEditable setter needs its missing-argument protocol")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_18)
                        _stmt_stack[-1].append(value_19)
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
                value_20 = local_t2p_l10558_09fc2a22da_2.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = 0.0
                if math.isnan(value_22):
                    value_22 = 0
                elif math.isinf(value_22):
                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                else:
                    value_22 = int(value_22)
                value_23 = int(value_22) & ((1 << 64) - 1)
                if value_23 < 0 or value_23 >= len(value_21.cells):
                    raise PortableFault(1, None)
                value_24 = value_21.cells[value_23].get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l10560_3c2c79b8f2_10
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_26, value_28)
                local_t2p_l10561_0f3840c05a_29 = value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l10561_0f3840c05a_29
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_32)
                local_t2p_l10562_c3f1580c53_33 = value_33
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l10562_c3f1580c53_33
                value_36 = value_35 == "inherit"
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l10556_8415dae0f6_0.get()
                        _stmt_stack[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l10559_c97109cc81_9
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("contenteditable")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, value_40, value_42, value_43)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = local_t2p_l10562_c3f1580c53_33
                        value_46 = value_45 == "true"
                        value_47 = value_46
                        if not value_46:
                            value_48 = local_t2p_l10562_c3f1580c53_33
                            value_49 = value_48 == "false"
                            value_47 = value_49
                        value_50 = value_47
                        if not value_47:
                            value_51 = local_t2p_l10562_c3f1580c53_33
                            value_52 = value_51 == "plaintext-only"
                            value_50 = value_52
                        if value_50:
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l10556_8415dae0f6_0.get()
                                _stmt_stack[-1].append(value_53)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l10559_c97109cc81_9
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell("contenteditable")
                                _stmt_stack[-1].append(value_59)
                                value_60 = local_t2p_l10562_c3f1580c53_33
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_56, value_58, value_59, value_61)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_63 = local_t2p_l10556_8415dae0f6_0.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell("SyntaxError")
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l10560_3c2c79b8f2_10
                                value_67 = value_66 + "The value provided ('"
                                value_68 = local_t2p_l10561_0f3840c05a_29
                                value_69 = value_67 + value_68
                                value_70 = value_69 + "') is not one of 'true', 'false', 'plaintext-only', or 'inherit'."
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_64, value_65, value_71)
                                _stmt_stack[-1].append(value_72)
                                raise _Thrown("_exception_722c8d56560652", value_72, True)
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_73)
                raise _Return(value_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96(state, local_t2p_l10563_e778e4e4bb_0, local_t2p_l10564_f07dfe96c4_1, local_t2p_l10565_f22e3c6866_2):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96, unit_bc6bfd611a40, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96 = True
    with state._heap.frame(state, (local_t2p_l10563_e778e4e4bb_0, local_t2p_l10564_f07dfe96c4_1, local_t2p_l10565_f22e3c6866_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10563_e778e4e4bb_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10564_f07dfe96c4_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_editable_ts_index_1054____5590998590(state, value_5, value_8)
                local_t2p_l10566_884be8be33_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_11 = local_t2p_l10566_884be8be33_9
                        value_12 = value_11 >= 0.0
                        value_13 = value_12
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_13:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l10563_e778e4e4bb_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l10566_884be8be33_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_17, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l10567_c10175b855_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l10567_c10175b855_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l10567_c10175b855_20
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                                value_25 = value_24 == "http://www.w3.org/1999/xhtml"
                                if value_25:
                                    _stmt_stack.append([])
                                    try:
                                        value_26 = local_t2p_l10563_e778e4e4bb_0.get()
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = _Cell(value_26)
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = local_t2p_l10566_884be8be33_9
                                        value_29 = _Cell(value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7(state, value_27, value_29)
                                        local_t2p_l10568_897583167d_30 = value_30
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_32 = local_t2p_l10568_897583167d_30
                                        value_33 = value_32 == "true"
                                        value_34 = value_33
                                        if not value_33:
                                            value_35 = local_t2p_l10568_897583167d_30
                                            value_36 = value_35 == "plaintext-only"
                                            value_34 = value_36
                                        if value_34:
                                            def value_37():
                                                nonlocal local_t2p_l10566_884be8be33_9, local_t2p_l10568_897583167d_30
                                                with _roots.heap.statement_context:
                                                    value_38 = _Cell(True)
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_38)
                                                    _stmt_stack[-1].append(value_39)
                                                    _roots.operands[0].append(value_39)
                                                    return (value_39,)
                                            _forwarded = value_37()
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
                                        value_40 = local_t2p_l10568_897583167d_30
                                        value_41 = value_40 == "false"
                                        if value_41:
                                            def value_42():
                                                nonlocal local_t2p_l10566_884be8be33_9, local_t2p_l10568_897583167d_30
                                                with _roots.heap.statement_context:
                                                    value_43 = _Cell(False)
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_43)
                                                    _stmt_stack[-1].append(value_44)
                                                    _roots.operands[0].append(value_44)
                                                    return (value_44,)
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
                                value_45 = local_t2p_l10567_c10175b855_20
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                value_47 = (value_46._fields[5].get() if value_46._addressed & (1 << 5) else value_46._fields[5])
                                local_t2p_l10566_884be8be33_9 = value_47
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
                value_48 = _Cell(False)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_48)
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

def fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c3e90dd76(state, local_t2p_l10569_d02b98f574_0, local_t2p_l10570_ddb8727dc7_1, local_t2p_l10571_7eb4a423f6_2, local_t2p_l10572_7922bbc6ea_3, local_t2p_l10573_20eab3f7ce_4):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c3e90dd76"
    with state._heap.frame(state, (local_t2p_l10569_d02b98f574_0, local_t2p_l10570_ddb8727dc7_1, local_t2p_l10571_7eb4a423f6_2, local_t2p_l10572_7922bbc6ea_3, local_t2p_l10573_20eab3f7ce_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l10569_d02b98f574_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10572_7922bbc6ea_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_9 = value_6.invoke(value_8)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_editable_ts_t2p_static_fn_3e86f206de(state, local_t2p_l10574_db43621376_0, local_t2p_l10575_6885cbd2db_1, local_t2p_l10576_28f01279ed_2, local_t2p_l10577_29bca01196_3, local_t2p_l10578_b2742354fb_4):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_3e86f206de"
    with state._heap.frame(state, (local_t2p_l10574_db43621376_0, local_t2p_l10575_6885cbd2db_1, local_t2p_l10576_28f01279ed_2, local_t2p_l10577_29bca01196_3, local_t2p_l10578_b2742354fb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l10574_db43621376_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10577_29bca01196_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10578_b2742354fb_4.get()
                _stmt_stack[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e(state, local_t2p_l10579_0db2a7146a_0, local_t2p_l10580_215bb1014f_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e = True
    with state._heap.frame(state, (local_t2p_l10579_0db2a7146a_0, local_t2p_l10580_215bb1014f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Illegal constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
                _stmt_stack[-1].append(value_4)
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37(state, local_t2p_l10581_1bfa094eb9_0, local_t2p_l10582_249778e3be_1, local_t2p_l10583_15d73f8b2c_2, local_t2p_l10584_8a6b415635_3, local_t2p_l10585_6f6ad7fd98_4):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37, unit_4d89f1d7a209, unit_557cc4ea44b0, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37 = True
    with state._heap.frame(state, (local_t2p_l10581_1bfa094eb9_0, local_t2p_l10582_249778e3be_1, local_t2p_l10583_15d73f8b2c_2, local_t2p_l10584_8a6b415635_3, local_t2p_l10585_6f6ad7fd98_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l10583_15d73f8b2c_2.get()
                value_7 = value_6 == "Range"
                if value_7:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_8 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(0.0, 0.0)
                                    local_t2p_l10586_8033a46749_8 = _roots.bind(_Cell(value_8))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_10 = _roots.keep(local_t2p_l10586_8033a46749_8)
                                value_11 = value_10
                            local_t2p_l10587_32431441d3_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l10587_32431441d3_11)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l10581_1bfa094eb9_0.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l10587_32431441d3_11
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l10587_32431441d3_11
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(False)
                            _stmt_stack[-1].append(value_19)
                            value_20 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_14, value_16, value_18, value_19)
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
                value_21 = local_t2p_l10583_15d73f8b2c_2.get()
                value_22 = value_21 == "StaticRange"
                if value_22:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l10585_6f6ad7fd98_4.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(1.0)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell("Failed to construct 'StaticRange': ")
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_24, value_25, value_26)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_28 = local_t2p_l10585_6f6ad7fd98_4.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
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
                            value_33 = _storage._copy_722c8d56560652(value_32, False)
                            local_t2p_l10588_782ad042da_33 = value_33
                            _roots.scopes[-1].append(local_t2p_l10588_782ad042da_33)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_35 = local_t2p_l10582_249778e3be_1.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l10588_782ad042da_33
                            value_38 = _storage._copy_722c8d56560652(value_37, False)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("endContainer")
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("Node")
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_36, value_42, value_43)
                            local_t2p_l10589_80aedbfe36_44 = value_44
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l10588_782ad042da_33
                            value_47 = _storage._copy_722c8d56560652(value_46, False)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("endOffset")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            local_t2p_l10590_c555331b3c_50 = value_50
                            _roots.scopes[-1].append(local_t2p_l10590_c555331b3c_50)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_52 = local_t2p_l10582_249778e3be_1.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l10588_782ad042da_33
                            value_55 = _storage._copy_722c8d56560652(value_54, False)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("startContainer")
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell("Node")
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_53, value_59, value_60)
                            local_t2p_l10591_53012484de_61 = value_61
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_63 = local_t2p_l10588_782ad042da_33
                            value_64 = _storage._copy_722c8d56560652(value_63, False)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell("startOffset")
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, value_66)
                            _stmt_stack[-1].append(value_67)
                            local_t2p_l10592_39d47c113b_67 = value_67
                            _roots.scopes[-1].append(local_t2p_l10592_39d47c113b_67)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_69 = local_t2p_l10592_39d47c113b_67
                            value_70 = _storage._read_tag_722c8d56560652(value_69, _roots.operands[-1])
                            value_71 = value_70 == 0
                            value_72 = value_71
                            if not value_71:
                                value_73 = local_t2p_l10590_c555331b3c_50
                                value_74 = _storage._read_tag_722c8d56560652(value_73, _roots.operands[-1])
                                value_75 = value_74 == 0
                                value_72 = value_75
                            if value_72:
                                _stmt_stack.append([])
                                try:
                                    value_76 = _Cell("StaticRange requires two offsets")
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    _roots.operands[0].append(value_77)
                                    return value_77
                                except (_Return, _Thrown) as _stmt_error:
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
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l10591_53012484de_61
                                    value_79 = local_t2p_l10592_39d47c113b_67
                                    value_80 = _storage._copy_722c8d56560652(value_79, False)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_81)
                                    value_83 = _roots.keep(Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_78, value_82))
                                    local_t2p_l10593_a79ef7110c_83 = _roots.bind(_Cell(value_83))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_85 = _roots.keep(local_t2p_l10593_a79ef7110c_83)
                                value_86 = value_85
                            local_t2p_l10594_ab815a5341_86 = value_86
                            _roots.scopes[-1].append(local_t2p_l10594_ab815a5341_86)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_88 = local_t2p_l10589_80aedbfe36_44
                                    value_89 = local_t2p_l10590_c555331b3c_50
                                    value_90 = _storage._copy_722c8d56560652(value_89, False)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_91)
                                    value_93 = _roots.keep(Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_88, value_92))
                                    local_t2p_l10595_67c4e37619_93 = _roots.bind(_Cell(value_93))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_95 = _roots.keep(local_t2p_l10595_67c4e37619_93)
                                value_96 = value_95
                            local_t2p_l10596_b35fc29b38_96 = value_96
                            _roots.scopes[-1].append(local_t2p_l10596_b35fc29b38_96)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_98 = local_t2p_l10581_1bfa094eb9_0.get()
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l10594_ab815a5341_86
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = local_t2p_l10596_b35fc29b38_96
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(True)
                            _stmt_stack[-1].append(value_104)
                            value_105 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_99, value_101, value_103, value_104)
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
                value_106 = _Cell("Failed to construct 'AbstractRange': Illegal constructor")
                _stmt_stack[-1].append(value_106)
                value_107 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_106)
                _stmt_stack[-1].append(value_107)
                _roots.operands[0].append(value_107)
                return value_107
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5(state, local_t2p_l10597_08a24e4dbf_0, local_t2p_l10598_5503d6b1b7_1, local_t2p_l10599_07ec046996_2, local_t2p_l10600_94b004109e_3):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5, unit_557cc4ea44b0, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5 = True
    with state._heap.frame(state, (local_t2p_l10597_08a24e4dbf_0, local_t2p_l10598_5503d6b1b7_1, local_t2p_l10599_07ec046996_2, local_t2p_l10600_94b004109e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10597_08a24e4dbf_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10600_94b004109e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l10601_7311d58d9a_10 = value_10
                _roots.scopes[-1].append(local_t2p_l10601_7311d58d9a_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l10599_07ec046996_2.get()
                value_13 = value_12 == "collapsed"
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l10601_7311d58d9a_10
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l10601_7311d58d9a_10
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_17, value_21)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_23)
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
                value_25 = local_t2p_l10599_07ec046996_2.get()
                value_26 = value_25 == "startContainer"
                value_27 = value_26
                if not value_26:
                    value_28 = local_t2p_l10599_07ec046996_2.get()
                    value_29 = value_28 == "endContainer"
                    value_27 = value_29
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l10598_5503d6b1b7_1.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l10599_07ec046996_2.get()
                        value_33 = value_32 == "startContainer"
                        if value_33:
                            value_35 = local_t2p_l10601_7311d58d9a_10
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                            _stmt_stack[-1].append(value_37)
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                            value_34 = value_39
                        else:
                            value_40 = local_t2p_l10601_7311d58d9a_10
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                            _stmt_stack[-1].append(value_42)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                            value_34 = value_44
                        value_45 = _Cell(value_34)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_31, value_45)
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
                value_47 = local_t2p_l10599_07ec046996_2.get()
                value_48 = value_47 == "startOffset"
                if value_48:
                    value_50 = local_t2p_l10601_7311d58d9a_10
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50.get()
                    _stmt_stack[-1].append(value_51)
                    value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                    _stmt_stack[-1].append(value_52)
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52.get()
                    _stmt_stack[-1].append(value_53)
                    value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                    value_49 = value_54
                else:
                    value_55 = local_t2p_l10601_7311d58d9a_10
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    _stmt_stack[-1].append(value_56)
                    value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                    _stmt_stack[-1].append(value_57)
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                    value_49 = value_59
                value_60 = _Cell(value_49)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_60)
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900(state, local_t2p_l10602_c2fc79ca1e_0, local_t2p_l10603_073156f28b_1, local_t2p_l10604_78cb4e257a_2):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900, unit_557cc4ea44b0, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900 = True
    with state._heap.frame(state, (local_t2p_l10602_c2fc79ca1e_0, local_t2p_l10603_073156f28b_1, local_t2p_l10604_78cb4e257a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10602_c2fc79ca1e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10604_78cb4e257a_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l10605_190a605570_9 = value_9
                _roots.scopes[-1].append(local_t2p_l10605_190a605570_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l10605_190a605570_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("Illegal invocation")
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
                value_16 = local_t2p_l10603_073156f28b_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10603_073156f28b_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l10605_190a605570_9
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l10605_190a605570_9
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, value_19, value_23, value_27)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_17, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_editable_ts_t2p_static_fn_6a8dd33f3a(state, local_t2p_l10606_a1a486dd28_0, local_t2p_l10607_c8963137c3_1, local_t2p_l10608_03f850a098_2, local_t2p_l10609_3809d9ece6_3):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_6a8dd33f3a"
    with state._heap.frame(state, (local_t2p_l10606_a1a486dd28_0, local_t2p_l10607_c8963137c3_1, local_t2p_l10608_03f850a098_2, local_t2p_l10609_3809d9ece6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10606_a1a486dd28_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10608_03f850a098_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10607_c8963137c3_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l10609_3809d9ece6_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a(state, value_6, value_9, value_11, value_13)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708(state, local_t2p_l10610_072e70b2b1_0, local_t2p_l10611_5ff5b7250f_1, local_t2p_l10612_5815ac3339_2, local_t2p_l10613_7d7254efd9_3):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708 = True
    with state._heap.frame(state, (local_t2p_l10610_072e70b2b1_0, local_t2p_l10611_5ff5b7250f_1, local_t2p_l10612_5815ac3339_2, local_t2p_l10613_7d7254efd9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10611_5ff5b7250f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10612_5815ac3339_2.get()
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
                with _roots.heap.scope_context:
                    try:
                        value_12 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(0.0, 0.0)
                        local_t2p_l10614_f0770d7b8e_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l10614_f0770d7b8e_12)
                    value_15 = value_14
                local_t2p_l10615_4f01ddaa6a_15 = value_15
                _roots.scopes[-1].append(local_t2p_l10615_4f01ddaa6a_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l10610_072e70b2b1_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l10615_4f01ddaa6a_15
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10615_4f01ddaa6a_15
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_18, value_20, value_22, value_23)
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

def fn_t2p_rt_browser_editable_ts_t2p_static_fn_2ec11233b7(state, local_t2p_l10616_b936c2832e_0, local_t2p_l10617_0e35754175_1, local_t2p_l10618_440fdb3dc8_2) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_2ec11233b7"
    with state._heap.frame(state, (local_t2p_l10616_b936c2832e_0, local_t2p_l10617_0e35754175_1, local_t2p_l10618_440fdb3dc8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10616_b936c2832e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10618_440fdb3dc8_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649(state, value_5, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l10617_0e35754175_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10618_440fdb3dc8_2.get()
                _stmt_stack[-1].append(value_10)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_11 = value_9.invoke(value_10)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890(state, local_t2p_l10619_0c1597901c_0, local_t2p_l10620_c9d585b91f_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890 = True
    with state._heap.frame(state, (local_t2p_l10619_0c1597901c_0, local_t2p_l10620_c9d585b91f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Illegal constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
                _stmt_stack[-1].append(value_4)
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6(state, local_t2p_l10621_4ab84d795f_0, local_t2p_l10622_1e17c3c2a5_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6 = True
    with state._heap.frame(state, (local_t2p_l10621_4ab84d795f_0, local_t2p_l10622_1e17c3c2a5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'Selection': Illegal constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
                _stmt_stack[-1].append(value_4)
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b(state, local_t2p_l10623_de7c4317d7_0, local_t2p_l10624_f0e17a3c87_1, local_t2p_l10625_e4539b6de1_2, local_t2p_l10626_f375870698_3):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b = True
    with state._heap.frame(state, (local_t2p_l10623_de7c4317d7_0, local_t2p_l10624_f0e17a3c87_1, local_t2p_l10625_e4539b6de1_2, local_t2p_l10626_f375870698_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10626_f375870698_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l10624_f0e17a3c87_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_13)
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
                value_15 = local_t2p_l10623_de7c4317d7_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l10625_e4539b6de1_2.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516(state, value_16, value_18)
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959(state, local_t2p_l10627_d49642034b_0, local_t2p_l10628_e4050ead76_1, local_t2p_l10629_0a8974f4a3_2, local_t2p_l10630_099890dc2e_3, local_t2p_l10631_9d06452d95_4, local_t2p_l10632_78f884c8ed_5):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959 = True
    with state._heap.frame(state, (local_t2p_l10627_d49642034b_0, local_t2p_l10628_e4050ead76_1, local_t2p_l10629_0a8974f4a3_2, local_t2p_l10630_099890dc2e_3, local_t2p_l10631_9d06452d95_4, local_t2p_l10632_78f884c8ed_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l10631_9d06452d95_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10628_e4050ead76_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_9, value_12)
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l10627_d49642034b_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l10629_0a8974f4a3_2.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10630_099890dc2e_3.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l10632_78f884c8ed_5.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4(state, value_18, value_20, value_22, value_24)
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673(state, local_t2p_l10633_65581539d8_0, local_t2p_l10634_8630d4ae1c_1, local_t2p_l10635_99522c478d_2, local_t2p_l10636_c158c3d025_3, local_t2p_l10637_ac79abfdda_4, local_t2p_l10638_d325c7e7b5_5):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673 = True
    with state._heap.frame(state, (local_t2p_l10633_65581539d8_0, local_t2p_l10634_8630d4ae1c_1, local_t2p_l10635_99522c478d_2, local_t2p_l10636_c158c3d025_3, local_t2p_l10637_ac79abfdda_4, local_t2p_l10638_d325c7e7b5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l10637_ac79abfdda_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l10637_ac79abfdda_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l10637_ac79abfdda_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l10634_8630d4ae1c_1.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = _storage._copy_722c8d56560652(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_20)
                    value_22 = not (value_21)
                    value_14 = value_22
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23)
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
            try:
                value_25 = local_t2p_l10633_65581539d8_0.get()
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a(state, local_t2p_l10639_1e4c373375_0, local_t2p_l10640_c551ae9c12_1, local_t2p_l10641_99bf195389_2, local_t2p_l10642_23d186a5d5_3):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a = True
    with state._heap.frame(state, (local_t2p_l10639_1e4c373375_0, local_t2p_l10640_c551ae9c12_1, local_t2p_l10641_99bf195389_2, local_t2p_l10642_23d186a5d5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10639_1e4c373375_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10641_99bf195389_2.get()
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
            try:
                value_12 = local_t2p_l10640_c551ae9c12_1.get()
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a(state, local_t2p_l10643_fae4560459_0, local_t2p_l10644_21ae4197ef_1, local_t2p_l10645_77103a62f2_2, local_t2p_l10646_049085c9a3_3, local_t2p_l10647_c68bcc7de6_4):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a, unit_978244ecfe9e, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a = True
    with state._heap.frame(state, (local_t2p_l10643_fae4560459_0, local_t2p_l10644_21ae4197ef_1, local_t2p_l10645_77103a62f2_2, local_t2p_l10646_049085c9a3_3, local_t2p_l10647_c68bcc7de6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l10645_77103a62f2_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l10646_049085c9a3_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l10648_197e86f4ca_11 = value_11
                _roots.scopes[-1].append(local_t2p_l10648_197e86f4ca_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l10648_197e86f4ca_11
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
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
            try:
                value_18 = local_t2p_l10648_197e86f4ca_11
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                local_t2p_l10649_858aa4fc6c_20 = value_20
                _roots.scopes[-1].append(local_t2p_l10649_858aa4fc6c_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_22 = local_t2p_l10648_197e86f4ca_11
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                local_t2p_l10650_b70da242b5_24 = value_24
                _roots.scopes[-1].append(local_t2p_l10650_b70da242b5_24)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l10643_fae4560459_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l10649_858aa4fc6c_20
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_27, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l10651_e5b274a2d8_32 = value_32
                _roots.scopes[-1].append(local_t2p_l10651_e5b274a2d8_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l10651_e5b274a2d8_32
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l10651_e5b274a2d8_32
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = len(value_37.cells)
                value_39 = int(value_38) & ((1 << 64) - 1)
                value_40 = float(value_39)
                value_41 = value_40 - 1.0
                value_42 = value_41
                if math.isnan(value_42):
                    value_42 = 0
                elif math.isinf(value_42):
                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                else:
                    value_42 = int(value_42)
                value_43 = int(value_42) & ((1 << 64) - 1)
                if value_43 < 0 or value_43 >= len(value_35.cells):
                    raise PortableFault(1, None)
                value_44 = value_35.cells[value_43].get()
                value_45 = value_44 != 0.0
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l10644_21ae4197ef_1.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = -(1.0)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_48 = value_46.invoke(value_47, 0.0, 0.0)
                        _stmt_stack[-1].append(value_48)
                        _roots.operands[0].append(value_48)
                        return value_48
                    except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l10643_fae4560459_0.get()
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10649_858aa4fc6c_20
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                _stmt_stack[-1].append(value_54)
                value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_52, value_56)
                _stmt_stack[-1].append(value_57)
                local_t2p_l10652_967a6b61eb_57 = value_57
                _roots.scopes[-1].append(local_t2p_l10652_967a6b61eb_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l10649_858aa4fc6c_20
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                _stmt_stack[-1].append(value_60)
                value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                value_62 = local_t2p_l10650_b70da242b5_24
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                value_65 = value_61 == value_64
                if value_65:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l10652_967a6b61eb_57
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                        value_69 = value_68 == "#text"
                        if value_69:
                            _stmt_stack.append([])
                            try:
                                value_70 = local_t2p_l10644_21ae4197ef_1.get()
                                _stmt_stack[-1].append(value_70)
                                value_71 = local_t2p_l10649_858aa4fc6c_20
                                if value_71 is None:
                                    raise PortableFault(1, None)
                                value_72 = value_71.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                                value_74 = local_t2p_l10649_858aa4fc6c_20
                                if value_74 is None:
                                    raise PortableFault(1, None)
                                value_75 = value_74.get()
                                _stmt_stack[-1].append(value_75)
                                value_76 = (value_75._fields[1].get() if value_75._addressed & (1 << 1) else value_75._fields[1])
                                value_77 = local_t2p_l10650_b70da242b5_24
                                if value_77 is None:
                                    raise PortableFault(1, None)
                                value_78 = value_77.get()
                                _stmt_stack[-1].append(value_78)
                                value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_70.invoke(value_73, value_76, value_79)
                                _stmt_stack[-1].append(value_80)
                                _roots.operands[0].append(value_80)
                                return value_80
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_81 = local_t2p_l10649_858aa4fc6c_20
                        if value_81 is None:
                            raise PortableFault(1, None)
                        value_82 = value_81.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                        value_84 = local_t2p_l10650_b70da242b5_24
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = (value_85._fields[1].get() if value_85._addressed & (1 << 1) else value_85._fields[1])
                        value_87 = value_83 == value_86
                        if value_87:
                            _stmt_stack.append([])
                            try:
                                value_88 = local_t2p_l10644_21ae4197ef_1.get()
                                _stmt_stack[-1].append(value_88)
                                value_89 = -(1.0)
                                if value_88 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_88.invoke(value_89, 0.0, 0.0)
                                _stmt_stack[-1].append(value_90)
                                _roots.operands[0].append(value_90)
                                return value_90
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = local_t2p_l10650_b70da242b5_24
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = (value_92._fields[1].get() if value_92._addressed & (1 << 1) else value_92._fields[1])
                        value_94 = local_t2p_l10649_858aa4fc6c_20
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_95 = value_94.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                        value_97 = value_96 + 1.0
                        value_98 = value_93 == value_97
                        if value_98:
                            try:
                                value_99 = local_t2p_l10652_967a6b61eb_57
                                if value_99 is None:
                                    raise PortableFault(1, None)
                                value_100 = value_99.get()
                                value_101 = (value_100._fields[6].get() if value_100._addressed & (1 << 6) else value_100._fields[6])
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101.get()
                                value_103 = local_t2p_l10649_858aa4fc6c_20
                                if value_103 is None:
                                    raise PortableFault(1, None)
                                value_104 = value_103.get()
                                value_105 = (value_104._fields[1].get() if value_104._addressed & (1 << 1) else value_104._fields[1])
                                value_106 = value_105
                                if math.isnan(value_106):
                                    value_106 = 0
                                elif math.isinf(value_106):
                                    value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                                else:
                                    value_106 = int(value_106)
                                value_107 = int(value_106) & ((1 << 64) - 1)
                                if value_107 < 0 or value_107 >= len(value_102.cells):
                                    raise PortableFault(1, None)
                                value_108 = value_102.cells[value_107].get()
                                local_t2p_l10653_8e16ec9502_108 = value_108
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_110 = local_t2p_l10643_fae4560459_0.get()
                                _stmt_stack[-1].append(value_110)
                                if value_110 is None:
                                    raise PortableFault(1, None)
                                value_111 = value_110.get()
                                _stmt_stack[-1].append(value_111)
                                value_112 = (value_111._fields[0].get() if value_111._addressed & (1 << 0) else value_111._fields[0])
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = local_t2p_l10653_8e16ec9502_108
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_113, value_115)
                                _stmt_stack[-1].append(value_116)
                                if value_116 is None:
                                    raise PortableFault(1, None)
                                value_117 = value_116.get()
                                _stmt_stack[-1].append(value_117)
                                value_118 = (value_117._fields[1].get() if value_117._addressed & (1 << 1) else value_117._fields[1])
                                value_119 = value_118 == "#text"
                                if value_119:
                                    with _roots.heap.statement_context:
                                        value_120 = local_t2p_l10644_21ae4197ef_1.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = local_t2p_l10653_8e16ec9502_108
                                        value_122 = local_t2p_l10643_fae4560459_0.get()
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = local_t2p_l10653_8e16ec9502_108
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59(state, value_123, value_125)
                                        if value_120 is None:
                                            raise PortableFault(1, None)
                                        value_127 = value_120.invoke(value_121, 0.0, value_126)
                                        _stmt_stack[-1].append(value_127)
                                        _roots.operands[0].append(value_127)
                                        return value_127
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
                                value_128 = local_t2p_l10644_21ae4197ef_1.get()
                                _stmt_stack[-1].append(value_128)
                                value_129 = local_t2p_l10653_8e16ec9502_108
                                value_130 = -(1.0)
                                value_131 = -(1.0)
                                if value_128 is None:
                                    raise PortableFault(1, None)
                                value_132 = value_128.invoke(value_129, value_130, value_131)
                                _stmt_stack[-1].append(value_132)
                                _roots.operands[0].append(value_132)
                                return value_132
                            except (_Return, _Thrown) as _stmt_error:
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
                value_133 = _Cell("t2p: range rectangles across text boxes require fragment union")
                _stmt_stack[-1].append(value_133)
                value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_133)
                _stmt_stack[-1].append(value_134)
                _roots.operands[0].append(value_134)
                return value_134
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_editable_ts_realms_4272___cb680d6e87(state):
    "Generated function: fn_t2p_rt_browser_editable_ts_realms_4272___cb680d6e87"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

def fn_t2p_rt_browser_editable_ts_t2p_u7432705f_98b5809d27(state):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_u7432705f_98b5809d27"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_editable_ts_realms_4272___cb680d6e87(state)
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
