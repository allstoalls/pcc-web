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
def fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, local_t2p_l6362_b382f491e1_0, local_t2p_l6363_e0bed81098_1, local_t2p_l6364_ae9e73af29_2) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486"
    global _linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486 = True
    with state._heap.frame(state, (local_t2p_l6362_b382f491e1_0, local_t2p_l6363_e0bed81098_1, local_t2p_l6364_ae9e73af29_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6362_b382f491e1_0.get()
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
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l6363_e0bed81098_1.get()
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l6364_ae9e73af29_2.get()
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_11, value_13, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l6365_7e316e187d_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l6365_7e316e187d_16.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 == 4
                if value_20:
                    value_22 = local_t2p_l6365_7e316e187d_16.get()
                    _roots.operands[-1].append(value_22)
                    if value_22.tag != 4:
                        raise PortableFault(1, None)
                    value_23 = value_22._read(0)
                    value_21 = value_23
                else:
                    value_21 = ""
                return value_21
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, local_t2p_l6366_a6c327e867_0, local_t2p_l6367_4376256e81_1):
    "Generated function: fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1"
    with state._heap.frame(state, (local_t2p_l6366_a6c327e867_0, local_t2p_l6367_4376256e81_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6368_6d9e5dec76_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l6368_6d9e5dec76_2
                            value_5 = local_t2p_l6366_a6c327e867_0.get()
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
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l6366_a6c327e867_0.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l6368_6d9e5dec76_2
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
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l6367_4376256e81_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l6366_a6c327e867_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = local_t2p_l6368_6d9e5dec76_2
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
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_34 = local_t2p_l6368_6d9e5dec76_2
                                value_35 = value_34 + 1.0
                                local_t2p_l6368_6d9e5dec76_2 = value_35
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_36 = local_t2p_l6367_4376256e81_1.get()
                        with _roots.heap.scope_context:
                            try:
                                value_37 = _Vector([], 0)
                                local_t2p_l6369_290b5fdf21_37 = _roots.bind(_Cell(value_37))
                            finally:
                                _roots.heap.poll()
                            value_39 = _roots.keep(local_t2p_l6369_290b5fdf21_37)
                            value_40 = _roots.keep(value_39)
                        value_41 = _roots.keep(Type_t2p_rt_browser_images_ts_ImageState_1111_e3f64884d6(value_36, 0.0, "", "", True, 0.0, 0.0, False, value_40))
                        local_t2p_l6370_33a1bad84a_41 = _roots.bind(_Cell(value_41))
                    value_43 = _roots.keep(local_t2p_l6370_33a1bad84a_41)
                    value_44 = _roots.keep(value_43)
                local_t2p_l6371_1c981e2214_44 = _roots.bind(_Cell(value_44))
            with _roots.heap.statement_context:
                value_46 = local_t2p_l6366_a6c327e867_0.get()
                _roots.operands[-1].append(value_46)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _roots.operands[-1].append(value_47)
                value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                _roots.operands[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l6371_1c981e2214_44.get()
                _roots.operands[-1].append(value_50)
                value_51 = _roots.keep(value_49.capacity)
                try:
                    value_49.cells.append(_Cell(value_50))
                    value_52 = _roots.keep(len(value_49.cells))
                    value_49.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                    if value_49.capacity != value_51:
                        value_49.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_53 = local_t2p_l6371_1c981e2214_44.get()
                _roots.operands[0].append(value_53)
                return value_53
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9 = False
def fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, local_t2p_l6372_ceee3d44bb_0, local_t2p_l6373_f0eba7dda6_1) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9"
    global _linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9 = True
    with state._heap.frame(state, (local_t2p_l6372_ceee3d44bb_0, local_t2p_l6373_f0eba7dda6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6372_ceee3d44bb_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l6373_f0eba7dda6_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("Element")
                _roots.operands[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_8, value_11, value_12)
                local_t2p_l6374_eac352b5fe_13 = value_13
            with _roots.heap.statement_context:
                value_15 = local_t2p_l6372_ceee3d44bb_0.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                _roots.operands[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _roots.operands[-1].append(value_20)
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l6374_eac352b5fe_13
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_22, value_24)
                _roots.operands[-1].append(value_25)
                local_t2p_l6375_37e60cdd49_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = local_t2p_l6375_37e60cdd49_25.get()
                _roots.operands[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _roots.operands[-1].append(value_28)
                value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                value_30 = value_29 != "img"
                value_31 = value_30
                if not value_30:
                    value_32 = local_t2p_l6375_37e60cdd49_25.get()
                    _roots.operands[-1].append(value_32)
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _roots.operands[-1].append(value_33)
                    value_34 = (value_33._fields[3].get() if value_33._addressed & (1 << 3) else value_33._fields[3])
                    value_35 = value_34 != "http://www.w3.org/1999/xhtml"
                    value_31 = value_35
                if value_31:
                    with _roots.heap.statement_context:
                        value_36 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_36)
                        _roots.operands[-1].append(value_37)
                    try:
                        value_38 = -(1.0)
                        return value_38
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_39 = local_t2p_l6374_eac352b5fe_13
                return value_39
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_images_ts_dimension_2455__d42013da79(state, local_t2p_l6376_33e32325a6_0) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_dimension_2455__d42013da79"
    with state._heap.frame(state, (local_t2p_l6376_33e32325a6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l6376_33e32325a6_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l6377_ded2b0dc3f_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l6377_ded2b0dc3f_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l6378_b84c2c477a_8 = _roots.bind(_Cell(value_8))
            try:
                local_t2p_l6379_5a67dba3d6_9 = 0.0
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l6380_03d31c008e_10 = 0.0
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l6381_1d5cbd90b5_11 = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_13 = local_t2p_l6379_5a67dba3d6_9
                        value_14 = local_t2p_l6378_b84c2c477a_8.get()
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        value_16 = len(value_15.cells)
                        value_17 = int(value_16) & ((1 << 64) - 1)
                        value_18 = float(value_17)
                        value_19 = value_13 < value_18
                        value_20 = value_19
                        if value_19:
                            value_21 = local_t2p_l6378_b84c2c477a_8.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = local_t2p_l6379_5a67dba3d6_9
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
                                value_29 = local_t2p_l6378_b84c2c477a_8.get()
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                value_31 = local_t2p_l6379_5a67dba3d6_9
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
                                value_37 = local_t2p_l6378_b84c2c477a_8.get()
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                value_39 = local_t2p_l6379_5a67dba3d6_9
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
                                value_45 = local_t2p_l6378_b84c2c477a_8.get()
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                value_47 = local_t2p_l6379_5a67dba3d6_9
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
                                value_53 = local_t2p_l6378_b84c2c477a_8.get()
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                value_55 = local_t2p_l6379_5a67dba3d6_9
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
                        _roots.heap.poll()
                    if not value_60:
                        break
                    try:
                        try:
                            value_61 = local_t2p_l6379_5a67dba3d6_9
                            value_62 = value_61 + 1.0
                            local_t2p_l6379_5a67dba3d6_9 = value_62
                        finally:
                            _roots.heap.poll()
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
                value_63 = local_t2p_l6379_5a67dba3d6_9
                value_64 = local_t2p_l6378_b84c2c477a_8.get()
                _roots.operands[-1].append(value_64)
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _roots.operands[-1].append(value_65)
                value_66 = _roots.keep(len(value_65.cells))
                value_67 = int(value_66) & ((1 << 64) - 1)
                value_68 = float(value_67)
                value_69 = value_63 < value_68
                value_70 = value_69
                if value_69:
                    value_71 = local_t2p_l6378_b84c2c477a_8.get()
                    _roots.operands[-1].append(value_71)
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71.get()
                    _roots.operands[-1].append(value_72)
                    value_73 = local_t2p_l6379_5a67dba3d6_9
                    value_74 = _roots.keep(value_73)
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
                        value_78 = local_t2p_l6379_5a67dba3d6_9
                        value_79 = value_78 + 1.0
                        local_t2p_l6379_5a67dba3d6_9 = value_79
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_80 = local_t2p_l6379_5a67dba3d6_9
                            value_81 = local_t2p_l6378_b84c2c477a_8.get()
                            if value_81 is None:
                                raise PortableFault(1, None)
                            value_82 = value_81.get()
                            value_83 = len(value_82.cells)
                            value_84 = int(value_83) & ((1 << 64) - 1)
                            value_85 = float(value_84)
                            value_86 = value_80 < value_85
                            value_87 = value_86
                        finally:
                            _roots.heap.poll()
                        if not value_87:
                            break
                        try:
                            try:
                                value_88 = local_t2p_l6378_b84c2c477a_8.get()
                                if value_88 is None:
                                    raise PortableFault(1, None)
                                value_89 = value_88.get()
                                value_90 = local_t2p_l6379_5a67dba3d6_9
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
                                local_t2p_l6382_e73bf715d7_94 = value_94
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_96 = local_t2p_l6382_e73bf715d7_94
                                value_97 = value_96 < 0.0
                                value_98 = value_97
                                if not value_97:
                                    value_99 = local_t2p_l6382_e73bf715d7_94
                                    value_100 = value_99 > 9.0
                                    value_98 = value_100
                                if value_98:
                                    with _roots.heap.statement_context:
                                        raise _Break()
                                else:
                                    pass
                            try:
                                value_101 = local_t2p_l6381_1d5cbd90b5_11
                                value_102 = value_101 + 1.0
                                local_t2p_l6381_1d5cbd90b5_11 = value_102
                            finally:
                                _roots.heap.poll()
                            try:
                                value_103 = local_t2p_l6380_03d31c008e_10
                                value_104 = value_103 * 10.0
                                value_105 = local_t2p_l6382_e73bf715d7_94
                                value_106 = value_104 + value_105
                                local_t2p_l6380_03d31c008e_10 = value_106
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_107 = local_t2p_l6380_03d31c008e_10
                                value_108 = value_107 > 2147483647.0
                                if value_108:
                                    try:
                                        return 0.0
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
                                value_109 = local_t2p_l6379_5a67dba3d6_9
                                value_110 = value_109 + 1.0
                                local_t2p_l6379_5a67dba3d6_9 = value_110
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_111 = local_t2p_l6381_1d5cbd90b5_11
                value_112 = value_111 == 0.0
                if value_112:
                    value_113 = 0.0
                else:
                    value_114 = local_t2p_l6380_03d31c008e_10
                    value_113 = value_114
                return value_113
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016 = False
def fn_t2p_rt_browser_images_ts_width_2877____9c40372016(state, local_t2p_l6383_64dbe27c07_0, local_t2p_l6384_f9aa425b9c_1, local_t2p_l6385_9dc8e923cb_2) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_width_2877____9c40372016"
    global _linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_width_2877____9c40372016 = True
    with state._heap.frame(state, (local_t2p_l6383_64dbe27c07_0, local_t2p_l6384_f9aa425b9c_1, local_t2p_l6385_9dc8e923cb_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6383_64dbe27c07_0.get()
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
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l6384_f9aa425b9c_1.get()
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l6385_9dc8e923cb_2.get()
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_11, value_13, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l6386_4e0819fcce_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l6386_4e0819fcce_16.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 == 4
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = local_t2p_l6386_4e0819fcce_16.get()
                        _roots.operands[-1].append(value_21)
                        if value_21.tag != 4:
                            raise PortableFault(1, None)
                        value_22 = value_21._read(0)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = fn_t2p_rt_browser_images_ts_dimension_2455__d42013da79(state, value_23)
                        return value_24
                else:
                    pass
            with _roots.heap.statement_context:
                value_25 = local_t2p_l6383_64dbe27c07_0.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l6384_f9aa425b9c_1.get()
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_26, value_28)
                _roots.operands[-1].append(value_29)
                local_t2p_l6387_39072b4057_29 = _roots.bind(_Cell(value_29))
            with _roots.heap.statement_context:
                value_31 = local_t2p_l6385_9dc8e923cb_2.get()
                value_32 = value_31 == "width"
                if value_32:
                    value_34 = local_t2p_l6387_39072b4057_29.get()
                    _roots.operands[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _roots.operands[-1].append(value_35)
                    value_36 = (value_35._fields[5].get() if value_35._addressed & (1 << 5) else value_35._fields[5])
                    value_33 = value_36
                else:
                    value_37 = local_t2p_l6387_39072b4057_29.get()
                    _roots.operands[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _roots.operands[-1].append(value_38)
                    value_39 = (value_38._fields[6].get() if value_38._addressed & (1 << 6) else value_38._fields[6])
                    value_33 = value_39
                return value_33
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a = False
def fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, local_t2p_l6388_7687dd0294_0, local_t2p_l6389_0f9ab817a6_1, local_t2p_l6390_cd84d5608f_2, local_t2p_l6391_f244f55d69_3) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_setDimension_31_851080887a"
    global _linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a, unit_3d0c4d3b503e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_setDimension_31_851080887a = True
    with state._heap.frame(state, (local_t2p_l6388_7687dd0294_0, local_t2p_l6389_0f9ab817a6_1, local_t2p_l6390_cd84d5608f_2, local_t2p_l6391_f244f55d69_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6391_f244f55d69_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToUint32_113276____e6ac028389(state, value_7)
                local_t2p_l6392_72c5361a04_8 = value_8
            with _roots.heap.statement_context:
                value_10 = local_t2p_l6392_72c5361a04_8
                value_11 = value_10 > 2147483647.0
                if value_11:
                    value_12 = 0.0
                else:
                    value_13 = local_t2p_l6392_72c5361a04_8
                    value_12 = value_13
                local_t2p_l6393_1965959120_13 = value_12
            with _roots.heap.statement_context:
                value_15 = local_t2p_l6388_7687dd0294_0.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                _roots.operands[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _roots.operands[-1].append(value_20)
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l6389_0f9ab817a6_1.get()
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l6390_cd84d5608f_2.get()
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                with _roots.heap.scope_context:
                    try:
                        value_27 = local_t2p_l6393_1965959120_13
                        local_t2p_l6394_fd92d99cf7_27 = value_27
                    finally:
                        _roots.heap.poll()
                    value_29 = local_t2p_l6394_fd92d99cf7_27
                    value_30 = value_29 == 0.0
                    if value_30:
                        value_31 = "0"
                    else:
                        value_32 = local_t2p_l6394_fd92d99cf7_27
                        value_33 = _roots.keep(_t2p_float_text(value_32, 64, "Decimal"))
                        value_31 = value_33
                    value_34 = _roots.keep(value_31)
                value_35 = "" + value_34
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d(state, value_22, value_24, value_26, value_36)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40 = False
def fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40(state, local_t2p_l6395_c0f7ede430_0, local_t2p_l6396_55efd35139_1) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40"
    global _linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40, unit_557cc4ea44b0, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40 = True
    with state._heap.frame(state, (local_t2p_l6395_c0f7ede430_0, local_t2p_l6396_55efd35139_1,)) as _roots:
        try:
            try:
                value_3 = local_t2p_l6396_55efd35139_1.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[8].get() if value_4._addressed & (1 << 8) else value_4._fields[8])
                local_t2p_l6397_34ee737548_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = _roots.keep(None)
                try:
                    value_9 = local_t2p_l6396_55efd35139_1.get()
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l6398_639febf0e8_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l6398_639febf0e8_12)
                    value_15 = _roots.keep(value_14)
                if value_7 is not None:
                    raise value_7
                value_8._cell(8).value = value_15
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6399_630e9ec092_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l6399_630e9ec092_15
                            value_18 = local_t2p_l6397_34ee737548_5.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            _roots.heap.poll()
                        if not value_24:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_25 = local_t2p_l6397_34ee737548_5.get()
                                _roots.operands[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = local_t2p_l6399_630e9ec092_15
                                value_28 = _roots.keep(value_27)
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
                                _roots.operands[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _roots.operands[-1].append(value_31)
                                value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                                _roots.operands[-1].append(value_32)
                                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_37 = local_t2p_l6395_c0f7ede430_0.get()
                                        _roots.operands[-1].append(value_37)
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _roots.operands[-1].append(value_38)
                                        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                        _roots.operands[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _roots.operands[-1].append(value_40)
                                        value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                                        _roots.operands[-1].append(value_41)
                                        value_42 = _Cell(value_41)
                                        _roots.operands[-1].append(value_42)
                                        value_43 = _Cell("EncodingError")
                                        _roots.operands[-1].append(value_43)
                                        value_44 = _Cell("The source image cannot be decoded.")
                                        _roots.operands[-1].append(value_44)
                                        value_45 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db(state, value_42, value_43, value_44)
                                        _roots.operands[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _roots.operands[-1].append(value_46)
                                        value_47 = _roots.keep(_Vector([value_46], 1))
                                        local_t2p_l6400_3aea37731f_47 = _roots.bind(_Cell(value_47))
                                    value_49 = _roots.keep(local_t2p_l6400_3aea37731f_47)
                                    value_50 = _roots.keep(value_49)
                                value_51 = _Cell(value_50)
                                _roots.operands[-1].append(value_51)
                                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_34, value_36, value_51)
                                _roots.operands[-1].append(value_52)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_53 = local_t2p_l6399_630e9ec092_15
                                value_54 = value_53 + 1.0
                                local_t2p_l6399_630e9ec092_15 = value_54
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf = False
def fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf(state, local_t2p_l6401_547c7200b0_0, local_t2p_l6402_c2fd9e9bf7_1, local_t2p_l6403_e4c9eb5b35_2) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf"
    global _linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf, unit_73e301235121, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf = True
    with state._heap.frame(state, (local_t2p_l6401_547c7200b0_0, local_t2p_l6402_c2fd9e9bf7_1, local_t2p_l6403_e4c9eb5b35_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6403_e4c9eb5b35_2.get()
                value_5 = value_4 != "src"
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l6401_547c7200b0_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                    _roots.operands[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _roots.operands[-1].append(value_14)
                    value_15 = local_t2p_l6402_c2fd9e9bf7_1.get()
                    value_16 = _Cell(value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_14, value_16)
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
                    value_20 = value_19 != "img"
                    value_6 = value_20
                if value_6:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l6401_547c7200b0_0.get()
                _roots.operands[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _roots.operands[-1].append(value_22)
                value_23 = (value_22._fields[6].get() if value_22._addressed & (1 << 6) else value_22._fields[6])
                value_24 = _roots.keep(not (value_23))
                if value_24:
                    with _roots.heap.statement_context:
                        value_25 = _Cell("t2p: image source changed after document retirement")
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_25)
                        _roots.operands[-1].append(value_26)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_27 = local_t2p_l6401_547c7200b0_0.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l6402_c2fd9e9bf7_1.get()
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_28, value_30)
                _roots.operands[-1].append(value_31)
                local_t2p_l6404_a9ebb170b3_31 = _roots.bind(_Cell(value_31))
            with _roots.heap.statement_context:
                value_33 = local_t2p_l6401_547c7200b0_0.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l6404_a9ebb170b3_31.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40(state, value_34, value_36)
            with _roots.heap.statement_context:
                value_38 = _roots.keep(None)
                try:
                    value_40 = local_t2p_l6404_a9ebb170b3_31.get()
                    _roots.operands[-1].append(value_40)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _roots.operands[-1].append(value_41)
                    value_39 = value_41
                except PortableFault as value_42:
                    value_38 = value_42
                    value_39 = None
                value_43 = local_t2p_l6401_547c7200b0_0.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l6402_c2fd9e9bf7_1.get()
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell("src")
                _roots.operands[-1].append(value_47)
                value_48 = fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, value_44, value_46, value_47)
                if value_38 is not None:
                    raise value_38
                value_39._cell(2).value = value_48
            try:
                value_49 = None
                try:
                    value_51 = local_t2p_l6404_a9ebb170b3_31.get()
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
                _roots.heap.poll()
            try:
                value_54 = None
                try:
                    value_56 = local_t2p_l6404_a9ebb170b3_31.get()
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
                _roots.heap.poll()
            try:
                value_59 = None
                try:
                    value_61 = local_t2p_l6404_a9ebb170b3_31.get()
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
                _roots.heap.poll()
            try:
                value_64 = None
                try:
                    value_66 = local_t2p_l6404_a9ebb170b3_31.get()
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
                _roots.heap.poll()
            try:
                value_69 = None
                try:
                    value_71 = local_t2p_l6404_a9ebb170b3_31.get()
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
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_74 = local_t2p_l6401_547c7200b0_0.get()
                _roots.operands[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _roots.operands[-1].append(value_75)
                value_76 = (value_75._fields[5].get() if value_75._addressed & (1 << 5) else value_75._fields[5])
                value_77 = value_76 >= 9007199254740991.0
                if value_77:
                    with _roots.heap.statement_context:
                        value_78 = _Cell("t2p: image request identity exhausted")
                        _roots.operands[-1].append(value_78)
                        value_79 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_78)
                        _roots.operands[-1].append(value_79)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_80 = None
                try:
                    value_82 = local_t2p_l6401_547c7200b0_0.get()
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82.get()
                    value_81 = value_83
                except PortableFault as value_84:
                    value_80 = value_84
                    value_81 = None
                value_85 = local_t2p_l6401_547c7200b0_0.get()
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                value_87 = (value_86._fields[5].get() if value_86._addressed & (1 << 5) else value_86._fields[5])
                value_88 = value_87 + 1.0
                if value_80 is not None:
                    raise value_80
                value_81._cell(5).value = value_88
            finally:
                _roots.heap.poll()
            try:
                value_89 = None
                try:
                    value_91 = local_t2p_l6404_a9ebb170b3_31.get()
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91.get()
                    value_90 = value_92
                except PortableFault as value_93:
                    value_89 = value_93
                    value_90 = None
                value_94 = local_t2p_l6401_547c7200b0_0.get()
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94.get()
                value_96 = (value_95._fields[5].get() if value_95._addressed & (1 << 5) else value_95._fields[5])
                if value_89 is not None:
                    raise value_89
                value_90._cell(1).value = value_96
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_97 = local_t2p_l6401_547c7200b0_0.get()
                        if value_97 is None:
                            raise PortableFault(1, None)
                        value_98 = value_97.get()
                        value_99 = (value_98._fields[5].get() if value_98._addressed & (1 << 5) else value_98._fields[5])
                        value_100 = local_t2p_l6402_c2fd9e9bf7_1.get()
                        value_101 = local_t2p_l6404_a9ebb170b3_31.get()
                        if value_101 is None:
                            raise PortableFault(1, None)
                        value_102 = value_101.get()
                        value_103 = (value_102._fields[2].get() if value_102._addressed & (1 << 2) else value_102._fields[2])
                        value_104 = Type_t2p_rt_browser_images_ts_JsImageRequest__04760c6072(value_99, value_100, value_103)
                        local_t2p_l6405_03316d618e_104 = _roots.bind(_Cell(value_104))
                    finally:
                        _roots.heap.poll()
                    value_106 = _roots.keep(local_t2p_l6405_03316d618e_104)
                    value_107 = _roots.keep(value_106)
                local_t2p_l6406_97d3c15d78_107 = _roots.bind(_Cell(value_107))
            with _roots.heap.statement_context:
                value_109 = local_t2p_l6401_547c7200b0_0.get()
                _roots.operands[-1].append(value_109)
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109.get()
                _roots.operands[-1].append(value_110)
                value_111 = (value_110._fields[3].get() if value_110._addressed & (1 << 3) else value_110._fields[3])
                _roots.operands[-1].append(value_111)
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                _roots.operands[-1].append(value_112)
                value_113 = local_t2p_l6406_97d3c15d78_107.get()
                _roots.operands[-1].append(value_113)
                value_114 = _roots.keep(value_112.capacity)
                try:
                    value_112.cells.append(_Cell(value_113))
                    value_115 = _roots.keep(len(value_112.cells))
                    value_112.capacity = value_114 if value_115 <= value_114 else max(value_115, max(1, value_114 * 2))
                    if value_112.capacity != value_114:
                        value_112.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_116 = local_t2p_l6401_547c7200b0_0.get()
                _roots.operands[-1].append(value_116)
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                _roots.operands[-1].append(value_117)
                value_118 = (value_117._fields[7].get() if value_117._addressed & (1 << 7) else value_117._fields[7])
                _roots.operands[-1].append(value_118)
                value_119 = local_t2p_l6406_97d3c15d78_107.get()
                _roots.operands[-1].append(value_119)
                if value_118 is None:
                    raise PortableFault(1, None)
                value_120 = value_118.invoke(value_119)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab = False
def fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab(state, local_t2p_l6407_eb865fe1e5_0):
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab"
    global _linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab, unit_1b146fe98089, unit_3d0c4d3b503e, unit_3e8550d7330a, unit_557cc4ea44b0, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_images_ts_jsBrowserImages_a8494955ab = True
    with state._heap.frame(state, (local_t2p_l6407_eb865fe1e5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l6407_eb865fe1e5_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_3)
                        with _roots.heap.scope_context:
                            try:
                                value_4 = _Vector([], 0)
                                local_t2p_l6408_f06e313bcf_4 = _roots.bind(_Cell(value_4))
                            finally:
                                _roots.heap.poll()
                            value_6 = _roots.keep(local_t2p_l6408_f06e313bcf_4)
                            value_7 = _roots.keep(value_6)
                        with _roots.heap.scope_context:
                            try:
                                value_8 = _Vector([], 0)
                                local_t2p_l6409_2449cbb814_8 = _roots.bind(_Cell(value_8))
                            finally:
                                _roots.heap.poll()
                            value_10 = _roots.keep(local_t2p_l6409_2449cbb814_8)
                            value_11 = _roots.keep(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l6410_539d149342_12 = _roots.bind(_Cell(value_12))
                            finally:
                                _roots.heap.poll()
                            value_14 = _roots.keep(local_t2p_l6410_539d149342_12)
                            value_15 = _roots.keep(value_14)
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
                        local_t2p_l6411_cef7b3cde4_20 = _roots.bind(_Cell(value_20))
                    value_22 = _roots.keep(local_t2p_l6411_cef7b3cde4_20)
                    value_23 = _roots.keep(value_22)
                local_t2p_l6412_84099ccb17_23 = _roots.bind(_Cell(value_23))
            try:
                value_25 = local_t2p_l6407_eb865fe1e5_0.get()
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                local_t2p_l6413_823b2a097c_27 = _roots.bind(_Cell(value_27))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_29 = local_t2p_l6413_823b2a097c_27.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell("HTMLImageElement")
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(True)
                _roots.operands[-1].append(value_32)
                value_33 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_30, value_31, value_32)
                _roots.operands[-1].append(value_33)
                local_t2p_l6414_64284d0821_33 = _roots.bind(_Cell(value_33))
            with _roots.heap.statement_context:
                value_35 = local_t2p_l6413_823b2a097c_27.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell("HTMLImageElement")
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(False)
                _roots.operands[-1].append(value_38)
                value_39 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_36, value_37, value_38)
                _roots.operands[-1].append(value_39)
                local_t2p_l6415_705a115dac_39 = _roots.bind(_Cell(value_39))
            with _roots.heap.statement_context:
                value_41 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domImageC_e73e9e9dcf(state)
                _roots.operands[-1].append(value_41)
                local_t2p_l6416_aebafea8c6_41 = _roots.bind(_Cell(value_41))
            with _roots.heap.statement_context:
                value_43 = local_t2p_l6416_aebafea8c6_41.get()
                _roots.operands[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _roots.operands[-1].append(value_44)
                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l6416_aebafea8c6_41.get()
                _roots.operands[-1].append(value_47)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _roots.operands[-1].append(value_48)
                value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                def value_51():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_51()
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db), (state, ))
                value_52 = _roots.keep(value_51())
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l6412_84099ccb17_23.get()
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l6413_823b2a097c_27.get()
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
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
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l6416_aebafea8c6_41.get()
                _roots.operands[-1].append(value_65)
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _roots.operands[-1].append(value_66)
                value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b(state, value_46, value_50, value_53, value_64, value_68)
                _roots.operands[-1].append(value_69)
                local_t2p_l6417_346c26da05_69 = _roots.bind(_Cell(value_69))
            with _roots.heap.statement_context:
                value_71 = local_t2p_l6417_346c26da05_69.get()
                _roots.operands[-1].append(value_71)
                value_72 = _storage._read_tag_37f69ecb266d05(value_71, _roots.operands[-1])
                value_73 = value_72 == 6
                if value_73:
                    with _roots.heap.statement_context:
                        value_74 = local_t2p_l6417_346c26da05_69.get()
                        _roots.operands[-1].append(value_74)
                        if value_74.tag != 6:
                            raise PortableFault(1, None)
                        value_75 = value_74._read(0)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = _Cell("prototype")
                        _roots.operands[-1].append(value_77)
                        value_78 = local_t2p_l6414_64284d0821_33.get()
                        _roots.operands[-1].append(value_78)
                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell(False)
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell(False)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(False)
                        _roots.operands[-1].append(value_83)
                        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_76, value_77, value_80, value_81, value_82, value_83)
                else:
                    pass
            try:
                value_85 = None
                try:
                    value_87 = local_t2p_l6412_84099ccb17_23.get()
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87.get()
                    value_86 = value_88
                except PortableFault as value_89:
                    value_85 = value_89
                    value_86 = None
                value_90 = local_t2p_l6417_346c26da05_69.get()
                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                if value_85 is not None:
                    raise value_85
                value_86._cell(1).value = _storage._store_37f69ecb266d05(value_86._cell(1).value, value_91)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_92 = local_t2p_l6415_705a115dac_39.get()
                _roots.operands[-1].append(value_92)
                value_93 = _storage._read_tag_37f69ecb266d05(value_92, _roots.operands[-1])
                value_94 = value_93 == 6
                if value_94:
                    with _roots.heap.scope_context:
                        try:
                            value_95 = local_t2p_l6415_705a115dac_39.get()
                            if value_95.tag != 6:
                                raise PortableFault(1, None)
                            value_96 = value_95._read(0)
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.get()
                            value_98 = (value_97._fields[5].get() if value_97._addressed & (1 << 5) else value_97._fields[5])
                            value_99 = _storage._copy_798546d244897c(value_98, False)
                            local_t2p_l6418_178bdb92fd_99 = _roots.bind(_Cell(value_99))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_101 = local_t2p_l6418_178bdb92fd_99.get()
                            _roots.operands[-1].append(value_101)
                            value_102 = _storage._copy_798546d244897c(value_101, False)
                            _roots.operands[-1].append(value_102)
                            value_103 = value_102.tag
                            value_104 = value_103 == 10
                            if value_104:
                                with _roots.heap.statement_context:
                                    value_105 = _roots.keep(None)
                                    try:
                                        value_107 = local_t2p_l6415_705a115dac_39.get()
                                        _roots.operands[-1].append(value_107)
                                        if value_107.tag != 6:
                                            raise PortableFault(1, None)
                                        value_108 = value_107._read(0)
                                        _roots.operands[-1].append(value_108)
                                        if value_108 is None:
                                            raise PortableFault(1, None)
                                        value_109 = value_108.get()
                                        _roots.operands[-1].append(value_109)
                                        value_106 = value_109
                                    except PortableFault as value_110:
                                        value_105 = value_110
                                        value_106 = None
                                    value_111 = local_t2p_l6418_178bdb92fd_99.get()
                                    _roots.operands[-1].append(value_111)
                                    if value_111.tag != 10:
                                        raise PortableFault(1, None)
                                    value_112 = value_111.cells[0].get()
                                    value_113 = _Cell(value_112)
                                    _roots.operands[-1].append(value_113)
                                    value_114 = local_t2p_l6418_178bdb92fd_99.get()
                                    _roots.operands[-1].append(value_114)
                                    if value_114.tag != 10:
                                        raise PortableFault(1, None)
                                    value_115 = value_114.cells[1].get()
                                    _roots.operands[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _roots.operands[-1].append(value_116)
                                    def value_117():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_117()
                                        return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5), (state, ))
                                    value_118 = _roots.keep(value_117())
                                    value_119 = _Cell(value_118)
                                    _roots.operands[-1].append(value_119)
                                    value_120 = local_t2p_l6418_178bdb92fd_99.get()
                                    _roots.operands[-1].append(value_120)
                                    if value_120.tag != 10:
                                        raise PortableFault(1, None)
                                    value_121 = value_120.cells[3].get()
                                    value_122 = _Cell(value_121)
                                    _roots.operands[-1].append(value_122)
                                    value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, [value_113, value_116, value_119, value_122])
                                    _roots.operands[-1].append(value_123)
                                    if value_105 is not None:
                                        raise value_105
                                    value_106._cell(5).value = _storage._store_798546d244897c(value_106._cell(5).value, value_123)
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_124 = [_Cell(item) for item in ("alt", "src", "width", "height", "naturalWidth", "naturalHeight", "complete", "currentSrc",)]
                        value_125 = _Vector(value_124, 8)
                        local_t2p_l6419_ecebcb4fef_125 = _roots.bind(_Cell(value_125))
                    finally:
                        _roots.heap.poll()
                    value_127 = _roots.keep(local_t2p_l6419_ecebcb4fef_125)
                    value_128 = _roots.keep(value_127)
                local_t2p_l6420_b9dbb1beb9_128 = _roots.bind(_Cell(value_128))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6421_fcf9035270_129 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_131 = local_t2p_l6421_fcf9035270_129
                            value_132 = local_t2p_l6420_b9dbb1beb9_128.get()
                            if value_132 is None:
                                raise PortableFault(1, None)
                            value_133 = value_132.get()
                            value_134 = len(value_133.cells)
                            value_135 = int(value_134) & ((1 << 64) - 1)
                            value_136 = float(value_135)
                            value_137 = value_131 < value_136
                            value_138 = value_137
                        finally:
                            _roots.heap.poll()
                        if not value_138:
                            break
                        try:
                            try:
                                value_139 = local_t2p_l6420_b9dbb1beb9_128.get()
                                if value_139 is None:
                                    raise PortableFault(1, None)
                                value_140 = value_139.get()
                                value_141 = local_t2p_l6421_fcf9035270_129
                                value_142 = value_141
                                if math.isnan(value_142):
                                    value_142 = 0
                                elif math.isinf(value_142):
                                    value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                                else:
                                    value_142 = int(value_142)
                                value_143 = int(value_142) & ((1 << 64) - 1)
                                if value_143 < 0 or value_143 >= len(value_140.cells):
                                    raise PortableFault(1, None)
                                value_144 = value_140.cells[value_143].get()
                                local_t2p_l6422_591f54e745_144 = value_144
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_146 = local_t2p_l6414_64284d0821_33.get()
                                _roots.operands[-1].append(value_146)
                                value_147 = _storage._copy_37f69ecb266d05(value_146, False)
                                _roots.operands[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _roots.operands[-1].append(value_148)
                                value_149 = _Cell("HTMLImageElement.prototype")
                                _roots.operands[-1].append(value_149)
                                value_150 = local_t2p_l6422_591f54e745_144
                                value_151 = _Cell(value_150)
                                _roots.operands[-1].append(value_151)
                                value_152 = _Cell("get")
                                _roots.operands[-1].append(value_152)
                                value_153 = local_t2p_l6412_84099ccb17_23.get()
                                _roots.operands[-1].append(value_153)
                                value_154 = _Cell(value_153)
                                _roots.operands[-1].append(value_154)
                                value_155 = local_t2p_l6422_591f54e745_144
                                value_156 = _Cell(value_155)
                                _roots.operands[-1].append(value_156)
                                def value_157(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_158 = capture0.get()
                                        value_159 = _Cell(value_158)
                                        value_160 = capture1.get()
                                        value_161 = _Cell(value_160)
                                        return value_157(value_159, value_161)
                                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046), (state, capture0, capture1,))
                                value_162 = _roots.keep(value_157(value_154, value_156))
                                value_163 = _Cell(value_162)
                                _roots.operands[-1].append(value_163)
                                value_164 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_148, value_149, value_151, value_152, value_163)
                                _roots.operands[-1].append(value_164)
                            with _roots.heap.statement_context:
                                value_165 = local_t2p_l6422_591f54e745_144
                                value_166 = value_165 == "alt"
                                value_167 = value_166
                                if not value_166:
                                    value_168 = local_t2p_l6422_591f54e745_144
                                    value_169 = value_168 == "src"
                                    value_167 = value_169
                                value_170 = value_167
                                if not value_167:
                                    value_171 = local_t2p_l6422_591f54e745_144
                                    value_172 = value_171 == "width"
                                    value_170 = value_172
                                value_173 = value_170
                                if not value_170:
                                    value_174 = local_t2p_l6422_591f54e745_144
                                    value_175 = value_174 == "height"
                                    value_173 = value_175
                                if value_173:
                                    with _roots.heap.statement_context:
                                        value_176 = local_t2p_l6414_64284d0821_33.get()
                                        _roots.operands[-1].append(value_176)
                                        value_177 = _storage._copy_37f69ecb266d05(value_176, False)
                                        _roots.operands[-1].append(value_177)
                                        value_178 = _Cell(value_177)
                                        _roots.operands[-1].append(value_178)
                                        value_179 = _Cell("HTMLImageElement.prototype")
                                        _roots.operands[-1].append(value_179)
                                        value_180 = local_t2p_l6422_591f54e745_144
                                        value_181 = _Cell(value_180)
                                        _roots.operands[-1].append(value_181)
                                        value_182 = _Cell("set")
                                        _roots.operands[-1].append(value_182)
                                        value_183 = local_t2p_l6412_84099ccb17_23.get()
                                        _roots.operands[-1].append(value_183)
                                        value_184 = _Cell(value_183)
                                        _roots.operands[-1].append(value_184)
                                        value_185 = local_t2p_l6413_823b2a097c_27.get()
                                        _roots.operands[-1].append(value_185)
                                        value_186 = _Cell(value_185)
                                        _roots.operands[-1].append(value_186)
                                        value_187 = local_t2p_l6422_591f54e745_144
                                        value_188 = _Cell(value_187)
                                        _roots.operands[-1].append(value_188)
                                        def value_189(capture0, capture1, capture2):
                                            def invoke(argument3, argument4):
                                                return fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_190 = capture0.get()
                                                value_191 = _Cell(value_190)
                                                value_192 = capture1.get()
                                                value_193 = _Cell(value_192)
                                                value_194 = capture2.get()
                                                value_195 = _Cell(value_194)
                                                return value_189(value_191, value_193, value_195)
                                            return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01), (state, capture0, capture1, capture2,))
                                        value_196 = _roots.keep(value_189(value_184, value_186, value_188))
                                        value_197 = _Cell(value_196)
                                        _roots.operands[-1].append(value_197)
                                        value_198 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_178, value_179, value_181, value_182, value_197)
                                        _roots.operands[-1].append(value_198)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_199 = local_t2p_l6421_fcf9035270_129
                                value_200 = value_199 + 1.0
                                local_t2p_l6421_fcf9035270_129 = value_200
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_201 = local_t2p_l6414_64284d0821_33.get()
                _roots.operands[-1].append(value_201)
                value_202 = _storage._copy_37f69ecb266d05(value_201, False)
                _roots.operands[-1].append(value_202)
                value_203 = _Cell(value_202)
                _roots.operands[-1].append(value_203)
                value_204 = _Cell("HTMLImageElement.prototype")
                _roots.operands[-1].append(value_204)
                value_205 = _Cell("decode")
                _roots.operands[-1].append(value_205)
                value_206 = _Cell("value")
                _roots.operands[-1].append(value_206)
                value_207 = local_t2p_l6412_84099ccb17_23.get()
                _roots.operands[-1].append(value_207)
                value_208 = _Cell(value_207)
                _roots.operands[-1].append(value_208)
                value_209 = local_t2p_l6413_823b2a097c_27.get()
                _roots.operands[-1].append(value_209)
                value_210 = _Cell(value_209)
                _roots.operands[-1].append(value_210)
                def value_211(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_212 = capture0.get()
                        value_213 = _Cell(value_212)
                        value_214 = capture1.get()
                        value_215 = _Cell(value_214)
                        return value_211(value_213, value_215)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa), (state, capture0, capture1,))
                value_216 = _roots.keep(value_211(value_208, value_210))
                value_217 = _Cell(value_216)
                _roots.operands[-1].append(value_217)
                value_218 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_203, value_204, value_205, value_206, value_217)
                _roots.operands[-1].append(value_218)
            try:
                value_219 = local_t2p_l6413_823b2a097c_27.get()
                if value_219 is None:
                    raise PortableFault(1, None)
                value_220 = value_219.get()
                value_221 = (value_220._fields[0].get() if value_220._addressed & (1 << 0) else value_220._fields[0])
                if value_221 is None:
                    raise PortableFault(1, None)
                value_222 = value_221.get()
                value_223 = (value_222._fields[5].get() if value_222._addressed & (1 << 5) else value_222._fields[5])
                local_t2p_l6423_8e6c104431_223 = _roots.bind(_Cell(value_223))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_225 = _roots.keep(None)
                try:
                    value_227 = local_t2p_l6413_823b2a097c_27.get()
                    _roots.operands[-1].append(value_227)
                    if value_227 is None:
                        raise PortableFault(1, None)
                    value_228 = value_227.get()
                    _roots.operands[-1].append(value_228)
                    value_229 = (value_228._fields[0].get() if value_228._addressed & (1 << 0) else value_228._fields[0])
                    _roots.operands[-1].append(value_229)
                    if value_229 is None:
                        raise PortableFault(1, None)
                    value_230 = value_229.get()
                    _roots.operands[-1].append(value_230)
                    value_226 = value_230
                except PortableFault as value_231:
                    value_225 = value_231
                    value_226 = None
                value_232 = local_t2p_l6412_84099ccb17_23.get()
                _roots.operands[-1].append(value_232)
                value_233 = _Cell(value_232)
                _roots.operands[-1].append(value_233)
                value_234 = local_t2p_l6423_8e6c104431_223.get()
                _roots.operands[-1].append(value_234)
                value_235 = _Cell(value_234)
                _roots.operands[-1].append(value_235)
                def value_236(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_237 = capture0.get()
                        value_238 = _Cell(value_237)
                        value_239 = capture1.get()
                        value_240 = value_239.clone() if value_239 is not None else None
                        value_241 = _Cell(value_240)
                        return value_236(value_238, value_241)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248), (state, capture0, capture1,))
                value_242 = _roots.keep(value_236(value_233, value_235))
                if value_225 is not None:
                    raise value_225
                value_226._cell(5).value = value_242
            try:
                value_243 = local_t2p_l6412_84099ccb17_23.get()
                _roots.operands[0].append(value_243)
                return value_243
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15 = False
def fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15(state, local_t2p_l6424_fe1d9a9dbc_0, local_t2p_l6425_61ff743527_1, local_t2p_l6426_276ffa1285_2, local_t2p_l6427_158e6c43c0_3, local_t2p_l6428_994cb05f52_4, local_t2p_l6429_ba7fe5f4d1_5) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15"
    global _linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15 = True
    with state._heap.frame(state, (local_t2p_l6424_fe1d9a9dbc_0, local_t2p_l6425_61ff743527_1, local_t2p_l6426_276ffa1285_2, local_t2p_l6427_158e6c43c0_3, local_t2p_l6428_994cb05f52_4, local_t2p_l6429_ba7fe5f4d1_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l6424_fe1d9a9dbc_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                value_10 = _roots.keep(not (value_9))
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = _Cell("t2p: image completion after document retirement")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_11)
                        _roots.operands[-1].append(value_12)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6430_94138ad800_12 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_14 = local_t2p_l6430_94138ad800_12
                            value_15 = local_t2p_l6424_fe1d9a9dbc_0.get()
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
                            _roots.heap.poll()
                        if not value_23:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_24 = local_t2p_l6424_fe1d9a9dbc_0.get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
                                _roots.operands[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = local_t2p_l6430_94138ad800_12
                                value_29 = _roots.keep(value_28)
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
                                _roots.operands[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                value_34 = local_t2p_l6425_61ff743527_1.get()
                                _roots.operands[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _roots.operands[-1].append(value_35)
                                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                                value_37 = value_33 == value_36
                                value_38 = value_37
                                if value_37:
                                    value_39 = local_t2p_l6424_fe1d9a9dbc_0.get()
                                    _roots.operands[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _roots.operands[-1].append(value_40)
                                    value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
                                    _roots.operands[-1].append(value_41)
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _roots.operands[-1].append(value_42)
                                    value_43 = local_t2p_l6430_94138ad800_12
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
                                    _roots.operands[-1].append(value_46)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                    value_49 = local_t2p_l6425_61ff743527_1.get()
                                    _roots.operands[-1].append(value_49)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _roots.operands[-1].append(value_50)
                                    value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                                    value_52 = value_48 == value_51
                                    value_38 = value_52
                                value_53 = value_38
                                if value_38:
                                    value_54 = local_t2p_l6424_fe1d9a9dbc_0.get()
                                    _roots.operands[-1].append(value_54)
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    _roots.operands[-1].append(value_55)
                                    value_56 = (value_55._fields[3].get() if value_55._addressed & (1 << 3) else value_55._fields[3])
                                    _roots.operands[-1].append(value_56)
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    _roots.operands[-1].append(value_57)
                                    value_58 = local_t2p_l6430_94138ad800_12
                                    value_59 = _roots.keep(value_58)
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
                                    _roots.operands[-1].append(value_61)
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    _roots.operands[-1].append(value_62)
                                    value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
                                    value_64 = local_t2p_l6425_61ff743527_1.get()
                                    _roots.operands[-1].append(value_64)
                                    if value_64 is None:
                                        raise PortableFault(1, None)
                                    value_65 = value_64.get()
                                    _roots.operands[-1].append(value_65)
                                    value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                                    value_67 = value_63 == value_66
                                    value_53 = value_67
                                if value_53:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_68():
                                                nonlocal local_t2p_l6430_94138ad800_12
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_69 = _Vector([], 0)
                                                        local_t2p_l6431_ca77037542_69 = _roots.bind(_Cell(value_69))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_71 = _roots.keep(local_t2p_l6431_ca77037542_69)
                                                    value_72 = _roots.keep(value_71)
                                                return value_72
                                            value_73 = _roots.keep(value_68())
                                            local_t2p_l6432_94ae4c9159_73 = _roots.bind(_Cell(value_73))
                                        with _roots.heap.statement_context:
                                            def value_75():
                                                nonlocal local_t2p_l6430_94138ad800_12
                                                try:
                                                    local_t2p_l6433_cfc64e50fb_75 = 0.0
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_77 = local_t2p_l6433_cfc64e50fb_75
                                                            value_78 = local_t2p_l6424_fe1d9a9dbc_0.get()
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
                                                            _roots.heap.poll()
                                                        if not value_86:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_87 = local_t2p_l6433_cfc64e50fb_75
                                                                value_88 = local_t2p_l6430_94138ad800_12
                                                                value_89 = value_87 != value_88
                                                                if value_89:
                                                                    with _roots.heap.statement_context:
                                                                        value_90 = local_t2p_l6432_94ae4c9159_73.get()
                                                                        _roots.operands[-1].append(value_90)
                                                                        if value_90 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_91 = value_90.get()
                                                                        _roots.operands[-1].append(value_91)
                                                                        value_92 = local_t2p_l6424_fe1d9a9dbc_0.get()
                                                                        _roots.operands[-1].append(value_92)
                                                                        if value_92 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_93 = value_92.get()
                                                                        _roots.operands[-1].append(value_93)
                                                                        value_94 = (value_93._fields[3].get() if value_93._addressed & (1 << 3) else value_93._fields[3])
                                                                        _roots.operands[-1].append(value_94)
                                                                        if value_94 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_95 = value_94.get()
                                                                        _roots.operands[-1].append(value_95)
                                                                        value_96 = local_t2p_l6433_cfc64e50fb_75
                                                                        value_97 = _roots.keep(value_96)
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
                                                                        _roots.operands[-1].append(value_99)
                                                                        value_100 = _roots.keep(value_91.capacity)
                                                                        try:
                                                                            value_91.cells.append(_Cell(value_99))
                                                                            value_101 = _roots.keep(len(value_91.cells))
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
                                                                value_102 = local_t2p_l6433_cfc64e50fb_75
                                                                value_103 = value_102 + 1.0
                                                                local_t2p_l6433_cfc64e50fb_75 = value_103
                                                            finally:
                                                                _roots.heap.poll()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_75()
                                        try:
                                            value_104 = None
                                            try:
                                                value_106 = local_t2p_l6424_fe1d9a9dbc_0.get()
                                                if value_106 is None:
                                                    raise PortableFault(1, None)
                                                value_107 = value_106.get()
                                                value_105 = value_107
                                            except PortableFault as value_108:
                                                value_104 = value_108
                                                value_105 = None
                                            value_109 = local_t2p_l6432_94ae4c9159_73.get()
                                            if value_104 is not None:
                                                raise value_104
                                            value_105._cell(3).value = value_109
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_110 = local_t2p_l6427_158e6c43c0_3.get()
                                            value_111 = value_110 < 0.0
                                            value_112 = value_111
                                            if not value_111:
                                                value_113 = local_t2p_l6428_994cb05f52_4.get()
                                                value_114 = value_113 < 0.0
                                                value_112 = value_114
                                            value_115 = value_112
                                            if not value_112:
                                                value_116 = local_t2p_l6427_158e6c43c0_3.get()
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
                                                value_120 = local_t2p_l6428_994cb05f52_4.get()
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
                                                value_124 = local_t2p_l6429_ba7fe5f4d1_5.get()
                                                value_125 = value_124
                                                if value_124:
                                                    value_126 = local_t2p_l6427_158e6c43c0_3.get()
                                                    value_127 = value_126 == 0.0
                                                    value_128 = value_127
                                                    if not value_127:
                                                        value_129 = local_t2p_l6428_994cb05f52_4.get()
                                                        value_130 = value_129 == 0.0
                                                        value_128 = value_130
                                                    value_125 = value_128
                                                value_123 = value_125
                                            if value_123:
                                                def value_131():
                                                    nonlocal local_t2p_l6430_94138ad800_12
                                                    with _roots.heap.statement_context:
                                                        value_132 = _Cell("t2p: invalid native image completion dimensions")
                                                        _roots.operands[-1].append(value_132)
                                                        value_133 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_132)
                                                        _roots.operands[-1].append(value_133)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                value_131()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_134 = local_t2p_l6424_fe1d9a9dbc_0.get()
                                            _roots.operands[-1].append(value_134)
                                            if value_134 is None:
                                                raise PortableFault(1, None)
                                            value_135 = value_134.get()
                                            _roots.operands[-1].append(value_135)
                                            value_136 = (value_135._fields[4].get() if value_135._addressed & (1 << 4) else value_135._fields[4])
                                            _roots.operands[-1].append(value_136)
                                            if value_136 is None:
                                                raise PortableFault(1, None)
                                            value_137 = value_136.get()
                                            _roots.operands[-1].append(value_137)
                                            def value_138():
                                                nonlocal local_t2p_l6430_94138ad800_12
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_139 = local_t2p_l6425_61ff743527_1.get()
                                                        value_140 = local_t2p_l6426_276ffa1285_2.get()
                                                        value_141 = local_t2p_l6427_158e6c43c0_3.get()
                                                        value_142 = local_t2p_l6428_994cb05f52_4.get()
                                                        value_143 = local_t2p_l6429_ba7fe5f4d1_5.get()
                                                        value_144 = Type_t2p_rt_browser_images_ts_ImageCompletion_281b8f366f(value_139, value_140, value_141, value_142, value_143)
                                                        local_t2p_l6434_f511ac9efd_144 = _roots.bind(_Cell(value_144))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_146 = _roots.keep(local_t2p_l6434_f511ac9efd_144)
                                                    value_147 = _roots.keep(value_146)
                                                return value_147
                                            value_148 = _roots.keep(value_138())
                                            value_149 = _roots.keep(value_137.capacity)
                                            try:
                                                value_137.cells.append(_Cell(value_148))
                                                value_150 = _roots.keep(len(value_137.cells))
                                                value_137.capacity = value_149 if value_150 <= value_149 else max(value_150, max(1, value_149 * 2))
                                                if value_137.capacity != value_149:
                                                    value_137.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        try:
                                            return None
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
                                value_151 = local_t2p_l6430_94138ad800_12
                                value_152 = value_151 + 1.0
                                local_t2p_l6430_94138ad800_12 = value_152
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_153 = _Cell("t2p: image completion has no pending request")
                _roots.operands[-1].append(value_153)
                value_154 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_153)
                _roots.operands[-1].append(value_154)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_images_ts_jsBrowserImageT_37c0040d85(state, local_t2p_l6435_4a59cee6d6_0) -> bool:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImageT_37c0040d85"
    with state._heap.frame(state, (local_t2p_l6435_4a59cee6d6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l6435_4a59cee6d6_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _roots.keep(len(value_5.cells))
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 == 0.0
                if value_9:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_10 = local_t2p_l6435_4a59cee6d6_0.get()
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
                local_t2p_l6436_b10280135a_16 = _roots.bind(_Cell(value_16))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l6437_dcacb62039_18 = _roots.bind(_Cell(value_18))
                    finally:
                        _roots.heap.poll()
                    value_20 = _roots.keep(local_t2p_l6437_dcacb62039_18)
                    value_21 = _roots.keep(value_20)
                local_t2p_l6438_ae5e69fe87_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6439_8b692fd407_22 = 1.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_24 = local_t2p_l6439_8b692fd407_22
                            value_25 = local_t2p_l6435_4a59cee6d6_0.get()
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
                            _roots.heap.poll()
                        if not value_33:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_34 = local_t2p_l6438_ae5e69fe87_21.get()
                                _roots.operands[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _roots.operands[-1].append(value_35)
                                value_36 = local_t2p_l6435_4a59cee6d6_0.get()
                                _roots.operands[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
                                _roots.operands[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _roots.operands[-1].append(value_39)
                                value_40 = local_t2p_l6439_8b692fd407_22
                                value_41 = _roots.keep(value_40)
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
                                _roots.operands[-1].append(value_43)
                                value_44 = _roots.keep(value_35.capacity)
                                try:
                                    value_35.cells.append(_Cell(value_43))
                                    value_45 = _roots.keep(len(value_35.cells))
                                    value_35.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                                    if value_35.capacity != value_44:
                                        value_35.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_46 = local_t2p_l6439_8b692fd407_22
                                value_47 = value_46 + 1.0
                                local_t2p_l6439_8b692fd407_22 = value_47
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_48 = None
                try:
                    value_50 = local_t2p_l6435_4a59cee6d6_0.get()
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50.get()
                    value_49 = value_51
                except PortableFault as value_52:
                    value_48 = value_52
                    value_49 = None
                value_53 = local_t2p_l6438_ae5e69fe87_21.get()
                if value_48 is not None:
                    raise value_48
                value_49._cell(4).value = value_53
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_54 = local_t2p_l6435_4a59cee6d6_0.get()
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l6436_b10280135a_16.get()
                _roots.operands[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _roots.operands[-1].append(value_57)
                value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                _roots.operands[-1].append(value_58)
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _roots.operands[-1].append(value_59)
                value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_55, value_61)
                _roots.operands[-1].append(value_62)
                local_t2p_l6440_5dd4bea97a_62 = _roots.bind(_Cell(value_62))
            with _roots.heap.statement_context:
                value_64 = local_t2p_l6440_5dd4bea97a_62.get()
                _roots.operands[-1].append(value_64)
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _roots.operands[-1].append(value_65)
                value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                value_67 = local_t2p_l6436_b10280135a_16.get()
                _roots.operands[-1].append(value_67)
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _roots.operands[-1].append(value_68)
                value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                _roots.operands[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _roots.operands[-1].append(value_70)
                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                value_72 = value_66 != value_71
                if value_72:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_73 = None
                try:
                    value_75 = local_t2p_l6440_5dd4bea97a_62.get()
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
                _roots.heap.poll()
            try:
                value_78 = None
                try:
                    value_80 = local_t2p_l6440_5dd4bea97a_62.get()
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80.get()
                    value_79 = value_81
                except PortableFault as value_82:
                    value_78 = value_82
                    value_79 = None
                value_83 = local_t2p_l6436_b10280135a_16.get()
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                value_85 = (value_84._fields[4].get() if value_84._addressed & (1 << 4) else value_84._fields[4])
                value_86 = not (value_85)
                if value_78 is not None:
                    raise value_78
                value_79._cell(7).value = value_86
            finally:
                _roots.heap.poll()
            try:
                value_87 = None
                try:
                    value_89 = local_t2p_l6440_5dd4bea97a_62.get()
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89.get()
                    value_88 = value_90
                except PortableFault as value_91:
                    value_87 = value_91
                    value_88 = None
                value_92 = local_t2p_l6436_b10280135a_16.get()
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                if value_87 is not None:
                    raise value_87
                value_88._cell(3).value = value_94
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_95 = _roots.keep(None)
                try:
                    value_97 = local_t2p_l6440_5dd4bea97a_62.get()
                    _roots.operands[-1].append(value_97)
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_98 = value_97.get()
                    _roots.operands[-1].append(value_98)
                    value_96 = value_98
                except PortableFault as value_99:
                    value_95 = value_99
                    value_96 = None
                value_100 = local_t2p_l6436_b10280135a_16.get()
                _roots.operands[-1].append(value_100)
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100.get()
                _roots.operands[-1].append(value_101)
                value_102 = (value_101._fields[4].get() if value_101._addressed & (1 << 4) else value_101._fields[4])
                if value_102:
                    value_104 = local_t2p_l6436_b10280135a_16.get()
                    _roots.operands[-1].append(value_104)
                    if value_104 is None:
                        raise PortableFault(1, None)
                    value_105 = value_104.get()
                    _roots.operands[-1].append(value_105)
                    value_106 = (value_105._fields[2].get() if value_105._addressed & (1 << 2) else value_105._fields[2])
                    value_103 = value_106
                else:
                    value_103 = 0.0
                if value_95 is not None:
                    raise value_95
                value_96._cell(5).value = value_103
            with _roots.heap.statement_context:
                value_107 = _roots.keep(None)
                try:
                    value_109 = local_t2p_l6440_5dd4bea97a_62.get()
                    _roots.operands[-1].append(value_109)
                    if value_109 is None:
                        raise PortableFault(1, None)
                    value_110 = value_109.get()
                    _roots.operands[-1].append(value_110)
                    value_108 = value_110
                except PortableFault as value_111:
                    value_107 = value_111
                    value_108 = None
                value_112 = local_t2p_l6436_b10280135a_16.get()
                _roots.operands[-1].append(value_112)
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112.get()
                _roots.operands[-1].append(value_113)
                value_114 = (value_113._fields[4].get() if value_113._addressed & (1 << 4) else value_113._fields[4])
                if value_114:
                    value_116 = local_t2p_l6436_b10280135a_16.get()
                    _roots.operands[-1].append(value_116)
                    if value_116 is None:
                        raise PortableFault(1, None)
                    value_117 = value_116.get()
                    _roots.operands[-1].append(value_117)
                    value_118 = (value_117._fields[3].get() if value_117._addressed & (1 << 3) else value_117._fields[3])
                    value_115 = value_118
                else:
                    value_115 = 0.0
                if value_107 is not None:
                    raise value_107
                value_108._cell(6).value = value_115
            with _roots.heap.statement_context:
                value_119 = local_t2p_l6435_4a59cee6d6_0.get()
                _roots.operands[-1].append(value_119)
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                _roots.operands[-1].append(value_120)
                value_121 = (value_120._fields[0].get() if value_120._addressed & (1 << 0) else value_120._fields[0])
                _roots.operands[-1].append(value_121)
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121.get()
                _roots.operands[-1].append(value_122)
                value_123 = (value_122._fields[6].get() if value_122._addressed & (1 << 6) else value_122._fields[6])
                _roots.operands[-1].append(value_123)
                value_124 = local_t2p_l6435_4a59cee6d6_0.get()
                _roots.operands[-1].append(value_124)
                value_125 = _Cell(value_124)
                _roots.operands[-1].append(value_125)
                value_126 = local_t2p_l6436_b10280135a_16.get()
                _roots.operands[-1].append(value_126)
                value_127 = _Cell(value_126)
                _roots.operands[-1].append(value_127)
                value_128 = local_t2p_l6440_5dd4bea97a_62.get()
                _roots.operands[-1].append(value_128)
                value_129 = _Cell(value_128)
                _roots.operands[-1].append(value_129)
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
                _roots.operands[-1].append(value_138)
            try:
                return True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_images_ts_jsBrowserImages_9baaf076e7(state, local_t2p_l6441_26051437fc_0) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImages_9baaf076e7"
    with state._heap.frame(state, (local_t2p_l6441_26051437fc_0,)) as _roots:
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l6441_26051437fc_0.get()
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
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = _roots.keep(None)
                try:
                    value_9 = local_t2p_l6441_26051437fc_0.get()
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l6442_8c197591c6_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l6442_8c197591c6_12)
                    value_15 = _roots.keep(value_14)
                if value_7 is not None:
                    raise value_7
                value_8._cell(2).value = value_15
            with _roots.heap.statement_context:
                value_16 = _roots.keep(None)
                try:
                    value_18 = local_t2p_l6441_26051437fc_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l6443_1ef95dedee_21 = _roots.bind(_Cell(value_21))
                    finally:
                        _roots.heap.poll()
                    value_23 = _roots.keep(local_t2p_l6443_1ef95dedee_21)
                    value_24 = _roots.keep(value_23)
                if value_16 is not None:
                    raise value_16
                value_17._cell(3).value = value_24
            with _roots.heap.statement_context:
                value_25 = _roots.keep(None)
                try:
                    value_27 = local_t2p_l6441_26051437fc_0.get()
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
                        local_t2p_l6444_e25ac3a265_30 = _roots.bind(_Cell(value_30))
                    finally:
                        _roots.heap.poll()
                    value_32 = _roots.keep(local_t2p_l6444_e25ac3a265_30)
                    value_33 = _roots.keep(value_32)
                if value_25 is not None:
                    raise value_25
                value_26._cell(4).value = value_33
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8 = False
def fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, local_t2p_l6445_34ffb58eab_0) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8"
    global _linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8 = True
    with state._heap.frame(state, (local_t2p_l6445_34ffb58eab_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l6445_34ffb58eab_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                if value_4:
                    try:
                        value_5 = local_t2p_l6445_34ffb58eab_0.get()
                        if value_5.tag != 4:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        return value_6
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = _Cell("t2p: image catalog text missing")
                _roots.operands[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                _roots.operands[-1].append(value_8)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476 = False
def fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476(state, local_t2p_l6446_aeab2e10d9_0) -> float:
    "Generated function: fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476"
    global _linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476 = True
    with state._heap.frame(state, (local_t2p_l6446_aeab2e10d9_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l6446_aeab2e10d9_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 3
                if value_4:
                    try:
                        value_5 = local_t2p_l6446_aeab2e10d9_0.get()
                        if value_5.tag != 3:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        return value_6
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = _Cell("t2p: image catalog dimension missing")
                _roots.operands[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                _roots.operands[-1].append(value_8)
            try:
                return 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f = False
def fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f(state, local_t2p_l6447_ec92b47a82_0, local_t2p_l6448_bcc1d6fcd3_1):
    "Generated function: fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f"
    global _linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f = True
    with state._heap.frame(state, (local_t2p_l6447_ec92b47a82_0, local_t2p_l6448_bcc1d6fcd3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6449_df07d7e3f3_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        with _roots.heap.statement_context:
                            value_4 = local_t2p_l6449_df07d7e3f3_2
                            value_5 = local_t2p_l6447_ec92b47a82_0.get()
                            _roots.operands[-1].append(value_5)
                            value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                            _roots.operands[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _roots.operands[-1].append(value_7)
                            value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_7)
                            value_9 = value_4 < value_8
                            value_10 = value_9
                        if not value_10:
                            break
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_11 = local_t2p_l6447_ec92b47a82_0.get()
                                    _roots.operands[-1].append(value_11)
                                    value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                                    _roots.operands[-1].append(value_12)
                                    value_13 = _Cell(value_12)
                                    _roots.operands[-1].append(value_13)
                                    value_14 = local_t2p_l6449_df07d7e3f3_2
                                    value_15 = _Cell(value_14)
                                    _roots.operands[-1].append(value_15)
                                    value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_13, value_15)
                                    _roots.operands[-1].append(value_16)
                                    local_t2p_l6450_434bd544d0_16 = _roots.bind(_Cell(value_16))
                                with _roots.heap.statement_context:
                                    value_18 = local_t2p_l6448_bcc1d6fcd3_1.get()
                                    value_19 = local_t2p_l6450_434bd544d0_16.get()
                                    _roots.operands[-1].append(value_19)
                                    value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                                    _roots.operands[-1].append(value_20)
                                    value_21 = _Cell(value_20)
                                    _roots.operands[-1].append(value_21)
                                    value_22 = _Cell("request")
                                    _roots.operands[-1].append(value_22)
                                    value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_21, value_22)
                                    _roots.operands[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _roots.operands[-1].append(value_24)
                                    value_25 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_24)
                                    value_26 = value_18 == value_25
                                    value_27 = value_26
                                    if not value_26:
                                        value_28 = local_t2p_l6448_bcc1d6fcd3_1.get()
                                        value_29 = local_t2p_l6450_434bd544d0_16.get()
                                        _roots.operands[-1].append(value_29)
                                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                        _roots.operands[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _roots.operands[-1].append(value_31)
                                        value_32 = _Cell("url")
                                        _roots.operands[-1].append(value_32)
                                        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_31, value_32)
                                        _roots.operands[-1].append(value_33)
                                        value_34 = _Cell(value_33)
                                        _roots.operands[-1].append(value_34)
                                        value_35 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_34)
                                        value_36 = value_28 == value_35
                                        value_27 = value_36
                                    if value_27:
                                        def value_37():
                                            nonlocal local_t2p_l6449_df07d7e3f3_2
                                            with _roots.heap.statement_context:
                                                value_38 = local_t2p_l6450_434bd544d0_16.get()
                                                _roots.operands[-1].append(value_38)
                                                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                                _roots.operands[-1].append(value_39)
                                                raise _Return(value_39)
                                        value_37()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_40 = local_t2p_l6449_df07d7e3f3_2
                                value_41 = value_40 + 1.0
                                local_t2p_l6449_df07d7e3f3_2 = value_41
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_42 = local_t2p_l6448_bcc1d6fcd3_1.get()
                value_43 = "t2p: image resource is outside the bound static catalog: " + value_42
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_44)
                _roots.operands[-1].append(value_45)
                _roots.operands[0].append(value_45)
                return value_45
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_images_ts_jsBrowserImageC_480e39a651(state, local_t2p_l6451_23659a32de_0, local_t2p_l6452_1b66c9662e_1) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_jsBrowserImageC_480e39a651"
    with state._heap.frame(state, (local_t2p_l6451_23659a32de_0, local_t2p_l6452_1b66c9662e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _roots.keep(None)
                try:
                    value_5 = local_t2p_l6451_23659a32de_0.get()
                    _roots.operands[-1].append(value_5)
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    _roots.operands[-1].append(value_6)
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l6452_1b66c9662e_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _storage._copy_37f69ecb266d05(value_12, True)
                        value_14 = _Cell(value_13)
                        return value_11(value_14)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c), (state, capture0,))
                value_15 = _roots.keep(value_11(value_10))
                if value_3 is not None:
                    raise value_3
                value_4._cell(8).value = value_15
            with _roots.heap.statement_context:
                value_16 = _roots.keep(None)
                try:
                    value_18 = local_t2p_l6451_23659a32de_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                value_21 = local_t2p_l6451_23659a32de_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l6452_1b66c9662e_1.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture1.get()
                        value_30 = _storage._copy_37f69ecb266d05(value_29, True)
                        value_31 = _Cell(value_30)
                        return value_26(value_28, value_31)
                    return _Function(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac, invoke, clone, state._function_code(fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac), (state, capture0, capture1,))
                value_32 = _roots.keep(value_26(value_22, value_25))
                if value_16 is not None:
                    raise value_16
                value_17._cell(7).value = value_32
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9(state, local_t2p_l6453_c955e79c3e_0) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_4_b80b008fd9"
    with state._heap.frame(state, (local_t2p_l6453_c955e79c3e_0,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979(state, local_t2p_l6454_56f9bd8438_0) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_f4dc082979 = True
    with state._heap.frame(state, (local_t2p_l6454_56f9bd8438_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("t2p: relative image URL needs its original document base/resource owner")
                _roots.operands[-1].append(value_2)
                value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_2)
                _roots.operands[-1].append(value_3)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db(state, local_t2p_l6455_93e9340ccf_0, local_t2p_l6456_59e50b698b_1):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_4_3b469ef9db = True
    with state._heap.frame(state, (local_t2p_l6455_93e9340ccf_0, local_t2p_l6456_59e50b698b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("Failed to construct 'Image': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _roots.operands[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d(state, local_t2p_l6457_efa1e420d1_0, local_t2p_l6458_a2a0fbec7e_1, local_t2p_l6459_8541a426dc_2, local_t2p_l6460_1f930e32f1_3):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d, unit_557cc4ea44b0, unit_aae94d9c4648
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_5ffade501d = True
    with state._heap.frame(state, (local_t2p_l6457_efa1e420d1_0, local_t2p_l6458_a2a0fbec7e_1, local_t2p_l6459_8541a426dc_2, local_t2p_l6460_1f930e32f1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6458_a2a0fbec7e_1.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("img")
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("http://www.w3.org/1999/xhtml")
                _roots.operands[-1].append(value_10)
                value_11 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateElement_55_de19d38db9(state, value_8, value_9, value_10)
                local_t2p_l6461_ba332a538a_11 = value_11
            with _roots.heap.statement_context:
                value_13 = local_t2p_l6458_a2a0fbec7e_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l6461_ba332a538a_11
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_14, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l6462_783b6c91a8_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                value_19 = local_t2p_l6460_1f930e32f1_3.get()
                _roots.operands[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _roots.operands[-1].append(value_20)
                value_21 = _roots.keep(len(value_20.cells))
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_23 > 0.0
                if value_24:
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l6457_efa1e420d1_0.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l6461_ba332a538a_11
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell("width")
                        _roots.operands[-1].append(value_29)
                        value_30 = local_t2p_l6460_1f930e32f1_3.get()
                        _roots.operands[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _roots.keep(0.0)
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
                        _roots.operands[-1].append(value_34)
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, value_26, value_28, value_29, value_36)
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l6460_1f930e32f1_3.get()
                _roots.operands[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _roots.operands[-1].append(value_39)
                value_40 = _roots.keep(len(value_39.cells))
                value_41 = int(value_40) & ((1 << 64) - 1)
                value_42 = float(value_41)
                value_43 = value_42 > 1.0
                if value_43:
                    with _roots.heap.statement_context:
                        value_44 = local_t2p_l6457_efa1e420d1_0.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = local_t2p_l6461_ba332a538a_11
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell("height")
                        _roots.operands[-1].append(value_48)
                        value_49 = local_t2p_l6460_1f930e32f1_3.get()
                        _roots.operands[-1].append(value_49)
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _roots.keep(1.0)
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
                        _roots.operands[-1].append(value_53)
                        value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        value_56 = fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, value_45, value_47, value_48, value_55)
                else:
                    pass
            try:
                value_57 = local_t2p_l6462_783b6c91a8_17.get()
                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                _roots.operands[0].append(value_58)
                return value_58
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5(state, local_t2p_l6463_8aa95d2f1b_0, local_t2p_l6464_eb8ce9e1f1_1):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_5_d6975771d5 = True
    with state._heap.frame(state, (local_t2p_l6463_8aa95d2f1b_0, local_t2p_l6464_eb8ce9e1f1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("Failed to construct 'HTMLImageElement': Illegal constructor")
                _roots.operands[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046(state, local_t2p_l6465_b7aa5645fe_0, local_t2p_l6466_abe44250e2_1, local_t2p_l6467_4ab6a02f82_2, local_t2p_l6468_c106151eda_3):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046, unit_232313f05355, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_6_d953a50046 = True
    with state._heap.frame(state, (local_t2p_l6465_b7aa5645fe_0, local_t2p_l6466_abe44250e2_1, local_t2p_l6467_4ab6a02f82_2, local_t2p_l6468_c106151eda_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6465_b7aa5645fe_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6467_4ab6a02f82_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, value_6, value_9)
                local_t2p_l6469_52d83c1bc0_10 = value_10
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6465_b7aa5645fe_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l6469_52d83c1bc0_10
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_13, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l6470_803217f0b9_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l6466_abe44250e2_1.get()
                value_19 = value_18 == "alt"
                if value_19:
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l6465_b7aa5645fe_0.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l6469_52d83c1bc0_10
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell("alt")
                        _roots.operands[-1].append(value_24)
                        value_25 = fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, value_21, value_23, value_24)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_26)
                        _roots.operands[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l6466_abe44250e2_1.get()
                value_29 = value_28 == "src"
                if value_29:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_30 = local_t2p_l6465_b7aa5645fe_0.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = local_t2p_l6469_52d83c1bc0_10
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("src")
                            _roots.operands[-1].append(value_34)
                            value_35 = fn_t2p_rt_browser_images_ts_attribute_1622__76a3d5f486(state, value_31, value_33, value_34)
                            local_t2p_l6471_2916d79e77_35 = value_35
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_37 = local_t2p_l6471_2916d79e77_35
                                    value_38 = value_37.encode('utf-16-le')
                                    def value_39(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_40 = value_39(value_38)
                                    local_t2p_l6472_8cf126c46f_40 = _roots.bind(_Cell(value_40))
                                finally:
                                    _roots.heap.poll()
                                value_42 = _roots.keep(local_t2p_l6472_8cf126c46f_40)
                                value_43 = _roots.keep(value_42)
                            local_t2p_l6473_a5468aa1f3_43 = _roots.bind(_Cell(value_43))
                        with _roots.heap.statement_context:
                            value_45 = local_t2p_l6471_2916d79e77_35
                            value_46 = value_45 == ""
                            value_47 = value_46
                            if not value_46:
                                value_48 = local_t2p_l6473_a5468aa1f3_43.get()
                                _roots.operands[-1].append(value_48)
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _roots.operands[-1].append(value_49)
                                value_50 = _roots.keep(len(value_49.cells))
                                value_51 = int(value_50) & ((1 << 64) - 1)
                                value_52 = float(value_51)
                                value_53 = value_52 >= 5.0
                                value_54 = value_53
                                if value_53:
                                    value_55 = local_t2p_l6473_a5468aa1f3_43.get()
                                    _roots.operands[-1].append(value_55)
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    _roots.operands[-1].append(value_56)
                                    value_57 = _roots.keep(0.0)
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
                                    value_62 = local_t2p_l6473_a5468aa1f3_43.get()
                                    _roots.operands[-1].append(value_62)
                                    if value_62 is None:
                                        raise PortableFault(1, None)
                                    value_63 = value_62.get()
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _roots.keep(1.0)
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
                                    value_69 = local_t2p_l6473_a5468aa1f3_43.get()
                                    _roots.operands[-1].append(value_69)
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _roots.keep(2.0)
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
                                    value_76 = local_t2p_l6473_a5468aa1f3_43.get()
                                    _roots.operands[-1].append(value_76)
                                    if value_76 is None:
                                        raise PortableFault(1, None)
                                    value_77 = value_76.get()
                                    _roots.operands[-1].append(value_77)
                                    value_78 = _roots.keep(3.0)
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
                                    value_83 = local_t2p_l6473_a5468aa1f3_43.get()
                                    _roots.operands[-1].append(value_83)
                                    if value_83 is None:
                                        raise PortableFault(1, None)
                                    value_84 = value_83.get()
                                    _roots.operands[-1].append(value_84)
                                    value_85 = _roots.keep(4.0)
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
                                with _roots.heap.statement_context:
                                    value_89 = local_t2p_l6471_2916d79e77_35
                                    value_90 = _Cell(value_89)
                                    _roots.operands[-1].append(value_90)
                                    value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_90)
                                    _roots.operands[-1].append(value_91)
                                    _roots.operands[0].append(value_91)
                                    return value_91
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_92 = local_t2p_l6465_b7aa5645fe_0.get()
                            _roots.operands[-1].append(value_92)
                            if value_92 is None:
                                raise PortableFault(1, None)
                            value_93 = value_92.get()
                            _roots.operands[-1].append(value_93)
                            value_94 = (value_93._fields[8].get() if value_93._addressed & (1 << 8) else value_93._fields[8])
                            _roots.operands[-1].append(value_94)
                            value_95 = local_t2p_l6471_2916d79e77_35
                            if value_94 is None:
                                raise PortableFault(1, None)
                            value_96 = value_94.invoke(value_95)
                            value_97 = _Cell(value_96)
                            _roots.operands[-1].append(value_97)
                            value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_97)
                            _roots.operands[-1].append(value_98)
                            _roots.operands[0].append(value_98)
                            return value_98
                else:
                    pass
            with _roots.heap.statement_context:
                value_99 = local_t2p_l6466_abe44250e2_1.get()
                value_100 = value_99 == "width"
                value_101 = value_100
                if not value_100:
                    value_102 = local_t2p_l6466_abe44250e2_1.get()
                    value_103 = value_102 == "height"
                    value_101 = value_103
                if value_101:
                    with _roots.heap.statement_context:
                        value_104 = local_t2p_l6465_b7aa5645fe_0.get()
                        _roots.operands[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        value_106 = local_t2p_l6469_52d83c1bc0_10
                        value_107 = _Cell(value_106)
                        _roots.operands[-1].append(value_107)
                        value_108 = local_t2p_l6466_abe44250e2_1.get()
                        value_109 = _Cell(value_108)
                        _roots.operands[-1].append(value_109)
                        value_110 = fn_t2p_rt_browser_images_ts_width_2877____9c40372016(state, value_105, value_107, value_109)
                        value_111 = _Cell(value_110)
                        _roots.operands[-1].append(value_111)
                        value_112 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_111)
                        _roots.operands[-1].append(value_112)
                        _roots.operands[0].append(value_112)
                        return value_112
                else:
                    pass
            with _roots.heap.statement_context:
                value_113 = local_t2p_l6466_abe44250e2_1.get()
                value_114 = value_113 == "naturalWidth"
                value_115 = value_114
                if not value_114:
                    value_116 = local_t2p_l6466_abe44250e2_1.get()
                    value_117 = value_116 == "naturalHeight"
                    value_115 = value_117
                if value_115:
                    with _roots.heap.statement_context:
                        value_118 = local_t2p_l6466_abe44250e2_1.get()
                        value_119 = value_118 == "naturalWidth"
                        if value_119:
                            value_121 = local_t2p_l6470_803217f0b9_16.get()
                            _roots.operands[-1].append(value_121)
                            if value_121 is None:
                                raise PortableFault(1, None)
                            value_122 = value_121.get()
                            _roots.operands[-1].append(value_122)
                            value_123 = (value_122._fields[5].get() if value_122._addressed & (1 << 5) else value_122._fields[5])
                            value_120 = value_123
                        else:
                            value_124 = local_t2p_l6470_803217f0b9_16.get()
                            _roots.operands[-1].append(value_124)
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124.get()
                            _roots.operands[-1].append(value_125)
                            value_126 = (value_125._fields[6].get() if value_125._addressed & (1 << 6) else value_125._fields[6])
                            value_120 = value_126
                        value_127 = _Cell(value_120)
                        _roots.operands[-1].append(value_127)
                        value_128 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_127)
                        _roots.operands[-1].append(value_128)
                        _roots.operands[0].append(value_128)
                        return value_128
                else:
                    pass
            with _roots.heap.statement_context:
                value_129 = local_t2p_l6466_abe44250e2_1.get()
                value_130 = value_129 == "complete"
                if value_130:
                    with _roots.heap.statement_context:
                        value_131 = local_t2p_l6470_803217f0b9_16.get()
                        _roots.operands[-1].append(value_131)
                        if value_131 is None:
                            raise PortableFault(1, None)
                        value_132 = value_131.get()
                        _roots.operands[-1].append(value_132)
                        value_133 = (value_132._fields[4].get() if value_132._addressed & (1 << 4) else value_132._fields[4])
                        value_134 = _Cell(value_133)
                        _roots.operands[-1].append(value_134)
                        value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_134)
                        _roots.operands[-1].append(value_135)
                        _roots.operands[0].append(value_135)
                        return value_135
                else:
                    pass
            with _roots.heap.statement_context:
                value_136 = local_t2p_l6470_803217f0b9_16.get()
                _roots.operands[-1].append(value_136)
                if value_136 is None:
                    raise PortableFault(1, None)
                value_137 = value_136.get()
                _roots.operands[-1].append(value_137)
                value_138 = (value_137._fields[3].get() if value_137._addressed & (1 << 3) else value_137._fields[3])
                value_139 = _Cell(value_138)
                _roots.operands[-1].append(value_139)
                value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_139)
                _roots.operands[-1].append(value_140)
                _roots.operands[0].append(value_140)
                return value_140
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01(state, local_t2p_l6474_f125e3bfc6_0, local_t2p_l6475_a32d9f1cfa_1, local_t2p_l6476_3753b8db96_2, local_t2p_l6477_8cccad2d86_3, local_t2p_l6478_f6d1d51e72_4):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01, unit_73e301235121, unit_8bbb157562b1, unit_bc6bfd611a40, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_7ca5b5de01 = True
    with state._heap.frame(state, (local_t2p_l6474_f125e3bfc6_0, local_t2p_l6475_a32d9f1cfa_1, local_t2p_l6476_3753b8db96_2, local_t2p_l6477_8cccad2d86_3, local_t2p_l6478_f6d1d51e72_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l6474_f125e3bfc6_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l6477_8cccad2d86_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, value_7, value_10)
                local_t2p_l6479_61a33ac381_11 = value_11
            with _roots.heap.statement_context:
                value_13 = local_t2p_l6478_f6d1d51e72_4.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = _roots.keep(len(value_14.cells))
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = float(value_16)
                value_18 = value_17 == 0.0
                if value_18:
                    with _roots.heap.statement_context:
                        value_19 = _Cell("t2p: direct image setter without argument needs its native conversion profile")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_19)
                        _roots.operands[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l6476_3753b8db96_2.get()
                value_22 = value_21 == "width"
                value_23 = value_22
                if not value_22:
                    value_24 = local_t2p_l6476_3753b8db96_2.get()
                    value_25 = value_24 == "height"
                    value_23 = value_25
                if value_23:
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l6474_f125e3bfc6_0.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l6479_61a33ac381_11
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = local_t2p_l6476_3753b8db96_2.get()
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = local_t2p_l6478_f6d1d51e72_4.get()
                        _roots.operands[-1].append(value_32)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _roots.keep(0.0)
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
                        _roots.operands[-1].append(value_36)
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = fn_t2p_rt_browser_images_ts_setDimension_31_851080887a(state, value_27, value_29, value_31, value_38)
                else:
                    with _roots.heap.statement_context:
                        value_40 = local_t2p_l6475_a32d9f1cfa_1.get()
                        _roots.operands[-1].append(value_40)
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = local_t2p_l6479_61a33ac381_11
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = local_t2p_l6476_3753b8db96_2.get()
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = local_t2p_l6478_f6d1d51e72_4.get()
                        _roots.operands[-1].append(value_48)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = _roots.keep(0.0)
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
                        _roots.operands[-1].append(value_52)
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = local_t2p_l6476_3753b8db96_2.get()
                        value_56 = "Failed to set the '" + value_55
                        value_57 = value_56 + "' property on 'HTMLImageElement': "
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_54, value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d(state, value_43, value_45, value_47, value_60)
            with _roots.heap.statement_context:
                value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa(state, local_t2p_l6480_45b1fd2c49_0, local_t2p_l6481_e8d9aa8d9d_1, local_t2p_l6482_08b294478d_2, local_t2p_l6483_05606bb492_3):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa, unit_557cc4ea44b0, unit_8bbb157562b1, unit_978244ecfe9e, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_7_bdc066e8aa = True
    with state._heap.frame(state, (local_t2p_l6480_45b1fd2c49_0, local_t2p_l6481_e8d9aa8d9d_1, local_t2p_l6482_08b294478d_2, local_t2p_l6483_05606bb492_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6480_45b1fd2c49_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6480_45b1fd2c49_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l6482_08b294478d_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_images_ts_imageIndex_2139_741b65fbc9(state, value_8, value_11)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_images_ts_state_1811____f5735de4d1(state, value_6, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l6484_77e93202fc_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_16)
                local_t2p_l6485_30737ed228_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l6484_77e93202fc_14.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = local_t2p_l6484_77e93202fc_14.get()
                        _roots.operands[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = (value_22._fields[5].get() if value_22._addressed & (1 << 5) else value_22._fields[5])
                        value_24 = value_23 > 0.0
                        value_25 = value_24
                        if value_24:
                            value_26 = local_t2p_l6484_77e93202fc_14.get()
                            _roots.operands[-1].append(value_26)
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            _roots.operands[-1].append(value_27)
                            value_28 = (value_27._fields[7].get() if value_27._addressed & (1 << 7) else value_27._fields[7])
                            value_29 = _roots.keep(not (value_28))
                            value_25 = value_29
                        if value_25:
                            with _roots.heap.statement_context:
                                value_30 = local_t2p_l6485_30737ed228_16.get()
                                _roots.operands[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _roots.operands[-1].append(value_31)
                                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                _roots.operands[-1].append(value_32)
                                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                with _roots.heap.scope_context:
                                    try:
                                        value_37 = _Vector([], 0)
                                        local_t2p_l6486_7bebc4b6b4_37 = _roots.bind(_Cell(value_37))
                                    finally:
                                        _roots.heap.poll()
                                    value_39 = _roots.keep(local_t2p_l6486_7bebc4b6b4_37)
                                    value_40 = _roots.keep(value_39)
                                value_41 = _Cell(value_40)
                                _roots.operands[-1].append(value_41)
                                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_34, value_36, value_41)
                                _roots.operands[-1].append(value_42)
                        else:
                            with _roots.heap.statement_context:
                                value_43 = local_t2p_l6485_30737ed228_16.get()
                                _roots.operands[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                                _roots.operands[-1].append(value_45)
                                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                _roots.operands[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _roots.operands[-1].append(value_47)
                                value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _roots.operands[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l6481_e8d9aa8d9d_1.get()
                                        _roots.operands[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _roots.operands[-1].append(value_51)
                                        value_52 = _Cell("EncodingError")
                                        _roots.operands[-1].append(value_52)
                                        value_53 = _Cell("The source image cannot be decoded.")
                                        _roots.operands[-1].append(value_53)
                                        value_54 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db(state, value_51, value_52, value_53)
                                        _roots.operands[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _roots.operands[-1].append(value_55)
                                        value_56 = _roots.keep(_Vector([value_55], 1))
                                        local_t2p_l6487_cf02ae708c_56 = _roots.bind(_Cell(value_56))
                                    value_58 = _roots.keep(local_t2p_l6487_cf02ae708c_56)
                                    value_59 = _roots.keep(value_58)
                                value_60 = _Cell(value_59)
                                _roots.operands[-1].append(value_60)
                                value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_47, value_49, value_60)
                                _roots.operands[-1].append(value_61)
                else:
                    with _roots.heap.statement_context:
                        value_62 = local_t2p_l6484_77e93202fc_14.get()
                        _roots.operands[-1].append(value_62)
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = (value_63._fields[8].get() if value_63._addressed & (1 << 8) else value_63._fields[8])
                        _roots.operands[-1].append(value_64)
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = local_t2p_l6485_30737ed228_16.get()
                        _roots.operands[-1].append(value_66)
                        value_67 = _roots.keep(value_65.capacity)
                        try:
                            value_65.cells.append(_Cell(value_66))
                            value_68 = _roots.keep(len(value_65.cells))
                            value_65.capacity = value_67 if value_68 <= value_67 else max(value_68, max(1, value_67 * 2))
                            if value_65.capacity != value_67:
                                value_65.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
            try:
                value_69 = local_t2p_l6485_30737ed228_16.get()
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                _roots.operands[0].append(value_72)
                return value_72
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248(state, local_t2p_l6488_453b925a86_0, local_t2p_l6489_aed169b01d_1, local_t2p_l6490_8b7e95dee0_2, local_t2p_l6491_9ebcab9aac_3) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_8_ad92a8c248"
    with state._heap.frame(state, (local_t2p_l6488_453b925a86_0, local_t2p_l6489_aed169b01d_1, local_t2p_l6490_8b7e95dee0_2, local_t2p_l6491_9ebcab9aac_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6489_aed169b01d_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6490_8b7e95dee0_2.get()
                value_7 = local_t2p_l6491_9ebcab9aac_3.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_6, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l6488_453b925a86_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l6490_8b7e95dee0_2.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l6491_9ebcab9aac_3.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_browser_images_ts_changed_3683____b8990fdcaf(state, value_10, value_12, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79 = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79(state, local_t2p_l6492_d2ed868afe_0, local_t2p_l6493_2eae37dbf2_1, local_t2p_l6494_f75bec2064_2):
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_9_103a637a79 = True
    with state._heap.frame(state, (local_t2p_l6492_d2ed868afe_0, local_t2p_l6493_2eae37dbf2_1, local_t2p_l6494_f75bec2064_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6493_2eae37dbf2_1.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                if value_6:
                    with _roots.heap.scope_context:
                        try:
                            value_7 = local_t2p_l6494_f75bec2064_2.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[8].get() if value_8._addressed & (1 << 8) else value_8._fields[8])
                            local_t2p_l6495_b297d3fd85_9 = _roots.bind(_Cell(value_9))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_11 = _roots.keep(None)
                            try:
                                value_13 = local_t2p_l6494_f75bec2064_2.get()
                                _roots.operands[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _roots.operands[-1].append(value_14)
                                value_12 = value_14
                            except PortableFault as value_15:
                                value_11 = value_15
                                value_12 = None
                            with _roots.heap.scope_context:
                                try:
                                    value_16 = _Vector([], 0)
                                    local_t2p_l6496_9dad4dc7c3_16 = _roots.bind(_Cell(value_16))
                                finally:
                                    _roots.heap.poll()
                                value_18 = _roots.keep(local_t2p_l6496_9dad4dc7c3_16)
                                value_19 = _roots.keep(value_18)
                            if value_11 is not None:
                                raise value_11
                            value_12._cell(8).value = value_19
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l6497_fbc2cbeba4_19 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_21 = local_t2p_l6497_fbc2cbeba4_19
                                        value_22 = local_t2p_l6495_b297d3fd85_9.get()
                                        if value_22 is None:
                                            raise PortableFault(1, None)
                                        value_23 = value_22.get()
                                        value_24 = len(value_23.cells)
                                        value_25 = int(value_24) & ((1 << 64) - 1)
                                        value_26 = float(value_25)
                                        value_27 = value_21 < value_26
                                        value_28 = value_27
                                    finally:
                                        _roots.heap.poll()
                                    if not value_28:
                                        break
                                    try:
                                        def value_29():
                                            nonlocal local_t2p_l6497_fbc2cbeba4_19
                                            with _roots.heap.statement_context:
                                                value_30 = local_t2p_l6495_b297d3fd85_9.get()
                                                _roots.operands[-1].append(value_30)
                                                if value_30 is None:
                                                    raise PortableFault(1, None)
                                                value_31 = value_30.get()
                                                _roots.operands[-1].append(value_31)
                                                value_32 = local_t2p_l6497_fbc2cbeba4_19
                                                value_33 = _roots.keep(value_32)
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
                                                _roots.operands[-1].append(value_35)
                                                if value_35 is None:
                                                    raise PortableFault(1, None)
                                                value_36 = value_35.get()
                                                _roots.operands[-1].append(value_36)
                                                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                                                _roots.operands[-1].append(value_37)
                                                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                                                _roots.operands[-1].append(value_38)
                                                value_39 = _Cell(value_38)
                                                _roots.operands[-1].append(value_39)
                                                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                _roots.operands[-1].append(value_40)
                                                value_41 = _Cell(value_40)
                                                _roots.operands[-1].append(value_41)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_42 = _Vector([], 0)
                                                        local_t2p_l6498_5288e50974_42 = _roots.bind(_Cell(value_42))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_44 = _roots.keep(local_t2p_l6498_5288e50974_42)
                                                    value_45 = _roots.keep(value_44)
                                                value_46 = _Cell(value_45)
                                                _roots.operands[-1].append(value_46)
                                                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_39, value_41, value_46)
                                                _roots.operands[-1].append(value_47)
                                        value_29()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_48():
                                            nonlocal local_t2p_l6497_fbc2cbeba4_19
                                            try:
                                                value_49 = local_t2p_l6497_fbc2cbeba4_19
                                                value_50 = value_49 + 1.0
                                                local_t2p_l6497_fbc2cbeba4_19 = value_50
                                            finally:
                                                _roots.heap.poll()
                                        value_48()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    with _roots.heap.statement_context:
                        value_51 = local_t2p_l6492_d2ed868afe_0.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = local_t2p_l6494_f75bec2064_2.get()
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = fn_t2p_rt_browser_images_ts_rejectDecoders__1dc1bd1b40(state, value_52, value_54)
            with _roots.heap.statement_context:
                value_56 = local_t2p_l6492_d2ed868afe_0.get()
                _roots.operands[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _roots.operands[-1].append(value_57)
                value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l6492_d2ed868afe_0.get()
                _roots.operands[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _roots.operands[-1].append(value_61)
                value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                _roots.operands[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _roots.operands[-1].append(value_63)
                value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = local_t2p_l6493_2eae37dbf2_1.get()
                _roots.operands[-1].append(value_66)
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _roots.operands[-1].append(value_67)
                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                _roots.operands[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _roots.operands[-1].append(value_69)
                value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_65, value_71)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = local_t2p_l6493_2eae37dbf2_1.get()
                _roots.operands[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _roots.operands[-1].append(value_75)
                value_76 = (value_75._fields[4].get() if value_75._addressed & (1 << 4) else value_75._fields[4])
                if value_76:
                    value_77 = "load"
                else:
                    value_77 = "error"
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d(state, value_59, value_73, value_78)
            with _roots.heap.statement_context:
                value_80 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_80)
                _roots.operands[0].append(value_80)
                return value_80
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c(state, local_t2p_l6499_a1772f2ae1_0, local_t2p_l6500_4da4dcbf62_1) -> str:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_d394c3cc9c = True
    with state._heap.frame(state, (local_t2p_l6499_a1772f2ae1_0, local_t2p_l6500_4da4dcbf62_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6499_a1772f2ae1_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6500_4da4dcbf62_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("url")
                _roots.operands[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_12)
                return value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac = False
def fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac(state, local_t2p_l6501_d4d836b942_0, local_t2p_l6502_4435c1dfc1_1, local_t2p_l6503_56c868aba6_2) -> None:
    "Generated function: fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac"
    global _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_images_ts_t2p_static_fn_1_27fba895ac = True
    with state._heap.frame(state, (local_t2p_l6501_d4d836b942_0, local_t2p_l6502_4435c1dfc1_1, local_t2p_l6503_56c868aba6_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6502_4435c1dfc1_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6503_56c868aba6_2.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_images_ts_asset_10386____e9917bfd4f(state, value_6, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l6504_2273969472_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l6504_2273969472_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("ok")
                _roots.operands[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l6505_60d6a56442_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                value_19 = local_t2p_l6505_60d6a56442_17.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._read_tag_37f69ecb266d05(value_19, _roots.operands[-1])
                value_21 = value_20 != 2
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = _Cell("t2p: image catalog completion missing")
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_22)
                        _roots.operands[-1].append(value_23)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l6501_d4d836b942_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l6503_56c868aba6_2.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l6504_2273969472_11.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell("url")
                _roots.operands[-1].append(value_31)
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_30, value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = fn_t2p_rt_browser_images_ts_text_10110____2e1b1dccb8(state, value_33)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l6504_2273969472_11.get()
                _roots.operands[-1].append(value_36)
                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell("width")
                _roots.operands[-1].append(value_39)
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_38, value_39)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476(state, value_41)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l6504_2273969472_11.get()
                _roots.operands[-1].append(value_44)
                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell("height")
                _roots.operands[-1].append(value_47)
                value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_46, value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = fn_t2p_rt_browser_images_ts_number_10245____3ae4d0e476(state, value_49)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l6505_60d6a56442_17.get()
                _roots.operands[-1].append(value_52)
                if value_52.tag != 2:
                    raise PortableFault(1, None)
                value_53 = value_52._read(0)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = fn_t2p_rt_browser_images_ts_jsBrowserImageC_43d4019d15(state, value_25, value_27, value_35, value_43, value_51, value_54)
            return None
        except _Return as returned:
            return returned.value
