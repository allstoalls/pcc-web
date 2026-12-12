# Generated Python functions and control flow; no executable IR payload.
from pcc_web.runtime import _css_access
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_dom_document_ts_JsDomAttribute_32_7fcf085e16(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663634366636643566363436663633373536643635366537343566373437335f73346137333434366636643431373437343732363936323735373436353566333333323332"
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

class Type_t2p_rt_dom_document_ts_JsDomNode_434____d9f7d57a99(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663634366636643566363436663633373536643635366537343566373437335f733461373334343666366434653666363436353566333433333334"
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

class Type_t2p_rt_dom_document_ts_JsDomDocument_704_5de3eafc52(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663634366636643566363436663633373536643635366537343566373437335f7334613733343436663664343436663633373536643635366537343566333733303334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_nodes_45978ecb29(self):
        return self._cell(0)

    @property
    def _slot_mode_e642b12901(self):
        return self._cell(1)

    @property
    def _slot_input_c96c6d5be8(self):
        return self._cell(2)

    @property
    def _slot_revision_2b214ddf33(self):
        return self._cell(3)

    @property
    def _slot_treeRevision_6b540c43a7(self):
        return self._cell(4)

    @property
    def _slot_attributeChanged_334a27ba86(self):
        return self._cell(5)

    @property
    def _slot_beforeDetach_d204d14942(self):
        return self._cell(6)

_linked_fn_t2p_rt_dom_document_ts_text_936____df926c2179 = False
def fn_t2p_rt_dom_document_ts_text_936____df926c2179(state, local_t2p_l3580_bc63e2169a_0) -> str:
    "Generated function: fn_t2p_rt_dom_document_ts_text_936____df926c2179"
    global _linked_fn_t2p_rt_dom_document_ts_text_936____df926c2179, unit_73e301235121
    if not _linked_fn_t2p_rt_dom_document_ts_text_936____df926c2179:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_dom_document_ts_text_936____df926c2179 = True
    with state._heap.frame(state, (local_t2p_l3580_bc63e2169a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l3580_bc63e2169a_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                if value_4:
                    try:
                        value_5 = local_t2p_l3580_bc63e2169a_0.get()
                        if value_5.tag != 4:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        return value_6
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = _Cell("t2p: DOM input requires a string")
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

def fn_t2p_rt_dom_document_ts_optionalText_1078_f66854cea9(state, local_t2p_l3581_711811e5e0_0) -> str:
    "Generated function: fn_t2p_rt_dom_document_ts_optionalText_1078_f66854cea9"
    with state._heap.frame(state, (local_t2p_l3581_711811e5e0_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l3581_711811e5e0_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 1
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l3581_711811e5e0_0.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                    value_8 = value_7 == 0
                    value_5 = value_8
                if value_5:
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l3581_711811e5e0_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = fn_t2p_rt_dom_document_ts_text_936____df926c2179(state, value_11)
                return value_12
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_document_ts_number_1208____814f597f50 = False
def fn_t2p_rt_dom_document_ts_number_1208____814f597f50(state, local_t2p_l3582_87688dc10b_0) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_number_1208____814f597f50"
    global _linked_fn_t2p_rt_dom_document_ts_number_1208____814f597f50, unit_73e301235121
    if not _linked_fn_t2p_rt_dom_document_ts_number_1208____814f597f50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_dom_document_ts_number_1208____814f597f50 = True
    with state._heap.frame(state, (local_t2p_l3582_87688dc10b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l3582_87688dc10b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 3
                if value_4:
                    try:
                        value_5 = local_t2p_l3582_87688dc10b_0.get()
                        if value_5.tag != 3:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        return value_6
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = _Cell("t2p: DOM input requires a number")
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

_linked_fn_t2p_rt_dom_document_ts_jsDomDocument_135_e85d85dc34 = False
def fn_t2p_rt_dom_document_ts_jsDomDocument_135_e85d85dc34(state, local_t2p_l3583_f4c84553e2_0):
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomDocument_135_e85d85dc34"
    global _linked_fn_t2p_rt_dom_document_ts_jsDomDocument_135_e85d85dc34, unit_8bbb157562b1, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomDocument_135_e85d85dc34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_dom_document_ts_jsDomDocument_135_e85d85dc34 = True
    with state._heap.frame(state, (local_t2p_l3583_f4c84553e2_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l3583_f4c84553e2_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("nodes")
                _roots.operands[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l3584_2ca8b0ef2b_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Vector([], 0)
                        local_t2p_l3585_0b5c79c602_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    value_10 = _roots.keep(local_t2p_l3585_0b5c79c602_8)
                    value_11 = _roots.keep(value_10)
                local_t2p_l3586_cedf7f0c83_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3587_3558b08da3_12 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        with _roots.heap.statement_context:
                            value_14 = local_t2p_l3587_3558b08da3_12
                            value_15 = local_t2p_l3584_2ca8b0ef2b_6.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _roots.operands[-1].append(value_17)
                            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_17)
                            value_19 = value_14 < value_18
                            value_20 = value_19
                        if not value_20:
                            break
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_21 = local_t2p_l3584_2ca8b0ef2b_6.get()
                                    _roots.operands[-1].append(value_21)
                                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                                    _roots.operands[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _roots.operands[-1].append(value_23)
                                    value_24 = local_t2p_l3587_3558b08da3_12
                                    value_25 = _Cell(value_24)
                                    _roots.operands[-1].append(value_25)
                                    value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_23, value_25)
                                    _roots.operands[-1].append(value_26)
                                    local_t2p_l3588_342bdf429a_26 = _roots.bind(_Cell(value_26))
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_28 = _Vector([], 0)
                                            local_t2p_l3589_705636df02_28 = _roots.bind(_Cell(value_28))
                                        finally:
                                            _roots.heap.poll()
                                        value_30 = _roots.keep(local_t2p_l3589_705636df02_28)
                                        value_31 = _roots.keep(value_30)
                                    local_t2p_l3590_a41735fff0_31 = _roots.bind(_Cell(value_31))
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_33 = _Vector([], 0)
                                            local_t2p_l3591_6edc6adfc7_33 = _roots.bind(_Cell(value_33))
                                        finally:
                                            _roots.heap.poll()
                                        value_35 = _roots.keep(local_t2p_l3591_6edc6adfc7_33)
                                        value_36 = _roots.keep(value_35)
                                    local_t2p_l3592_c1b0930991_36 = _roots.bind(_Cell(value_36))
                                with _roots.heap.statement_context:
                                    value_38 = local_t2p_l3588_342bdf429a_26.get()
                                    _roots.operands[-1].append(value_38)
                                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                    _roots.operands[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _roots.operands[-1].append(value_40)
                                    value_41 = _Cell("children")
                                    _roots.operands[-1].append(value_41)
                                    value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_40, value_41)
                                    _roots.operands[-1].append(value_42)
                                    local_t2p_l3593_4711776dfb_42 = _roots.bind(_Cell(value_42))
                                with _roots.heap.statement_context:
                                    value_44 = local_t2p_l3588_342bdf429a_26.get()
                                    _roots.operands[-1].append(value_44)
                                    value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                    _roots.operands[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _roots.operands[-1].append(value_46)
                                    value_47 = _Cell("attributes")
                                    _roots.operands[-1].append(value_47)
                                    value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_46, value_47)
                                    _roots.operands[-1].append(value_48)
                                    local_t2p_l3594_412c319140_48 = _roots.bind(_Cell(value_48))
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l3595_342de6727a_49 = 0.0
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            with _roots.heap.statement_context:
                                                value_51 = local_t2p_l3595_342de6727a_49
                                                value_52 = local_t2p_l3593_4711776dfb_42.get()
                                                _roots.operands[-1].append(value_52)
                                                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                                _roots.operands[-1].append(value_53)
                                                value_54 = _Cell(value_53)
                                                _roots.operands[-1].append(value_54)
                                                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_54)
                                                value_56 = value_51 < value_55
                                                value_57 = value_56
                                            if not value_57:
                                                break
                                            try:
                                                def value_58():
                                                    nonlocal local_t2p_l3587_3558b08da3_12, local_t2p_l3595_342de6727a_49
                                                    with _roots.heap.statement_context:
                                                        value_59 = local_t2p_l3590_a41735fff0_31.get()
                                                        _roots.operands[-1].append(value_59)
                                                        if value_59 is None:
                                                            raise PortableFault(1, None)
                                                        value_60 = value_59.get()
                                                        _roots.operands[-1].append(value_60)
                                                        value_61 = local_t2p_l3593_4711776dfb_42.get()
                                                        _roots.operands[-1].append(value_61)
                                                        value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                                        _roots.operands[-1].append(value_62)
                                                        value_63 = _Cell(value_62)
                                                        _roots.operands[-1].append(value_63)
                                                        value_64 = local_t2p_l3595_342de6727a_49
                                                        value_65 = _Cell(value_64)
                                                        _roots.operands[-1].append(value_65)
                                                        value_66 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_63, value_65)
                                                        _roots.operands[-1].append(value_66)
                                                        value_67 = _Cell(value_66)
                                                        _roots.operands[-1].append(value_67)
                                                        value_68 = fn_t2p_rt_dom_document_ts_number_1208____814f597f50(state, value_67)
                                                        value_69 = _roots.keep(value_60.capacity)
                                                        try:
                                                            value_60.cells.append(_Cell(value_68))
                                                            value_70 = _roots.keep(len(value_60.cells))
                                                            value_60.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                                                            if value_60.capacity != value_69:
                                                                value_60.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_58()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_71():
                                                    nonlocal local_t2p_l3587_3558b08da3_12, local_t2p_l3595_342de6727a_49
                                                    try:
                                                        value_72 = local_t2p_l3595_342de6727a_49
                                                        value_73 = value_72 + 1.0
                                                        local_t2p_l3595_342de6727a_49 = value_73
                                                    finally:
                                                        _roots.heap.poll()
                                                value_71()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l3596_87c73fa29a_73 = 0.0
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            with _roots.heap.statement_context:
                                                value_75 = local_t2p_l3596_87c73fa29a_73
                                                value_76 = local_t2p_l3594_412c319140_48.get()
                                                _roots.operands[-1].append(value_76)
                                                value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                                                _roots.operands[-1].append(value_77)
                                                value_78 = _Cell(value_77)
                                                _roots.operands[-1].append(value_78)
                                                value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_78)
                                                value_80 = value_75 < value_79
                                                value_81 = value_80
                                            if not value_81:
                                                break
                                            try:
                                                def value_82():
                                                    nonlocal local_t2p_l3587_3558b08da3_12, local_t2p_l3596_87c73fa29a_73
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_83 = local_t2p_l3594_412c319140_48.get()
                                                            _roots.operands[-1].append(value_83)
                                                            value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                                                            _roots.operands[-1].append(value_84)
                                                            value_85 = _Cell(value_84)
                                                            _roots.operands[-1].append(value_85)
                                                            value_86 = local_t2p_l3596_87c73fa29a_73
                                                            value_87 = _Cell(value_86)
                                                            _roots.operands[-1].append(value_87)
                                                            value_88 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_85, value_87)
                                                            _roots.operands[-1].append(value_88)
                                                            local_t2p_l3597_e50f116729_88 = _roots.bind(_Cell(value_88))
                                                        with _roots.heap.statement_context:
                                                            value_90 = local_t2p_l3592_c1b0930991_36.get()
                                                            _roots.operands[-1].append(value_90)
                                                            if value_90 is None:
                                                                raise PortableFault(1, None)
                                                            value_91 = value_90.get()
                                                            _roots.operands[-1].append(value_91)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_92 = local_t2p_l3597_e50f116729_88.get()
                                                                    _roots.operands[-1].append(value_92)
                                                                    value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                                                                    _roots.operands[-1].append(value_93)
                                                                    value_94 = _Cell(value_93)
                                                                    _roots.operands[-1].append(value_94)
                                                                    value_95 = _Cell("name")
                                                                    _roots.operands[-1].append(value_95)
                                                                    value_96 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_94, value_95)
                                                                    _roots.operands[-1].append(value_96)
                                                                    value_97 = _Cell(value_96)
                                                                    _roots.operands[-1].append(value_97)
                                                                    value_98 = fn_t2p_rt_dom_document_ts_text_936____df926c2179(state, value_97)
                                                                    value_99 = local_t2p_l3597_e50f116729_88.get()
                                                                    _roots.operands[-1].append(value_99)
                                                                    value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                                                                    _roots.operands[-1].append(value_100)
                                                                    value_101 = _Cell(value_100)
                                                                    _roots.operands[-1].append(value_101)
                                                                    value_102 = _Cell("value")
                                                                    _roots.operands[-1].append(value_102)
                                                                    value_103 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_101, value_102)
                                                                    _roots.operands[-1].append(value_103)
                                                                    value_104 = _Cell(value_103)
                                                                    _roots.operands[-1].append(value_104)
                                                                    value_105 = fn_t2p_rt_dom_document_ts_text_936____df926c2179(state, value_104)
                                                                    value_106 = local_t2p_l3597_e50f116729_88.get()
                                                                    _roots.operands[-1].append(value_106)
                                                                    value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                                                                    _roots.operands[-1].append(value_107)
                                                                    value_108 = _Cell(value_107)
                                                                    _roots.operands[-1].append(value_108)
                                                                    value_109 = _Cell("namespace")
                                                                    _roots.operands[-1].append(value_109)
                                                                    value_110 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_108, value_109)
                                                                    _roots.operands[-1].append(value_110)
                                                                    value_111 = _Cell(value_110)
                                                                    _roots.operands[-1].append(value_111)
                                                                    value_112 = fn_t2p_rt_dom_document_ts_optionalText_1078_f66854cea9(state, value_111)
                                                                    value_113 = local_t2p_l3597_e50f116729_88.get()
                                                                    _roots.operands[-1].append(value_113)
                                                                    value_114 = _storage._copy_37f69ecb266d05(value_113, False)
                                                                    _roots.operands[-1].append(value_114)
                                                                    value_115 = _Cell(value_114)
                                                                    _roots.operands[-1].append(value_115)
                                                                    value_116 = _Cell("prefix")
                                                                    _roots.operands[-1].append(value_116)
                                                                    value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_115, value_116)
                                                                    _roots.operands[-1].append(value_117)
                                                                    value_118 = _Cell(value_117)
                                                                    _roots.operands[-1].append(value_118)
                                                                    value_119 = fn_t2p_rt_dom_document_ts_optionalText_1078_f66854cea9(state, value_118)
                                                                    value_120 = _roots.keep(Type_t2p_rt_dom_document_ts_JsDomAttribute_32_7fcf085e16(value_98, value_105, value_112, value_119, 0.0))
                                                                    local_t2p_l3598_14812506e4_120 = _roots.bind(_Cell(value_120))
                                                                value_122 = _roots.keep(local_t2p_l3598_14812506e4_120)
                                                                value_123 = _roots.keep(value_122)
                                                            value_124 = _roots.keep(value_91.capacity)
                                                            try:
                                                                value_91.cells.append(_Cell(value_123))
                                                                value_125 = _roots.keep(len(value_91.cells))
                                                                value_91.capacity = value_124 if value_125 <= value_124 else max(value_125, max(1, value_124 * 2))
                                                                if value_91.capacity != value_124:
                                                                    value_91.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                value_82()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_126():
                                                    nonlocal local_t2p_l3587_3558b08da3_12, local_t2p_l3596_87c73fa29a_73
                                                    try:
                                                        value_127 = local_t2p_l3596_87c73fa29a_73
                                                        value_128 = value_127 + 1.0
                                                        local_t2p_l3596_87c73fa29a_73 = value_128
                                                    finally:
                                                        _roots.heap.poll()
                                                value_126()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_129 = local_t2p_l3588_342bdf429a_26.get()
                                    _roots.operands[-1].append(value_129)
                                    value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                                    _roots.operands[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _roots.operands[-1].append(value_131)
                                    value_132 = _Cell("template_content")
                                    _roots.operands[-1].append(value_132)
                                    value_133 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_131, value_132)
                                    _roots.operands[-1].append(value_133)
                                    local_t2p_l3599_59742fc62b_133 = _roots.bind(_Cell(value_133))
                                with _roots.heap.statement_context:
                                    value_135 = local_t2p_l3586_cedf7f0c83_11.get()
                                    _roots.operands[-1].append(value_135)
                                    if value_135 is None:
                                        raise PortableFault(1, None)
                                    value_136 = value_135.get()
                                    _roots.operands[-1].append(value_136)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_137 = local_t2p_l3587_3558b08da3_12
                                            value_138 = local_t2p_l3588_342bdf429a_26.get()
                                            _roots.operands[-1].append(value_138)
                                            value_139 = _storage._copy_37f69ecb266d05(value_138, False)
                                            _roots.operands[-1].append(value_139)
                                            value_140 = _Cell(value_139)
                                            _roots.operands[-1].append(value_140)
                                            value_141 = _Cell("node_name")
                                            _roots.operands[-1].append(value_141)
                                            value_142 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_140, value_141)
                                            _roots.operands[-1].append(value_142)
                                            value_143 = _Cell(value_142)
                                            _roots.operands[-1].append(value_143)
                                            value_144 = fn_t2p_rt_dom_document_ts_text_936____df926c2179(state, value_143)
                                            value_145 = local_t2p_l3588_342bdf429a_26.get()
                                            _roots.operands[-1].append(value_145)
                                            value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                                            _roots.operands[-1].append(value_146)
                                            value_147 = _Cell(value_146)
                                            _roots.operands[-1].append(value_147)
                                            value_148 = _Cell("tag")
                                            _roots.operands[-1].append(value_148)
                                            value_149 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_147, value_148)
                                            _roots.operands[-1].append(value_149)
                                            value_150 = _Cell(value_149)
                                            _roots.operands[-1].append(value_150)
                                            value_151 = fn_t2p_rt_dom_document_ts_optionalText_1078_f66854cea9(state, value_150)
                                            value_152 = local_t2p_l3588_342bdf429a_26.get()
                                            _roots.operands[-1].append(value_152)
                                            value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                                            _roots.operands[-1].append(value_153)
                                            value_154 = _Cell(value_153)
                                            _roots.operands[-1].append(value_154)
                                            value_155 = _Cell("namespace")
                                            _roots.operands[-1].append(value_155)
                                            value_156 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_154, value_155)
                                            _roots.operands[-1].append(value_156)
                                            value_157 = _Cell(value_156)
                                            _roots.operands[-1].append(value_157)
                                            value_158 = fn_t2p_rt_dom_document_ts_optionalText_1078_f66854cea9(state, value_157)
                                            value_159 = local_t2p_l3588_342bdf429a_26.get()
                                            _roots.operands[-1].append(value_159)
                                            value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                                            _roots.operands[-1].append(value_160)
                                            value_161 = _Cell(value_160)
                                            _roots.operands[-1].append(value_161)
                                            value_162 = _Cell("value")
                                            _roots.operands[-1].append(value_162)
                                            value_163 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_161, value_162)
                                            _roots.operands[-1].append(value_163)
                                            value_164 = _Cell(value_163)
                                            _roots.operands[-1].append(value_164)
                                            value_165 = fn_t2p_rt_dom_document_ts_optionalText_1078_f66854cea9(state, value_164)
                                            value_166 = local_t2p_l3588_342bdf429a_26.get()
                                            _roots.operands[-1].append(value_166)
                                            value_167 = _storage._copy_37f69ecb266d05(value_166, False)
                                            _roots.operands[-1].append(value_167)
                                            value_168 = _Cell(value_167)
                                            _roots.operands[-1].append(value_168)
                                            value_169 = _Cell("parent")
                                            _roots.operands[-1].append(value_169)
                                            value_170 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_168, value_169)
                                            _roots.operands[-1].append(value_170)
                                            value_171 = _Cell(value_170)
                                            _roots.operands[-1].append(value_171)
                                            value_172 = fn_t2p_rt_dom_document_ts_number_1208____814f597f50(state, value_171)
                                            value_173 = local_t2p_l3590_a41735fff0_31.get()
                                            _roots.operands[-1].append(value_173)
                                            value_174 = local_t2p_l3592_c1b0930991_36.get()
                                            _roots.operands[-1].append(value_174)
                                            value_175 = local_t2p_l3599_59742fc62b_133.get()
                                            _roots.operands[-1].append(value_175)
                                            value_176 = _storage._read_tag_37f69ecb266d05(value_175, _roots.operands[-1])
                                            value_177 = value_176 == 3
                                            if value_177:
                                                value_179 = local_t2p_l3599_59742fc62b_133.get()
                                                _roots.operands[-1].append(value_179)
                                                if value_179.tag != 3:
                                                    raise PortableFault(1, None)
                                                value_180 = value_179._read(0)
                                                value_178 = value_180
                                            else:
                                                value_181 = _roots.keep(-(1.0))
                                                value_178 = value_181
                                            value_182 = _roots.keep(Type_t2p_rt_dom_document_ts_JsDomNode_434____d9f7d57a99(value_137, value_144, value_151, value_158, value_165, value_172, value_173, 0.0, value_174, value_178))
                                            local_t2p_l3600_79c229dcbd_182 = _roots.bind(_Cell(value_182))
                                        value_184 = _roots.keep(local_t2p_l3600_79c229dcbd_182)
                                        value_185 = _roots.keep(value_184)
                                    value_186 = _roots.keep(value_136.capacity)
                                    try:
                                        value_136.cells.append(_Cell(value_185))
                                        value_187 = _roots.keep(len(value_136.cells))
                                        value_136.capacity = value_186 if value_187 <= value_186 else max(value_187, max(1, value_186 * 2))
                                        if value_136.capacity != value_186:
                                            value_136.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_188 = local_t2p_l3587_3558b08da3_12
                                value_189 = value_188 + 1.0
                                local_t2p_l3587_3558b08da3_12 = value_189
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3601_edaa1b7a5f_189 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_191 = local_t2p_l3601_edaa1b7a5f_189
                            value_192 = local_t2p_l3586_cedf7f0c83_11.get()
                            if value_192 is None:
                                raise PortableFault(1, None)
                            value_193 = value_192.get()
                            value_194 = len(value_193.cells)
                            value_195 = int(value_194) & ((1 << 64) - 1)
                            value_196 = float(value_195)
                            value_197 = value_191 < value_196
                            value_198 = value_197
                        finally:
                            _roots.heap.poll()
                        if not value_198:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_199 = local_t2p_l3586_cedf7f0c83_11.get()
                                _roots.operands[-1].append(value_199)
                                if value_199 is None:
                                    raise PortableFault(1, None)
                                value_200 = value_199.get()
                                _roots.operands[-1].append(value_200)
                                value_201 = local_t2p_l3601_edaa1b7a5f_189
                                value_202 = _roots.keep(value_201)
                                if math.isnan(value_202):
                                    value_202 = 0
                                elif math.isinf(value_202):
                                    value_202 = ((1 << 64) - 1) if value_202 > 0 else 0
                                else:
                                    value_202 = int(value_202)
                                value_203 = int(value_202) & ((1 << 64) - 1)
                                if value_203 < 0 or value_203 >= len(value_200.cells):
                                    raise PortableFault(1, None)
                                value_204 = value_200.cells[value_203].get()
                                _roots.operands[-1].append(value_204)
                                if value_204 is None:
                                    raise PortableFault(1, None)
                                value_205 = value_204.get()
                                _roots.operands[-1].append(value_205)
                                value_206 = (value_205._fields[9].get() if value_205._addressed & (1 << 9) else value_205._fields[9])
                                value_207 = value_206 >= 0.0
                                if value_207:
                                    try:
                                        value_208 = None
                                        try:
                                            value_210 = local_t2p_l3586_cedf7f0c83_11.get()
                                            if value_210 is None:
                                                raise PortableFault(1, None)
                                            value_211 = value_210.get()
                                            value_212 = local_t2p_l3586_cedf7f0c83_11.get()
                                            if value_212 is None:
                                                raise PortableFault(1, None)
                                            value_213 = value_212.get()
                                            value_214 = local_t2p_l3601_edaa1b7a5f_189
                                            value_215 = value_214
                                            if math.isnan(value_215):
                                                value_215 = 0
                                            elif math.isinf(value_215):
                                                value_215 = ((1 << 64) - 1) if value_215 > 0 else 0
                                            else:
                                                value_215 = int(value_215)
                                            value_216 = int(value_215) & ((1 << 64) - 1)
                                            if value_216 < 0 or value_216 >= len(value_213.cells):
                                                raise PortableFault(1, None)
                                            value_217 = value_213.cells[value_216].get()
                                            if value_217 is None:
                                                raise PortableFault(1, None)
                                            value_218 = value_217.get()
                                            value_219 = (value_218._fields[9].get() if value_218._addressed & (1 << 9) else value_218._fields[9])
                                            value_220 = value_219
                                            if math.isnan(value_220):
                                                value_220 = 0
                                            elif math.isinf(value_220):
                                                value_220 = ((1 << 64) - 1) if value_220 > 0 else 0
                                            else:
                                                value_220 = int(value_220)
                                            value_221 = int(value_220) & ((1 << 64) - 1)
                                            if value_221 < 0 or value_221 >= len(value_211.cells):
                                                raise PortableFault(1, None)
                                            value_222 = value_211.cells[value_221].get()
                                            if value_222 is None:
                                                raise PortableFault(1, None)
                                            value_223 = value_222.get()
                                            value_209 = value_223
                                        except PortableFault as value_224:
                                            value_208 = value_224
                                            value_209 = None
                                        value_225 = -(1.0)
                                        if value_208 is not None:
                                            raise value_208
                                        value_209._cell(5).value = value_225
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
                                value_226 = local_t2p_l3601_edaa1b7a5f_189
                                value_227 = value_226 + 1.0
                                local_t2p_l3601_edaa1b7a5f_189 = value_227
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_228 = local_t2p_l3586_cedf7f0c83_11.get()
                        _roots.operands[-1].append(value_228)
                        value_229 = local_t2p_l3583_f4c84553e2_0.get()
                        _roots.operands[-1].append(value_229)
                        value_230 = _storage._copy_37f69ecb266d05(value_229, False)
                        _roots.operands[-1].append(value_230)
                        value_231 = _Cell(value_230)
                        _roots.operands[-1].append(value_231)
                        value_232 = _Cell("document")
                        _roots.operands[-1].append(value_232)
                        value_233 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_231, value_232)
                        _roots.operands[-1].append(value_233)
                        value_234 = _Cell(value_233)
                        _roots.operands[-1].append(value_234)
                        value_235 = _Cell("mode")
                        _roots.operands[-1].append(value_235)
                        value_236 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_234, value_235)
                        _roots.operands[-1].append(value_236)
                        value_237 = _Cell(value_236)
                        _roots.operands[-1].append(value_237)
                        value_238 = fn_t2p_rt_dom_document_ts_text_936____df926c2179(state, value_237)
                        value_239 = local_t2p_l3583_f4c84553e2_0.get()
                        _roots.operands[-1].append(value_239)
                        value_240 = _storage._copy_37f69ecb266d05(value_239, False)
                        _roots.operands[-1].append(value_240)
                        def value_241():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_dom_document_ts_t2p_static_fn_276_e6edf82538(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_241()
                            return _Function(fn_t2p_rt_dom_document_ts_t2p_static_fn_276_e6edf82538, invoke, clone, state._function_code(fn_t2p_rt_dom_document_ts_t2p_static_fn_276_e6edf82538), (state, ))
                        value_242 = _roots.keep(value_241())
                        def value_243():
                            def invoke(argument0):
                                return fn_t2p_rt_dom_document_ts_t2p_static_fn_281_e4bf5876ce(state, _Cell(argument0))
                            def clone():
                                return value_243()
                            return _Function(fn_t2p_rt_dom_document_ts_t2p_static_fn_281_e4bf5876ce, invoke, clone, state._function_code(fn_t2p_rt_dom_document_ts_t2p_static_fn_281_e4bf5876ce), (state, ))
                        value_244 = _roots.keep(value_243())
                        value_245 = _roots.keep(Type_t2p_rt_dom_document_ts_JsDomDocument_704_5de3eafc52(value_228, value_238, value_240, 0.0, 0.0, value_242, value_244))
                        local_t2p_l3602_9795715b15_245 = _roots.bind(_Cell(value_245))
                    value_247 = _roots.keep(local_t2p_l3602_9795715b15_245)
                    value_248 = _roots.keep(value_247)
                _roots.operands[0].append(value_248)
                return value_248
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290 = False
def fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, local_t2p_l3603_6881214490_0, local_t2p_l3604_10eed67a87_1):
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290"
    global _linked_fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290, unit_73e301235121
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _bound_result = _css_access.dom_node(local_t2p_l3603_6881214490_0, local_t2p_l3604_10eed67a87_1)
            if _bound_result is not None:
                state._heap.poll((state, local_t2p_l3603_6881214490_0, local_t2p_l3604_10eed67a87_1, _bound_result))
                return _bound_result
    with state._heap.frame(state, (local_t2p_l3603_6881214490_0, local_t2p_l3604_10eed67a87_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l3604_10eed67a87_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l3604_10eed67a87_1.get()
                    value_7 = local_t2p_l3603_6881214490_0.get()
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
                    value_11 = _roots.keep(len(value_10.cells))
                    value_12 = int(value_11) & ((1 << 64) - 1)
                    value_13 = float(value_12)
                    value_14 = value_6 >= value_13
                    value_5 = value_14
                value_15 = value_5
                if not value_5:
                    value_16 = local_t2p_l3604_10eed67a87_1.get()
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
                    with _roots.heap.statement_context:
                        value_19 = _Cell("t2p: DOM node index is not owned by this document")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_19)
                        _roots.operands[-1].append(value_20)
                else:
                    pass
            try:
                value_21 = local_t2p_l3603_6881214490_0.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = local_t2p_l3604_10eed67a87_1.get()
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
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_document_ts_qualified_3075____2a23ec7e52(state, local_t2p_l3605_e887d6a94f_0) -> str:
    "Generated function: fn_t2p_rt_dom_document_ts_qualified_3075____2a23ec7e52"
    with state._heap.frame(state, (local_t2p_l3605_e887d6a94f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l3605_e887d6a94f_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                value_5 = value_4 == ""
                if value_5:
                    value_7 = local_t2p_l3605_e887d6a94f_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    value_6 = value_9
                else:
                    value_10 = local_t2p_l3605_e887d6a94f_0.get()
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = (value_11._fields[3].get() if value_11._addressed & (1 << 3) else value_11._fields[3])
                    value_13 = value_12 + ":"
                    value_14 = local_t2p_l3605_e887d6a94f_0.get()
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    value_17 = value_13 + value_16
                    value_6 = value_17
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490 = False
def fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, local_t2p_l3606_b4cf7dac01_0, local_t2p_l3607_937cb7ac0a_1, local_t2p_l3608_f134c9349f_2):
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490"
    global _linked_fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490 = True
    with state._heap.frame(state, (local_t2p_l3606_b4cf7dac01_0, local_t2p_l3607_937cb7ac0a_1, local_t2p_l3608_f134c9349f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l3606_b4cf7dac01_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l3607_937cb7ac0a_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l3609_e91a0c825a_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3610_62dade459a_9 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l3610_62dade459a_9
                            value_12 = local_t2p_l3609_e91a0c825a_8.get()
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
                            _roots.heap.poll()
                        if not value_20:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_21 = local_t2p_l3609_e91a0c825a_8.get()
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = (value_22._fields[8].get() if value_22._addressed & (1 << 8) else value_22._fields[8])
                                _roots.operands[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _roots.operands[-1].append(value_24)
                                value_25 = local_t2p_l3610_62dade459a_9
                                value_26 = _roots.keep(value_25)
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
                                _roots.operands[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _roots.operands[-1].append(value_29)
                                value_30 = fn_t2p_rt_dom_document_ts_qualified_3075____2a23ec7e52(state, value_29)
                                value_31 = local_t2p_l3608_f134c9349f_2.get()
                                value_32 = value_30 == value_31
                                if value_32:
                                    try:
                                        value_33 = local_t2p_l3609_e91a0c825a_8.get()
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = (value_34._fields[8].get() if value_34._addressed & (1 << 8) else value_34._fields[8])
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        value_37 = local_t2p_l3610_62dade459a_9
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
                                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_43,))
                                        _roots.operands[0].append(value_44)
                                        return value_44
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
                                value_45 = local_t2p_l3610_62dade459a_9
                                value_46 = value_45 + 1.0
                                local_t2p_l3610_62dade459a_9 = value_46
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                _roots.operands[0].append(value_47)
                return value_47
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_document_ts_jsDomAttributeRev_5247018a4a(state, local_t2p_l3611_5ec9bcf85d_0, local_t2p_l3612_339e56eea8_1, local_t2p_l3613_08e2632442_2) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomAttributeRev_5247018a4a"
    with state._heap.frame(state, (local_t2p_l3611_5ec9bcf85d_0, local_t2p_l3612_339e56eea8_1, local_t2p_l3613_08e2632442_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l3611_5ec9bcf85d_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l3612_339e56eea8_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[8].get() if value_9._addressed & (1 << 8) else value_9._fields[8])
                _roots.operands[-1].append(value_10)
                local_t2p_l3614_5a9ae36de9_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3615_762fe5fef4_11 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l3615_762fe5fef4_11
                            value_14 = local_t2p_l3614_5a9ae36de9_10.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
                            value_20 = value_19
                        finally:
                            _roots.heap.poll()
                        if not value_20:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_21 = local_t2p_l3614_5a9ae36de9_10.get()
                                _roots.operands[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = local_t2p_l3615_762fe5fef4_11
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
                                value_27 = _Cell(value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = fn_t2p_rt_dom_document_ts_qualified_3075____2a23ec7e52(state, value_27)
                                value_29 = local_t2p_l3613_08e2632442_2.get()
                                value_30 = value_28 == value_29
                                if value_30:
                                    try:
                                        value_31 = local_t2p_l3614_5a9ae36de9_10.get()
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        value_33 = local_t2p_l3615_762fe5fef4_11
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
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_39 = local_t2p_l3615_762fe5fef4_11
                                value_40 = value_39 + 1.0
                                local_t2p_l3615_762fe5fef4_11 = value_40
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_41 = -(1.0)
                return value_41
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d = False
def fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d(state, local_t2p_l3616_30c472a6d6_0, local_t2p_l3617_f52e1ae3e7_1, local_t2p_l3618_becba5c361_2, local_t2p_l3619_f4fffda9e6_3) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d"
    global _linked_fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d, unit_73e301235121
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d = True
    with state._heap.frame(state, (local_t2p_l3616_30c472a6d6_0, local_t2p_l3617_f52e1ae3e7_1, local_t2p_l3618_becba5c361_2, local_t2p_l3619_f4fffda9e6_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l3616_30c472a6d6_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l3617_f52e1ae3e7_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l3620_a5f518218e_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l3620_a5f518218e_9.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                value_14 = value_13 == ""
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = _Cell("t2p: DOM attributes require an element")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_15)
                        _roots.operands[-1].append(value_16)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3621_cd5771a34d_16 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_18 = local_t2p_l3621_cd5771a34d_16
                            value_19 = local_t2p_l3620_a5f518218e_9.get()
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
                            _roots.heap.poll()
                        if not value_27:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_28 = local_t2p_l3620_a5f518218e_9.get()
                                _roots.operands[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = (value_29._fields[8].get() if value_29._addressed & (1 << 8) else value_29._fields[8])
                                _roots.operands[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _roots.operands[-1].append(value_31)
                                value_32 = local_t2p_l3621_cd5771a34d_16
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
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = fn_t2p_rt_dom_document_ts_qualified_3075____2a23ec7e52(state, value_36)
                                value_38 = local_t2p_l3618_becba5c361_2.get()
                                value_39 = value_37 == value_38
                                if value_39:
                                    try:
                                        value_40 = None
                                        try:
                                            value_42 = local_t2p_l3616_30c472a6d6_0.get()
                                            if value_42 is None:
                                                raise PortableFault(1, None)
                                            value_43 = value_42.get()
                                            value_41 = value_43
                                        except PortableFault as value_44:
                                            value_40 = value_44
                                            value_41 = None
                                        value_45 = local_t2p_l3616_30c472a6d6_0.get()
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_45.get()
                                        value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
                                        value_48 = value_47 + 1.0
                                        if value_40 is not None:
                                            raise value_40
                                        value_41._cell(3).value = value_48
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_49 = local_t2p_l3620_a5f518218e_9.get()
                                        _roots.operands[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _roots.operands[-1].append(value_50)
                                        value_51 = (value_50._fields[8].get() if value_50._addressed & (1 << 8) else value_50._fields[8])
                                        _roots.operands[-1].append(value_51)
                                        if value_51 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_51.get()
                                        _roots.operands[-1].append(value_52)
                                        value_53 = local_t2p_l3621_cd5771a34d_16
                                        value_54 = _roots.keep(value_53)
                                        if math.isnan(value_54):
                                            value_54 = 0
                                        elif math.isinf(value_54):
                                            value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                        else:
                                            value_54 = int(value_54)
                                        value_55 = int(value_54) & ((1 << 64) - 1)
                                        if value_55 < 0 or value_55 >= len(value_52.cells):
                                            raise PortableFault(1, None)
                                        value_56 = value_52.cells[value_55].get()
                                        _roots.operands[-1].append(value_56)
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        _roots.operands[-1].append(value_57)
                                        value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                                        value_59 = local_t2p_l3619_f4fffda9e6_3.get()
                                        value_60 = value_58 != value_59
                                        if value_60:
                                            def value_61():
                                                nonlocal local_t2p_l3621_cd5771a34d_16
                                                try:
                                                    value_62 = None
                                                    try:
                                                        value_64 = local_t2p_l3620_a5f518218e_9.get()
                                                        if value_64 is None:
                                                            raise PortableFault(1, None)
                                                        value_65 = value_64.get()
                                                        value_63 = value_65
                                                    except PortableFault as value_66:
                                                        value_62 = value_66
                                                        value_63 = None
                                                    value_67 = local_t2p_l3616_30c472a6d6_0.get()
                                                    if value_67 is None:
                                                        raise PortableFault(1, None)
                                                    value_68 = value_67.get()
                                                    value_69 = (value_68._fields[3].get() if value_68._addressed & (1 << 3) else value_68._fields[3])
                                                    if value_62 is not None:
                                                        raise value_62
                                                    value_63._cell(7).value = value_69
                                                finally:
                                                    _roots.heap.poll()
                                                try:
                                                    value_70 = None
                                                    try:
                                                        value_72 = local_t2p_l3620_a5f518218e_9.get()
                                                        if value_72 is None:
                                                            raise PortableFault(1, None)
                                                        value_73 = value_72.get()
                                                        value_74 = (value_73._fields[8].get() if value_73._addressed & (1 << 8) else value_73._fields[8])
                                                        if value_74 is None:
                                                            raise PortableFault(1, None)
                                                        value_75 = value_74.get()
                                                        value_76 = local_t2p_l3621_cd5771a34d_16
                                                        value_77 = value_76
                                                        if math.isnan(value_77):
                                                            value_77 = 0
                                                        elif math.isinf(value_77):
                                                            value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                                        else:
                                                            value_77 = int(value_77)
                                                        value_78 = int(value_77) & ((1 << 64) - 1)
                                                        if value_78 < 0 or value_78 >= len(value_75.cells):
                                                            raise PortableFault(1, None)
                                                        value_79 = value_75.cells[value_78].get()
                                                        if value_79 is None:
                                                            raise PortableFault(1, None)
                                                        value_80 = value_79.get()
                                                        value_71 = value_80
                                                    except PortableFault as value_81:
                                                        value_70 = value_81
                                                        value_71 = None
                                                    value_82 = local_t2p_l3616_30c472a6d6_0.get()
                                                    if value_82 is None:
                                                        raise PortableFault(1, None)
                                                    value_83 = value_82.get()
                                                    value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                                                    if value_70 is not None:
                                                        raise value_70
                                                    value_71._cell(4).value = value_84
                                                finally:
                                                    _roots.heap.poll()
                                                try:
                                                    value_85 = None
                                                    try:
                                                        value_87 = local_t2p_l3620_a5f518218e_9.get()
                                                        if value_87 is None:
                                                            raise PortableFault(1, None)
                                                        value_88 = value_87.get()
                                                        value_89 = (value_88._fields[8].get() if value_88._addressed & (1 << 8) else value_88._fields[8])
                                                        if value_89 is None:
                                                            raise PortableFault(1, None)
                                                        value_90 = value_89.get()
                                                        value_91 = local_t2p_l3621_cd5771a34d_16
                                                        value_92 = value_91
                                                        if math.isnan(value_92):
                                                            value_92 = 0
                                                        elif math.isinf(value_92):
                                                            value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                                        else:
                                                            value_92 = int(value_92)
                                                        value_93 = int(value_92) & ((1 << 64) - 1)
                                                        if value_93 < 0 or value_93 >= len(value_90.cells):
                                                            raise PortableFault(1, None)
                                                        value_94 = value_90.cells[value_93].get()
                                                        if value_94 is None:
                                                            raise PortableFault(1, None)
                                                        value_95 = value_94.get()
                                                        value_86 = value_95
                                                    except PortableFault as value_96:
                                                        value_85 = value_96
                                                        value_86 = None
                                                    value_97 = local_t2p_l3619_f4fffda9e6_3.get()
                                                    if value_85 is not None:
                                                        raise value_85
                                                    value_86._cell(1).value = value_97
                                                finally:
                                                    _roots.heap.poll()
                                            value_61()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_98 = local_t2p_l3616_30c472a6d6_0.get()
                                        _roots.operands[-1].append(value_98)
                                        if value_98 is None:
                                            raise PortableFault(1, None)
                                        value_99 = value_98.get()
                                        _roots.operands[-1].append(value_99)
                                        value_100 = (value_99._fields[5].get() if value_99._addressed & (1 << 5) else value_99._fields[5])
                                        _roots.operands[-1].append(value_100)
                                        value_101 = local_t2p_l3617_f52e1ae3e7_1.get()
                                        value_102 = local_t2p_l3618_becba5c361_2.get()
                                        if value_100 is None:
                                            raise PortableFault(1, None)
                                        value_103 = value_100.invoke(value_101, value_102)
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
                                value_104 = local_t2p_l3621_cd5771a34d_16
                                value_105 = value_104 + 1.0
                                local_t2p_l3621_cd5771a34d_16 = value_105
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_106 = None
                try:
                    value_108 = local_t2p_l3616_30c472a6d6_0.get()
                    if value_108 is None:
                        raise PortableFault(1, None)
                    value_109 = value_108.get()
                    value_107 = value_109
                except PortableFault as value_110:
                    value_106 = value_110
                    value_107 = None
                value_111 = local_t2p_l3616_30c472a6d6_0.get()
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                value_113 = (value_112._fields[3].get() if value_112._addressed & (1 << 3) else value_112._fields[3])
                value_114 = value_113 + 1.0
                if value_106 is not None:
                    raise value_106
                value_107._cell(3).value = value_114
            finally:
                _roots.heap.poll()
            try:
                value_115 = None
                try:
                    value_117 = local_t2p_l3620_a5f518218e_9.get()
                    if value_117 is None:
                        raise PortableFault(1, None)
                    value_118 = value_117.get()
                    value_116 = value_118
                except PortableFault as value_119:
                    value_115 = value_119
                    value_116 = None
                value_120 = local_t2p_l3616_30c472a6d6_0.get()
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120.get()
                value_122 = (value_121._fields[3].get() if value_121._addressed & (1 << 3) else value_121._fields[3])
                if value_115 is not None:
                    raise value_115
                value_116._cell(7).value = value_122
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_123 = local_t2p_l3620_a5f518218e_9.get()
                _roots.operands[-1].append(value_123)
                if value_123 is None:
                    raise PortableFault(1, None)
                value_124 = value_123.get()
                _roots.operands[-1].append(value_124)
                value_125 = (value_124._fields[8].get() if value_124._addressed & (1 << 8) else value_124._fields[8])
                _roots.operands[-1].append(value_125)
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125.get()
                _roots.operands[-1].append(value_126)
                with _roots.heap.scope_context:
                    try:
                        value_127 = local_t2p_l3618_becba5c361_2.get()
                        value_128 = local_t2p_l3619_f4fffda9e6_3.get()
                        value_129 = local_t2p_l3616_30c472a6d6_0.get()
                        if value_129 is None:
                            raise PortableFault(1, None)
                        value_130 = value_129.get()
                        value_131 = (value_130._fields[3].get() if value_130._addressed & (1 << 3) else value_130._fields[3])
                        value_132 = Type_t2p_rt_dom_document_ts_JsDomAttribute_32_7fcf085e16(value_127, value_128, "", "", value_131)
                        local_t2p_l3622_1d58e20d14_132 = _roots.bind(_Cell(value_132))
                    finally:
                        _roots.heap.poll()
                    value_134 = _roots.keep(local_t2p_l3622_1d58e20d14_132)
                    value_135 = _roots.keep(value_134)
                value_136 = _roots.keep(value_126.capacity)
                try:
                    value_126.cells.append(_Cell(value_135))
                    value_137 = _roots.keep(len(value_126.cells))
                    value_126.capacity = value_136 if value_137 <= value_136 else max(value_137, max(1, value_136 * 2))
                    if value_126.capacity != value_136:
                        value_126.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_138 = local_t2p_l3616_30c472a6d6_0.get()
                _roots.operands[-1].append(value_138)
                if value_138 is None:
                    raise PortableFault(1, None)
                value_139 = value_138.get()
                _roots.operands[-1].append(value_139)
                value_140 = (value_139._fields[5].get() if value_139._addressed & (1 << 5) else value_139._fields[5])
                _roots.operands[-1].append(value_140)
                value_141 = local_t2p_l3617_f52e1ae3e7_1.get()
                value_142 = local_t2p_l3618_becba5c361_2.get()
                if value_140 is None:
                    raise PortableFault(1, None)
                value_143 = value_140.invoke(value_141, value_142)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_6759f16e67(state, local_t2p_l3623_c5f71b5a63_0, local_t2p_l3624_dab8221765_1, local_t2p_l3625_c6a254cbc3_2) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_6759f16e67"
    with state._heap.frame(state, (local_t2p_l3623_c5f71b5a63_0, local_t2p_l3624_dab8221765_1, local_t2p_l3625_c6a254cbc3_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l3623_c5f71b5a63_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l3624_dab8221765_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l3626_9d2a422864_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l3627_c185ecb962_10 = _roots.bind(_Cell(value_10))
                    finally:
                        _roots.heap.poll()
                    value_12 = _roots.keep(local_t2p_l3627_c185ecb962_10)
                    value_13 = _roots.keep(value_12)
                local_t2p_l3628_5ae8be89c7_13 = _roots.bind(_Cell(value_13))
            try:
                local_t2p_l3629_ce6487c007_14 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3630_e3c8b6b895_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l3630_e3c8b6b895_15
                            value_18 = local_t2p_l3626_9d2a422864_8.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = (value_19._fields[8].get() if value_19._addressed & (1 << 8) else value_19._fields[8])
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_17 < value_24
                            value_26 = value_25
                        finally:
                            _roots.heap.poll()
                        if not value_26:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_27 = local_t2p_l3626_9d2a422864_8.get()
                                _roots.operands[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _roots.operands[-1].append(value_28)
                                value_29 = (value_28._fields[8].get() if value_28._addressed & (1 << 8) else value_28._fields[8])
                                _roots.operands[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = local_t2p_l3630_e3c8b6b895_15
                                value_32 = _roots.keep(value_31)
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
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = fn_t2p_rt_dom_document_ts_qualified_3075____2a23ec7e52(state, value_35)
                                value_37 = local_t2p_l3625_c6a254cbc3_2.get()
                                value_38 = value_36 == value_37
                                if value_38:
                                    try:
                                        local_t2p_l3629_ce6487c007_14 = True
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    with _roots.heap.statement_context:
                                        value_39 = local_t2p_l3628_5ae8be89c7_13.get()
                                        _roots.operands[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _roots.operands[-1].append(value_40)
                                        value_41 = local_t2p_l3626_9d2a422864_8.get()
                                        _roots.operands[-1].append(value_41)
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        _roots.operands[-1].append(value_42)
                                        value_43 = (value_42._fields[8].get() if value_42._addressed & (1 << 8) else value_42._fields[8])
                                        _roots.operands[-1].append(value_43)
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        _roots.operands[-1].append(value_44)
                                        value_45 = local_t2p_l3630_e3c8b6b895_15
                                        value_46 = _roots.keep(value_45)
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
                                        _roots.operands[-1].append(value_48)
                                        value_49 = _roots.keep(value_40.capacity)
                                        try:
                                            value_40.cells.append(_Cell(value_48))
                                            value_50 = _roots.keep(len(value_40.cells))
                                            value_40.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                                            if value_40.capacity != value_49:
                                                value_40.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_51 = local_t2p_l3630_e3c8b6b895_15
                                value_52 = value_51 + 1.0
                                local_t2p_l3630_e3c8b6b895_15 = value_52
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_53 = local_t2p_l3629_ce6487c007_14
                if value_53:
                    try:
                        value_54 = None
                        try:
                            value_56 = local_t2p_l3626_9d2a422864_8.get()
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            value_55 = value_57
                        except PortableFault as value_58:
                            value_54 = value_58
                            value_55 = None
                        value_59 = local_t2p_l3628_5ae8be89c7_13.get()
                        if value_54 is not None:
                            raise value_54
                        value_55._cell(8).value = value_59
                    finally:
                        _roots.heap.poll()
                    try:
                        value_60 = None
                        try:
                            value_62 = local_t2p_l3623_c5f71b5a63_0.get()
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            value_61 = value_63
                        except PortableFault as value_64:
                            value_60 = value_64
                            value_61 = None
                        value_65 = local_t2p_l3623_c5f71b5a63_0.get()
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65.get()
                        value_67 = (value_66._fields[3].get() if value_66._addressed & (1 << 3) else value_66._fields[3])
                        value_68 = value_67 + 1.0
                        if value_60 is not None:
                            raise value_60
                        value_61._cell(3).value = value_68
                    finally:
                        _roots.heap.poll()
                    try:
                        value_69 = None
                        try:
                            value_71 = local_t2p_l3626_9d2a422864_8.get()
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            value_70 = value_72
                        except PortableFault as value_73:
                            value_69 = value_73
                            value_70 = None
                        value_74 = local_t2p_l3623_c5f71b5a63_0.get()
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74.get()
                        value_76 = (value_75._fields[3].get() if value_75._addressed & (1 << 3) else value_75._fields[3])
                        if value_69 is not None:
                            raise value_69
                        value_70._cell(7).value = value_76
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_77 = local_t2p_l3623_c5f71b5a63_0.get()
                        _roots.operands[-1].append(value_77)
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        _roots.operands[-1].append(value_78)
                        value_79 = (value_78._fields[5].get() if value_78._addressed & (1 << 5) else value_78._fields[5])
                        _roots.operands[-1].append(value_79)
                        value_80 = local_t2p_l3624_dab8221765_1.get()
                        value_81 = local_t2p_l3625_c6a254cbc3_2.get()
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_82 = value_79.invoke(value_80, value_81)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_document_ts_jsDomToggleAttrib_c4a84d53d9(state, local_t2p_l3631_2d6d5712d1_0, local_t2p_l3632_317c808175_1, local_t2p_l3633_9c43504fba_2, local_t2p_l3634_6ed8cbc9bd_3) -> bool:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomToggleAttrib_c4a84d53d9"
    with state._heap.frame(state, (local_t2p_l3631_2d6d5712d1_0, local_t2p_l3632_317c808175_1, local_t2p_l3633_9c43504fba_2, local_t2p_l3634_6ed8cbc9bd_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l3631_2d6d5712d1_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l3632_317c808175_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l3633_9c43504fba_2.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_6, value_8, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 != 1
                local_t2p_l3635_7c7cc2293b_13 = value_13
            with _roots.heap.statement_context:
                value_15 = local_t2p_l3635_7c7cc2293b_13
                value_16 = _roots.keep(not (value_15))
                if value_16:
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l3634_6ed8cbc9bd_3.get()
                        value_18 = value_17 != 0.0
                        if value_18:
                            with _roots.heap.statement_context:
                                value_19 = local_t2p_l3631_2d6d5712d1_0.get()
                                _roots.operands[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l3632_317c808175_1.get()
                                value_22 = _Cell(value_21)
                                _roots.operands[-1].append(value_22)
                                value_23 = local_t2p_l3633_9c43504fba_2.get()
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell("")
                                _roots.operands[-1].append(value_25)
                                value_26 = fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d(state, value_20, value_22, value_24, value_25)
                            try:
                                return True
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_27 = local_t2p_l3634_6ed8cbc9bd_3.get()
                value_28 = value_27 == 1.0
                if value_28:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_29 = local_t2p_l3631_2d6d5712d1_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l3632_317c808175_1.get()
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l3633_9c43504fba_2.get()
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_6759f16e67(state, value_30, value_32, value_34)
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_document_ts_jsDomFindElement__a8c14193b1(state, local_t2p_l3636_373a0adb2b_0, local_t2p_l3637_d3a20ddc66_1, local_t2p_l3638_05e46f4345_2) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomFindElement__a8c14193b1"
    with state._heap.frame(state, (local_t2p_l3636_373a0adb2b_0, local_t2p_l3637_d3a20ddc66_1, local_t2p_l3638_05e46f4345_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l3636_373a0adb2b_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l3637_d3a20ddc66_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                _roots.operands[-1].append(value_10)
                local_t2p_l3639_baeb7dc082_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3640_513d6ca7bb_11 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l3640_513d6ca7bb_11
                            value_14 = local_t2p_l3639_baeb7dc082_10.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
                            value_20 = value_19
                        finally:
                            _roots.heap.poll()
                        if not value_20:
                            break
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_21 = local_t2p_l3636_373a0adb2b_0.get()
                                    _roots.operands[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _roots.operands[-1].append(value_22)
                                    value_23 = local_t2p_l3639_baeb7dc082_10.get()
                                    _roots.operands[-1].append(value_23)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _roots.operands[-1].append(value_24)
                                    value_25 = local_t2p_l3640_513d6ca7bb_11
                                    value_26 = _roots.keep(value_25)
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
                                    _roots.operands[-1].append(value_29)
                                    value_30 = fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_22, value_29)
                                    _roots.operands[-1].append(value_30)
                                    local_t2p_l3641_2218f13ef3_30 = _roots.bind(_Cell(value_30))
                                with _roots.heap.statement_context:
                                    value_32 = local_t2p_l3641_2218f13ef3_30.get()
                                    _roots.operands[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _roots.operands[-1].append(value_33)
                                    value_34 = (value_33._fields[3].get() if value_33._addressed & (1 << 3) else value_33._fields[3])
                                    value_35 = value_34 == "http://www.w3.org/1999/xhtml"
                                    value_36 = value_35
                                    if value_35:
                                        value_37 = local_t2p_l3641_2218f13ef3_30.get()
                                        _roots.operands[-1].append(value_37)
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _roots.operands[-1].append(value_38)
                                        value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                                        value_40 = local_t2p_l3638_05e46f4345_2.get()
                                        value_41 = value_39 == value_40
                                        value_36 = value_41
                                    if value_36:
                                        def value_42():
                                            nonlocal local_t2p_l3640_513d6ca7bb_11
                                            with _roots.heap.statement_context:
                                                value_43 = local_t2p_l3641_2218f13ef3_30.get()
                                                _roots.operands[-1].append(value_43)
                                                if value_43 is None:
                                                    raise PortableFault(1, None)
                                                value_44 = value_43.get()
                                                _roots.operands[-1].append(value_44)
                                                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                                                raise _Return(value_45)
                                        value_42()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_46 = local_t2p_l3640_513d6ca7bb_11
                                value_47 = value_46 + 1.0
                                local_t2p_l3640_513d6ca7bb_11 = value_47
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_48 = -(1.0)
                return value_48
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_document_ts_jsDomGetElementBy_ab933e799c(state, local_t2p_l3642_382eb4bc2c_0, local_t2p_l3643_507f0858b8_1) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomGetElementBy_ab933e799c"
    with state._heap.frame(state, (local_t2p_l3642_382eb4bc2c_0, local_t2p_l3643_507f0858b8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l3643_507f0858b8_1.get()
                value_4 = value_3 == ""
                if value_4:
                    try:
                        value_5 = -(1.0)
                        return value_5
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Cell(0.0)
                        value_7 = _Vector([value_6], 1)
                        local_t2p_l3644_6c97c1463e_7 = _roots.bind(_Cell(value_7))
                    finally:
                        _roots.heap.poll()
                    value_9 = _roots.keep(local_t2p_l3644_6c97c1463e_7)
                    value_10 = _roots.keep(value_9)
                local_t2p_l3645_6f77e07672_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_12 = local_t2p_l3645_6f77e07672_10.get()
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        value_14 = len(value_13.cells)
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        value_16 = float(value_15)
                        value_17 = value_16 > 0.0
                        value_18 = value_17
                    finally:
                        _roots.heap.poll()
                    if not value_18:
                        break
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_19 = local_t2p_l3645_6f77e07672_10.get()
                                _roots.operands[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _roots.operands[-1].append(value_20)
                                value_21 = fn_t2p_rt_dom_document_ts_take_6537____d827c79152(state, value_20)
                                local_t2p_l3646_44624b2281_21 = value_21
                            with _roots.heap.statement_context:
                                value_23 = local_t2p_l3642_382eb4bc2c_0.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = local_t2p_l3646_44624b2281_21
                                value_26 = _Cell(value_25)
                                _roots.operands[-1].append(value_26)
                                value_27 = fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_24, value_26)
                                _roots.operands[-1].append(value_27)
                                local_t2p_l3647_1bed75e947_27 = _roots.bind(_Cell(value_27))
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l3648_a174e131e7_28 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_30 = local_t2p_l3648_a174e131e7_28
                                            value_31 = local_t2p_l3647_1bed75e947_27.get()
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
                                            _roots.heap.poll()
                                        if not value_39:
                                            break
                                        try:
                                            def value_40():
                                                nonlocal local_t2p_l3646_44624b2281_21, local_t2p_l3648_a174e131e7_28
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_41 = local_t2p_l3647_1bed75e947_27.get()
                                                        if value_41 is None:
                                                            raise PortableFault(1, None)
                                                        value_42 = value_41.get()
                                                        value_43 = (value_42._fields[8].get() if value_42._addressed & (1 << 8) else value_42._fields[8])
                                                        if value_43 is None:
                                                            raise PortableFault(1, None)
                                                        value_44 = value_43.get()
                                                        value_45 = local_t2p_l3648_a174e131e7_28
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
                                                        local_t2p_l3649_ec9a710ef4_48 = _roots.bind(_Cell(value_48))
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        value_50 = local_t2p_l3649_ec9a710ef4_48.get()
                                                        _roots.operands[-1].append(value_50)
                                                        if value_50 is None:
                                                            raise PortableFault(1, None)
                                                        value_51 = value_50.get()
                                                        _roots.operands[-1].append(value_51)
                                                        value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
                                                        value_53 = value_52 == ""
                                                        value_54 = value_53
                                                        if value_53:
                                                            value_55 = local_t2p_l3649_ec9a710ef4_48.get()
                                                            _roots.operands[-1].append(value_55)
                                                            if value_55 is None:
                                                                raise PortableFault(1, None)
                                                            value_56 = value_55.get()
                                                            _roots.operands[-1].append(value_56)
                                                            value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                                                            value_58 = value_57 == "id"
                                                            value_54 = value_58
                                                        value_59 = value_54
                                                        if value_54:
                                                            value_60 = local_t2p_l3649_ec9a710ef4_48.get()
                                                            _roots.operands[-1].append(value_60)
                                                            if value_60 is None:
                                                                raise PortableFault(1, None)
                                                            value_61 = value_60.get()
                                                            _roots.operands[-1].append(value_61)
                                                            value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                                                            value_63 = local_t2p_l3643_507f0858b8_1.get()
                                                            value_64 = value_62 == value_63
                                                            value_59 = value_64
                                                        if value_59:
                                                            with _roots.heap.statement_context:
                                                                value_65 = local_t2p_l3646_44624b2281_21
                                                                raise _Return(value_65)
                                                        else:
                                                            pass
                                            value_40()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_66():
                                                nonlocal local_t2p_l3646_44624b2281_21, local_t2p_l3648_a174e131e7_28
                                                try:
                                                    value_67 = local_t2p_l3648_a174e131e7_28
                                                    value_68 = value_67 + 1.0
                                                    local_t2p_l3648_a174e131e7_28 = value_68
                                                finally:
                                                    _roots.heap.poll()
                                            value_66()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                try:
                                    value_69 = local_t2p_l3647_1bed75e947_27.get()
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
                                    local_t2p_l3650_c51fcd0a87_76 = value_76
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_78 = local_t2p_l3650_c51fcd0a87_76
                                            value_79 = value_78 >= 0.0
                                            value_80 = value_79
                                        finally:
                                            _roots.heap.poll()
                                        if not value_80:
                                            break
                                        try:
                                            def value_81():
                                                nonlocal local_t2p_l3646_44624b2281_21, local_t2p_l3650_c51fcd0a87_76
                                                with _roots.heap.statement_context:
                                                    value_82 = local_t2p_l3645_6f77e07672_10.get()
                                                    _roots.operands[-1].append(value_82)
                                                    if value_82 is None:
                                                        raise PortableFault(1, None)
                                                    value_83 = value_82.get()
                                                    _roots.operands[-1].append(value_83)
                                                    value_84 = local_t2p_l3647_1bed75e947_27.get()
                                                    _roots.operands[-1].append(value_84)
                                                    if value_84 is None:
                                                        raise PortableFault(1, None)
                                                    value_85 = value_84.get()
                                                    _roots.operands[-1].append(value_85)
                                                    value_86 = (value_85._fields[6].get() if value_85._addressed & (1 << 6) else value_85._fields[6])
                                                    _roots.operands[-1].append(value_86)
                                                    if value_86 is None:
                                                        raise PortableFault(1, None)
                                                    value_87 = value_86.get()
                                                    _roots.operands[-1].append(value_87)
                                                    value_88 = local_t2p_l3650_c51fcd0a87_76
                                                    value_89 = _roots.keep(value_88)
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
                                                    value_92 = _roots.keep(value_83.capacity)
                                                    try:
                                                        value_83.cells.append(_Cell(value_91))
                                                        value_93 = _roots.keep(len(value_83.cells))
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
                                                nonlocal local_t2p_l3646_44624b2281_21, local_t2p_l3650_c51fcd0a87_76
                                                try:
                                                    value_95 = local_t2p_l3650_c51fcd0a87_76
                                                    value_96 = value_95 - 1.0
                                                    local_t2p_l3650_c51fcd0a87_76 = value_96
                                                finally:
                                                    _roots.heap.poll()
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
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_document_ts_take_6537____d827c79152(state, local_t2p_l3651_f4f1aec9b2_0) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_take_6537____d827c79152"
    with state._heap.frame(state, (local_t2p_l3651_f4f1aec9b2_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l3651_f4f1aec9b2_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = local_t2p_l3651_f4f1aec9b2_0.get()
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
                local_t2p_l3652_5680101a34_12 = value_12
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_14 = local_t2p_l3651_f4f1aec9b2_0.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = _roots.keep(len(value_15.cells))
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = value_17 > 0
                if value_18:
                    with _roots.heap.statement_context:
                        value_19 = local_t2p_l3651_f4f1aec9b2_0.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l3651_f4f1aec9b2_0.get()
                        _roots.operands[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _roots.keep(len(value_21.cells))
                        value_23 = int(value_22) & ((1 << 64) - 1)
                        value_24 = value_23 - 1
                        value_25 = int(value_24) & ((1 << 64) - 1)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_26 = value_19.get()
                        _roots.operands[-1].append(value_26)
                        if value_25 < 0 or value_25 > len(value_26.cells):
                            raise PortableFault(1, None)
                        for value_27 in value_26.cells[value_25:]:
                            value_27.clear()
                        del value_26.cells[value_25:]
                else:
                    pass
            try:
                value_28 = local_t2p_l3652_5680101a34_12
                return value_28
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_document_ts_jsDomTextContent__4f11faf425 = False
def fn_t2p_rt_dom_document_ts_jsDomTextContent__4f11faf425(state, local_t2p_l3653_2b8f7e346e_0, local_t2p_l3654_2f1269a62e_1):
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomTextContent__4f11faf425"
    global _linked_fn_t2p_rt_dom_document_ts_jsDomTextContent__4f11faf425, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomTextContent__4f11faf425:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dom_document_ts_jsDomTextContent__4f11faf425 = True
    with state._heap.frame(state, (local_t2p_l3653_2b8f7e346e_0, local_t2p_l3654_2f1269a62e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l3653_2b8f7e346e_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l3654_2f1269a62e_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l3655_68ca2845a2_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l3655_68ca2845a2_7.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                value_12 = value_11 == "#document"
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l3655_68ca2845a2_7.get()
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                    value_17 = value_16 == "#documentType"
                    value_13 = value_17
                if value_13:
                    try:
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _roots.operands[0].append(value_18)
                        return value_18
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_19 = local_t2p_l3655_68ca2845a2_7.get()
                _roots.operands[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _roots.operands[-1].append(value_20)
                value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                value_22 = value_21 == "#text"
                value_23 = value_22
                if not value_22:
                    value_24 = local_t2p_l3655_68ca2845a2_7.get()
                    _roots.operands[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                    value_27 = value_26 == "#comment"
                    value_23 = value_27
                if value_23:
                    try:
                        value_28 = local_t2p_l3655_68ca2845a2_7.get()
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        value_30 = (value_29._fields[4].get() if value_29._addressed & (1 << 4) else value_29._fields[4])
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_31,))
                        _roots.operands[0].append(value_32)
                        return value_32
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                local_t2p_l3656_2b9d6fabb8_32 = ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_34 = _Vector([], 0)
                        local_t2p_l3657_ea21d5970f_34 = _roots.bind(_Cell(value_34))
                    finally:
                        _roots.heap.poll()
                    value_36 = _roots.keep(local_t2p_l3657_ea21d5970f_34)
                    value_37 = _roots.keep(value_36)
                local_t2p_l3658_b1abc3f158_37 = _roots.bind(_Cell(value_37))
            with _roots.heap.statement_context:
                try:
                    value_39 = local_t2p_l3655_68ca2845a2_7.get()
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
                    local_t2p_l3659_0fe7a21bfe_46 = value_46
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_48 = local_t2p_l3659_0fe7a21bfe_46
                            value_49 = value_48 >= 0.0
                            value_50 = value_49
                        finally:
                            _roots.heap.poll()
                        if not value_50:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_51 = local_t2p_l3658_b1abc3f158_37.get()
                                _roots.operands[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _roots.operands[-1].append(value_52)
                                value_53 = local_t2p_l3655_68ca2845a2_7.get()
                                _roots.operands[-1].append(value_53)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _roots.operands[-1].append(value_54)
                                value_55 = (value_54._fields[6].get() if value_54._addressed & (1 << 6) else value_54._fields[6])
                                _roots.operands[-1].append(value_55)
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _roots.operands[-1].append(value_56)
                                value_57 = local_t2p_l3659_0fe7a21bfe_46
                                value_58 = _roots.keep(value_57)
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
                                value_61 = _roots.keep(value_52.capacity)
                                try:
                                    value_52.cells.append(_Cell(value_60))
                                    value_62 = _roots.keep(len(value_52.cells))
                                    value_52.capacity = value_61 if value_62 <= value_61 else max(value_62, max(1, value_61 * 2))
                                    if value_52.capacity != value_61:
                                        value_52.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_63 = local_t2p_l3659_0fe7a21bfe_46
                                value_64 = value_63 - 1.0
                                local_t2p_l3659_0fe7a21bfe_46 = value_64
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_65 = local_t2p_l3658_b1abc3f158_37.get()
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65.get()
                        value_67 = len(value_66.cells)
                        value_68 = int(value_67) & ((1 << 64) - 1)
                        value_69 = float(value_68)
                        value_70 = value_69 > 0.0
                        value_71 = value_70
                    finally:
                        _roots.heap.poll()
                    if not value_71:
                        break
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_72 = local_t2p_l3653_2b8f7e346e_0.get()
                                _roots.operands[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _roots.operands[-1].append(value_73)
                                value_74 = local_t2p_l3658_b1abc3f158_37.get()
                                _roots.operands[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _roots.operands[-1].append(value_75)
                                value_76 = fn_t2p_rt_dom_document_ts_take_6537____d827c79152(state, value_75)
                                value_77 = _Cell(value_76)
                                _roots.operands[-1].append(value_77)
                                value_78 = fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_73, value_77)
                                _roots.operands[-1].append(value_78)
                                local_t2p_l3660_1d5d4ce995_78 = _roots.bind(_Cell(value_78))
                            with _roots.heap.statement_context:
                                value_80 = local_t2p_l3660_1d5d4ce995_78.get()
                                _roots.operands[-1].append(value_80)
                                if value_80 is None:
                                    raise PortableFault(1, None)
                                value_81 = value_80.get()
                                _roots.operands[-1].append(value_81)
                                value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                                value_83 = value_82 == "#text"
                                if value_83:
                                    try:
                                        value_84 = local_t2p_l3656_2b9d6fabb8_32
                                        value_85 = local_t2p_l3660_1d5d4ce995_78.get()
                                        if value_85 is None:
                                            raise PortableFault(1, None)
                                        value_86 = value_85.get()
                                        value_87 = (value_86._fields[4].get() if value_86._addressed & (1 << 4) else value_86._fields[4])
                                        value_88 = value_84 + value_87
                                        local_t2p_l3656_2b9d6fabb8_32 = value_88
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                try:
                                    value_89 = local_t2p_l3660_1d5d4ce995_78.get()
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
                                    local_t2p_l3661_4dc90b18b4_96 = value_96
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_98 = local_t2p_l3661_4dc90b18b4_96
                                            value_99 = value_98 >= 0.0
                                            value_100 = value_99
                                        finally:
                                            _roots.heap.poll()
                                        if not value_100:
                                            break
                                        try:
                                            def value_101():
                                                nonlocal local_t2p_l3656_2b9d6fabb8_32, local_t2p_l3661_4dc90b18b4_96
                                                with _roots.heap.statement_context:
                                                    value_102 = local_t2p_l3658_b1abc3f158_37.get()
                                                    _roots.operands[-1].append(value_102)
                                                    if value_102 is None:
                                                        raise PortableFault(1, None)
                                                    value_103 = value_102.get()
                                                    _roots.operands[-1].append(value_103)
                                                    value_104 = local_t2p_l3660_1d5d4ce995_78.get()
                                                    _roots.operands[-1].append(value_104)
                                                    if value_104 is None:
                                                        raise PortableFault(1, None)
                                                    value_105 = value_104.get()
                                                    _roots.operands[-1].append(value_105)
                                                    value_106 = (value_105._fields[6].get() if value_105._addressed & (1 << 6) else value_105._fields[6])
                                                    _roots.operands[-1].append(value_106)
                                                    if value_106 is None:
                                                        raise PortableFault(1, None)
                                                    value_107 = value_106.get()
                                                    _roots.operands[-1].append(value_107)
                                                    value_108 = local_t2p_l3661_4dc90b18b4_96
                                                    value_109 = _roots.keep(value_108)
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
                                                    value_112 = _roots.keep(value_103.capacity)
                                                    try:
                                                        value_103.cells.append(_Cell(value_111))
                                                        value_113 = _roots.keep(len(value_103.cells))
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
                                                nonlocal local_t2p_l3656_2b9d6fabb8_32, local_t2p_l3661_4dc90b18b4_96
                                                try:
                                                    value_115 = local_t2p_l3661_4dc90b18b4_96
                                                    value_116 = value_115 - 1.0
                                                    local_t2p_l3661_4dc90b18b4_96 = value_116
                                                finally:
                                                    _roots.heap.poll()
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
                value_117 = local_t2p_l3656_2b9d6fabb8_32
                value_118 = value_117
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_118,))
                _roots.operands[0].append(value_119)
                return value_119
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__6ed7313968 = False
def fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__6ed7313968(state, local_t2p_l3662_61f7a59b07_0, local_t2p_l3663_d4fa74798b_1) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__6ed7313968"
    global _linked_fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__6ed7313968, unit_73e301235121, unit_eb89fb697373
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__6ed7313968:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__6ed7313968 = True
    with state._heap.frame(state, (local_t2p_l3662_61f7a59b07_0, local_t2p_l3663_d4fa74798b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l3662_61f7a59b07_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l3663_d4fa74798b_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l3664_a724dc8c4a_7 = _roots.bind(_Cell(value_7))
            try:
                local_t2p_l3665_f8ee80272b_8 = "http://www.w3.org/1999/xhtml"
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_10 = local_t2p_l3664_a724dc8c4a_7.get()
                _roots.operands[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _roots.operands[-1].append(value_11)
                value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
                value_13 = value_12 != "button"
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l3664_a724dc8c4a_7.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                    value_18 = local_t2p_l3665_f8ee80272b_8
                    value_19 = value_17 != value_18
                    value_14 = value_19
                value_20 = value_14
                if not value_14:
                    value_21 = local_t2p_l3662_61f7a59b07_0.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = local_t2p_l3663_d4fa74798b_1.get()
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell("disabled")
                    _roots.operands[-1].append(value_25)
                    value_26 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_22, value_24, value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = value_26.tag
                    value_28 = value_27 != 1
                    value_20 = value_28
                if value_20:
                    try:
                        value_29 = -(1.0)
                        return value_29
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_30 = local_t2p_l3662_61f7a59b07_0.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l3663_d4fa74798b_1.get()
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("type")
                _roots.operands[-1].append(value_34)
                value_35 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_31, value_33, value_34)
                _roots.operands[-1].append(value_35)
                local_t2p_l3666_d766a83b77_35 = _roots.bind(_Cell(value_35))
            with _roots.heap.statement_context:
                value_37 = local_t2p_l3666_d766a83b77_35.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._read_tag_37f69ecb266d05(value_37, _roots.operands[-1])
                value_39 = value_38 == 4
                if value_39:
                    with _roots.heap.statement_context:
                        value_40 = local_t2p_l3666_d766a83b77_35.get()
                        _roots.operands[-1].append(value_40)
                        if value_40.tag != 4:
                            raise PortableFault(1, None)
                        value_41 = value_40._read(0)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_42)
                        local_t2p_l3667_cfeaf7a61b_43 = value_43
                    with _roots.heap.statement_context:
                        value_45 = local_t2p_l3667_cfeaf7a61b_43
                        value_46 = value_45 == "button"
                        value_47 = value_46
                        if not value_46:
                            value_48 = local_t2p_l3667_cfeaf7a61b_43
                            value_49 = value_48 == "reset"
                            value_47 = value_49
                        if value_47:
                            try:
                                value_50 = -(1.0)
                                return value_50
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_51 = local_t2p_l3667_cfeaf7a61b_43
                        value_52 = value_51 != "submit"
                        value_53 = value_52
                        if value_52:
                            value_54 = local_t2p_l3662_61f7a59b07_0.get()
                            _roots.operands[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _roots.operands[-1].append(value_55)
                            value_56 = local_t2p_l3663_d4fa74798b_1.get()
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = _Cell("command")
                            _roots.operands[-1].append(value_58)
                            value_59 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_55, value_57, value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = value_59.tag
                            value_61 = value_60 != 1
                            value_62 = value_61
                            if not value_61:
                                value_63 = local_t2p_l3662_61f7a59b07_0.get()
                                _roots.operands[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _roots.operands[-1].append(value_64)
                                value_65 = local_t2p_l3663_d4fa74798b_1.get()
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = _Cell("commandfor")
                                _roots.operands[-1].append(value_67)
                                value_68 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_64, value_66, value_67)
                                _roots.operands[-1].append(value_68)
                                value_69 = value_68.tag
                                value_70 = value_69 != 1
                                value_62 = value_70
                            value_53 = value_62
                        if value_53:
                            try:
                                value_71 = -(1.0)
                                return value_71
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                else:
                    with _roots.heap.statement_context:
                        value_72 = local_t2p_l3662_61f7a59b07_0.get()
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = local_t2p_l3663_d4fa74798b_1.get()
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell("command")
                        _roots.operands[-1].append(value_76)
                        value_77 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_73, value_75, value_76)
                        _roots.operands[-1].append(value_77)
                        value_78 = value_77.tag
                        value_79 = value_78 != 1
                        value_80 = value_79
                        if not value_79:
                            value_81 = local_t2p_l3662_61f7a59b07_0.get()
                            _roots.operands[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _roots.operands[-1].append(value_82)
                            value_83 = local_t2p_l3663_d4fa74798b_1.get()
                            value_84 = _Cell(value_83)
                            _roots.operands[-1].append(value_84)
                            value_85 = _Cell("commandfor")
                            _roots.operands[-1].append(value_85)
                            value_86 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_82, value_84, value_85)
                            _roots.operands[-1].append(value_86)
                            value_87 = value_86.tag
                            value_88 = value_87 != 1
                            value_80 = value_88
                        if value_80:
                            try:
                                value_89 = -(1.0)
                                return value_89
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
            try:
                value_90 = -(1.0)
                local_t2p_l3668_17c4249efd_90 = value_90
            finally:
                _roots.heap.poll()
            try:
                value_92 = local_t2p_l3664_a724dc8c4a_7.get()
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                value_94 = (value_93._fields[5].get() if value_93._addressed & (1 << 5) else value_93._fields[5])
                local_t2p_l3669_28d9a25999_94 = value_94
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_96 = local_t2p_l3669_28d9a25999_94
                        value_97 = value_96 >= 0.0
                        value_98 = value_97
                    finally:
                        _roots.heap.poll()
                    if not value_98:
                        break
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_99 = local_t2p_l3662_61f7a59b07_0.get()
                                _roots.operands[-1].append(value_99)
                                value_100 = _Cell(value_99)
                                _roots.operands[-1].append(value_100)
                                value_101 = local_t2p_l3669_28d9a25999_94
                                value_102 = _Cell(value_101)
                                _roots.operands[-1].append(value_102)
                                value_103 = fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_100, value_102)
                                _roots.operands[-1].append(value_103)
                                local_t2p_l3670_662bef432c_103 = _roots.bind(_Cell(value_103))
                            with _roots.heap.statement_context:
                                value_105 = local_t2p_l3670_662bef432c_103.get()
                                _roots.operands[-1].append(value_105)
                                if value_105 is None:
                                    raise PortableFault(1, None)
                                value_106 = value_105.get()
                                _roots.operands[-1].append(value_106)
                                value_107 = (value_106._fields[3].get() if value_106._addressed & (1 << 3) else value_106._fields[3])
                                value_108 = local_t2p_l3665_f8ee80272b_8
                                value_109 = value_107 == value_108
                                value_110 = value_109
                                if value_109:
                                    value_111 = local_t2p_l3670_662bef432c_103.get()
                                    _roots.operands[-1].append(value_111)
                                    if value_111 is None:
                                        raise PortableFault(1, None)
                                    value_112 = value_111.get()
                                    _roots.operands[-1].append(value_112)
                                    value_113 = (value_112._fields[2].get() if value_112._addressed & (1 << 2) else value_112._fields[2])
                                    value_114 = value_113 == "form"
                                    value_110 = value_114
                                value_115 = value_110
                                if value_110:
                                    value_116 = local_t2p_l3668_17c4249efd_90
                                    value_117 = value_116 < 0.0
                                    value_115 = value_117
                                if value_115:
                                    try:
                                        value_118 = local_t2p_l3669_28d9a25999_94
                                        local_t2p_l3668_17c4249efd_90 = value_118
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_119 = local_t2p_l3670_662bef432c_103.get()
                                _roots.operands[-1].append(value_119)
                                if value_119 is None:
                                    raise PortableFault(1, None)
                                value_120 = value_119.get()
                                _roots.operands[-1].append(value_120)
                                value_121 = (value_120._fields[3].get() if value_120._addressed & (1 << 3) else value_120._fields[3])
                                value_122 = local_t2p_l3665_f8ee80272b_8
                                value_123 = value_121 == value_122
                                value_124 = value_123
                                if value_123:
                                    value_125 = local_t2p_l3670_662bef432c_103.get()
                                    _roots.operands[-1].append(value_125)
                                    if value_125 is None:
                                        raise PortableFault(1, None)
                                    value_126 = value_125.get()
                                    _roots.operands[-1].append(value_126)
                                    value_127 = (value_126._fields[2].get() if value_126._addressed & (1 << 2) else value_126._fields[2])
                                    value_128 = value_127 == "fieldset"
                                    value_124 = value_128
                                value_129 = value_124
                                if value_124:
                                    value_130 = local_t2p_l3662_61f7a59b07_0.get()
                                    _roots.operands[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _roots.operands[-1].append(value_131)
                                    value_132 = local_t2p_l3669_28d9a25999_94
                                    value_133 = _Cell(value_132)
                                    _roots.operands[-1].append(value_133)
                                    value_134 = _Cell("disabled")
                                    _roots.operands[-1].append(value_134)
                                    value_135 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_131, value_133, value_134)
                                    _roots.operands[-1].append(value_135)
                                    value_136 = value_135.tag
                                    value_137 = value_136 != 1
                                    value_129 = value_137
                                if value_129:
                                    with _roots.heap.statement_context:
                                        value_138 = _Cell("t2p: disabled fieldset submit activation requires its first-legend protocol")
                                        _roots.operands[-1].append(value_138)
                                        value_139 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_138)
                                        _roots.operands[-1].append(value_139)
                                    try:
                                        value_140 = -(1.0)
                                        return value_140
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_141 = local_t2p_l3669_28d9a25999_94
                                value_142 = value_141 == 0.0
                                if value_142:
                                    with _roots.heap.statement_context:
                                        raise _Break()
                                else:
                                    pass
                            try:
                                value_143 = local_t2p_l3670_662bef432c_103.get()
                                if value_143 is None:
                                    raise PortableFault(1, None)
                                value_144 = value_143.get()
                                value_145 = (value_144._fields[5].get() if value_144._addressed & (1 << 5) else value_144._fields[5])
                                local_t2p_l3669_28d9a25999_94 = value_145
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
                value_146 = local_t2p_l3669_28d9a25999_94
                value_147 = value_146 != 0.0
                if value_147:
                    try:
                        value_148 = -(1.0)
                        return value_148
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_149 = local_t2p_l3662_61f7a59b07_0.get()
                _roots.operands[-1].append(value_149)
                value_150 = _Cell(value_149)
                _roots.operands[-1].append(value_150)
                value_151 = local_t2p_l3663_d4fa74798b_1.get()
                value_152 = _Cell(value_151)
                _roots.operands[-1].append(value_152)
                value_153 = _Cell("form")
                _roots.operands[-1].append(value_153)
                value_154 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_150, value_152, value_153)
                _roots.operands[-1].append(value_154)
                local_t2p_l3671_de64281709_154 = _roots.bind(_Cell(value_154))
            with _roots.heap.statement_context:
                value_156 = local_t2p_l3671_de64281709_154.get()
                _roots.operands[-1].append(value_156)
                value_157 = _storage._read_tag_37f69ecb266d05(value_156, _roots.operands[-1])
                value_158 = value_157 != 4
                if value_158:
                    try:
                        value_159 = local_t2p_l3668_17c4249efd_90
                        return value_159
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_160 = local_t2p_l3662_61f7a59b07_0.get()
                _roots.operands[-1].append(value_160)
                value_161 = _Cell(value_160)
                _roots.operands[-1].append(value_161)
                value_162 = local_t2p_l3671_de64281709_154.get()
                _roots.operands[-1].append(value_162)
                if value_162.tag != 4:
                    raise PortableFault(1, None)
                value_163 = value_162._read(0)
                value_164 = _Cell(value_163)
                _roots.operands[-1].append(value_164)
                value_165 = fn_t2p_rt_dom_document_ts_jsDomGetElementBy_ab933e799c(state, value_161, value_164)
                local_t2p_l3672_feb43a1c7b_165 = value_165
            with _roots.heap.statement_context:
                value_167 = local_t2p_l3672_feb43a1c7b_165
                value_168 = value_167 < 0.0
                if value_168:
                    try:
                        value_169 = -(1.0)
                        return value_169
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_170 = local_t2p_l3662_61f7a59b07_0.get()
                _roots.operands[-1].append(value_170)
                value_171 = _Cell(value_170)
                _roots.operands[-1].append(value_171)
                value_172 = local_t2p_l3672_feb43a1c7b_165
                value_173 = _Cell(value_172)
                _roots.operands[-1].append(value_173)
                value_174 = fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_171, value_173)
                _roots.operands[-1].append(value_174)
                local_t2p_l3673_2db817e351_174 = _roots.bind(_Cell(value_174))
            with _roots.heap.statement_context:
                value_176 = local_t2p_l3673_2db817e351_174.get()
                _roots.operands[-1].append(value_176)
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176.get()
                _roots.operands[-1].append(value_177)
                value_178 = (value_177._fields[2].get() if value_177._addressed & (1 << 2) else value_177._fields[2])
                value_179 = value_178 == "form"
                value_180 = value_179
                if value_179:
                    value_181 = local_t2p_l3673_2db817e351_174.get()
                    _roots.operands[-1].append(value_181)
                    if value_181 is None:
                        raise PortableFault(1, None)
                    value_182 = value_181.get()
                    _roots.operands[-1].append(value_182)
                    value_183 = (value_182._fields[3].get() if value_182._addressed & (1 << 3) else value_182._fields[3])
                    value_184 = local_t2p_l3665_f8ee80272b_8
                    value_185 = value_183 == value_184
                    value_180 = value_185
                if value_180:
                    value_187 = local_t2p_l3672_feb43a1c7b_165
                    value_186 = value_187
                else:
                    value_188 = _roots.keep(-(1.0))
                    value_186 = value_188
                return value_186
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_document_ts_t2p_static_fn_276_e6edf82538(state, local_t2p_l3674_1a2dc82137_0, local_t2p_l3675_fade0ef370_1) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_t2p_static_fn_276_e6edf82538"
    with state._heap.frame(state, (local_t2p_l3674_1a2dc82137_0, local_t2p_l3675_fade0ef370_1,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_dom_document_ts_t2p_static_fn_281_e4bf5876ce(state, local_t2p_l3676_b0de08b962_0) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_t2p_static_fn_281_e4bf5876ce"
    with state._heap.frame(state, (local_t2p_l3676_b0de08b962_0,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value
