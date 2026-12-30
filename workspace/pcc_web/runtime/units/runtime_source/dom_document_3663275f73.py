# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
def fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7 = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = value_2.tag
        value_4 = value_3 == 4
        if value_4:
            value_5 = local_t2p_l0_f2d30b3280_0
            if value_5.tag != 4:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            return value_6
        else:
            pass
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: DOM input requires a string", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610(state, local_t2p_l1_135d58562b_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    try:
        value_2 = local_t2p_l1_135d58562b_0
        value_3 = value_2.tag
        value_4 = value_3 == 1
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l1_135d58562b_0
            value_7 = value_6.tag
            value_8 = value_7 == 0
            value_5 = value_8
        if value_5:
            return ""
        else:
            pass
        value_9 = local_t2p_l1_135d58562b_0
        value_10 = fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7(state, value_9, True)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_document_ts_number_1482____183ae80f75 = False
def fn_t2p_rt_dom_document_ts_number_1482____183ae80f75(state, local_t2p_l2_2f5406a576_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_number_1482____183ae80f75"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
    global _linked_fn_t2p_rt_dom_document_ts_number_1482____183ae80f75, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_dom_document_ts_number_1482____183ae80f75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_dom_document_ts_number_1482____183ae80f75 = True
    try:
        value_2 = local_t2p_l2_2f5406a576_0
        value_3 = value_2.tag
        value_4 = value_3 == 3
        if value_4:
            value_5 = local_t2p_l2_2f5406a576_0
            if value_5.tag != 3:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            return value_6
        else:
            pass
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: DOM input requires a number", True)
        return 0.0
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_document_ts_jsDomDocument_163_d9706ff498 = False
def fn_t2p_rt_dom_document_ts_jsDomDocument_163_d9706ff498(state, local_t2p_l3_4724bf89c3_0, _by_value=False):
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomDocument_163_d9706ff498"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
    global _linked_fn_t2p_rt_dom_document_ts_jsDomDocument_163_d9706ff498, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomDocument_163_d9706ff498:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_dom_document_ts_jsDomDocument_163_d9706ff498 = True
    try:
        value_2 = local_t2p_l3_4724bf89c3_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "nodes", True)
        local_t2p_l4_683efe3e44_3 = value_3
        value_5 = _Vector([], 0)
        local_t2p_l5_b0cb50bf84_5 = _Cell(value_5)
        value_7 = local_t2p_l5_b0cb50bf84_5
        value_8 = value_7
        local_t2p_l6_67104717c4_8 = value_8
        local_t2p_l7_cf2c831fd4_9 = 0.0
        while True:
            value_11 = local_t2p_l7_cf2c831fd4_9
            value_12 = local_t2p_l4_683efe3e44_3
            value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_12, True)
            value_14 = value_11 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l4_683efe3e44_3
                value_17 = local_t2p_l7_cf2c831fd4_9
                value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_16, value_17, True)
                local_t2p_l8_73d7c64049_18 = value_18
                value_20 = _Vector([], 0)
                local_t2p_l9_48b1474cb7_20 = _Cell(value_20)
                value_22 = local_t2p_l9_48b1474cb7_20
                value_23 = value_22
                local_t2p_l10_bfb1783f2d_23 = value_23
                value_25 = _Vector([], 0)
                local_t2p_l11_3de17e38ad_25 = _Cell(value_25)
                value_27 = local_t2p_l11_3de17e38ad_25
                value_28 = value_27
                local_t2p_l12_ce5cecb714_28 = value_28
                value_30 = local_t2p_l8_73d7c64049_18
                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "children", True)
                local_t2p_l13_7c5e0b83ce_31 = value_31
                value_33 = local_t2p_l8_73d7c64049_18
                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "attributes", True)
                local_t2p_l14_1e0578a88a_34 = value_34
                local_t2p_l15_c11a0aeb31_35 = 0.0
                while True:
                    value_37 = local_t2p_l15_c11a0aeb31_35
                    value_38 = local_t2p_l13_7c5e0b83ce_31
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_38, True)
                    value_40 = value_37 < value_39
                    value_41 = value_40
                    if not value_41:
                        break
                    try:
                        value_42 = local_t2p_l10_bfb1783f2d_23
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42._value if not value_42._state else value_42.get()
                        value_44 = local_t2p_l13_7c5e0b83ce_31
                        value_45 = local_t2p_l15_c11a0aeb31_35
                        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_44, value_45, True)
                        value_47 = fn_t2p_rt_dom_document_ts_number_1482____183ae80f75(state, value_46, True)
                        value_48 = value_43.capacity
                        try:
                            value_43.cells.append(_Cell(value_47))
                            value_49 = len(value_43.cells)
                            value_43.capacity = value_48 if value_49 <= value_48 else max(value_49, max(1, value_48 * 2))
                            if value_43.capacity != value_48:
                                value_43.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_50 = local_t2p_l15_c11a0aeb31_35
                        value_51 = value_50 + 1.0
                        local_t2p_l15_c11a0aeb31_35 = value_51
                    except _Continue:
                        continue
                    except _Break:
                        break
                local_t2p_l16_0ee134e0ea_51 = 0.0
                while True:
                    value_53 = local_t2p_l16_0ee134e0ea_51
                    value_54 = local_t2p_l14_1e0578a88a_34
                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_54, True)
                    value_56 = value_53 < value_55
                    value_57 = value_56
                    if not value_57:
                        break
                    try:
                        value_58 = local_t2p_l14_1e0578a88a_34
                        value_59 = local_t2p_l16_0ee134e0ea_51
                        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_58, value_59, True)
                        local_t2p_l17_abcbcd630c_60 = value_60
                        value_62 = local_t2p_l12_ce5cecb714_28
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62._value if not value_62._state else value_62.get()
                        value_64 = local_t2p_l17_abcbcd630c_60
                        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "name", True)
                        value_66 = fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7(state, value_65, True)
                        value_67 = local_t2p_l17_abcbcd630c_60
                        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "value", True)
                        value_69 = fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7(state, value_68, True)
                        value_70 = local_t2p_l17_abcbcd630c_60
                        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "namespace", True)
                        value_72 = fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610(state, value_71, True)
                        value_73 = local_t2p_l17_abcbcd630c_60
                        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "prefix", True)
                        value_75 = fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610(state, value_74, True)
                        value_76 = Type_t2p_rt_dom_document_ts_JsDomAttribute_33_69cce6807d(value_66, value_69, value_72, value_75, 0.0)
                        local_t2p_l18_8601e4b9fd_76 = _Cell(value_76)
                        value_78 = local_t2p_l18_8601e4b9fd_76
                        value_79 = value_78
                        value_80 = value_63.capacity
                        try:
                            value_63.cells.append(_Cell(value_79))
                            value_81 = len(value_63.cells)
                            value_63.capacity = value_80 if value_81 <= value_80 else max(value_81, max(1, value_80 * 2))
                            if value_63.capacity != value_80:
                                value_63.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_82 = local_t2p_l16_0ee134e0ea_51
                        value_83 = value_82 + 1.0
                        local_t2p_l16_0ee134e0ea_51 = value_83
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_84 = local_t2p_l8_73d7c64049_18
                value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, "template_content", True)
                local_t2p_l19_4c1a73dcb3_85 = value_85
                value_87 = local_t2p_l6_67104717c4_8
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87._value if not value_87._state else value_87.get()
                value_89 = local_t2p_l7_cf2c831fd4_9
                value_90 = local_t2p_l8_73d7c64049_18
                value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, "node_name", True)
                value_92 = fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7(state, value_91, True)
                value_93 = local_t2p_l8_73d7c64049_18
                value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, "tag", True)
                value_95 = fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610(state, value_94, True)
                value_96 = local_t2p_l8_73d7c64049_18
                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, "namespace", True)
                value_98 = fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610(state, value_97, True)
                value_99 = local_t2p_l8_73d7c64049_18
                value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "value", True)
                value_101 = fn_t2p_rt_dom_document_ts_optionalText_1352_efe3b7e610(state, value_100, True)
                value_102 = local_t2p_l8_73d7c64049_18
                value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_102, "parent", True)
                value_104 = fn_t2p_rt_dom_document_ts_number_1482____183ae80f75(state, value_103, True)
                value_105 = local_t2p_l10_bfb1783f2d_23
                value_106 = local_t2p_l12_ce5cecb714_28
                value_107 = local_t2p_l19_4c1a73dcb3_85
                value_108 = value_107.tag
                value_109 = value_108 == 3
                if value_109:
                    value_111 = local_t2p_l19_4c1a73dcb3_85
                    if value_111.tag != 3:
                        raise PortableFault(1, None)
                    value_112 = (value_111._payload[0] if type(value_111._payload) is tuple else value_111._payload[0].get())
                    value_110 = value_112
                else:
                    value_113 = -(1.0)
                    value_110 = value_113
                value_114 = Type_t2p_rt_dom_document_ts_JsDomNode_450____3dc3f0fa36(value_89, value_92, value_95, value_98, value_101, value_104, value_105, 0.0, value_106, value_110)
                local_t2p_l20_414de710bd_114 = _Cell(value_114)
                value_116 = local_t2p_l20_414de710bd_114
                value_117 = value_116
                value_118 = value_88.capacity
                try:
                    value_88.cells.append(_Cell(value_117))
                    value_119 = len(value_88.cells)
                    value_88.capacity = value_118 if value_119 <= value_118 else max(value_119, max(1, value_118 * 2))
                    if value_88.capacity != value_118:
                        value_88.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_120 = local_t2p_l7_cf2c831fd4_9
                value_121 = value_120 + 1.0
                local_t2p_l7_cf2c831fd4_9 = value_121
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l21_5df930dc86_121 = 0.0
        while True:
            value_123 = local_t2p_l21_5df930dc86_121
            value_124 = local_t2p_l6_67104717c4_8
            if value_124 is None:
                raise PortableFault(1, None)
            value_125 = value_124._value if not value_124._state else value_124.get()
            value_126 = len(value_125.cells)
            value_127 = int(value_126) & ((1 << 64) - 1)
            value_128 = float(value_127)
            value_129 = value_123 < value_128
            value_130 = value_129
            if not value_130:
                break
            try:
                value_131 = local_t2p_l6_67104717c4_8
                if value_131 is None:
                    raise PortableFault(1, None)
                value_132 = value_131._value if not value_131._state else value_131.get()
                value_133 = local_t2p_l21_5df930dc86_121
                value_134 = value_133
                if math.isnan(value_134):
                    value_134 = 0
                elif math.isinf(value_134):
                    value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                else:
                    value_134 = int(value_134)
                value_135 = int(value_134) & ((1 << 64) - 1)
                if value_135 < 0 or value_135 >= len(value_132.cells):
                    raise PortableFault(1, None)
                value_136 = value_132.cells[value_135]
                value_136 = value_136._value if not value_136._state else value_136.get()
                if value_136 is None:
                    raise PortableFault(1, None)
                value_137 = value_136._value if not value_136._state else value_136.get()
                value_138 = (value_137._fields[9].get() if value_137._addressed & (1 << 9) else value_137._fields[9])
                value_139 = value_138 >= 0.0
                if value_139:
                    value_140 = None
                    try:
                        value_142 = local_t2p_l6_67104717c4_8
                        if value_142 is None:
                            raise PortableFault(1, None)
                        value_143 = value_142._value if not value_142._state else value_142.get()
                        value_144 = local_t2p_l6_67104717c4_8
                        if value_144 is None:
                            raise PortableFault(1, None)
                        value_145 = value_144._value if not value_144._state else value_144.get()
                        value_146 = local_t2p_l21_5df930dc86_121
                        value_147 = value_146
                        if math.isnan(value_147):
                            value_147 = 0
                        elif math.isinf(value_147):
                            value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                        else:
                            value_147 = int(value_147)
                        value_148 = int(value_147) & ((1 << 64) - 1)
                        if value_148 < 0 or value_148 >= len(value_145.cells):
                            raise PortableFault(1, None)
                        value_149 = value_145.cells[value_148]
                        value_149 = value_149._value if not value_149._state else value_149.get()
                        if value_149 is None:
                            raise PortableFault(1, None)
                        value_150 = value_149._value if not value_149._state else value_149.get()
                        value_151 = (value_150._fields[9].get() if value_150._addressed & (1 << 9) else value_150._fields[9])
                        value_152 = value_151
                        if math.isnan(value_152):
                            value_152 = 0
                        elif math.isinf(value_152):
                            value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                        else:
                            value_152 = int(value_152)
                        value_153 = int(value_152) & ((1 << 64) - 1)
                        if value_153 < 0 or value_153 >= len(value_143.cells):
                            raise PortableFault(1, None)
                        value_154 = value_143.cells[value_153]
                        value_154 = value_154._value if not value_154._state else value_154.get()
                        if value_154 is None:
                            raise PortableFault(1, None)
                        value_155 = value_154._value if not value_154._state else value_154.get()
                        value_141 = value_155
                    except PortableFault as value_156:
                        value_140 = value_156
                        value_141 = None
                    value_157 = -(1.0)
                    if value_140 is not None:
                        raise value_140
                    value_141._cell(5).value = value_157
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_158 = local_t2p_l21_5df930dc86_121
                value_159 = value_158 + 1.0
                local_t2p_l21_5df930dc86_121 = value_159
            except _Continue:
                continue
            except _Break:
                break
        value_160 = local_t2p_l6_67104717c4_8
        def value_161():
            def invoke(argument0):
                return fn_t2p_rt_dom_document_ts_t2p_static_fn_294_ccef8b0313(state, _Cell(argument0))
            def clone():
                return value_161()
            return _Function(fn_t2p_rt_dom_document_ts_t2p_static_fn_294_ccef8b0313, invoke, clone, state._function_code(fn_t2p_rt_dom_document_ts_t2p_static_fn_294_ccef8b0313), (state, ))
        value_162 = value_161()
        value_163 = local_t2p_l3_4724bf89c3_0
        value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_163, "document", True)
        value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_164, "mode", True)
        value_166 = fn_t2p_rt_dom_document_ts_text_1210____8659f30fb7(state, value_165, True)
        value_167 = local_t2p_l3_4724bf89c3_0
        def value_168():
            def invoke(argument0, argument1):
                return fn_t2p_rt_dom_document_ts_t2p_static_fn_307_9d65c576ee(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_168()
            return _Function(fn_t2p_rt_dom_document_ts_t2p_static_fn_307_9d65c576ee, invoke, clone, state._function_code(fn_t2p_rt_dom_document_ts_t2p_static_fn_307_9d65c576ee), (state, ))
        value_169 = value_168()
        def value_170():
            def invoke(argument0):
                return fn_t2p_rt_dom_document_ts_t2p_static_fn_312_65fd8d24e7(state, _Cell(argument0))
            def clone():
                return value_170()
            return _Function(fn_t2p_rt_dom_document_ts_t2p_static_fn_312_65fd8d24e7, invoke, clone, state._function_code(fn_t2p_rt_dom_document_ts_t2p_static_fn_312_65fd8d24e7), (state, ))
        value_171 = value_170()
        value_172 = Type_t2p_rt_dom_document_ts_JsDomDocument_943_04ff2fc668(value_162, value_160, value_166, value_167, 0.0, 0.0, value_169, value_171)
        local_t2p_l22_ac72df1520_172 = _Cell(value_172)
        value_174 = local_t2p_l22_ac72df1520_172
        value_175 = value_174
        return value_175
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3 = False
def fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, _by_value=False):
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
    global _linked_fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3 = True
    try:
        value_3 = local_t2p_l24_80c640f929_1
        value_4 = value_3 < 0.0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l24_80c640f929_1
            value_7 = local_t2p_l23_70c7383ef8_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_6 >= value_13
            value_5 = value_14
        value_15 = value_5
        if not value_5:
            value_16 = local_t2p_l24_80c640f929_1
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
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: DOM node index is not owned by this document", True)
        else:
            pass
        value_20 = local_t2p_l23_70c7383ef8_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = local_t2p_l24_80c640f929_1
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
        value_27 = value_23.cells[value_26]
        value_27 = value_27._value if not value_27._state else value_27.get()
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_document_ts_qualified_3386____dfab49764b(state, local_t2p_l25_e68f9c066f_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_dom_document_ts_qualified_3386____dfab49764b"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
    try:
        value_2 = local_t2p_l25_e68f9c066f_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
        value_5 = value_4 == ""
        if value_5:
            value_7 = local_t2p_l25_e68f9c066f_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
            value_6 = value_9
        else:
            value_10 = local_t2p_l25_e68f9c066f_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[3].get() if value_11._addressed & (1 << 3) else value_11._fields[3])
            value_13 = value_12 + ":"
            value_14 = local_t2p_l25_e68f9c066f_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
            value_17 = value_13 + value_16
            value_6 = value_17
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8 = False
def fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, local_t2p_l28_fa5f01525c_2, _by_value=False):
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
        local_t2p_l27_bbe1d21ecf_1 = local_t2p_l27_bbe1d21ecf_1._value if not local_t2p_l27_bbe1d21ecf_1._state else local_t2p_l27_bbe1d21ecf_1.get()
        local_t2p_l28_fa5f01525c_2 = local_t2p_l28_fa5f01525c_2._value if not local_t2p_l28_fa5f01525c_2._state else local_t2p_l28_fa5f01525c_2.get()
    global _linked_fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8 = True
    try:
        value_4 = local_t2p_l26_3953cfda15_0
        value_5 = local_t2p_l27_bbe1d21ecf_1
        value_6 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_5, True)
        local_t2p_l29_4c5d1997b2_6 = value_6
        local_t2p_l30_f4b3324412_7 = 0.0
        while True:
            value_9 = local_t2p_l30_f4b3324412_7
            value_10 = local_t2p_l29_4c5d1997b2_6
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[8].get() if value_11._addressed & (1 << 8) else value_11._fields[8])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_9 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l29_4c5d1997b2_6
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[8].get() if value_20._addressed & (1 << 8) else value_20._fields[8])
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l30_f4b3324412_7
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
                value_26 = value_22.cells[value_25]
                value_26 = value_26._value if not value_26._state else value_26.get()
                value_27 = fn_t2p_rt_dom_document_ts_qualified_3386____dfab49764b(state, value_26, True)
                value_28 = local_t2p_l28_fa5f01525c_2
                value_29 = value_27 == value_28
                if value_29:
                    value_30 = local_t2p_l29_4c5d1997b2_6
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = (value_31._fields[8].get() if value_31._addressed & (1 << 8) else value_31._fields[8])
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l30_f4b3324412_7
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
                    value_37 = value_33.cells[value_36]
                    value_37 = value_37._value if not value_37._state else value_37.get()
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                    value_40 = value_39
                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                    return value_41
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_42 = local_t2p_l30_f4b3324412_7
                value_43 = value_42 + 1.0
                local_t2p_l30_f4b3324412_7 = value_43
            except _Continue:
                continue
            except _Break:
                break
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_document_ts_jsDomAttributeRev_3abf667d6b(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomAttributeRev_3abf667d6b"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
        local_t2p_l32_adacdc6612_1 = local_t2p_l32_adacdc6612_1._value if not local_t2p_l32_adacdc6612_1._state else local_t2p_l32_adacdc6612_1.get()
        local_t2p_l33_2273933e52_2 = local_t2p_l33_2273933e52_2._value if not local_t2p_l33_2273933e52_2._state else local_t2p_l33_2273933e52_2.get()
    try:
        value_4 = local_t2p_l31_c45a39a612_0
        value_5 = local_t2p_l32_adacdc6612_1
        value_6 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_5, True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[8].get() if value_7._addressed & (1 << 8) else value_7._fields[8])
        local_t2p_l34_ff37ecc8ca_8 = value_8
        local_t2p_l35_b2aa569bbd_9 = 0.0
        while True:
            value_11 = local_t2p_l35_b2aa569bbd_9
            value_12 = local_t2p_l34_ff37ecc8ca_8
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_11 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l34_ff37ecc8ca_8
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l35_b2aa569bbd_9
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
                value_24 = value_20.cells[value_23]
                value_24 = value_24._value if not value_24._state else value_24.get()
                value_25 = fn_t2p_rt_dom_document_ts_qualified_3386____dfab49764b(state, value_24, True)
                value_26 = local_t2p_l33_2273933e52_2
                value_27 = value_25 == value_26
                if value_27:
                    value_28 = local_t2p_l34_ff37ecc8ca_8
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l35_b2aa569bbd_9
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
                    value_33 = value_29.cells[value_32]
                    value_33 = value_33._value if not value_33._state else value_33.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[4].get() if value_34._addressed & (1 << 4) else value_34._fields[4])
                    return value_35
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l35_b2aa569bbd_9
                value_37 = value_36 + 1.0
                local_t2p_l35_b2aa569bbd_9 = value_37
            except _Continue:
                continue
            except _Break:
                break
        value_38 = -(1.0)
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_document_ts_attributeChange_4_283b9f62fc(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_attributeChange_4_283b9f62fc"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
        local_t2p_l38_1ba6fabe56_2 = local_t2p_l38_1ba6fabe56_2._value if not local_t2p_l38_1ba6fabe56_2._state else local_t2p_l38_1ba6fabe56_2.get()
        local_t2p_l39_f5e4bdac94_3 = local_t2p_l39_f5e4bdac94_3._value if not local_t2p_l39_f5e4bdac94_3._state else local_t2p_l39_f5e4bdac94_3.get()
    try:
        value_5 = local_t2p_l36_817f2a98e4_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = local_t2p_l37_91a9f6584d_1
        value_9 = local_t2p_l38_1ba6fabe56_2
        value_10 = local_t2p_l39_f5e4bdac94_3
        value_11 = _Vector([], 0)
        local_t2p_l40_8779ef86a9_11 = _Cell(value_11)
        value_13 = local_t2p_l40_8779ef86a9_11
        value_14 = value_13
        value_15 = _Vector([], 0)
        local_t2p_l41_2e65edf862_15 = _Cell(value_15)
        value_17 = local_t2p_l41_2e65edf862_15
        value_18 = value_17
        value_19 = -(1.0)
        value_20 = -(1.0)
        value_21 = Type_t2p_rt_dom_document_ts_JsDomChange_720___d3833fa0cd(value_8, "attributes", value_9, value_10, value_14, value_18, value_19, value_20)
        local_t2p_l42_cf6373f4d7_21 = _Cell(value_21)
        value_23 = local_t2p_l42_cf6373f4d7_21
        value_24 = value_23
        if value_7 is None:
            raise PortableFault(1, None)
        value_25 = value_7.invoke(value_24)
        value_26 = local_t2p_l36_817f2a98e4_0
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
        value_29 = local_t2p_l37_91a9f6584d_1
        value_30 = local_t2p_l38_1ba6fabe56_2
        if value_28 is None:
            raise PortableFault(1, None)
        value_31 = value_28.invoke(value_29, value_30)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d = False
def fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, local_t2p_l46_1d7e83e9bb_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d"
    if not _by_value:
        local_t2p_l43_afdf41e8b9_0 = local_t2p_l43_afdf41e8b9_0._value if not local_t2p_l43_afdf41e8b9_0._state else local_t2p_l43_afdf41e8b9_0.get()
        local_t2p_l44_98e87f3811_1 = local_t2p_l44_98e87f3811_1._value if not local_t2p_l44_98e87f3811_1._state else local_t2p_l44_98e87f3811_1.get()
        local_t2p_l45_43479e4ff3_2 = local_t2p_l45_43479e4ff3_2._value if not local_t2p_l45_43479e4ff3_2._state else local_t2p_l45_43479e4ff3_2.get()
        local_t2p_l46_1d7e83e9bb_3 = local_t2p_l46_1d7e83e9bb_3._value if not local_t2p_l46_1d7e83e9bb_3._state else local_t2p_l46_1d7e83e9bb_3.get()
    global _linked_fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d = True
    try:
        value_5 = local_t2p_l43_afdf41e8b9_0
        value_6 = local_t2p_l44_98e87f3811_1
        value_7 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_6, True)
        local_t2p_l47_e24738c294_7 = value_7
        value_9 = local_t2p_l47_e24738c294_7
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
        value_12 = value_11 == ""
        if value_12:
            value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: DOM attributes require an element", True)
            return None
        else:
            pass
        local_t2p_l48_6e13c3f6c3_13 = 0.0
        while True:
            value_15 = local_t2p_l48_6e13c3f6c3_13
            value_16 = local_t2p_l47_e24738c294_7
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[8].get() if value_17._addressed & (1 << 8) else value_17._fields[8])
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_15 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l47_e24738c294_7
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[8].get() if value_26._addressed & (1 << 8) else value_26._fields[8])
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l48_6e13c3f6c3_13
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
                value_32 = value_28.cells[value_31]
                value_32 = value_32._value if not value_32._state else value_32.get()
                value_33 = fn_t2p_rt_dom_document_ts_qualified_3386____dfab49764b(state, value_32, True)
                value_34 = local_t2p_l45_43479e4ff3_2
                value_35 = value_33 == value_34
                if value_35:
                    value_36 = local_t2p_l47_e24738c294_7
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = (value_37._fields[8].get() if value_37._addressed & (1 << 8) else value_37._fields[8])
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = local_t2p_l48_6e13c3f6c3_13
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
                    value_43 = value_39.cells[value_42]
                    value_43 = value_43._value if not value_43._state else value_43.get()
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                    value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_45, True)
                    local_t2p_l49_dfa465f779_46 = value_46
                    value_48 = None
                    try:
                        value_50 = local_t2p_l43_afdf41e8b9_0
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50._value if not value_50._state else value_50.get()
                        value_49 = value_51
                    except PortableFault as value_52:
                        value_48 = value_52
                        value_49 = None
                    value_53 = local_t2p_l43_afdf41e8b9_0
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = (value_54._fields[4].get() if value_54._addressed & (1 << 4) else value_54._fields[4])
                    value_56 = value_55 + 1.0
                    if value_48 is not None:
                        raise value_48
                    value_49._cell(4).value = value_56
                    value_57 = local_t2p_l47_e24738c294_7
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = (value_58._fields[8].get() if value_58._addressed & (1 << 8) else value_58._fields[8])
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59._value if not value_59._state else value_59.get()
                    value_61 = local_t2p_l48_6e13c3f6c3_13
                    value_62 = value_61
                    if math.isnan(value_62):
                        value_62 = 0
                    elif math.isinf(value_62):
                        value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                    else:
                        value_62 = int(value_62)
                    value_63 = int(value_62) & ((1 << 64) - 1)
                    if value_63 < 0 or value_63 >= len(value_60.cells):
                        raise PortableFault(1, None)
                    value_64 = value_60.cells[value_63]
                    value_64 = value_64._value if not value_64._state else value_64.get()
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64._value if not value_64._state else value_64.get()
                    value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                    value_67 = local_t2p_l46_1d7e83e9bb_3
                    value_68 = value_66 != value_67
                    if value_68:
                        value_69 = None
                        try:
                            value_71 = local_t2p_l47_e24738c294_7
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71._value if not value_71._state else value_71.get()
                            value_70 = value_72
                        except PortableFault as value_73:
                            value_69 = value_73
                            value_70 = None
                        value_74 = local_t2p_l43_afdf41e8b9_0
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74._value if not value_74._state else value_74.get()
                        value_76 = (value_75._fields[4].get() if value_75._addressed & (1 << 4) else value_75._fields[4])
                        if value_69 is not None:
                            raise value_69
                        value_70._cell(7).value = value_76
                        value_77 = None
                        try:
                            value_79 = local_t2p_l47_e24738c294_7
                            if value_79 is None:
                                raise PortableFault(1, None)
                            value_80 = value_79._value if not value_79._state else value_79.get()
                            value_81 = (value_80._fields[8].get() if value_80._addressed & (1 << 8) else value_80._fields[8])
                            if value_81 is None:
                                raise PortableFault(1, None)
                            value_82 = value_81._value if not value_81._state else value_81.get()
                            value_83 = local_t2p_l48_6e13c3f6c3_13
                            value_84 = value_83
                            if math.isnan(value_84):
                                value_84 = 0
                            elif math.isinf(value_84):
                                value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                            else:
                                value_84 = int(value_84)
                            value_85 = int(value_84) & ((1 << 64) - 1)
                            if value_85 < 0 or value_85 >= len(value_82.cells):
                                raise PortableFault(1, None)
                            value_86 = value_82.cells[value_85]
                            value_86 = value_86._value if not value_86._state else value_86.get()
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86._value if not value_86._state else value_86.get()
                            value_78 = value_87
                        except PortableFault as value_88:
                            value_77 = value_88
                            value_78 = None
                        value_89 = local_t2p_l43_afdf41e8b9_0
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89._value if not value_89._state else value_89.get()
                        value_91 = (value_90._fields[4].get() if value_90._addressed & (1 << 4) else value_90._fields[4])
                        if value_77 is not None:
                            raise value_77
                        value_78._cell(4).value = value_91
                        value_92 = None
                        try:
                            value_94 = local_t2p_l47_e24738c294_7
                            if value_94 is None:
                                raise PortableFault(1, None)
                            value_95 = value_94._value if not value_94._state else value_94.get()
                            value_96 = (value_95._fields[8].get() if value_95._addressed & (1 << 8) else value_95._fields[8])
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96._value if not value_96._state else value_96.get()
                            value_98 = local_t2p_l48_6e13c3f6c3_13
                            value_99 = value_98
                            if math.isnan(value_99):
                                value_99 = 0
                            elif math.isinf(value_99):
                                value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                            else:
                                value_99 = int(value_99)
                            value_100 = int(value_99) & ((1 << 64) - 1)
                            if value_100 < 0 or value_100 >= len(value_97.cells):
                                raise PortableFault(1, None)
                            value_101 = value_97.cells[value_100]
                            value_101 = value_101._value if not value_101._state else value_101.get()
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101._value if not value_101._state else value_101.get()
                            value_93 = value_102
                        except PortableFault as value_103:
                            value_92 = value_103
                            value_93 = None
                        value_104 = local_t2p_l46_1d7e83e9bb_3
                        if value_92 is not None:
                            raise value_92
                        value_93._cell(1).value = value_104
                    else:
                        pass
                    value_105 = local_t2p_l43_afdf41e8b9_0
                    value_106 = local_t2p_l44_98e87f3811_1
                    value_107 = local_t2p_l45_43479e4ff3_2
                    value_108 = local_t2p_l49_dfa465f779_46
                    value_109 = fn_t2p_rt_dom_document_ts_attributeChange_4_283b9f62fc(state, value_105, value_106, value_107, value_108, True)
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_110 = local_t2p_l48_6e13c3f6c3_13
                value_111 = value_110 + 1.0
                local_t2p_l48_6e13c3f6c3_13 = value_111
            except _Continue:
                continue
            except _Break:
                break
        value_112 = None
        try:
            value_114 = local_t2p_l43_afdf41e8b9_0
            if value_114 is None:
                raise PortableFault(1, None)
            value_115 = value_114._value if not value_114._state else value_114.get()
            value_113 = value_115
        except PortableFault as value_116:
            value_112 = value_116
            value_113 = None
        value_117 = local_t2p_l43_afdf41e8b9_0
        if value_117 is None:
            raise PortableFault(1, None)
        value_118 = value_117._value if not value_117._state else value_117.get()
        value_119 = (value_118._fields[4].get() if value_118._addressed & (1 << 4) else value_118._fields[4])
        value_120 = value_119 + 1.0
        if value_112 is not None:
            raise value_112
        value_113._cell(4).value = value_120
        value_121 = None
        try:
            value_123 = local_t2p_l47_e24738c294_7
            if value_123 is None:
                raise PortableFault(1, None)
            value_124 = value_123._value if not value_123._state else value_123.get()
            value_122 = value_124
        except PortableFault as value_125:
            value_121 = value_125
            value_122 = None
        value_126 = local_t2p_l43_afdf41e8b9_0
        if value_126 is None:
            raise PortableFault(1, None)
        value_127 = value_126._value if not value_126._state else value_126.get()
        value_128 = (value_127._fields[4].get() if value_127._addressed & (1 << 4) else value_127._fields[4])
        if value_121 is not None:
            raise value_121
        value_122._cell(7).value = value_128
        value_129 = local_t2p_l47_e24738c294_7
        if value_129 is None:
            raise PortableFault(1, None)
        value_130 = value_129._value if not value_129._state else value_129.get()
        value_131 = (value_130._fields[8].get() if value_130._addressed & (1 << 8) else value_130._fields[8])
        if value_131 is None:
            raise PortableFault(1, None)
        value_132 = value_131._value if not value_131._state else value_131.get()
        value_133 = local_t2p_l45_43479e4ff3_2
        value_134 = local_t2p_l46_1d7e83e9bb_3
        value_135 = local_t2p_l43_afdf41e8b9_0
        if value_135 is None:
            raise PortableFault(1, None)
        value_136 = value_135._value if not value_135._state else value_135.get()
        value_137 = (value_136._fields[4].get() if value_136._addressed & (1 << 4) else value_136._fields[4])
        value_138 = Type_t2p_rt_dom_document_ts_JsDomAttribute_33_69cce6807d(value_133, value_134, "", "", value_137)
        local_t2p_l50_a93244f920_138 = _Cell(value_138)
        value_140 = local_t2p_l50_a93244f920_138
        value_141 = value_140
        value_142 = value_132.capacity
        try:
            value_132.cells.append(_Cell(value_141))
            value_143 = len(value_132.cells)
            value_132.capacity = value_142 if value_143 <= value_142 else max(value_143, max(1, value_142 * 2))
            if value_132.capacity != value_142:
                value_132.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_144 = local_t2p_l43_afdf41e8b9_0
        value_145 = local_t2p_l44_98e87f3811_1
        value_146 = local_t2p_l45_43479e4ff3_2
        value_147 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_148 = fn_t2p_rt_dom_document_ts_attributeChange_4_283b9f62fc(state, value_144, value_145, value_146, value_147, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c = False
def fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l52_4223434bf1_1 = local_t2p_l52_4223434bf1_1._value if not local_t2p_l52_4223434bf1_1._state else local_t2p_l52_4223434bf1_1.get()
        local_t2p_l53_5fc9cb59f5_2 = local_t2p_l53_5fc9cb59f5_2._value if not local_t2p_l53_5fc9cb59f5_2._state else local_t2p_l53_5fc9cb59f5_2.get()
    global _linked_fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c = True
    try:
        value_4 = local_t2p_l51_495981ac44_0
        value_5 = local_t2p_l52_4223434bf1_1
        value_6 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_5, True)
        local_t2p_l54_0591951947_6 = value_6
        value_8 = _Vector([], 0)
        local_t2p_l55_88de113ff7_8 = _Cell(value_8)
        value_10 = local_t2p_l55_88de113ff7_8
        value_11 = value_10
        local_t2p_l56_3eec12e389_11 = value_11
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        local_t2p_l57_b6d032597d_13 = _Cell(value_13)
        local_t2p_l58_6c79e4146d_14 = 0.0
        while True:
            value_16 = local_t2p_l58_6c79e4146d_14
            value_17 = local_t2p_l54_0591951947_6
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[8].get() if value_18._addressed & (1 << 8) else value_18._fields[8])
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_16 < value_23
            value_25 = value_24
            if not value_25:
                break
            try:
                value_26 = local_t2p_l54_0591951947_6
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[8].get() if value_27._addressed & (1 << 8) else value_27._fields[8])
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = local_t2p_l58_6c79e4146d_14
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
                value_33 = value_29.cells[value_32]
                value_33 = value_33._value if not value_33._state else value_33.get()
                value_34 = fn_t2p_rt_dom_document_ts_qualified_3386____dfab49764b(state, value_33, True)
                value_35 = local_t2p_l53_5fc9cb59f5_2
                value_36 = value_34 == value_35
                if value_36:
                    value_37 = local_t2p_l54_0591951947_6
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[8].get() if value_38._addressed & (1 << 8) else value_38._fields[8])
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = local_t2p_l58_6c79e4146d_14
                    value_42 = value_41
                    if math.isnan(value_42):
                        value_42 = 0
                    elif math.isinf(value_42):
                        value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                    else:
                        value_42 = int(value_42)
                    value_43 = int(value_42) & ((1 << 64) - 1)
                    if value_43 < 0 or value_43 >= len(value_40.cells):
                        raise PortableFault(1, None)
                    value_44 = value_40.cells[value_43]
                    value_44 = value_44._value if not value_44._state else value_44.get()
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                    value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_46, True)
                    local_t2p_l57_b6d032597d_13._value = value_47
                    local_t2p_l57_b6d032597d_13._state = 0
                else:
                    value_48 = local_t2p_l56_3eec12e389_11
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = local_t2p_l54_0591951947_6
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50._value if not value_50._state else value_50.get()
                    value_52 = (value_51._fields[8].get() if value_51._addressed & (1 << 8) else value_51._fields[8])
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = local_t2p_l58_6c79e4146d_14
                    value_55 = value_54
                    if math.isnan(value_55):
                        value_55 = 0
                    elif math.isinf(value_55):
                        value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                    else:
                        value_55 = int(value_55)
                    value_56 = int(value_55) & ((1 << 64) - 1)
                    if value_56 < 0 or value_56 >= len(value_53.cells):
                        raise PortableFault(1, None)
                    value_57 = value_53.cells[value_56]
                    value_57 = value_57._value if not value_57._state else value_57.get()
                    value_58 = value_49.capacity
                    try:
                        value_49.cells.append(_Cell(value_57))
                        value_59 = len(value_49.cells)
                        value_49.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                        if value_49.capacity != value_58:
                            value_49.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_60 = local_t2p_l58_6c79e4146d_14
                value_61 = value_60 + 1.0
                local_t2p_l58_6c79e4146d_14 = value_61
            except _Continue:
                continue
            except _Break:
                break
        value_62 = local_t2p_l57_b6d032597d_13._value if not local_t2p_l57_b6d032597d_13._state else local_t2p_l57_b6d032597d_13.get()
        value_63 = value_62.tag
        value_64 = value_63 != 1
        if value_64:
            value_65 = None
            try:
                value_67 = local_t2p_l54_0591951947_6
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_66 = value_68
            except PortableFault as value_69:
                value_65 = value_69
                value_66 = None
            value_70 = local_t2p_l56_3eec12e389_11
            if value_65 is not None:
                raise value_65
            value_66._cell(8).value = value_70
            value_71 = None
            try:
                value_73 = local_t2p_l51_495981ac44_0
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73._value if not value_73._state else value_73.get()
                value_72 = value_74
            except PortableFault as value_75:
                value_71 = value_75
                value_72 = None
            value_76 = local_t2p_l51_495981ac44_0
            if value_76 is None:
                raise PortableFault(1, None)
            value_77 = value_76._value if not value_76._state else value_76.get()
            value_78 = (value_77._fields[4].get() if value_77._addressed & (1 << 4) else value_77._fields[4])
            value_79 = value_78 + 1.0
            if value_71 is not None:
                raise value_71
            value_72._cell(4).value = value_79
            value_80 = None
            try:
                value_82 = local_t2p_l54_0591951947_6
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82._value if not value_82._state else value_82.get()
                value_81 = value_83
            except PortableFault as value_84:
                value_80 = value_84
                value_81 = None
            value_85 = local_t2p_l51_495981ac44_0
            if value_85 is None:
                raise PortableFault(1, None)
            value_86 = value_85._value if not value_85._state else value_85.get()
            value_87 = (value_86._fields[4].get() if value_86._addressed & (1 << 4) else value_86._fields[4])
            if value_80 is not None:
                raise value_80
            value_81._cell(7).value = value_87
            value_88 = local_t2p_l51_495981ac44_0
            value_89 = local_t2p_l52_4223434bf1_1
            value_90 = local_t2p_l53_5fc9cb59f5_2
            value_91 = local_t2p_l57_b6d032597d_13._value if not local_t2p_l57_b6d032597d_13._state else local_t2p_l57_b6d032597d_13.get()
            value_92 = fn_t2p_rt_dom_document_ts_attributeChange_4_283b9f62fc(state, value_88, value_89, value_90, value_91, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_document_ts_jsDomToggleAttrib_a5931e08cc(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomToggleAttrib_a5931e08cc"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
        local_t2p_l60_9f8a8b22eb_1 = local_t2p_l60_9f8a8b22eb_1._value if not local_t2p_l60_9f8a8b22eb_1._state else local_t2p_l60_9f8a8b22eb_1.get()
        local_t2p_l61_2f58a2b6a6_2 = local_t2p_l61_2f58a2b6a6_2._value if not local_t2p_l61_2f58a2b6a6_2._state else local_t2p_l61_2f58a2b6a6_2.get()
        local_t2p_l62_b3013a9588_3 = local_t2p_l62_b3013a9588_3._value if not local_t2p_l62_b3013a9588_3._state else local_t2p_l62_b3013a9588_3.get()
    try:
        value_5 = local_t2p_l59_1390630493_0
        value_6 = local_t2p_l60_9f8a8b22eb_1
        value_7 = local_t2p_l61_2f58a2b6a6_2
        value_8 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_5, value_6, value_7, True)
        value_9 = value_8.tag
        value_10 = value_9 != 1
        local_t2p_l63_db453540ac_10 = value_10
        value_12 = local_t2p_l63_db453540ac_10
        value_13 = not (value_12)
        if value_13:
            value_14 = local_t2p_l62_b3013a9588_3
            value_15 = value_14 != 0.0
            if value_15:
                value_16 = local_t2p_l59_1390630493_0
                value_17 = local_t2p_l60_9f8a8b22eb_1
                value_18 = local_t2p_l61_2f58a2b6a6_2
                value_19 = fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_16, value_17, value_18, "", True)
                return True
            else:
                pass
            return False
        else:
            pass
        value_20 = local_t2p_l62_b3013a9588_3
        value_21 = value_20 == 1.0
        if value_21:
            return True
        else:
            pass
        value_22 = local_t2p_l59_1390630493_0
        value_23 = local_t2p_l60_9f8a8b22eb_1
        value_24 = local_t2p_l61_2f58a2b6a6_2
        value_25 = fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, value_22, value_23, value_24, True)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2"
    if not _by_value:
        local_t2p_l64_adcd6ff785_0 = local_t2p_l64_adcd6ff785_0._value if not local_t2p_l64_adcd6ff785_0._state else local_t2p_l64_adcd6ff785_0.get()
        local_t2p_l65_f9c133897b_1 = local_t2p_l65_f9c133897b_1._value if not local_t2p_l65_f9c133897b_1._state else local_t2p_l65_f9c133897b_1.get()
        local_t2p_l66_5e235f308e_2 = local_t2p_l66_5e235f308e_2._value if not local_t2p_l66_5e235f308e_2._state else local_t2p_l66_5e235f308e_2.get()
    try:
        value_4 = local_t2p_l64_adcd6ff785_0
        value_5 = local_t2p_l65_f9c133897b_1
        value_6 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_5, True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
        local_t2p_l67_c324e1f797_8 = value_8
        local_t2p_l68_7c1e8a52bd_9 = 0.0
        while True:
            value_11 = local_t2p_l68_7c1e8a52bd_9
            value_12 = local_t2p_l67_c324e1f797_8
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_11 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l64_adcd6ff785_0
                value_20 = local_t2p_l67_c324e1f797_8
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l68_7c1e8a52bd_9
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
                value_25 = value_21.cells[value_24]
                value_25 = value_25._value if not value_25._state else value_25.get()
                value_26 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_19, value_25, True)
                local_t2p_l69_b7c6e616fa_26 = value_26
                value_28 = local_t2p_l69_b7c6e616fa_26
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[3].get() if value_29._addressed & (1 << 3) else value_29._fields[3])
                value_31 = value_30 == "http://www.w3.org/1999/xhtml"
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l69_b7c6e616fa_26
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                    value_36 = local_t2p_l66_5e235f308e_2
                    value_37 = value_35 == value_36
                    value_32 = value_37
                if value_32:
                    value_38 = local_t2p_l69_b7c6e616fa_26
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                    return value_40
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_41 = local_t2p_l68_7c1e8a52bd_9
                value_42 = value_41 + 1.0
                local_t2p_l68_7c1e8a52bd_9 = value_42
            except _Continue:
                continue
            except _Break:
                break
        value_43 = -(1.0)
        return value_43
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_document_ts_jsDomGetElementBy_89fb2b88e6(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomGetElementBy_89fb2b88e6"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
        local_t2p_l71_410ee583b3_1 = local_t2p_l71_410ee583b3_1._value if not local_t2p_l71_410ee583b3_1._state else local_t2p_l71_410ee583b3_1.get()
    try:
        value_3 = local_t2p_l71_410ee583b3_1
        value_4 = value_3 == ""
        if value_4:
            value_5 = -(1.0)
            return value_5
        else:
            pass
        value_6 = _Cell(0.0)
        value_7 = _Vector([value_6], 1)
        local_t2p_l72_8a8b358134_7 = _Cell(value_7)
        value_9 = local_t2p_l72_8a8b358134_7
        value_10 = value_9
        local_t2p_l73_0c46b7f83c_10 = value_10
        while True:
            value_12 = local_t2p_l73_0c46b7f83c_10
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_16 > 0.0
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l73_0c46b7f83c_10
                value_20 = fn_t2p_rt_dom_document_ts_take_7212____261582d4a0(state, value_19, True)
                local_t2p_l74_dfd2936577_20 = value_20
                value_22 = local_t2p_l70_df915044d4_0
                value_23 = local_t2p_l74_dfd2936577_20
                value_24 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_22, value_23, True)
                local_t2p_l75_8904cfc5f1_24 = value_24
                local_t2p_l76_7abea40ec6_25 = 0.0
                while True:
                    value_27 = local_t2p_l76_7abea40ec6_25
                    value_28 = local_t2p_l75_8904cfc5f1_24
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = (value_29._fields[8].get() if value_29._addressed & (1 << 8) else value_29._fields[8])
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = len(value_31.cells)
                    value_33 = int(value_32) & ((1 << 64) - 1)
                    value_34 = float(value_33)
                    value_35 = value_27 < value_34
                    value_36 = value_35
                    if not value_36:
                        break
                    try:
                        value_37 = local_t2p_l75_8904cfc5f1_24
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37._value if not value_37._state else value_37.get()
                        value_39 = (value_38._fields[8].get() if value_38._addressed & (1 << 8) else value_38._fields[8])
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39._value if not value_39._state else value_39.get()
                        value_41 = local_t2p_l76_7abea40ec6_25
                        value_42 = value_41
                        if math.isnan(value_42):
                            value_42 = 0
                        elif math.isinf(value_42):
                            value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                        else:
                            value_42 = int(value_42)
                        value_43 = int(value_42) & ((1 << 64) - 1)
                        if value_43 < 0 or value_43 >= len(value_40.cells):
                            raise PortableFault(1, None)
                        value_44 = value_40.cells[value_43]
                        value_44 = value_44._value if not value_44._state else value_44.get()
                        local_t2p_l77_93acd82ba8_44 = value_44
                        value_46 = local_t2p_l77_93acd82ba8_44
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46._value if not value_46._state else value_46.get()
                        value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                        value_49 = value_48 == ""
                        value_50 = value_49
                        if value_49:
                            value_51 = local_t2p_l77_93acd82ba8_44
                            if value_51 is None:
                                raise PortableFault(1, None)
                            value_52 = value_51._value if not value_51._state else value_51.get()
                            value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                            value_54 = value_53 == "id"
                            value_50 = value_54
                        value_55 = value_50
                        if value_50:
                            value_56 = local_t2p_l77_93acd82ba8_44
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56._value if not value_56._state else value_56.get()
                            value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                            value_59 = local_t2p_l71_410ee583b3_1
                            value_60 = value_58 == value_59
                            value_55 = value_60
                        if value_55:
                            value_61 = local_t2p_l74_dfd2936577_20
                            return value_61
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_62 = local_t2p_l76_7abea40ec6_25
                        value_63 = value_62 + 1.0
                        local_t2p_l76_7abea40ec6_25 = value_63
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_64 = local_t2p_l75_8904cfc5f1_24
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = (value_65._fields[6].get() if value_65._addressed & (1 << 6) else value_65._fields[6])
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = len(value_67.cells)
                value_69 = int(value_68) & ((1 << 64) - 1)
                value_70 = float(value_69)
                value_71 = value_70 - 1.0
                local_t2p_l78_74f2c69a00_71 = value_71
                while True:
                    value_73 = local_t2p_l78_74f2c69a00_71
                    value_74 = value_73 >= 0.0
                    value_75 = value_74
                    if not value_75:
                        break
                    try:
                        value_76 = local_t2p_l73_0c46b7f83c_10
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76._value if not value_76._state else value_76.get()
                        value_78 = local_t2p_l75_8904cfc5f1_24
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78._value if not value_78._state else value_78.get()
                        value_80 = (value_79._fields[6].get() if value_79._addressed & (1 << 6) else value_79._fields[6])
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80._value if not value_80._state else value_80.get()
                        value_82 = local_t2p_l78_74f2c69a00_71
                        value_83 = value_82
                        if math.isnan(value_83):
                            value_83 = 0
                        elif math.isinf(value_83):
                            value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                        else:
                            value_83 = int(value_83)
                        value_84 = int(value_83) & ((1 << 64) - 1)
                        if value_84 < 0 or value_84 >= len(value_81.cells):
                            raise PortableFault(1, None)
                        value_85 = value_81.cells[value_84]
                        value_85 = value_85._value if not value_85._state else value_85.get()
                        value_86 = value_77.capacity
                        try:
                            value_77.cells.append(_Cell(value_85))
                            value_87 = len(value_77.cells)
                            value_77.capacity = value_86 if value_87 <= value_86 else max(value_87, max(1, value_86 * 2))
                            if value_77.capacity != value_86:
                                value_77.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_88 = local_t2p_l78_74f2c69a00_71
                        value_89 = value_88 - 1.0
                        local_t2p_l78_74f2c69a00_71 = value_89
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
        value_90 = -(1.0)
        return value_90
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_document_ts_take_7212____261582d4a0(state, local_t2p_l79_e582939d8a_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_take_7212____261582d4a0"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
    try:
        value_2 = local_t2p_l79_e582939d8a_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = local_t2p_l79_e582939d8a_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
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
        value_12 = value_3.cells[value_11]
        value_12 = value_12._value if not value_12._state else value_12.get()
        local_t2p_l80_57d75c6e32_12 = value_12
        value_14 = local_t2p_l79_e582939d8a_0
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = len(value_15.cells)
        value_17 = int(value_16) & ((1 << 64) - 1)
        value_18 = value_17 > 0
        if value_18:
            value_19 = local_t2p_l79_e582939d8a_0
            value_20 = local_t2p_l79_e582939d8a_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = value_23 - 1
            value_25 = int(value_24) & ((1 << 64) - 1)
            if value_19 is None:
                raise PortableFault(1, None)
            value_26 = value_19._value if not value_19._state else value_19.get()
            if value_25 < 0 or value_25 > len(value_26.cells):
                raise PortableFault(1, None)
            for value_27 in value_26.cells[value_25:]:
                value_27.clear()
            del value_26.cells[value_25:]
        else:
            pass
        value_28 = local_t2p_l80_57d75c6e32_12
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962 = False
def fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1, _by_value=False):
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962"
    if not _by_value:
        local_t2p_l81_ac80d6242e_0 = local_t2p_l81_ac80d6242e_0._value if not local_t2p_l81_ac80d6242e_0._state else local_t2p_l81_ac80d6242e_0.get()
        local_t2p_l82_620cd159b2_1 = local_t2p_l82_620cd159b2_1._value if not local_t2p_l82_620cd159b2_1._state else local_t2p_l82_620cd159b2_1.get()
    global _linked_fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962 = True
    try:
        value_3 = local_t2p_l81_ac80d6242e_0
        value_4 = local_t2p_l82_620cd159b2_1
        value_5 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_3, value_4, True)
        local_t2p_l83_8862fa430a_5 = value_5
        value_7 = local_t2p_l83_8862fa430a_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = value_9 == "#document"
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l83_8862fa430a_5
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
            value_15 = value_14 == "#documentType"
            value_11 = value_15
        if value_11:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            return value_16
        else:
            pass
        value_17 = local_t2p_l83_8862fa430a_5
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
        value_20 = value_19 == "#text"
        value_21 = value_20
        if not value_20:
            value_22 = local_t2p_l83_8862fa430a_5
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
            value_25 = value_24 == "#comment"
            value_21 = value_25
        if value_21:
            value_26 = local_t2p_l83_8862fa430a_5
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
            value_29 = value_28
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
            return value_30
        else:
            pass
        local_t2p_l84_b80febd6a6_30 = ""
        value_32 = _Vector([], 0)
        local_t2p_l85_d19e62c43f_32 = _Cell(value_32)
        value_34 = local_t2p_l85_d19e62c43f_32
        value_35 = value_34
        local_t2p_l86_e42fdd540d_35 = value_35
        value_37 = local_t2p_l83_8862fa430a_5
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[6].get() if value_38._addressed & (1 << 6) else value_38._fields[6])
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = len(value_40.cells)
        value_42 = int(value_41) & ((1 << 64) - 1)
        value_43 = float(value_42)
        value_44 = value_43 - 1.0
        local_t2p_l87_b8501ed3b0_44 = value_44
        while True:
            value_46 = local_t2p_l87_b8501ed3b0_44
            value_47 = value_46 >= 0.0
            value_48 = value_47
            if not value_48:
                break
            try:
                value_49 = local_t2p_l86_e42fdd540d_35
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = local_t2p_l83_8862fa430a_5
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = (value_52._fields[6].get() if value_52._addressed & (1 << 6) else value_52._fields[6])
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_55 = local_t2p_l87_b8501ed3b0_44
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
                value_58 = value_54.cells[value_57]
                value_58 = value_58._value if not value_58._state else value_58.get()
                value_59 = value_50.capacity
                try:
                    value_50.cells.append(_Cell(value_58))
                    value_60 = len(value_50.cells)
                    value_50.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                    if value_50.capacity != value_59:
                        value_50.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_61 = local_t2p_l87_b8501ed3b0_44
                value_62 = value_61 - 1.0
                local_t2p_l87_b8501ed3b0_44 = value_62
            except _Continue:
                continue
            except _Break:
                break
        while True:
            value_63 = local_t2p_l86_e42fdd540d_35
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = len(value_64.cells)
            value_66 = int(value_65) & ((1 << 64) - 1)
            value_67 = float(value_66)
            value_68 = value_67 > 0.0
            value_69 = value_68
            if not value_69:
                break
            try:
                value_70 = local_t2p_l81_ac80d6242e_0
                value_71 = local_t2p_l86_e42fdd540d_35
                value_72 = fn_t2p_rt_dom_document_ts_take_7212____261582d4a0(state, value_71, True)
                value_73 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_70, value_72, True)
                local_t2p_l88_53a4f681e3_73 = value_73
                value_75 = local_t2p_l88_53a4f681e3_73
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = (value_76._fields[1].get() if value_76._addressed & (1 << 1) else value_76._fields[1])
                value_78 = value_77 == "#text"
                if value_78:
                    value_79 = local_t2p_l84_b80febd6a6_30
                    value_80 = local_t2p_l88_53a4f681e3_73
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80._value if not value_80._state else value_80.get()
                    value_82 = (value_81._fields[4].get() if value_81._addressed & (1 << 4) else value_81._fields[4])
                    value_83 = value_79 + value_82
                    local_t2p_l84_b80febd6a6_30 = value_83
                else:
                    pass
                value_84 = local_t2p_l88_53a4f681e3_73
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84._value if not value_84._state else value_84.get()
                value_86 = (value_85._fields[6].get() if value_85._addressed & (1 << 6) else value_85._fields[6])
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_88 = len(value_87.cells)
                value_89 = int(value_88) & ((1 << 64) - 1)
                value_90 = float(value_89)
                value_91 = value_90 - 1.0
                local_t2p_l89_8ab40717a2_91 = value_91
                while True:
                    value_93 = local_t2p_l89_8ab40717a2_91
                    value_94 = value_93 >= 0.0
                    value_95 = value_94
                    if not value_95:
                        break
                    try:
                        value_96 = local_t2p_l86_e42fdd540d_35
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96._value if not value_96._state else value_96.get()
                        value_98 = local_t2p_l88_53a4f681e3_73
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98._value if not value_98._state else value_98.get()
                        value_100 = (value_99._fields[6].get() if value_99._addressed & (1 << 6) else value_99._fields[6])
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100._value if not value_100._state else value_100.get()
                        value_102 = local_t2p_l89_8ab40717a2_91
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
                        value_105 = value_101.cells[value_104]
                        value_105 = value_105._value if not value_105._state else value_105.get()
                        value_106 = value_97.capacity
                        try:
                            value_97.cells.append(_Cell(value_105))
                            value_107 = len(value_97.cells)
                            value_97.capacity = value_106 if value_107 <= value_106 else max(value_107, max(1, value_106 * 2))
                            if value_97.capacity != value_106:
                                value_97.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_108 = local_t2p_l89_8ab40717a2_91
                        value_109 = value_108 - 1.0
                        local_t2p_l89_8ab40717a2_91 = value_109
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
        value_110 = local_t2p_l84_b80febd6a6_30
        value_111 = value_110
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
        return value_112
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_document_ts_jsDomControlState_770dbd94bb(state, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, local_t2p_l92_887e886a3b_2, local_t2p_l93_bae8f70828_3, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomControlState_770dbd94bb"
    if not _by_value:
        local_t2p_l90_7eadb0def4_0 = local_t2p_l90_7eadb0def4_0._value if not local_t2p_l90_7eadb0def4_0._state else local_t2p_l90_7eadb0def4_0.get()
        local_t2p_l91_73f9084c56_1 = local_t2p_l91_73f9084c56_1._value if not local_t2p_l91_73f9084c56_1._state else local_t2p_l91_73f9084c56_1.get()
        local_t2p_l92_887e886a3b_2 = local_t2p_l92_887e886a3b_2._value if not local_t2p_l92_887e886a3b_2._state else local_t2p_l92_887e886a3b_2.get()
        local_t2p_l93_bae8f70828_3 = local_t2p_l93_bae8f70828_3._value if not local_t2p_l93_bae8f70828_3._state else local_t2p_l93_bae8f70828_3.get()
    try:
        local_t2p_l94_457d2acd90_4 = "http://www.w3.org/1999/xhtml"
        value_6 = local_t2p_l92_887e886a3b_2
        value_7 = local_t2p_l90_7eadb0def4_0
        value_8 = local_t2p_l91_73f9084c56_1
        if value_6 is None:
            raise PortableFault(1, None)
        value_9 = value_6.invoke(value_7, value_8)
        local_t2p_l95_83189293b8_9 = value_9
        value_11 = local_t2p_l95_83189293b8_9
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
        local_t2p_l96_15cb31a92e_13 = value_13
        value_15 = local_t2p_l95_83189293b8_9
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
        value_18 = local_t2p_l94_457d2acd90_4
        value_19 = value_17 != value_18
        value_20 = value_19
        if not value_19:
            value_21 = local_t2p_l96_15cb31a92e_13
            value_22 = value_21 != "button"
            value_23 = value_22
            if value_22:
                value_24 = local_t2p_l96_15cb31a92e_13
                value_25 = value_24 != "input"
                value_23 = value_25
            value_26 = value_23
            if value_23:
                value_27 = local_t2p_l96_15cb31a92e_13
                value_28 = value_27 != "select"
                value_26 = value_28
            value_29 = value_26
            if value_26:
                value_30 = local_t2p_l96_15cb31a92e_13
                value_31 = value_30 != "textarea"
                value_29 = value_31
            value_32 = value_29
            if value_29:
                value_33 = local_t2p_l96_15cb31a92e_13
                value_34 = value_33 != "option"
                value_32 = value_34
            value_35 = value_32
            if value_32:
                value_36 = local_t2p_l96_15cb31a92e_13
                value_37 = value_36 != "optgroup"
                value_35 = value_37
            value_38 = value_35
            if value_35:
                value_39 = local_t2p_l96_15cb31a92e_13
                value_40 = value_39 != "fieldset"
                value_38 = value_40
            value_20 = value_38
        if value_20:
            value_41 = -(1.0)
            return value_41
        else:
            pass
        value_42 = local_t2p_l93_bae8f70828_3
        value_43 = local_t2p_l90_7eadb0def4_0
        value_44 = local_t2p_l91_73f9084c56_1
        if value_42 is None:
            raise PortableFault(1, None)
        value_45 = value_42.invoke(value_43, value_44, "disabled")
        value_46 = value_45.tag
        value_47 = value_46 == 4
        if value_47:
            return 1.0
        else:
            pass
        value_48 = local_t2p_l91_73f9084c56_1
        local_t2p_l97_710aa6b62f_48 = value_48
        value_50 = local_t2p_l95_83189293b8_9
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = (value_51._fields[5].get() if value_51._addressed & (1 << 5) else value_51._fields[5])
        local_t2p_l98_fb80d8a83a_52 = value_52
        while True:
            value_54 = local_t2p_l98_fb80d8a83a_52
            value_55 = value_54 > 0.0
            value_56 = value_55
            if not value_56:
                break
            try:
                value_57 = local_t2p_l92_887e886a3b_2
                value_58 = local_t2p_l90_7eadb0def4_0
                value_59 = local_t2p_l98_fb80d8a83a_52
                if value_57 is None:
                    raise PortableFault(1, None)
                value_60 = value_57.invoke(value_58, value_59)
                local_t2p_l99_92f082e013_60 = value_60
                value_62 = local_t2p_l99_92f082e013_60
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                value_65 = local_t2p_l94_457d2acd90_4
                value_66 = value_64 == value_65
                if value_66:
                    value_67 = local_t2p_l96_15cb31a92e_13
                    value_68 = value_67 == "option"
                    value_69 = value_68
                    if not value_68:
                        value_70 = local_t2p_l96_15cb31a92e_13
                        value_71 = value_70 == "optgroup"
                        value_69 = value_71
                    value_72 = value_69
                    if value_69:
                        value_73 = local_t2p_l99_92f082e013_60
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73._value if not value_73._state else value_73.get()
                        value_75 = (value_74._fields[2].get() if value_74._addressed & (1 << 2) else value_74._fields[2])
                        value_76 = value_75 == "select"
                        value_77 = value_76
                        if not value_76:
                            value_78 = local_t2p_l96_15cb31a92e_13
                            value_79 = value_78 == "option"
                            value_80 = value_79
                            if value_79:
                                value_81 = local_t2p_l99_92f082e013_60
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81._value if not value_81._state else value_81.get()
                                value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
                                value_84 = value_83 == "optgroup"
                                value_80 = value_84
                            value_77 = value_80
                        value_72 = value_77
                    value_85 = value_72
                    if value_72:
                        value_86 = local_t2p_l93_bae8f70828_3
                        value_87 = local_t2p_l90_7eadb0def4_0
                        value_88 = local_t2p_l98_fb80d8a83a_52
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_89 = value_86.invoke(value_87, value_88, "disabled")
                        value_90 = value_89.tag
                        value_91 = value_90 == 4
                        value_85 = value_91
                    if value_85:
                        return 1.0
                    else:
                        pass
                    value_92 = local_t2p_l99_92f082e013_60
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92._value if not value_92._state else value_92.get()
                    value_94 = (value_93._fields[2].get() if value_93._addressed & (1 << 2) else value_93._fields[2])
                    value_95 = value_94 == "fieldset"
                    value_96 = value_95
                    if value_95:
                        value_97 = local_t2p_l93_bae8f70828_3
                        value_98 = local_t2p_l90_7eadb0def4_0
                        value_99 = local_t2p_l98_fb80d8a83a_52
                        if value_97 is None:
                            raise PortableFault(1, None)
                        value_100 = value_97.invoke(value_98, value_99, "disabled")
                        value_101 = value_100.tag
                        value_102 = value_101 == 4
                        value_96 = value_102
                    if value_96:
                        local_t2p_l100_b145b592de_102 = False
                        local_t2p_l101_11840e347f_103 = 0.0
                        while True:
                            value_105 = local_t2p_l101_11840e347f_103
                            value_106 = local_t2p_l99_92f082e013_60
                            if value_106 is None:
                                raise PortableFault(1, None)
                            value_107 = value_106._value if not value_106._state else value_106.get()
                            value_108 = (value_107._fields[6].get() if value_107._addressed & (1 << 6) else value_107._fields[6])
                            if value_108 is None:
                                raise PortableFault(1, None)
                            value_109 = value_108._value if not value_108._state else value_108.get()
                            value_110 = len(value_109.cells)
                            value_111 = int(value_110) & ((1 << 64) - 1)
                            value_112 = float(value_111)
                            value_113 = value_105 < value_112
                            value_114 = value_113
                            if not value_114:
                                break
                            try:
                                value_115 = local_t2p_l92_887e886a3b_2
                                value_116 = local_t2p_l90_7eadb0def4_0
                                value_117 = local_t2p_l99_92f082e013_60
                                if value_117 is None:
                                    raise PortableFault(1, None)
                                value_118 = value_117._value if not value_117._state else value_117.get()
                                value_119 = (value_118._fields[6].get() if value_118._addressed & (1 << 6) else value_118._fields[6])
                                if value_119 is None:
                                    raise PortableFault(1, None)
                                value_120 = value_119._value if not value_119._state else value_119.get()
                                value_121 = local_t2p_l101_11840e347f_103
                                value_122 = value_121
                                if math.isnan(value_122):
                                    value_122 = 0
                                elif math.isinf(value_122):
                                    value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                                else:
                                    value_122 = int(value_122)
                                value_123 = int(value_122) & ((1 << 64) - 1)
                                if value_123 < 0 or value_123 >= len(value_120.cells):
                                    raise PortableFault(1, None)
                                value_124 = value_120.cells[value_123]
                                value_124 = value_124._value if not value_124._state else value_124.get()
                                if value_115 is None:
                                    raise PortableFault(1, None)
                                value_125 = value_115.invoke(value_116, value_124)
                                local_t2p_l102_cfdbf1cea5_125 = value_125
                                value_127 = local_t2p_l102_cfdbf1cea5_125
                                if value_127 is None:
                                    raise PortableFault(1, None)
                                value_128 = value_127._value if not value_127._state else value_127.get()
                                value_129 = (value_128._fields[3].get() if value_128._addressed & (1 << 3) else value_128._fields[3])
                                value_130 = local_t2p_l94_457d2acd90_4
                                value_131 = value_129 == value_130
                                value_132 = value_131
                                if value_131:
                                    value_133 = local_t2p_l102_cfdbf1cea5_125
                                    if value_133 is None:
                                        raise PortableFault(1, None)
                                    value_134 = value_133._value if not value_133._state else value_133.get()
                                    value_135 = (value_134._fields[2].get() if value_134._addressed & (1 << 2) else value_134._fields[2])
                                    value_136 = value_135 == "legend"
                                    value_132 = value_136
                                if value_132:
                                    def value_137():
                                        nonlocal local_t2p_l100_b145b592de_102, local_t2p_l101_11840e347f_103, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, local_t2p_l92_887e886a3b_2, local_t2p_l93_bae8f70828_3, local_t2p_l94_457d2acd90_4, local_t2p_l96_15cb31a92e_13, local_t2p_l97_710aa6b62f_48, local_t2p_l98_fb80d8a83a_52
                                        value_138 = local_t2p_l102_cfdbf1cea5_125
                                        if value_138 is None:
                                            raise PortableFault(1, None)
                                        value_139 = value_138._value if not value_138._state else value_138.get()
                                        value_140 = (value_139._fields[0].get() if value_139._addressed & (1 << 0) else value_139._fields[0])
                                        value_141 = local_t2p_l97_710aa6b62f_48
                                        value_142 = value_140 == value_141
                                        local_t2p_l100_b145b592de_102 = value_142
                                        raise _Break()
                                    value_137()
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_143 = local_t2p_l101_11840e347f_103
                                value_144 = value_143 + 1.0
                                local_t2p_l101_11840e347f_103 = value_144
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_145 = local_t2p_l100_b145b592de_102
                        value_146 = not (value_145)
                        if value_146:
                            return 1.0
                        else:
                            pass
                    else:
                        pass
                else:
                    pass
                value_147 = local_t2p_l98_fb80d8a83a_52
                local_t2p_l97_710aa6b62f_48 = value_147
                value_148 = local_t2p_l99_92f082e013_60
                if value_148 is None:
                    raise PortableFault(1, None)
                value_149 = value_148._value if not value_148._state else value_148.get()
                value_150 = (value_149._fields[5].get() if value_149._addressed & (1 << 5) else value_149._fields[5])
                local_t2p_l98_fb80d8a83a_52 = value_150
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
        return 0.0
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_document_ts_jsDomControlState_121dcbaa98(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomControlState_121dcbaa98"
    if not _by_value:
        local_t2p_l103_c6600a5705_0 = local_t2p_l103_c6600a5705_0._value if not local_t2p_l103_c6600a5705_0._state else local_t2p_l103_c6600a5705_0.get()
        local_t2p_l104_7e36effbcb_1 = local_t2p_l104_7e36effbcb_1._value if not local_t2p_l104_7e36effbcb_1._state else local_t2p_l104_7e36effbcb_1.get()
    try:
        value_3 = local_t2p_l103_c6600a5705_0
        value_4 = local_t2p_l104_7e36effbcb_1
        def value_5():
            def invoke(argument0, argument1):
                return fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3, invoke, clone, state._function_code(fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3), (state, ))
        value_6 = value_5()
        def value_7():
            def invoke(argument0, argument1, argument2):
                return fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
            def clone():
                return value_7()
            return _Function(fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8, invoke, clone, state._function_code(fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8), (state, ))
        value_8 = value_7()
        value_9 = fn_t2p_rt_dom_document_ts_jsDomControlState_770dbd94bb(state, value_3, value_4, value_6, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__4c70461ac7 = False
def fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__4c70461ac7(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__4c70461ac7"
    if not _by_value:
        local_t2p_l105_94afa48e74_0 = local_t2p_l105_94afa48e74_0._value if not local_t2p_l105_94afa48e74_0._state else local_t2p_l105_94afa48e74_0.get()
        local_t2p_l106_ce297db04e_1 = local_t2p_l106_ce297db04e_1._value if not local_t2p_l106_ce297db04e_1._state else local_t2p_l106_ce297db04e_1.get()
    global _linked_fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__4c70461ac7, unit_eb89fb697373
    if not _linked_fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__4c70461ac7:
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__4c70461ac7 = True
    try:
        value_3 = local_t2p_l105_94afa48e74_0
        value_4 = local_t2p_l106_ce297db04e_1
        value_5 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_3, value_4, True)
        local_t2p_l107_4e12ac27c8_5 = value_5
        local_t2p_l108_d9cd7b3475_6 = "http://www.w3.org/1999/xhtml"
        value_8 = local_t2p_l107_4e12ac27c8_5
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
        value_11 = value_10 != "button"
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l107_4e12ac27c8_5
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
            value_16 = local_t2p_l108_d9cd7b3475_6
            value_17 = value_15 != value_16
            value_12 = value_17
        value_18 = value_12
        if not value_12:
            value_19 = local_t2p_l105_94afa48e74_0
            value_20 = local_t2p_l106_ce297db04e_1
            value_21 = fn_t2p_rt_dom_document_ts_jsDomControlState_121dcbaa98(state, value_19, value_20, True)
            value_22 = value_21 == 1.0
            value_18 = value_22
        if value_18:
            value_23 = -(1.0)
            return value_23
        else:
            pass
        value_24 = local_t2p_l105_94afa48e74_0
        value_25 = local_t2p_l106_ce297db04e_1
        value_26 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_24, value_25, "type", True)
        local_t2p_l109_9cb708f1bd_26 = value_26
        value_28 = local_t2p_l109_9cb708f1bd_26
        value_29 = value_28.tag
        value_30 = value_29 == 4
        if value_30:
            value_31 = local_t2p_l109_9cb708f1bd_26
            if value_31.tag != 4:
                raise PortableFault(1, None)
            value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
            value_33 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_32, True)
            local_t2p_l110_ea352cdc7a_33 = value_33
            value_35 = local_t2p_l110_ea352cdc7a_33
            value_36 = value_35 == "button"
            value_37 = value_36
            if not value_36:
                value_38 = local_t2p_l110_ea352cdc7a_33
                value_39 = value_38 == "reset"
                value_37 = value_39
            if value_37:
                value_40 = -(1.0)
                return value_40
            else:
                pass
            value_41 = local_t2p_l110_ea352cdc7a_33
            value_42 = value_41 != "submit"
            value_43 = value_42
            if value_42:
                value_44 = local_t2p_l105_94afa48e74_0
                value_45 = local_t2p_l106_ce297db04e_1
                value_46 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_44, value_45, "command", True)
                value_47 = value_46.tag
                value_48 = value_47 != 1
                value_49 = value_48
                if not value_48:
                    value_50 = local_t2p_l105_94afa48e74_0
                    value_51 = local_t2p_l106_ce297db04e_1
                    value_52 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_50, value_51, "commandfor", True)
                    value_53 = value_52.tag
                    value_54 = value_53 != 1
                    value_49 = value_54
                value_43 = value_49
            if value_43:
                value_55 = -(1.0)
                return value_55
            else:
                pass
        else:
            value_56 = local_t2p_l105_94afa48e74_0
            value_57 = local_t2p_l106_ce297db04e_1
            value_58 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_56, value_57, "command", True)
            value_59 = value_58.tag
            value_60 = value_59 != 1
            value_61 = value_60
            if not value_60:
                value_62 = local_t2p_l105_94afa48e74_0
                value_63 = local_t2p_l106_ce297db04e_1
                value_64 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_62, value_63, "commandfor", True)
                value_65 = value_64.tag
                value_66 = value_65 != 1
                value_61 = value_66
            if value_61:
                value_67 = -(1.0)
                return value_67
            else:
                pass
        value_68 = -(1.0)
        local_t2p_l111_90fcc95819_68 = value_68
        value_70 = local_t2p_l107_4e12ac27c8_5
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70._value if not value_70._state else value_70.get()
        value_72 = (value_71._fields[5].get() if value_71._addressed & (1 << 5) else value_71._fields[5])
        local_t2p_l112_d2555c70f0_72 = value_72
        while True:
            value_74 = local_t2p_l112_d2555c70f0_72
            value_75 = value_74 >= 0.0
            value_76 = value_75
            if not value_76:
                break
            try:
                value_77 = local_t2p_l105_94afa48e74_0
                value_78 = local_t2p_l112_d2555c70f0_72
                value_79 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_77, value_78, True)
                local_t2p_l113_2af19f2002_79 = value_79
                value_81 = local_t2p_l113_2af19f2002_79
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81._value if not value_81._state else value_81.get()
                value_83 = (value_82._fields[3].get() if value_82._addressed & (1 << 3) else value_82._fields[3])
                value_84 = local_t2p_l108_d9cd7b3475_6
                value_85 = value_83 == value_84
                value_86 = value_85
                if value_85:
                    value_87 = local_t2p_l113_2af19f2002_79
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87._value if not value_87._state else value_87.get()
                    value_89 = (value_88._fields[2].get() if value_88._addressed & (1 << 2) else value_88._fields[2])
                    value_90 = value_89 == "form"
                    value_86 = value_90
                value_91 = value_86
                if value_86:
                    value_92 = local_t2p_l111_90fcc95819_68
                    value_93 = value_92 < 0.0
                    value_91 = value_93
                if value_91:
                    value_94 = local_t2p_l112_d2555c70f0_72
                    local_t2p_l111_90fcc95819_68 = value_94
                else:
                    pass
                value_95 = local_t2p_l112_d2555c70f0_72
                value_96 = value_95 == 0.0
                if value_96:
                    raise _Break()
                else:
                    pass
                value_97 = local_t2p_l113_2af19f2002_79
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97._value if not value_97._state else value_97.get()
                value_99 = (value_98._fields[5].get() if value_98._addressed & (1 << 5) else value_98._fields[5])
                local_t2p_l112_d2555c70f0_72 = value_99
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
        value_100 = local_t2p_l112_d2555c70f0_72
        value_101 = value_100 != 0.0
        if value_101:
            value_102 = -(1.0)
            return value_102
        else:
            pass
        value_103 = local_t2p_l105_94afa48e74_0
        value_104 = local_t2p_l106_ce297db04e_1
        value_105 = fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_103, value_104, "form", True)
        local_t2p_l114_c1b047f1d0_105 = value_105
        value_107 = local_t2p_l114_c1b047f1d0_105
        value_108 = value_107.tag
        value_109 = value_108 != 4
        if value_109:
            value_110 = local_t2p_l111_90fcc95819_68
            return value_110
        else:
            pass
        value_111 = local_t2p_l105_94afa48e74_0
        value_112 = local_t2p_l114_c1b047f1d0_105
        if value_112.tag != 4:
            raise PortableFault(1, None)
        value_113 = (value_112._payload[0] if type(value_112._payload) is tuple else value_112._payload[0].get())
        value_114 = fn_t2p_rt_dom_document_ts_jsDomGetElementBy_89fb2b88e6(state, value_111, value_113, True)
        local_t2p_l115_7d3eede67d_114 = value_114
        value_116 = local_t2p_l115_7d3eede67d_114
        value_117 = value_116 < 0.0
        if value_117:
            value_118 = -(1.0)
            return value_118
        else:
            pass
        value_119 = local_t2p_l105_94afa48e74_0
        value_120 = local_t2p_l115_7d3eede67d_114
        value_121 = fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_119, value_120, True)
        local_t2p_l116_1b5eaeac14_121 = value_121
        value_123 = local_t2p_l116_1b5eaeac14_121
        if value_123 is None:
            raise PortableFault(1, None)
        value_124 = value_123._value if not value_123._state else value_123.get()
        value_125 = (value_124._fields[2].get() if value_124._addressed & (1 << 2) else value_124._fields[2])
        value_126 = value_125 == "form"
        value_127 = value_126
        if value_126:
            value_128 = local_t2p_l116_1b5eaeac14_121
            if value_128 is None:
                raise PortableFault(1, None)
            value_129 = value_128._value if not value_128._state else value_128.get()
            value_130 = (value_129._fields[3].get() if value_129._addressed & (1 << 3) else value_129._fields[3])
            value_131 = local_t2p_l108_d9cd7b3475_6
            value_132 = value_130 == value_131
            value_127 = value_132
        if value_127:
            value_134 = local_t2p_l115_7d3eede67d_114
            value_133 = value_134
        else:
            value_135 = -(1.0)
            value_133 = value_135
        return value_133
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_document_ts_t2p_static_fn_294_ccef8b0313(state, local_t2p_l117_eddef7ff3e_0) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_t2p_static_fn_294_ccef8b0313"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_document_ts_t2p_static_fn_307_9d65c576ee(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_t2p_static_fn_307_9d65c576ee"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_document_ts_t2p_static_fn_312_65fd8d24e7(state, local_t2p_l120_83e9545801_0) -> None:
    "Generated function: fn_t2p_rt_dom_document_ts_t2p_static_fn_312_65fd8d24e7"
    try:
        return None
    except _Return as returned:
        return returned.value
