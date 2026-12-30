# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_images_ts_JsImageRequest__04760c6072(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663639366436313637363537333566373437335f733461373334393664363136373635353236353731373536353733373435663331333033343338"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_id_a56145270c(self):
        return self._cell(0)

    @property
    def _slot_node_545ea53846(self):
        return self._cell(1)

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(2)

class Type_t2p_rt_browser_images_ts_ImageState_1111_e3f64884d6(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663639366436313637363537333566373437335f73343936643631363736353533373436313734363535663331333133313331"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(1)

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(2)

    @property
    def _slot_current_97b0560280(self):
        return self._cell(3)

    @property
    def _slot_complete_eebbf6457e(self):
        return self._cell(4)

    @property
    def _slot_width_dec0f004ea(self):
        return self._cell(5)

    @property
    def _slot_height_39e0f5efdc(self):
        return self._cell(6)

    @property
    def _slot_failed_5d28a90f44(self):
        return self._cell(7)

    @property
    def _slot_decoders_795b822f98(self):
        return self._cell(8)

class Type_t2p_rt_browser_images_ts_ImageCompletion_281b8f366f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663639366436313637363537333566373437335f7334393664363136373635343336663664373036633635373436393666366535663331333233373338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(0)

    @property
    def _slot_url_28e5ebabd9(self):
        return self._cell(1)

    @property
    def _slot_width_dec0f004ea(self):
        return self._cell(2)

    @property
    def _slot_height_39e0f5efdc(self):
        return self._cell(3)

    @property
    def _slot_ok_2689367b20(self):
        return self._cell(4)

class Type_t2p_rt_browser_images_ts_JsBrowserImages_b3dbaa70df(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663639366436313637363537333566373437335f7334613733343237323666373737333635373234393664363136373635373335663331333333383335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_constructor_e3c1703abf(self):
        return self._cell(1)

    @property
    def _slot_states_923b4b90ea(self):
        return self._cell(2)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(3)

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(4)

    @property
    def _slot_nextId_8570b7151a(self):
        return self._cell(5)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(6)

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(7)

    @property
    def _slot_resolve_fdf09cdfc2(self):
        return self._cell(8)

_linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486 = False
def fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, local_t2p_l9915_70e011af05_0, local_t2p_l9916_1925f2ffe2_1, local_t2p_l9917_f2bfdec191_2) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486"
    global _linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486 = True
    with state._heap.frame(state, (local_t2p_l9915_70e011af05_0, local_t2p_l9916_1925f2ffe2_1, local_t2p_l9917_f2bfdec191_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9915_70e011af05_0.get()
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
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l9916_1925f2ffe2_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9917_f2bfdec191_2.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_11, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l9918_3b8488f2ac_16 = value_16
                _roots.scopes[-1].append(local_t2p_l9918_3b8488f2ac_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l9918_3b8488f2ac_16
                value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                value_20 = value_19 == 4
                if value_20:
                    value_22 = local_t2p_l9918_3b8488f2ac_16
                    if value_22.tag != 4:
                        raise PortableFault(1, None)
                    value_23 = value_22._read(0)
                    value_21 = value_23
                else:
                    value_21 = ""
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, local_t2p_l9919_47b5ae2679_0, local_t2p_l9920_73cd8338e8_1):
    "Generated function: fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1"
    with state._heap.frame(state, (local_t2p_l9919_47b5ae2679_0, local_t2p_l9920_73cd8338e8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l9921_42100aecd1_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l9921_42100aecd1_2
                            value_5 = local_t2p_l9919_47b5ae2679_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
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
                                value_14 = local_t2p_l9919_47b5ae2679_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l9921_42100aecd1_2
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
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l9920_73cd8338e8_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l9919_47b5ae2679_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = local_t2p_l9921_42100aecd1_2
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
                                        _roots.operands[0].append(value_33)
                                        return value_33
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
                                value_34 = local_t2p_l9921_42100aecd1_2
                                value_35 = value_34 + 1.0
                                local_t2p_l9921_42100aecd1_2 = value_35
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
                        value_36 = local_t2p_l9920_73cd8338e8_1.get()
                        with _roots.heap.scope_context:
                            try:
                                value_37 = _Vector([], 0)
                                local_t2p_l9922_655ca60666_37 = _roots.bind(_Cell(value_37))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_39 = _roots.keep(local_t2p_l9922_655ca60666_37)
                            value_40 = value_39
                        value_41 = _roots.keep(Type_t2p_rt_browser_images_ts_ImageState_1111_e3f64884d6(value_36, 0.0, "", "", True, 0.0, 0.0, False, value_40))
                        local_t2p_l9923_2fd1e881f9_41 = _roots.bind(_Cell(value_41))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l9923_2fd1e881f9_41)
                    value_44 = value_43
                local_t2p_l9924_88fe22a87d_44 = value_44
                _roots.scopes[-1].append(local_t2p_l9924_88fe22a87d_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l9919_47b5ae2679_0.get()
                _stmt_stack[-1].append(value_46)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                _stmt_stack[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l9924_88fe22a87d_44
                value_51 = value_49.capacity
                try:
                    value_49.cells.append(_Cell(value_50))
                    value_52 = len(value_49.cells)
                    value_49.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                    if value_49.capacity != value_51:
                        value_49.owner = object()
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
                value_53 = local_t2p_l9924_88fe22a87d_44
                _roots.operands[0].append(value_53)
                return value_53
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

_linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9 = False
def fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, local_t2p_l9925_36bb409012_0, local_t2p_l9926_c5af072ca8_1) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9"
    global _linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9 = True
    with state._heap.frame(state, (local_t2p_l9925_36bb409012_0, local_t2p_l9926_c5af072ca8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9925_36bb409012_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9926_c5af072ca8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("Element")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_8, value_11, value_12)
                local_t2p_l9927_f5be64b9cd_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l9925_36bb409012_0.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l9927_f5be64b9cd_13
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_22, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l9928_b946622776_25 = value_25
                _roots.scopes[-1].append(local_t2p_l9928_b946622776_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l9928_b946622776_25
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                value_30 = value_29 != "img"
                value_31 = value_30
                if not value_30:
                    value_32 = local_t2p_l9928_b946622776_25
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = (value_33._fields[3].get() if value_33._addressed & (1 << 3) else value_33._fields[3])
                    value_35 = value_34 != "http://www.w3.org/1999/xhtml"
                    value_31 = value_35
                if value_31:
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
                    try:
                        value_38 = -(1.0)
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
            try:
                value_39 = local_t2p_l9927_f5be64b9cd_13
                return value_39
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

def fn_t2p_rt_browser_images_ts_dimension_2455__d42013da79(state, local_t2p_l9929_bed101c3a7_0) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_dimension_2455__d42013da79"
    with state._heap.frame(state, (local_t2p_l9929_bed101c3a7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l9929_bed101c3a7_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l9930_e242ab2a05_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l9930_e242ab2a05_5)
                    value_8 = value_7
                local_t2p_l9931_88830a608c_8 = value_8
                _roots.scopes[-1].append(local_t2p_l9931_88830a608c_8)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l9932_4980b6a934_9 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9933_30d4558398_10 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9934_1670375ecd_11 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_13 = local_t2p_l9932_4980b6a934_9
                        value_14 = local_t2p_l9931_88830a608c_8
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        value_16 = len(value_15.cells)
                        value_17 = int(value_16) & ((1 << 64) - 1)
                        value_18 = float(value_17)
                        value_19 = value_13 < value_18
                        value_20 = value_19
                        if value_19:
                            value_21 = local_t2p_l9931_88830a608c_8
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = local_t2p_l9932_4980b6a934_9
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
                            value_27 = value_26 == 32.0
                            value_28 = value_27
                            if not value_27:
                                value_29 = local_t2p_l9931_88830a608c_8
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                value_31 = local_t2p_l9932_4980b6a934_9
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
                                value_35 = value_34 == 9.0
                                value_28 = value_35
                            value_36 = value_28
                            if not value_28:
                                value_37 = local_t2p_l9931_88830a608c_8
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                value_39 = local_t2p_l9932_4980b6a934_9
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
                                value_43 = value_42 == 10.0
                                value_36 = value_43
                            value_44 = value_36
                            if not value_36:
                                value_45 = local_t2p_l9931_88830a608c_8
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                value_47 = local_t2p_l9932_4980b6a934_9
                                value_48 = value_47
                                if math.isnan(value_48):
                                    value_48 = 0
                                elif math.isinf(value_48):
                                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                else:
                                    value_48 = int(value_48)
                                value_49 = int(value_48) & ((1 << 64) - 1)
                                if value_49 < 0 or value_49 >= len(value_46.cells):
                                    raise PortableFault(1, None)
                                value_50 = value_46.cells[value_49].get()
                                value_51 = value_50 == 13.0
                                value_44 = value_51
                            value_52 = value_44
                            if not value_44:
                                value_53 = local_t2p_l9931_88830a608c_8
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                value_55 = local_t2p_l9932_4980b6a934_9
                                value_56 = value_55
                                if math.isnan(value_56):
                                    value_56 = 0
                                elif math.isinf(value_56):
                                    value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                else:
                                    value_56 = int(value_56)
                                value_57 = int(value_56) & ((1 << 64) - 1)
                                if value_57 < 0 or value_57 >= len(value_54.cells):
                                    raise PortableFault(1, None)
                                value_58 = value_54.cells[value_57].get()
                                value_59 = value_58 == 12.0
                                value_52 = value_59
                            value_20 = value_52
                        value_60 = value_20
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_60:
                        break
                    try:
                        try:
                            value_61 = local_t2p_l9932_4980b6a934_9
                            value_62 = value_61 + 1.0
                            local_t2p_l9932_4980b6a934_9 = value_62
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
                value_63 = local_t2p_l9932_4980b6a934_9
                value_64 = local_t2p_l9931_88830a608c_8
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = len(value_65.cells)
                value_67 = int(value_66) & ((1 << 64) - 1)
                value_68 = float(value_67)
                value_69 = value_63 < value_68
                value_70 = value_69
                if value_69:
                    value_71 = local_t2p_l9931_88830a608c_8
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71.get()
                    _stmt_stack[-1].append(value_72)
                    value_73 = local_t2p_l9932_4980b6a934_9
                    value_74 = value_73
                    if math.isnan(value_74):
                        value_74 = 0
                    elif math.isinf(value_74):
                        value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                    else:
                        value_74 = int(value_74)
                    value_75 = int(value_74) & ((1 << 64) - 1)
                    if value_75 < 0 or value_75 >= len(value_72.cells):
                        raise PortableFault(1, None)
                    value_76 = value_72.cells[value_75].get()
                    value_77 = value_76 == 43.0
                    value_70 = value_77
                if value_70:
                    try:
                        value_78 = local_t2p_l9932_4980b6a934_9
                        value_79 = value_78 + 1.0
                        local_t2p_l9932_4980b6a934_9 = value_79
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
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_80 = local_t2p_l9932_4980b6a934_9
                            value_81 = local_t2p_l9931_88830a608c_8
                            if value_81 is None:
                                raise PortableFault(1, None)
                            value_82 = value_81.get()
                            value_83 = len(value_82.cells)
                            value_84 = int(value_83) & ((1 << 64) - 1)
                            value_85 = float(value_84)
                            value_86 = value_80 < value_85
                            value_87 = value_86
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_87:
                            break
                        try:
                            try:
                                value_88 = local_t2p_l9931_88830a608c_8
                                if value_88 is None:
                                    raise PortableFault(1, None)
                                value_89 = value_88.get()
                                value_90 = local_t2p_l9932_4980b6a934_9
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
                                value_94 = value_93 - 48.0
                                local_t2p_l9935_c4d63ad7c5_94 = value_94
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_96 = local_t2p_l9935_c4d63ad7c5_94
                                value_97 = value_96 < 0.0
                                value_98 = value_97
                                if not value_97:
                                    value_99 = local_t2p_l9935_c4d63ad7c5_94
                                    value_100 = value_99 > 9.0
                                    value_98 = value_100
                                if value_98:
                                    with _roots.heap.statement_context:
                                        raise _Break()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_101 = local_t2p_l9934_1670375ecd_11
                                value_102 = value_101 + 1.0
                                local_t2p_l9934_1670375ecd_11 = value_102
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_103 = local_t2p_l9933_30d4558398_10
                                value_104 = value_103 * 10.0
                                value_105 = local_t2p_l9935_c4d63ad7c5_94
                                value_106 = value_104 + value_105
                                local_t2p_l9933_30d4558398_10 = value_106
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_107 = local_t2p_l9933_30d4558398_10
                                value_108 = value_107 > 2147483647.0
                                if value_108:
                                    try:
                                        return 0.0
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
                                value_109 = local_t2p_l9932_4980b6a934_9
                                value_110 = value_109 + 1.0
                                local_t2p_l9932_4980b6a934_9 = value_110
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
                value_111 = local_t2p_l9934_1670375ecd_11
                value_112 = value_111 == 0.0
                if value_112:
                    value_113 = 0.0
                else:
                    value_114 = local_t2p_l9933_30d4558398_10
                    value_113 = value_114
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

_linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016 = False
def fn_t2p_rt_browser_images_ts_width_2877____9c40372016(state, local_t2p_l9936_4b92fd56ee_0, local_t2p_l9937_0ddc3e7820_1, local_t2p_l9938_a6732355b1_2) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_width_2877____9c40372016"
    global _linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016 = True
    with state._heap.frame(state, (local_t2p_l9936_4b92fd56ee_0, local_t2p_l9937_0ddc3e7820_1, local_t2p_l9938_a6732355b1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9936_4b92fd56ee_0.get()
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
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l9937_0ddc3e7820_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9938_a6732355b1_2.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_11, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l9939_d02d1cb2f8_16 = value_16
                _roots.scopes[-1].append(local_t2p_l9939_d02d1cb2f8_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l9939_d02d1cb2f8_16
                value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                value_20 = value_19 == 4
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l9939_d02d1cb2f8_16
                        if value_21.tag != 4:
                            raise PortableFault(1, None)
                        value_22 = value_21._read(0)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = fn_t2p_rt_browser_images_ts_dimension_2455__d42013da79(state, value_23)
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
                value_25 = local_t2p_l9936_4b92fd56ee_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l9937_0ddc3e7820_1.get()
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_26, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l9940_1304ebd7d0_29 = value_29
                _roots.scopes[-1].append(local_t2p_l9940_1304ebd7d0_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l9938_a6732355b1_2.get()
                value_32 = value_31 == "width"
                if value_32:
                    value_34 = local_t2p_l9940_1304ebd7d0_29
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = (value_35._fields[5].get() if value_35._addressed & (1 << 5) else value_35._fields[5])
                    value_33 = value_36
                else:
                    value_37 = local_t2p_l9940_1304ebd7d0_29
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = (value_38._fields[6].get() if value_38._addressed & (1 << 6) else value_38._fields[6])
                    value_33 = value_39
                return value_33
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a = False
def fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, local_t2p_l9941_98c50534ea_0, local_t2p_l9942_f85e688bc3_1, local_t2p_l9943_a89b3c1ed4_2, local_t2p_l9944_c9cdcd4459_3) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_setDimension_31_851080887a"
    global _linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a, unit_4d89f1d7a209, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a = True
    with state._heap.frame(state, (local_t2p_l9941_98c50534ea_0, local_t2p_l9942_f85e688bc3_1, local_t2p_l9943_a89b3c1ed4_2, local_t2p_l9944_c9cdcd4459_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l9944_c9cdcd4459_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_7)
                local_t2p_l9945_5d273e6678_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l9945_5d273e6678_8
                value_11 = value_10 > 2147483647.0
                if value_11:
                    value_12 = 0.0
                else:
                    value_13 = local_t2p_l9945_5d273e6678_8
                    value_12 = value_13
                local_t2p_l9946_c4e2b4363a_13 = value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l9941_98c50534ea_0.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l9942_f85e688bc3_1.get()
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l9943_a89b3c1ed4_2.get()
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    try:
                        value_27 = local_t2p_l9946_c4e2b4363a_13
                        local_t2p_l9947_2fb549b889_27 = value_27
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l9947_2fb549b889_27
                    value_30 = value_29 == 0.0
                    if value_30:
                        value_31 = "0"
                    else:
                        value_32 = local_t2p_l9947_2fb549b889_27
                        value_33 = _roots.keep(_t2p_float_text(value_32, 64, "Decimal"))
                        value_31 = value_33
                    value_34 = _roots.keep(value_31)
                value_35 = "" + value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_22, value_24, value_26, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40 = False
def fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40(state, local_t2p_l9948_ec0da9a10e_0, local_t2p_l9949_deab8814d4_1) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40"
    global _linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40, unit_557cc4ea44b0, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40 = True
    with state._heap.frame(state, (local_t2p_l9948_ec0da9a10e_0, local_t2p_l9949_deab8814d4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l9949_deab8814d4_1.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[8].get() if value_4._addressed & (1 << 8) else value_4._fields[8])
                local_t2p_l9950_e8ff760928_5 = value_5
                _roots.scopes[-1].append(local_t2p_l9950_e8ff760928_5)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l9949_deab8814d4_1.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l9951_460a76537f_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l9951_460a76537f_12)
                    value_15 = value_14
                if value_7 is not None:
                    raise value_7
                value_8._cell(8).value = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l9952_960372de12_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l9952_960372de12_15
                            value_18 = local_t2p_l9950_e8ff760928_5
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
                                value_25 = local_t2p_l9950_e8ff760928_5
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l9952_960372de12_15
                                value_28 = value_27
                                if math.isnan(value_28):
                                    value_28 = 0
                                elif math.isinf(value_28):
                                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                else:
                                    value_28 = int(value_28)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                if value_29 < 0 or value_29 >= len(value_26.cells):
                                    raise PortableFault(1, None)
                                value_30 = value_26.cells[value_29].get()
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                                _stmt_stack[-1].append(value_32)
                                value_33 = _storage._copy_722c8d56560652(value_32, False)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_37 = local_t2p_l9948_ec0da9a10e_0.get()
                                        _stmt_stack[-1].append(value_37)
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                        _stmt_stack[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell("EncodingError")
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell("The source image cannot be decoded.")
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_42, value_43, value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _roots.keep(_Vector([value_46], 1))
                                        local_t2p_l9953_58a7de5f0f_47 = _roots.bind(_Cell(value_47))
                                    value_49 = _roots.keep(local_t2p_l9953_58a7de5f0f_47)
                                    value_50 = value_49
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_34, value_36, value_51)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_53 = local_t2p_l9952_960372de12_15
                                value_54 = value_53 + 1.0
                                local_t2p_l9952_960372de12_15 = value_54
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf = False
def fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf(state, local_t2p_l9954_a189286bcd_0, local_t2p_l9955_75cb27439f_1, local_t2p_l9956_1b21a0623f_2) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf"
    global _linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf = True
    with state._heap.frame(state, (local_t2p_l9954_a189286bcd_0, local_t2p_l9955_75cb27439f_1, local_t2p_l9956_1b21a0623f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9956_1b21a0623f_2.get()
                value_5 = value_4 != "src"
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l9954_a189286bcd_0.get()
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
                    value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l9955_75cb27439f_1.get()
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_14, value_16)
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
                    value_20 = value_19 != "img"
                    value_6 = value_20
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
                value_21 = local_t2p_l9954_a189286bcd_0.get()
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[6].get() if value_22._addressed & (1 << 6) else value_22._fields[6])
                value_24 = not (value_23)
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("t2p: image source changed after document retirement")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_25)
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
                value_27 = local_t2p_l9954_a189286bcd_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9955_75cb27439f_1.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_28, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l9957_2bb43c75b8_31 = value_31
                _roots.scopes[-1].append(local_t2p_l9957_2bb43c75b8_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l9954_a189286bcd_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9957_2bb43c75b8_31
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40(state, value_34, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = None
                try:
                    value_40 = local_t2p_l9957_2bb43c75b8_31
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_39 = value_41
                except PortableFault as value_42:
                    value_38 = value_42
                    value_39 = None
                value_43 = local_t2p_l9954_a189286bcd_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9955_75cb27439f_1.get()
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("src")
                _stmt_stack[-1].append(value_47)
                value_48 = fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, value_44, value_46, value_47)
                if value_38 is not None:
                    raise value_38
                value_39._cell(2).value = value_48
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = None
                try:
                    value_51 = local_t2p_l9957_2bb43c75b8_31
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    value_50 = value_52
                except PortableFault as value_53:
                    value_49 = value_53
                    value_50 = None
                if value_49 is not None:
                    raise value_49
                value_50._cell(3).value = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_54 = None
                try:
                    value_56 = local_t2p_l9957_2bb43c75b8_31
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    value_55 = value_57
                except PortableFault as value_58:
                    value_54 = value_58
                    value_55 = None
                if value_54 is not None:
                    raise value_54
                value_55._cell(5).value = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_59 = None
                try:
                    value_61 = local_t2p_l9957_2bb43c75b8_31
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                if value_59 is not None:
                    raise value_59
                value_60._cell(6).value = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_64 = None
                try:
                    value_66 = local_t2p_l9957_2bb43c75b8_31
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66.get()
                    value_65 = value_67
                except PortableFault as value_68:
                    value_64 = value_68
                    value_65 = None
                if value_64 is not None:
                    raise value_64
                value_65._cell(7).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_69 = None
                try:
                    value_71 = local_t2p_l9957_2bb43c75b8_31
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71.get()
                    value_70 = value_72
                except PortableFault as value_73:
                    value_69 = value_73
                    value_70 = None
                if value_69 is not None:
                    raise value_69
                value_70._cell(4).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l9954_a189286bcd_0.get()
                _stmt_stack[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = (value_75._fields[5].get() if value_75._addressed & (1 << 5) else value_75._fields[5])
                value_77 = value_76 >= 9007199254740991.0
                if value_77:
                    _stmt_stack.append([])
                    try:
                        value_78 = _Cell("t2p: image request identity exhausted")
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_78)
                        _stmt_stack[-1].append(value_79)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_80 = None
                try:
                    value_82 = local_t2p_l9954_a189286bcd_0.get()
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82.get()
                    value_81 = value_83
                except PortableFault as value_84:
                    value_80 = value_84
                    value_81 = None
                value_85 = local_t2p_l9954_a189286bcd_0.get()
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                value_87 = (value_86._fields[5].get() if value_86._addressed & (1 << 5) else value_86._fields[5])
                value_88 = value_87 + 1.0
                if value_80 is not None:
                    raise value_80
                value_81._cell(5).value = value_88
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_89 = None
                try:
                    value_91 = local_t2p_l9957_2bb43c75b8_31
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91.get()
                    value_90 = value_92
                except PortableFault as value_93:
                    value_89 = value_93
                    value_90 = None
                value_94 = local_t2p_l9954_a189286bcd_0.get()
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94.get()
                value_96 = (value_95._fields[5].get() if value_95._addressed & (1 << 5) else value_95._fields[5])
                if value_89 is not None:
                    raise value_89
                value_90._cell(1).value = value_96
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_97 = local_t2p_l9954_a189286bcd_0.get()
                        if value_97 is None:
                            raise PortableFault(1, None)
                        value_98 = value_97.get()
                        value_99 = (value_98._fields[5].get() if value_98._addressed & (1 << 5) else value_98._fields[5])
                        value_100 = local_t2p_l9955_75cb27439f_1.get()
                        value_101 = local_t2p_l9957_2bb43c75b8_31
                        if value_101 is None:
                            raise PortableFault(1, None)
                        value_102 = value_101.get()
                        value_103 = (value_102._fields[2].get() if value_102._addressed & (1 << 2) else value_102._fields[2])
                        value_104 = Type_t2p_rt_browser_images_ts_JsImageRequest__04760c6072(value_99, value_100, value_103)
                        local_t2p_l9958_f4a765cf42_104 = _roots.bind(_Cell(value_104))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_106 = _roots.keep(local_t2p_l9958_f4a765cf42_104)
                    value_107 = value_106
                local_t2p_l9959_7d715aaf17_107 = value_107
                _roots.scopes[-1].append(local_t2p_l9959_7d715aaf17_107)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_109 = local_t2p_l9954_a189286bcd_0.get()
                _stmt_stack[-1].append(value_109)
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109.get()
                _stmt_stack[-1].append(value_110)
                value_111 = (value_110._fields[3].get() if value_110._addressed & (1 << 3) else value_110._fields[3])
                _stmt_stack[-1].append(value_111)
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l9959_7d715aaf17_107
                value_114 = value_112.capacity
                try:
                    value_112.cells.append(_Cell(value_113))
                    value_115 = len(value_112.cells)
                    value_112.capacity = value_114 if value_115 <= value_114 else max(value_115, max(1, value_114 * 2))
                    if value_112.capacity != value_114:
                        value_112.owner = object()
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
                value_116 = local_t2p_l9954_a189286bcd_0.get()
                _stmt_stack[-1].append(value_116)
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                _stmt_stack[-1].append(value_117)
                value_118 = (value_117._fields[7].get() if value_117._addressed & (1 << 7) else value_117._fields[7])
                _stmt_stack[-1].append(value_118)
                value_119 = local_t2p_l9959_7d715aaf17_107
                if value_118 is None:
                    raise PortableFault(1, None)
                value_120 = value_118.invoke(value_119)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab = False
def fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab(state, local_t2p_l9960_1e90b3a9cc_0):
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab"
    global _linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab = True
    with state._heap.frame(state, (local_t2p_l9960_1e90b3a9cc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l9960_1e90b3a9cc_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_3)
                        with _roots.heap.scope_context:
                            try:
                                value_4 = _Vector([], 0)
                                local_t2p_l9961_7c1ae1fafa_4 = _roots.bind(_Cell(value_4))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_6 = _roots.keep(local_t2p_l9961_7c1ae1fafa_4)
                            value_7 = value_6
                        with _roots.heap.scope_context:
                            try:
                                value_8 = _Vector([], 0)
                                local_t2p_l9962_512c38cec8_8 = _roots.bind(_Cell(value_8))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_10 = _roots.keep(local_t2p_l9962_512c38cec8_8)
                            value_11 = value_10
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l9963_a542ab422f_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l9963_a542ab422f_12)
                            value_15 = value_14
                        def value_16():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9(state, _Cell(argument0))
                            def clone():
                                return value_16()
                            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9), (state, ))
                        value_17 = _roots.keep(value_16())
                        def value_18():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979(state, _Cell(argument0))
                            def clone():
                                return value_18()
                            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979), (state, ))
                        value_19 = _roots.keep(value_18())
                        value_20 = _roots.keep(Type_t2p_rt_browser_images_ts_JsBrowserImages_b3dbaa70df(value_2, value_3, value_7, value_11, value_15, 0.0, True, value_17, value_19))
                        local_t2p_l9964_18964034fc_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l9964_18964034fc_20)
                    value_23 = value_22
                local_t2p_l9965_b0a4fc03b6_23 = value_23
                _roots.scopes[-1].append(local_t2p_l9965_b0a4fc03b6_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l9960_1e90b3a9cc_0.get()
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                local_t2p_l9966_3bb57944b4_27 = value_27
                _roots.scopes[-1].append(local_t2p_l9966_3bb57944b4_27)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l9966_3bb57944b4_27
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("HTMLImageElement")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_30, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l9967_b6984b4ddf_33 = value_33
                _roots.scopes[-1].append(local_t2p_l9967_b6984b4ddf_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l9966_3bb57944b4_27
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("HTMLImageElement")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(False)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_36, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l9968_8a2adc6a7b_39 = value_39
                _roots.scopes[-1].append(local_t2p_l9968_8a2adc6a7b_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domImageC_08e182e283(state)
                _stmt_stack[-1].append(value_41)
                local_t2p_l9969_c9099f10c8_41 = value_41
                _roots.scopes[-1].append(local_t2p_l9969_c9099f10c8_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l9969_c9099f10c8_41
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9969_c9099f10c8_41
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _stmt_stack[-1].append(value_48)
                value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_51()
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db), (state, ))
                value_52 = _roots.keep(value_51())
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l9965_b0a4fc03b6_23
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l9966_3bb57944b4_27
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                def value_58(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_59 = capture0.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture1.get()
                        value_62 = _Cell(value_61)
                        return value_58(value_60, value_62)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d), (state, capture0, capture1,))
                value_63 = _roots.keep(value_58(value_55, value_57))
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l9969_c9099f10c8_41
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_46, value_50, value_53, value_64, value_68)
                _stmt_stack[-1].append(value_69)
                local_t2p_l9970_802667464b_69 = value_69
                _roots.scopes[-1].append(local_t2p_l9970_802667464b_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l9970_802667464b_69
                value_72 = _storage._read_tag_722c8d56560652(value_71, _roots.operands[-1])
                value_73 = value_72 == 7
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l9970_802667464b_69
                        if value_74.tag != 7:
                            raise PortableFault(1, None)
                        value_75 = value_74._read(0)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("prototype")
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l9967_b6984b4ddf_33
                        value_79 = _storage._copy_722c8d56560652(value_78, False)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(False)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(False)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(False)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_76, value_77, value_80, value_81, value_82, value_83)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_85 = None
                try:
                    value_87 = local_t2p_l9965_b0a4fc03b6_23
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87.get()
                    value_86 = value_88
                except PortableFault as value_89:
                    value_85 = value_89
                    value_86 = None
                value_90 = local_t2p_l9970_802667464b_69
                value_91 = _storage._copy_722c8d56560652(value_90, False)
                if value_85 is not None:
                    raise value_85
                value_86._cell(1).value = _storage._store_722c8d56560652(value_86._cell(1).value, value_91)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_92 = local_t2p_l9968_8a2adc6a7b_39
                value_93 = _storage._read_tag_722c8d56560652(value_92, _roots.operands[-1])
                value_94 = value_93 == 7
                if value_94:
                    with _roots.heap.scope_context:
                        try:
                            value_95 = local_t2p_l9968_8a2adc6a7b_39
                            if value_95.tag != 7:
                                raise PortableFault(1, None)
                            value_96 = value_95._read(0)
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.get()
                            value_98 = (value_97._fields[6].get() if value_97._addressed & (1 << 6) else value_97._fields[6])
                            value_99 = _storage._copy_bd2038ed2e069f(value_98, False)
                            local_t2p_l9971_b12d431788_99 = value_99
                            _roots.scopes[-1].append(local_t2p_l9971_b12d431788_99)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_101 = local_t2p_l9971_b12d431788_99
                            value_102 = _storage._read_tag_bd2038ed2e069f(value_101, _roots.operands[-1])
                            value_103 = value_102 == 10
                            if value_103:
                                _stmt_stack.append([])
                                try:
                                    value_104 = None
                                    try:
                                        value_106 = local_t2p_l9968_8a2adc6a7b_39
                                        if value_106.tag != 7:
                                            raise PortableFault(1, None)
                                        value_107 = value_106._read(0)
                                        _stmt_stack[-1].append(value_107)
                                        if value_107 is None:
                                            raise PortableFault(1, None)
                                        value_108 = value_107.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_105 = value_108
                                    except PortableFault as value_109:
                                        value_104 = value_109
                                        value_105 = None
                                    value_110 = local_t2p_l9971_b12d431788_99
                                    if value_110.tag != 10:
                                        raise PortableFault(1, None)
                                    value_111 = value_110._read(0)
                                    value_112 = value_111
                                    value_113 = local_t2p_l9971_b12d431788_99
                                    if value_113.tag != 10:
                                        raise PortableFault(1, None)
                                    value_114 = value_113._read(1)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = value_114
                                    _stmt_stack[-1].append(value_115)
                                    def value_116():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_116()
                                        return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5), (state, ))
                                    value_117 = _roots.keep(value_116())
                                    value_118 = value_117
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l9971_b12d431788_99
                                    if value_119.tag != 10:
                                        raise PortableFault(1, None)
                                    value_120 = value_119._read(3)
                                    value_121 = value_120
                                    value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_112, value_115, value_118, value_121,))
                                    _stmt_stack[-1].append(value_122)
                                    if value_104 is not None:
                                        raise value_104
                                    value_105._cell(6).value = _storage._store_bd2038ed2e069f(value_105._cell(6).value, value_122)
                                except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        value_123 = [_Cell(item) for item in ("alt", "src", "width", "height", "naturalWidth", "naturalHeight", "complete", "currentSrc",)]
                        value_124 = _Vector(value_123, 8)
                        local_t2p_l9972_847cd9c376_124 = _roots.bind(_Cell(value_124))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_126 = _roots.keep(local_t2p_l9972_847cd9c376_124)
                    value_127 = value_126
                local_t2p_l9973_95eaf662c9_127 = value_127
                _roots.scopes[-1].append(local_t2p_l9973_95eaf662c9_127)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l9974_6ba20927df_128 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_130 = local_t2p_l9974_6ba20927df_128
                            value_131 = local_t2p_l9973_95eaf662c9_127
                            if value_131 is None:
                                raise PortableFault(1, None)
                            value_132 = value_131.get()
                            value_133 = len(value_132.cells)
                            value_134 = int(value_133) & ((1 << 64) - 1)
                            value_135 = float(value_134)
                            value_136 = value_130 < value_135
                            value_137 = value_136
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_137:
                            break
                        try:
                            try:
                                value_138 = local_t2p_l9973_95eaf662c9_127
                                if value_138 is None:
                                    raise PortableFault(1, None)
                                value_139 = value_138.get()
                                value_140 = local_t2p_l9974_6ba20927df_128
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
                                local_t2p_l9975_efb6cad55b_143 = value_143
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_145 = local_t2p_l9967_b6984b4ddf_33
                                value_146 = _storage._copy_722c8d56560652(value_145, False)
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell("HTMLImageElement.prototype")
                                _stmt_stack[-1].append(value_148)
                                value_149 = local_t2p_l9975_efb6cad55b_143
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell("get")
                                _stmt_stack[-1].append(value_151)
                                value_152 = local_t2p_l9965_b0a4fc03b6_23
                                value_153 = _Cell(value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = local_t2p_l9975_efb6cad55b_143
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                def value_156(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_157 = capture0.get()
                                        value_158 = _Cell(value_157)
                                        value_159 = capture1.get()
                                        value_160 = _Cell(value_159)
                                        return value_156(value_158, value_160)
                                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046), (state, capture0, capture1,))
                                value_161 = _roots.keep(value_156(value_153, value_155))
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_147, value_148, value_150, value_151, value_162)
                                _stmt_stack[-1].append(value_163)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_164 = local_t2p_l9975_efb6cad55b_143
                                value_165 = value_164 == "alt"
                                value_166 = value_165
                                if not value_165:
                                    value_167 = local_t2p_l9975_efb6cad55b_143
                                    value_168 = value_167 == "src"
                                    value_166 = value_168
                                value_169 = value_166
                                if not value_166:
                                    value_170 = local_t2p_l9975_efb6cad55b_143
                                    value_171 = value_170 == "width"
                                    value_169 = value_171
                                value_172 = value_169
                                if not value_169:
                                    value_173 = local_t2p_l9975_efb6cad55b_143
                                    value_174 = value_173 == "height"
                                    value_172 = value_174
                                if value_172:
                                    with _roots.heap.statement_context:
                                        value_175 = local_t2p_l9967_b6984b4ddf_33
                                        value_176 = _storage._copy_722c8d56560652(value_175, False)
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = _Cell(value_176)
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = _Cell("HTMLImageElement.prototype")
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = local_t2p_l9975_efb6cad55b_143
                                        value_180 = _Cell(value_179)
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = _Cell("set")
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = local_t2p_l9965_b0a4fc03b6_23
                                        value_183 = _Cell(value_182)
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = local_t2p_l9966_3bb57944b4_27
                                        value_185 = _Cell(value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = local_t2p_l9975_efb6cad55b_143
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        def value_188(capture0, capture1, capture2):
                                            def invoke(argument3, argument4):
                                                return fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_189 = capture0.get()
                                                value_190 = _Cell(value_189)
                                                value_191 = capture1.get()
                                                value_192 = _Cell(value_191)
                                                value_193 = capture2.get()
                                                value_194 = _Cell(value_193)
                                                return value_188(value_190, value_192, value_194)
                                            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01), (state, capture0, capture1, capture2,))
                                        value_195 = _roots.keep(value_188(value_183, value_185, value_187))
                                        value_196 = _Cell(value_195)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_177, value_178, value_180, value_181, value_196)
                                        _stmt_stack[-1].append(value_197)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_198 = local_t2p_l9974_6ba20927df_128
                                value_199 = value_198 + 1.0
                                local_t2p_l9974_6ba20927df_128 = value_199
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
                value_200 = local_t2p_l9967_b6984b4ddf_33
                value_201 = _storage._copy_722c8d56560652(value_200, False)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell("HTMLImageElement.prototype")
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell("decode")
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell("value")
                _stmt_stack[-1].append(value_205)
                value_206 = local_t2p_l9965_b0a4fc03b6_23
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = local_t2p_l9966_3bb57944b4_27
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                def value_210(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_211 = capture0.get()
                        value_212 = _Cell(value_211)
                        value_213 = capture1.get()
                        value_214 = _Cell(value_213)
                        return value_210(value_212, value_214)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa), (state, capture0, capture1,))
                value_215 = _roots.keep(value_210(value_207, value_209))
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_202, value_203, value_204, value_205, value_216)
                _stmt_stack[-1].append(value_217)
            except (_Return, _Thrown) as _stmt_error:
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
                value_218 = local_t2p_l9966_3bb57944b4_27
                if value_218 is None:
                    raise PortableFault(1, None)
                value_219 = value_218.get()
                value_220 = (value_219._fields[0].get() if value_219._addressed & (1 << 0) else value_219._fields[0])
                if value_220 is None:
                    raise PortableFault(1, None)
                value_221 = value_220.get()
                value_222 = (value_221._fields[6].get() if value_221._addressed & (1 << 6) else value_221._fields[6])
                local_t2p_l9976_6d5c37baa6_222 = value_222
                _roots.scopes[-1].append(local_t2p_l9976_6d5c37baa6_222)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_224 = None
                try:
                    value_226 = local_t2p_l9966_3bb57944b4_27
                    if value_226 is None:
                        raise PortableFault(1, None)
                    value_227 = value_226.get()
                    _stmt_stack[-1].append(value_227)
                    value_228 = (value_227._fields[0].get() if value_227._addressed & (1 << 0) else value_227._fields[0])
                    _stmt_stack[-1].append(value_228)
                    if value_228 is None:
                        raise PortableFault(1, None)
                    value_229 = value_228.get()
                    _stmt_stack[-1].append(value_229)
                    value_225 = value_229
                except PortableFault as value_230:
                    value_224 = value_230
                    value_225 = None
                value_231 = local_t2p_l9965_b0a4fc03b6_23
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = local_t2p_l9976_6d5c37baa6_222
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                def value_235(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_236 = capture0.get()
                        value_237 = _Cell(value_236)
                        value_238 = capture1.get()
                        value_239 = value_238.clone() if value_238 is not None else None
                        value_240 = _Cell(value_239)
                        return value_235(value_237, value_240)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248), (state, capture0, capture1,))
                value_241 = _roots.keep(value_235(value_232, value_234))
                if value_224 is not None:
                    raise value_224
                value_225._cell(6).value = value_241
            except (_Return, _Thrown) as _stmt_error:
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
                value_242 = local_t2p_l9965_b0a4fc03b6_23
                _roots.operands[0].append(value_242)
                return value_242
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

_linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15 = False
def fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15(state, local_t2p_l9977_b32018a829_0, local_t2p_l9978_a6635bf0ea_1, local_t2p_l9979_ee11d5bb56_2, local_t2p_l9980_422a2135b4_3, local_t2p_l9981_91c699ab33_4, local_t2p_l9982_1e14d91b4f_5) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15"
    global _linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15 = True
    with state._heap.frame(state, (local_t2p_l9977_b32018a829_0, local_t2p_l9978_a6635bf0ea_1, local_t2p_l9979_ee11d5bb56_2, local_t2p_l9980_422a2135b4_3, local_t2p_l9981_91c699ab33_4, local_t2p_l9982_1e14d91b4f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9977_b32018a829_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                value_10 = not (value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("t2p: image completion after document retirement")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_11)
                        _stmt_stack[-1].append(value_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l9983_c8fc8c99d6_12 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_14 = local_t2p_l9983_c8fc8c99d6_12
                            value_15 = local_t2p_l9977_b32018a829_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = len(value_18.cells)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            value_21 = float(value_20)
                            value_22 = value_14 < value_21
                            value_23 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_23:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_24 = local_t2p_l9977_b32018a829_0.get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l9983_c8fc8c99d6_12
                                value_29 = value_28
                                if math.isnan(value_29):
                                    value_29 = 0
                                elif math.isinf(value_29):
                                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                else:
                                    value_29 = int(value_29)
                                value_30 = int(value_29) & ((1 << 64) - 1)
                                if value_30 < 0 or value_30 >= len(value_27.cells):
                                    raise PortableFault(1, None)
                                value_31 = value_27.cells[value_30].get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                value_34 = local_t2p_l9978_a6635bf0ea_1.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                                value_37 = value_33 == value_36
                                value_38 = value_37
                                if value_37:
                                    value_39 = local_t2p_l9977_b32018a829_0.get()
                                    _stmt_stack[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
                                    _stmt_stack[-1].append(value_41)
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l9983_c8fc8c99d6_12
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
                                    _stmt_stack[-1].append(value_46)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                    value_49 = local_t2p_l9978_a6635bf0ea_1.get()
                                    _stmt_stack[-1].append(value_49)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                                    value_52 = value_48 == value_51
                                    value_38 = value_52
                                value_53 = value_38
                                if value_38:
                                    value_54 = local_t2p_l9977_b32018a829_0.get()
                                    _stmt_stack[-1].append(value_54)
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = (value_55._fields[3].get() if value_55._addressed & (1 << 3) else value_55._fields[3])
                                    _stmt_stack[-1].append(value_56)
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l9983_c8fc8c99d6_12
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
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
                                    value_64 = local_t2p_l9978_a6635bf0ea_1.get()
                                    _stmt_stack[-1].append(value_64)
                                    if value_64 is None:
                                        raise PortableFault(1, None)
                                    value_65 = value_64.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                                    value_67 = value_63 == value_66
                                    value_53 = value_67
                                if value_53:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_68():
                                                nonlocal local_t2p_l9983_c8fc8c99d6_12
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_69 = _Vector([], 0)
                                                        local_t2p_l9984_270179a5e7_69 = _roots.bind(_Cell(value_69))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_71 = _roots.keep(local_t2p_l9984_270179a5e7_69)
                                                    value_72 = value_71
                                                return value_72
                                            value_73 = _roots.keep(value_68())
                                            local_t2p_l9985_2ad50a3b7a_73 = _roots.bind(_Cell(value_73))
                                        with _roots.heap.statement_context:
                                            def value_75():
                                                nonlocal local_t2p_l9983_c8fc8c99d6_12
                                                try:
                                                    local_t2p_l9986_6f12282526_75 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_77 = local_t2p_l9986_6f12282526_75
                                                            value_78 = local_t2p_l9977_b32018a829_0.get()
                                                            if value_78 is None:
                                                                raise PortableFault(1, None)
                                                            value_79 = value_78.get()
                                                            value_80 = (value_79._fields[3].get() if value_79._addressed & (1 << 3) else value_79._fields[3])
                                                            if value_80 is None:
                                                                raise PortableFault(1, None)
                                                            value_81 = value_80.get()
                                                            value_82 = len(value_81.cells)
                                                            value_83 = int(value_82) & ((1 << 64) - 1)
                                                            value_84 = float(value_83)
                                                            value_85 = value_77 < value_84
                                                            value_86 = value_85
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_86:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_87 = local_t2p_l9986_6f12282526_75
                                                                value_88 = local_t2p_l9983_c8fc8c99d6_12
                                                                value_89 = value_87 != value_88
                                                                if value_89:
                                                                    with _roots.heap.statement_context:
                                                                        value_90 = local_t2p_l9985_2ad50a3b7a_73.get()
                                                                        _stmt_stack[-1].append(value_90)
                                                                        if value_90 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_91 = value_90.get()
                                                                        _stmt_stack[-1].append(value_91)
                                                                        value_92 = local_t2p_l9977_b32018a829_0.get()
                                                                        _stmt_stack[-1].append(value_92)
                                                                        if value_92 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_93 = value_92.get()
                                                                        _stmt_stack[-1].append(value_93)
                                                                        value_94 = (value_93._fields[3].get() if value_93._addressed & (1 << 3) else value_93._fields[3])
                                                                        _stmt_stack[-1].append(value_94)
                                                                        if value_94 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_95 = value_94.get()
                                                                        _stmt_stack[-1].append(value_95)
                                                                        value_96 = local_t2p_l9986_6f12282526_75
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
                                                                        _stmt_stack[-1].append(value_99)
                                                                        value_100 = value_91.capacity
                                                                        try:
                                                                            value_91.cells.append(_Cell(value_99))
                                                                            value_101 = len(value_91.cells)
                                                                            value_91.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                                                                            if value_91.capacity != value_100:
                                                                                value_91.owner = object()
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
                                                                value_102 = local_t2p_l9986_6f12282526_75
                                                                value_103 = value_102 + 1.0
                                                                local_t2p_l9986_6f12282526_75 = value_103
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_75()
                                        try:
                                            value_104 = None
                                            try:
                                                value_106 = local_t2p_l9977_b32018a829_0.get()
                                                if value_106 is None:
                                                    raise PortableFault(1, None)
                                                value_107 = value_106.get()
                                                value_105 = value_107
                                            except PortableFault as value_108:
                                                value_104 = value_108
                                                value_105 = None
                                            value_109 = local_t2p_l9985_2ad50a3b7a_73.get()
                                            if value_104 is not None:
                                                raise value_104
                                            value_105._cell(3).value = value_109
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_110 = local_t2p_l9980_422a2135b4_3.get()
                                            value_111 = value_110 < 0.0
                                            value_112 = value_111
                                            if not value_111:
                                                value_113 = local_t2p_l9981_91c699ab33_4.get()
                                                value_114 = value_113 < 0.0
                                                value_112 = value_114
                                            value_115 = value_112
                                            if not value_112:
                                                value_116 = local_t2p_l9980_422a2135b4_3.get()
                                                if 1.0 == 0.0:
                                                    value_117 = float('nan')
                                                else:
                                                    try:
                                                        value_117 = math.fmod(value_116, 1.0)
                                                    except ValueError:
                                                        value_117 = float('nan')
                                                value_118 = value_117 != 0.0
                                                value_115 = value_118
                                            value_119 = value_115
                                            if not value_115:
                                                value_120 = local_t2p_l9981_91c699ab33_4.get()
                                                if 1.0 == 0.0:
                                                    value_121 = float('nan')
                                                else:
                                                    try:
                                                        value_121 = math.fmod(value_120, 1.0)
                                                    except ValueError:
                                                        value_121 = float('nan')
                                                value_122 = value_121 != 0.0
                                                value_119 = value_122
                                            value_123 = value_119
                                            if not value_119:
                                                value_124 = local_t2p_l9982_1e14d91b4f_5.get()
                                                value_125 = value_124
                                                if value_124:
                                                    value_126 = local_t2p_l9980_422a2135b4_3.get()
                                                    value_127 = value_126 == 0.0
                                                    value_128 = value_127
                                                    if not value_127:
                                                        value_129 = local_t2p_l9981_91c699ab33_4.get()
                                                        value_130 = value_129 == 0.0
                                                        value_128 = value_130
                                                    value_125 = value_128
                                                value_123 = value_125
                                            if value_123:
                                                def value_131():
                                                    nonlocal local_t2p_l9983_c8fc8c99d6_12
                                                    with _roots.heap.statement_context:
                                                        value_132 = _Cell("t2p: invalid native image completion dimensions")
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                value_131()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_134 = local_t2p_l9977_b32018a829_0.get()
                                            _stmt_stack[-1].append(value_134)
                                            if value_134 is None:
                                                raise PortableFault(1, None)
                                            value_135 = value_134.get()
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = (value_135._fields[4].get() if value_135._addressed & (1 << 4) else value_135._fields[4])
                                            _stmt_stack[-1].append(value_136)
                                            if value_136 is None:
                                                raise PortableFault(1, None)
                                            value_137 = value_136.get()
                                            _stmt_stack[-1].append(value_137)
                                            def value_138():
                                                nonlocal local_t2p_l9983_c8fc8c99d6_12
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_139 = local_t2p_l9978_a6635bf0ea_1.get()
                                                        value_140 = local_t2p_l9979_ee11d5bb56_2.get()
                                                        value_141 = local_t2p_l9980_422a2135b4_3.get()
                                                        value_142 = local_t2p_l9981_91c699ab33_4.get()
                                                        value_143 = local_t2p_l9982_1e14d91b4f_5.get()
                                                        value_144 = Type_t2p_rt_browser_images_ts_ImageCompletion_281b8f366f(value_139, value_140, value_141, value_142, value_143)
                                                        local_t2p_l9987_209f6dc9d6_144 = _roots.bind(_Cell(value_144))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_146 = _roots.keep(local_t2p_l9987_209f6dc9d6_144)
                                                    value_147 = value_146
                                                return value_147
                                            value_148 = _roots.keep(value_138())
                                            value_149 = value_137.capacity
                                            try:
                                                value_137.cells.append(_Cell(value_148))
                                                value_150 = len(value_137.cells)
                                                value_137.capacity = value_149 if value_150 <= value_149 else max(value_150, max(1, value_149 * 2))
                                                if value_137.capacity != value_149:
                                                    value_137.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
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
                                value_151 = local_t2p_l9983_c8fc8c99d6_12
                                value_152 = value_151 + 1.0
                                local_t2p_l9983_c8fc8c99d6_12 = value_152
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
                value_153 = _Cell("t2p: image completion has no pending request")
                _stmt_stack[-1].append(value_153)
                value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_153)
                _stmt_stack[-1].append(value_154)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_images_ts_jsBrowserImageT_37c0040d85(state, local_t2p_l9988_6017defe51_0) -> bool:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImageT_37c0040d85"
    with state._heap.frame(state, (local_t2p_l9988_6017defe51_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l9988_6017defe51_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 == 0.0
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
                value_10 = local_t2p_l9988_6017defe51_0.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = 0.0
                if math.isnan(value_14):
                    value_14 = 0
                elif math.isinf(value_14):
                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                else:
                    value_14 = int(value_14)
                value_15 = int(value_14) & ((1 << 64) - 1)
                if value_15 < 0 or value_15 >= len(value_13.cells):
                    raise PortableFault(1, None)
                value_16 = value_13.cells[value_15].get()
                local_t2p_l9989_e94dbf540a_16 = value_16
                _roots.scopes[-1].append(local_t2p_l9989_e94dbf540a_16)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l9990_bc93a18985_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l9990_bc93a18985_18)
                    value_21 = value_20
                local_t2p_l9991_488c03e9bc_21 = value_21
                _roots.scopes[-1].append(local_t2p_l9991_488c03e9bc_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l9992_f3d16de50a_22 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_24 = local_t2p_l9992_f3d16de50a_22
                            value_25 = local_t2p_l9988_6017defe51_0.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = (value_26._fields[4].get() if value_26._addressed & (1 << 4) else value_26._fields[4])
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_24 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l9991_488c03e9bc_21
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l9988_6017defe51_0.get()
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
                                _stmt_stack[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l9992_f3d16de50a_22
                                value_41 = value_40
                                if math.isnan(value_41):
                                    value_41 = 0
                                elif math.isinf(value_41):
                                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                else:
                                    value_41 = int(value_41)
                                value_42 = int(value_41) & ((1 << 64) - 1)
                                if value_42 < 0 or value_42 >= len(value_39.cells):
                                    raise PortableFault(1, None)
                                value_43 = value_39.cells[value_42].get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = value_35.capacity
                                try:
                                    value_35.cells.append(_Cell(value_43))
                                    value_45 = len(value_35.cells)
                                    value_35.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                                    if value_35.capacity != value_44:
                                        value_35.owner = object()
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
                                value_46 = local_t2p_l9992_f3d16de50a_22
                                value_47 = value_46 + 1.0
                                local_t2p_l9992_f3d16de50a_22 = value_47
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
                value_48 = None
                try:
                    value_50 = local_t2p_l9988_6017defe51_0.get()
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50.get()
                    value_49 = value_51
                except PortableFault as value_52:
                    value_48 = value_52
                    value_49 = None
                value_53 = local_t2p_l9991_488c03e9bc_21
                if value_48 is not None:
                    raise value_48
                value_49._cell(4).value = value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l9988_6017defe51_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l9989_e94dbf540a_16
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
                value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_55, value_61)
                _stmt_stack[-1].append(value_62)
                local_t2p_l9993_4e3a1dcb6f_62 = value_62
                _roots.scopes[-1].append(local_t2p_l9993_4e3a1dcb6f_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l9993_4e3a1dcb6f_62
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                value_67 = local_t2p_l9989_e94dbf540a_16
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
                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                value_72 = value_66 != value_71
                if value_72:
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
                value_73 = None
                try:
                    value_75 = local_t2p_l9993_4e3a1dcb6f_62
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    value_74 = value_76
                except PortableFault as value_77:
                    value_73 = value_77
                    value_74 = None
                if value_73 is not None:
                    raise value_73
                value_74._cell(4).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_78 = None
                try:
                    value_80 = local_t2p_l9993_4e3a1dcb6f_62
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80.get()
                    value_79 = value_81
                except PortableFault as value_82:
                    value_78 = value_82
                    value_79 = None
                value_83 = local_t2p_l9989_e94dbf540a_16
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                value_85 = (value_84._fields[4].get() if value_84._addressed & (1 << 4) else value_84._fields[4])
                value_86 = not (value_85)
                if value_78 is not None:
                    raise value_78
                value_79._cell(7).value = value_86
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_87 = None
                try:
                    value_89 = local_t2p_l9993_4e3a1dcb6f_62
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89.get()
                    value_88 = value_90
                except PortableFault as value_91:
                    value_87 = value_91
                    value_88 = None
                value_92 = local_t2p_l9989_e94dbf540a_16
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                if value_87 is not None:
                    raise value_87
                value_88._cell(3).value = value_94
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = None
                try:
                    value_97 = local_t2p_l9993_4e3a1dcb6f_62
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_98 = value_97.get()
                    _stmt_stack[-1].append(value_98)
                    value_96 = value_98
                except PortableFault as value_99:
                    value_95 = value_99
                    value_96 = None
                value_100 = local_t2p_l9989_e94dbf540a_16
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100.get()
                _stmt_stack[-1].append(value_101)
                value_102 = (value_101._fields[4].get() if value_101._addressed & (1 << 4) else value_101._fields[4])
                if value_102:
                    value_104 = local_t2p_l9989_e94dbf540a_16
                    if value_104 is None:
                        raise PortableFault(1, None)
                    value_105 = value_104.get()
                    _stmt_stack[-1].append(value_105)
                    value_106 = (value_105._fields[2].get() if value_105._addressed & (1 << 2) else value_105._fields[2])
                    value_103 = value_106
                else:
                    value_103 = 0.0
                if value_95 is not None:
                    raise value_95
                value_96._cell(5).value = value_103
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_107 = None
                try:
                    value_109 = local_t2p_l9993_4e3a1dcb6f_62
                    if value_109 is None:
                        raise PortableFault(1, None)
                    value_110 = value_109.get()
                    _stmt_stack[-1].append(value_110)
                    value_108 = value_110
                except PortableFault as value_111:
                    value_107 = value_111
                    value_108 = None
                value_112 = local_t2p_l9989_e94dbf540a_16
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112.get()
                _stmt_stack[-1].append(value_113)
                value_114 = (value_113._fields[4].get() if value_113._addressed & (1 << 4) else value_113._fields[4])
                if value_114:
                    value_116 = local_t2p_l9989_e94dbf540a_16
                    if value_116 is None:
                        raise PortableFault(1, None)
                    value_117 = value_116.get()
                    _stmt_stack[-1].append(value_117)
                    value_118 = (value_117._fields[3].get() if value_117._addressed & (1 << 3) else value_117._fields[3])
                    value_115 = value_118
                else:
                    value_115 = 0.0
                if value_107 is not None:
                    raise value_107
                value_108._cell(6).value = value_115
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = local_t2p_l9988_6017defe51_0.get()
                _stmt_stack[-1].append(value_119)
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                _stmt_stack[-1].append(value_120)
                value_121 = (value_120._fields[0].get() if value_120._addressed & (1 << 0) else value_120._fields[0])
                _stmt_stack[-1].append(value_121)
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121.get()
                _stmt_stack[-1].append(value_122)
                value_123 = (value_122._fields[6].get() if value_122._addressed & (1 << 6) else value_122._fields[6])
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l9988_6017defe51_0.get()
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l9989_e94dbf540a_16
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l9993_4e3a1dcb6f_62
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                def value_130(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79(state, capture0, capture1, capture2)
                    def clone():
                        value_131 = capture0.get()
                        value_132 = _Cell(value_131)
                        value_133 = capture1.get()
                        value_134 = _Cell(value_133)
                        value_135 = capture2.get()
                        value_136 = _Cell(value_135)
                        return value_130(value_132, value_134, value_136)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79), (state, capture0, capture1, capture2,))
                value_137 = _roots.keep(value_130(value_125, value_127, value_129))
                if value_123 is None:
                    raise PortableFault(1, None)
                value_138 = value_123.invoke(value_137)
                _stmt_stack[-1].append(value_138)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_images_ts_jsBrowserImages_9baaf076e7(state, local_t2p_l9994_cd6e6e572f_0) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImages_9baaf076e7"
    with state._heap.frame(state, (local_t2p_l9994_cd6e6e572f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l9994_cd6e6e572f_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(6).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l9994_cd6e6e572f_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l9995_17e9e7bcae_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l9995_17e9e7bcae_12)
                    value_15 = value_14
                if value_7 is not None:
                    raise value_7
                value_8._cell(2).value = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = None
                try:
                    value_18 = local_t2p_l9994_cd6e6e572f_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l9996_1d63bb1be5_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l9996_1d63bb1be5_21)
                    value_24 = value_23
                if value_16 is not None:
                    raise value_16
                value_17._cell(3).value = value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_27 = local_t2p_l9994_cd6e6e572f_0.get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                with _roots.heap.scope_context:
                    try:
                        value_30 = _Vector([], 0)
                        local_t2p_l9997_daba96127b_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l9997_daba96127b_30)
                    value_33 = value_32
                if value_25 is not None:
                    raise value_25
                value_26._cell(4).value = value_33
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8 = False
def fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, local_t2p_l9998_f4bca07cb5_0) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8"
    global _linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8 = True
    with state._heap.frame(state, (local_t2p_l9998_f4bca07cb5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l9998_f4bca07cb5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                if value_4:
                    try:
                        value_5 = local_t2p_l9998_f4bca07cb5_0.get()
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
                value_7 = _Cell("t2p: image catalog text missing")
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

_linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476 = False
def fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476(state, local_t2p_l9999_fb13b37a78_0) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476"
    global _linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476 = True
    with state._heap.frame(state, (local_t2p_l9999_fb13b37a78_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l9999_fb13b37a78_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 3
                if value_4:
                    try:
                        value_5 = local_t2p_l9999_fb13b37a78_0.get()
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
                value_7 = _Cell("t2p: image catalog dimension missing")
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

_linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f = False
def fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f(state, local_t2p_l10000_3951375c97_0, local_t2p_l10001_5cbef794c0_1):
    "Generated function: fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f"
    global _linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f = True
    with state._heap.frame(state, (local_t2p_l10000_3951375c97_0, local_t2p_l10001_5cbef794c0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l10002_2b67838b50_2 = 0.0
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
                            value_4 = local_t2p_l10002_2b67838b50_2
                            value_5 = local_t2p_l10000_3951375c97_0.get()
                            _stmt_stack[-1].append(value_5)
                            value_6 = _storage._copy_722c8d56560652(value_5, False)
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_7)
                            value_9 = value_4 < value_8
                            value_10 = value_9
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_11 = local_t2p_l10000_3951375c97_0.get()
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = _Cell(value_12)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = local_t2p_l10002_2b67838b50_2
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_13, value_15)
                                    _stmt_stack[-1].append(value_16)
                                    local_t2p_l10003_0da41068ed_16 = _roots.bind(_Cell(value_16))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l10001_5cbef794c0_1.get()
                                    value_19 = local_t2p_l10003_0da41068ed_16.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _storage._copy_722c8d56560652(value_19, False)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell("request")
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_24)
                                    value_26 = value_18 == value_25
                                    value_27 = value_26
                                    if not value_26:
                                        value_28 = local_t2p_l10001_5cbef794c0_1.get()
                                        value_29 = local_t2p_l10003_0da41068ed_16.get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _Cell("url")
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_34)
                                        value_36 = value_28 == value_35
                                        value_27 = value_36
                                    if value_27:
                                        def value_37():
                                            nonlocal local_t2p_l10002_2b67838b50_2
                                            with _roots.heap.statement_context:
                                                value_38 = local_t2p_l10003_0da41068ed_16.get()
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = _storage._copy_722c8d56560652(value_38, False)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_40 = local_t2p_l10002_2b67838b50_2
                                value_41 = value_40 + 1.0
                                local_t2p_l10002_2b67838b50_2 = value_41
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
                value_42 = local_t2p_l10001_5cbef794c0_1.get()
                value_43 = "t2p: image resource is outside the bound static catalog: " + value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_44)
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

def fn_t2p_rt_browser_images_ts_jsBrowserImageC_480e39a651(state, local_t2p_l10004_524315ea6b_0, local_t2p_l10005_6a3e45888f_1) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImageC_480e39a651"
    with state._heap.frame(state, (local_t2p_l10004_524315ea6b_0, local_t2p_l10005_6a3e45888f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l10004_524315ea6b_0.get()
                    _stmt_stack[-1].append(value_5)
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    _stmt_stack[-1].append(value_6)
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l10005_6a3e45888f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _storage._copy_722c8d56560652(value_12, True)
                        value_14 = _Cell(value_13)
                        return value_11(value_14)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c), (state, capture0,))
                value_15 = _roots.keep(value_11(value_10))
                if value_3 is not None:
                    raise value_3
                value_4._cell(8).value = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = None
                try:
                    value_18 = local_t2p_l10004_524315ea6b_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                value_21 = local_t2p_l10004_524315ea6b_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l10005_6a3e45888f_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture1.get()
                        value_30 = _storage._copy_722c8d56560652(value_29, True)
                        value_31 = _Cell(value_30)
                        return value_26(value_28, value_31)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac), (state, capture0, capture1,))
                value_32 = _roots.keep(value_26(value_22, value_25))
                if value_16 is not None:
                    raise value_16
                value_17._cell(7).value = value_32
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9(state, local_t2p_l10006_13fc0f2d3c_0) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9"
    with state._heap.frame(state, (local_t2p_l10006_13fc0f2d3c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979(state, local_t2p_l10007_fee7bfe55d_0) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979 = True
    with state._heap.frame(state, (local_t2p_l10007_fee7bfe55d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: relative image URL needs its original document base/resource owner")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_2)
                _stmt_stack[-1].append(value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db(state, local_t2p_l10008_202e7af225_0, local_t2p_l10009_4fb56220fe_1):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db = True
    with state._heap.frame(state, (local_t2p_l10008_202e7af225_0, local_t2p_l10009_4fb56220fe_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'Image': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d(state, local_t2p_l10010_9e9912cac3_0, local_t2p_l10011_11798f5644_1, local_t2p_l10012_bb4fd76dcd_2, local_t2p_l10013_2b79b0de21_3):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d, unit_557cc4ea44b0, unit_aae94d9c4648
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d = True
    with state._heap.frame(state, (local_t2p_l10010_9e9912cac3_0, local_t2p_l10011_11798f5644_1, local_t2p_l10012_bb4fd76dcd_2, local_t2p_l10013_2b79b0de21_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10011_11798f5644_1.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("img")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("http://www.w3.org/1999/xhtml")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6(state, value_8, value_9, value_10)
                local_t2p_l10014_a784addf44_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l10011_11798f5644_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l10014_a784addf44_11
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l10015_14d4c11b2d_17 = value_17
                _roots.scopes[-1].append(local_t2p_l10015_14d4c11b2d_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10013_2b79b0de21_3.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_23 > 0.0
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l10010_9e9912cac3_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l10014_a784addf44_11
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("width")
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l10013_2b79b0de21_3.get()
                        _stmt_stack[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = 0.0
                        if math.isnan(value_32):
                            value_32 = 0
                        elif math.isinf(value_32):
                            value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                        else:
                            value_32 = int(value_32)
                        value_33 = int(value_32) & ((1 << 64) - 1)
                        if value_33 < 0 or value_33 >= len(value_31.cells):
                            raise PortableFault(1, None)
                        value_34 = value_31.cells[value_33].get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, value_26, value_28, value_29, value_36)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l10013_2b79b0de21_3.get()
                _stmt_stack[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _stmt_stack[-1].append(value_39)
                value_40 = len(value_39.cells)
                value_41 = int(value_40) & ((1 << 64) - 1)
                value_42 = float(value_41)
                value_43 = value_42 > 1.0
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l10010_9e9912cac3_0.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l10014_a784addf44_11
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("height")
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l10013_2b79b0de21_3.get()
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
                        value_56 = fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, value_45, value_47, value_48, value_55)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l10015_14d4c11b2d_17
                value_58 = _storage._copy_722c8d56560652(value_57, False)
                _roots.operands[0].append(value_58)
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5(state, local_t2p_l10016_0579901475_0, local_t2p_l10017_1849bbce52_1):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5 = True
    with state._heap.frame(state, (local_t2p_l10016_0579901475_0, local_t2p_l10017_1849bbce52_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'HTMLImageElement': Illegal constructor")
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046(state, local_t2p_l10018_d6f694f71e_0, local_t2p_l10019_6deff3b298_1, local_t2p_l10020_1f9226723c_2, local_t2p_l10021_b7f2bb8b50_3):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046 = True
    with state._heap.frame(state, (local_t2p_l10018_d6f694f71e_0, local_t2p_l10019_6deff3b298_1, local_t2p_l10020_1f9226723c_2, local_t2p_l10021_b7f2bb8b50_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10018_d6f694f71e_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10020_1f9226723c_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, value_6, value_9)
                local_t2p_l10022_de08e5a228_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l10018_d6f694f71e_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l10022_de08e5a228_10
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l10023_0ba0599160_16 = value_16
                _roots.scopes[-1].append(local_t2p_l10023_0ba0599160_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l10019_6deff3b298_1.get()
                value_19 = value_18 == "alt"
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l10018_d6f694f71e_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l10022_de08e5a228_10
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("alt")
                        _stmt_stack[-1].append(value_24)
                        value_25 = fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, value_21, value_23, value_24)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_26)
                        _stmt_stack[-1].append(value_27)
                        _roots.operands[0].append(value_27)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l10019_6deff3b298_1.get()
                value_29 = value_28 == "src"
                if value_29:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l10018_d6f694f71e_0.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l10022_de08e5a228_10
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("src")
                            _stmt_stack[-1].append(value_34)
                            value_35 = fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, value_31, value_33, value_34)
                            local_t2p_l10024_5d7d12f124_35 = value_35
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_37 = local_t2p_l10024_5d7d12f124_35
                                    value_38 = value_37.encode('utf-16-le')
                                    def value_39(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_40 = value_39(value_38)
                                    local_t2p_l10025_762198bc9a_40 = _roots.bind(_Cell(value_40))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_42 = _roots.keep(local_t2p_l10025_762198bc9a_40)
                                value_43 = value_42
                            local_t2p_l10026_01f51d0649_43 = value_43
                            _roots.scopes[-1].append(local_t2p_l10026_01f51d0649_43)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_45 = local_t2p_l10024_5d7d12f124_35
                            value_46 = value_45 == ""
                            value_47 = value_46
                            if not value_46:
                                value_48 = local_t2p_l10026_01f51d0649_43
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = len(value_49.cells)
                                value_51 = int(value_50) & ((1 << 64) - 1)
                                value_52 = float(value_51)
                                value_53 = value_52 >= 5.0
                                value_54 = value_53
                                if value_53:
                                    value_55 = local_t2p_l10026_01f51d0649_43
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
                                    value_60 = value_59 == 100.0
                                    value_54 = value_60
                                value_61 = value_54
                                if value_54:
                                    value_62 = local_t2p_l10026_01f51d0649_43
                                    if value_62 is None:
                                        raise PortableFault(1, None)
                                    value_63 = value_62.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = 1.0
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
                                    value_67 = value_66 == 97.0
                                    value_61 = value_67
                                value_68 = value_61
                                if value_61:
                                    value_69 = local_t2p_l10026_01f51d0649_43
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = 2.0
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
                                    value_74 = value_73 == 116.0
                                    value_68 = value_74
                                value_75 = value_68
                                if value_68:
                                    value_76 = local_t2p_l10026_01f51d0649_43
                                    if value_76 is None:
                                        raise PortableFault(1, None)
                                    value_77 = value_76.get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = 3.0
                                    if math.isnan(value_78):
                                        value_78 = 0
                                    elif math.isinf(value_78):
                                        value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                    else:
                                        value_78 = int(value_78)
                                    value_79 = int(value_78) & ((1 << 64) - 1)
                                    if value_79 < 0 or value_79 >= len(value_77.cells):
                                        raise PortableFault(1, None)
                                    value_80 = value_77.cells[value_79].get()
                                    value_81 = value_80 == 97.0
                                    value_75 = value_81
                                value_82 = value_75
                                if value_75:
                                    value_83 = local_t2p_l10026_01f51d0649_43
                                    if value_83 is None:
                                        raise PortableFault(1, None)
                                    value_84 = value_83.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = 4.0
                                    if math.isnan(value_85):
                                        value_85 = 0
                                    elif math.isinf(value_85):
                                        value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                                    else:
                                        value_85 = int(value_85)
                                    value_86 = int(value_85) & ((1 << 64) - 1)
                                    if value_86 < 0 or value_86 >= len(value_84.cells):
                                        raise PortableFault(1, None)
                                    value_87 = value_84.cells[value_86].get()
                                    value_88 = value_87 == 58.0
                                    value_82 = value_88
                                value_47 = value_82
                            if value_47:
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l10024_5d7d12f124_35
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    _roots.operands[0].append(value_91)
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
                        _stmt_stack.append([])
                        try:
                            value_92 = local_t2p_l10018_d6f694f71e_0.get()
                            _stmt_stack[-1].append(value_92)
                            if value_92 is None:
                                raise PortableFault(1, None)
                            value_93 = value_92.get()
                            _stmt_stack[-1].append(value_93)
                            value_94 = (value_93._fields[8].get() if value_93._addressed & (1 << 8) else value_93._fields[8])
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l10024_5d7d12f124_35
                            if value_94 is None:
                                raise PortableFault(1, None)
                            value_96 = value_94.invoke(value_95)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_97)
                            _stmt_stack[-1].append(value_98)
                            _roots.operands[0].append(value_98)
                            return value_98
                        except (_Return, _Thrown) as _stmt_error:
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
                value_99 = local_t2p_l10019_6deff3b298_1.get()
                value_100 = value_99 == "width"
                value_101 = value_100
                if not value_100:
                    value_102 = local_t2p_l10019_6deff3b298_1.get()
                    value_103 = value_102 == "height"
                    value_101 = value_103
                if value_101:
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l10018_d6f694f71e_0.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l10022_de08e5a228_10
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l10019_6deff3b298_1.get()
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = fn_t2p_rt_browser_images_ts_width_2877____9c40372016(state, value_105, value_107, value_109)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_111)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_113 = local_t2p_l10019_6deff3b298_1.get()
                value_114 = value_113 == "naturalWidth"
                value_115 = value_114
                if not value_114:
                    value_116 = local_t2p_l10019_6deff3b298_1.get()
                    value_117 = value_116 == "naturalHeight"
                    value_115 = value_117
                if value_115:
                    _stmt_stack.append([])
                    try:
                        value_118 = local_t2p_l10019_6deff3b298_1.get()
                        value_119 = value_118 == "naturalWidth"
                        if value_119:
                            value_121 = local_t2p_l10023_0ba0599160_16
                            if value_121 is None:
                                raise PortableFault(1, None)
                            value_122 = value_121.get()
                            _stmt_stack[-1].append(value_122)
                            value_123 = (value_122._fields[5].get() if value_122._addressed & (1 << 5) else value_122._fields[5])
                            value_120 = value_123
                        else:
                            value_124 = local_t2p_l10023_0ba0599160_16
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124.get()
                            _stmt_stack[-1].append(value_125)
                            value_126 = (value_125._fields[6].get() if value_125._addressed & (1 << 6) else value_125._fields[6])
                            value_120 = value_126
                        value_127 = _Cell(value_120)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_127)
                        _stmt_stack[-1].append(value_128)
                        _roots.operands[0].append(value_128)
                        return value_128
                    except (_Return, _Thrown) as _stmt_error:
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
                value_129 = local_t2p_l10019_6deff3b298_1.get()
                value_130 = value_129 == "complete"
                if value_130:
                    _stmt_stack.append([])
                    try:
                        value_131 = local_t2p_l10023_0ba0599160_16
                        if value_131 is None:
                            raise PortableFault(1, None)
                        value_132 = value_131.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = (value_132._fields[4].get() if value_132._addressed & (1 << 4) else value_132._fields[4])
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_134)
                        _stmt_stack[-1].append(value_135)
                        _roots.operands[0].append(value_135)
                        return value_135
                    except (_Return, _Thrown) as _stmt_error:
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
                value_136 = local_t2p_l10023_0ba0599160_16
                if value_136 is None:
                    raise PortableFault(1, None)
                value_137 = value_136.get()
                _stmt_stack[-1].append(value_137)
                value_138 = (value_137._fields[3].get() if value_137._addressed & (1 << 3) else value_137._fields[3])
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_139)
                _stmt_stack[-1].append(value_140)
                _roots.operands[0].append(value_140)
                return value_140
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01(state, local_t2p_l10027_30fabf5238_0, local_t2p_l10028_fc67e10808_1, local_t2p_l10029_168670a37c_2, local_t2p_l10030_9f6d354c8c_3, local_t2p_l10031_ef50412a97_4):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01, unit_978244ecfe9e, unit_bc6bfd611a40, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01 = True
    with state._heap.frame(state, (local_t2p_l10027_30fabf5238_0, local_t2p_l10028_fc67e10808_1, local_t2p_l10029_168670a37c_2, local_t2p_l10030_9f6d354c8c_3, local_t2p_l10031_ef50412a97_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l10027_30fabf5238_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l10030_9f6d354c8c_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, value_7, value_10)
                local_t2p_l10032_9b0cfde441_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l10031_ef50412a97_4.get()
                _stmt_stack[-1].append(value_13)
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
                        value_19 = _Cell("t2p: direct image setter without argument needs its native conversion profile")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_19)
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
                value_21 = local_t2p_l10029_168670a37c_2.get()
                value_22 = value_21 == "width"
                value_23 = value_22
                if not value_22:
                    value_24 = local_t2p_l10029_168670a37c_2.get()
                    value_25 = value_24 == "height"
                    value_23 = value_25
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l10027_30fabf5238_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l10032_9b0cfde441_11
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l10029_168670a37c_2.get()
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l10031_ef50412a97_4.get()
                        _stmt_stack[-1].append(value_32)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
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
                        _stmt_stack[-1].append(value_36)
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, value_27, value_29, value_31, value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_40 = local_t2p_l10028_fc67e10808_1.get()
                        _stmt_stack[-1].append(value_40)
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l10032_9b0cfde441_11
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l10029_168670a37c_2.get()
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l10031_ef50412a97_4.get()
                        _stmt_stack[-1].append(value_48)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = 0.0
                        if math.isnan(value_50):
                            value_50 = 0
                        elif math.isinf(value_50):
                            value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                        else:
                            value_50 = int(value_50)
                        value_51 = int(value_50) & ((1 << 64) - 1)
                        if value_51 < 0 or value_51 >= len(value_49.cells):
                            raise PortableFault(1, None)
                        value_52 = value_49.cells[value_51].get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l10029_168670a37c_2.get()
                        value_56 = "Failed to set the '" + value_55
                        value_57 = value_56 + "' property on 'HTMLImageElement': "
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_54, value_58)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_43, value_45, value_47, value_60)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa(state, local_t2p_l10033_c2097fe1a7_0, local_t2p_l10034_198dd690b7_1, local_t2p_l10035_763209a05e_2, local_t2p_l10036_91fab8503c_3):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa, unit_276a81d31fb4, unit_557cc4ea44b0, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa = True
    with state._heap.frame(state, (local_t2p_l10033_c2097fe1a7_0, local_t2p_l10034_198dd690b7_1, local_t2p_l10035_763209a05e_2, local_t2p_l10036_91fab8503c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10033_c2097fe1a7_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10033_c2097fe1a7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10035_763209a05e_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, value_8, value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_6, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l10037_f1f4c4b103_14 = value_14
                _roots.scopes[-1].append(local_t2p_l10037_f1f4c4b103_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_16)
                local_t2p_l10038_20d926bb40_16 = value_16
                _roots.scopes[-1].append(local_t2p_l10038_20d926bb40_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l10037_f1f4c4b103_14
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l10037_f1f4c4b103_14
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[5].get() if value_22._addressed & (1 << 5) else value_22._fields[5])
                        value_24 = value_23 > 0.0
                        value_25 = value_24
                        if value_24:
                            value_26 = local_t2p_l10037_f1f4c4b103_14
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = (value_27._fields[7].get() if value_27._addressed & (1 << 7) else value_27._fields[7])
                            value_29 = not (value_28)
                            value_25 = value_29
                        if value_25:
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l10038_20d926bb40_16
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                _stmt_stack[-1].append(value_32)
                                value_33 = _storage._copy_722c8d56560652(value_32, False)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                with _roots.heap.scope_context:
                                    try:
                                        value_37 = _Vector([], 0)
                                        local_t2p_l10039_db51dba582_37 = _roots.bind(_Cell(value_37))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_39 = _roots.keep(local_t2p_l10039_db51dba582_37)
                                    value_40 = value_39
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_34, value_36, value_41)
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
                        else:
                            _stmt_stack.append([])
                            try:
                                value_43 = local_t2p_l10038_20d926bb40_16
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                                _stmt_stack[-1].append(value_45)
                                value_46 = _storage._copy_722c8d56560652(value_45, False)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l10034_198dd690b7_1.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell("EncodingError")
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell("The source image cannot be decoded.")
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_51, value_52, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _roots.keep(_Vector([value_55], 1))
                                        local_t2p_l10040_270cb6ef75_56 = _roots.bind(_Cell(value_56))
                                    value_58 = _roots.keep(local_t2p_l10040_270cb6ef75_56)
                                    value_59 = value_58
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_47, value_49, value_60)
                                _stmt_stack[-1].append(value_61)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l10037_f1f4c4b103_14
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
                        value_66 = local_t2p_l10038_20d926bb40_16
                        value_67 = value_65.capacity
                        try:
                            value_65.cells.append(_Cell(value_66))
                            value_68 = len(value_65.cells)
                            value_65.capacity = value_67 if value_68 <= value_67 else max(value_68, max(1, value_67 * 2))
                            if value_65.capacity != value_67:
                                value_65.owner = object()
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l10038_20d926bb40_16
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                value_72 = _storage._copy_722c8d56560652(value_71, False)
                _roots.operands[0].append(value_72)
                return value_72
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

def fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248(state, local_t2p_l10041_74796c26fb_0, local_t2p_l10042_4a0c26a6a2_1, local_t2p_l10043_7d24425e9f_2, local_t2p_l10044_0147d2bc39_3) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248"
    with state._heap.frame(state, (local_t2p_l10041_74796c26fb_0, local_t2p_l10042_4a0c26a6a2_1, local_t2p_l10043_7d24425e9f_2, local_t2p_l10044_0147d2bc39_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10042_4a0c26a6a2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10043_7d24425e9f_2.get()
                value_7 = local_t2p_l10044_0147d2bc39_3.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l10041_74796c26fb_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10043_7d24425e9f_2.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l10044_0147d2bc39_3.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf(state, value_10, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79(state, local_t2p_l10045_3c020dd5ae_0, local_t2p_l10046_15bb79c92c_1, local_t2p_l10047_e9a9f9acf2_2):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79 = True
    with state._heap.frame(state, (local_t2p_l10045_3c020dd5ae_0, local_t2p_l10046_15bb79c92c_1, local_t2p_l10047_e9a9f9acf2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l10046_15bb79c92c_1.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                if value_6:
                    with _roots.heap.scope_context:
                        try:
                            value_7 = local_t2p_l10047_e9a9f9acf2_2.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[8].get() if value_8._addressed & (1 << 8) else value_8._fields[8])
                            local_t2p_l10048_34227b4409_9 = _roots.bind(_Cell(value_9))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = None
                            try:
                                value_13 = local_t2p_l10047_e9a9f9acf2_2.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_12 = value_14
                            except PortableFault as value_15:
                                value_11 = value_15
                                value_12 = None
                            with _roots.heap.scope_context:
                                try:
                                    value_16 = _Vector([], 0)
                                    local_t2p_l10049_b29f10557d_16 = _roots.bind(_Cell(value_16))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_18 = _roots.keep(local_t2p_l10049_b29f10557d_16)
                                value_19 = value_18
                            if value_11 is not None:
                                raise value_11
                            value_12._cell(8).value = value_19
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l10050_caefdeb1ee_19 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_21 = local_t2p_l10050_caefdeb1ee_19
                                        value_22 = local_t2p_l10048_34227b4409_9.get()
                                        if value_22 is None:
                                            raise PortableFault(1, None)
                                        value_23 = value_22.get()
                                        value_24 = len(value_23.cells)
                                        value_25 = int(value_24) & ((1 << 64) - 1)
                                        value_26 = float(value_25)
                                        value_27 = value_21 < value_26
                                        value_28 = value_27
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_28:
                                        break
                                    try:
                                        def value_29():
                                            nonlocal local_t2p_l10050_caefdeb1ee_19
                                            with _roots.heap.statement_context:
                                                value_30 = local_t2p_l10048_34227b4409_9.get()
                                                _stmt_stack[-1].append(value_30)
                                                if value_30 is None:
                                                    raise PortableFault(1, None)
                                                value_31 = value_30.get()
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = local_t2p_l10050_caefdeb1ee_19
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
                                                if value_35 is None:
                                                    raise PortableFault(1, None)
                                                value_36 = value_35.get()
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = _storage._copy_722c8d56560652(value_37, False)
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = _Cell(value_38)
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = _Cell(value_40)
                                                _stmt_stack[-1].append(value_41)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_42 = _Vector([], 0)
                                                        local_t2p_l10051_1986c1f516_42 = _roots.bind(_Cell(value_42))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_44 = _roots.keep(local_t2p_l10051_1986c1f516_42)
                                                    value_45 = value_44
                                                value_46 = _Cell(value_45)
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_39, value_41, value_46)
                                                _stmt_stack[-1].append(value_47)
                                        value_29()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_48():
                                            nonlocal local_t2p_l10050_caefdeb1ee_19
                                            try:
                                                value_49 = local_t2p_l10050_caefdeb1ee_19
                                                value_50 = value_49 + 1.0
                                                local_t2p_l10050_caefdeb1ee_19 = value_50
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_48()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l10045_3c020dd5ae_0.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l10047_e9a9f9acf2_2.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40(state, value_52, value_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l10045_3c020dd5ae_0.get()
                _stmt_stack[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _stmt_stack[-1].append(value_57)
                value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l10045_3c020dd5ae_0.get()
                _stmt_stack[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l10046_15bb79c92c_1.get()
                _stmt_stack[-1].append(value_66)
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_65, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l10046_15bb79c92c_1.get()
                _stmt_stack[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = (value_75._fields[4].get() if value_75._addressed & (1 << 4) else value_75._fields[4])
                if value_76:
                    value_77 = "load"
                else:
                    value_77 = "error"
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d(state, value_59, value_73, value_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c(state, local_t2p_l10052_b3efc1dc29_0, local_t2p_l10053_accee6344c_1) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c = True
    with state._heap.frame(state, (local_t2p_l10052_b3efc1dc29_0, local_t2p_l10053_accee6344c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10052_b3efc1dc29_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10053_accee6344c_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("url")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_12)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac(state, local_t2p_l10054_81b3251ffa_0, local_t2p_l10055_98ac1dc868_1, local_t2p_l10056_10b24b0aeb_2) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac = True
    with state._heap.frame(state, (local_t2p_l10054_81b3251ffa_0, local_t2p_l10055_98ac1dc868_1, local_t2p_l10056_10b24b0aeb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10055_98ac1dc868_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10056_10b24b0aeb_2.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f(state, value_6, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l10057_aaa245ad91_11 = value_11
                _roots.scopes[-1].append(local_t2p_l10057_aaa245ad91_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l10057_aaa245ad91_11
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("ok")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l10058_6f5fa236f3_17 = value_17
                _roots.scopes[-1].append(local_t2p_l10058_6f5fa236f3_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10058_6f5fa236f3_17
                value_20 = _storage._read_tag_722c8d56560652(value_19, _roots.operands[-1])
                value_21 = value_20 != 2
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = _Cell("t2p: image catalog completion missing")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_22)
                        _stmt_stack[-1].append(value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l10054_81b3251ffa_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l10056_10b24b0aeb_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l10057_aaa245ad91_11
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("url")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_33)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l10057_aaa245ad91_11
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("width")
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476(state, value_41)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l10057_aaa245ad91_11
                value_45 = _storage._copy_722c8d56560652(value_44, False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("height")
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476(state, value_49)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l10058_6f5fa236f3_17
                if value_52.tag != 2:
                    raise PortableFault(1, None)
                value_53 = value_52._read(0)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15(state, value_25, value_27, value_35, value_43, value_51, value_54)
            except (_Return, _Thrown) as _stmt_error:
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
