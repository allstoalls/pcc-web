# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74 = False
def fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, local_t2p_l3_4724bf89c3_3, local_t2p_l4_683efe3e44_4, local_t2p_l5_b0cb50bf84_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
        local_t2p_l3_4724bf89c3_3 = local_t2p_l3_4724bf89c3_3._value if not local_t2p_l3_4724bf89c3_3._state else local_t2p_l3_4724bf89c3_3.get()
        local_t2p_l4_683efe3e44_4 = local_t2p_l4_683efe3e44_4._value if not local_t2p_l4_683efe3e44_4._state else local_t2p_l4_683efe3e44_4.get()
        local_t2p_l5_b0cb50bf84_5 = local_t2p_l5_b0cb50bf84_5._value if not local_t2p_l5_b0cb50bf84_5._state else local_t2p_l5_b0cb50bf84_5.get()
    global _linked_fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74 = True
    try:
        value_7 = local_t2p_l2_2f5406a576_2
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = value_11 != 0.0
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l3_4724bf89c3_3
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_18 != 0.0
            value_13 = value_19
        if value_13:
            value_20 = local_t2p_l0_f2d30b3280_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
            value_23 = local_t2p_l1_135d58562b_1
            value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            value_25 = local_t2p_l2_2f5406a576_2
            value_26 = local_t2p_l3_4724bf89c3_3
            value_27 = local_t2p_l4_683efe3e44_4
            value_28 = local_t2p_l5_b0cb50bf84_5
            value_29 = unit_bc6bfd611a40.Type_t2p_rt_dom_document_ts_JsDomChange_720___d3833fa0cd(value_23, "childList", "", value_24, value_25, value_26, value_27, value_28)
            local_t2p_l6_67104717c4_29 = _Cell(value_29)
            value_31 = local_t2p_l6_67104717c4_29
            value_32 = value_31
            if value_22 is None:
                raise PortableFault(1, None)
            value_33 = value_22.invoke(value_32)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef = False
def fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
        local_t2p_l9_48b1474cb7_2 = local_t2p_l9_48b1474cb7_2._value if not local_t2p_l9_48b1474cb7_2._state else local_t2p_l9_48b1474cb7_2.get()
    global _linked_fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef = True
    try:
        value_4 = local_t2p_l7_cf2c831fd4_0
        value_5 = local_t2p_l8_73d7c64049_1
        value_6 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_5, True)
        local_t2p_l10_bfb1783f2d_6 = value_6
        value_8 = local_t2p_l10_bfb1783f2d_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_10, True)
        local_t2p_l11_3de17e38ad_11 = value_11
        value_13 = None
        try:
            value_15 = local_t2p_l10_bfb1783f2d_6
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        value_18 = local_t2p_l9_48b1474cb7_2
        if value_13 is not None:
            raise value_13
        value_14._cell(4).value = value_18
        value_19 = None
        try:
            value_21 = local_t2p_l7_cf2c831fd4_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_20 = value_22
        except PortableFault as value_23:
            value_19 = value_23
            value_20 = None
        value_24 = local_t2p_l7_cf2c831fd4_0
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
        value_27 = value_26 + 1.0
        if value_19 is not None:
            raise value_19
        value_20._cell(5).value = value_27
        value_28 = None
        try:
            value_30 = local_t2p_l7_cf2c831fd4_0
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_29 = value_31
        except PortableFault as value_32:
            value_28 = value_32
            value_29 = None
        value_33 = local_t2p_l7_cf2c831fd4_0
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = (value_34._fields[4].get() if value_34._addressed & (1 << 4) else value_34._fields[4])
        value_36 = value_35 + 1.0
        if value_28 is not None:
            raise value_28
        value_29._cell(4).value = value_36
        value_37 = local_t2p_l7_cf2c831fd4_0
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
        value_40 = local_t2p_l8_73d7c64049_1
        value_41 = local_t2p_l11_3de17e38ad_11
        value_42 = _Vector([], 0)
        local_t2p_l12_ce5cecb714_42 = _Cell(value_42)
        value_44 = local_t2p_l12_ce5cecb714_42
        value_45 = value_44
        value_46 = _Vector([], 0)
        local_t2p_l13_7c5e0b83ce_46 = _Cell(value_46)
        value_48 = local_t2p_l13_7c5e0b83ce_46
        value_49 = value_48
        value_50 = -(1.0)
        value_51 = -(1.0)
        value_52 = unit_bc6bfd611a40.Type_t2p_rt_dom_document_ts_JsDomChange_720___d3833fa0cd(value_40, "characterData", "", value_41, value_45, value_49, value_50, value_51)
        local_t2p_l14_1e0578a88a_52 = _Cell(value_52)
        value_54 = local_t2p_l14_1e0578a88a_52
        value_55 = value_54
        if value_39 is None:
            raise PortableFault(1, None)
        value_56 = value_39.invoke(value_55)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1 = False
def fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, local_t2p_l19_4c1a73dcb3_4, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
        local_t2p_l17_abcbcd630c_2 = local_t2p_l17_abcbcd630c_2._value if not local_t2p_l17_abcbcd630c_2._state else local_t2p_l17_abcbcd630c_2.get()
        local_t2p_l18_8601e4b9fd_3 = local_t2p_l18_8601e4b9fd_3._value if not local_t2p_l18_8601e4b9fd_3._state else local_t2p_l18_8601e4b9fd_3.get()
        local_t2p_l19_4c1a73dcb3_4 = local_t2p_l19_4c1a73dcb3_4._value if not local_t2p_l19_4c1a73dcb3_4._state else local_t2p_l19_4c1a73dcb3_4.get()
    global _linked_fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1 = True
    try:
        value_6 = local_t2p_l15_c11a0aeb31_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        local_t2p_l20_414de710bd_12 = value_12
        value_14 = local_t2p_l15_c11a0aeb31_0
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = local_t2p_l20_414de710bd_12
        value_19 = local_t2p_l16_0ee134e0ea_1
        value_20 = local_t2p_l17_abcbcd630c_2
        value_21 = local_t2p_l18_8601e4b9fd_3
        value_22 = local_t2p_l19_4c1a73dcb3_4
        value_23 = -(1.0)
        value_24 = _Vector([], 0)
        local_t2p_l21_5df930dc86_24 = _Cell(value_24)
        value_26 = local_t2p_l21_5df930dc86_24
        value_27 = value_26
        value_28 = _Vector([], 0)
        local_t2p_l22_ac72df1520_28 = _Cell(value_28)
        value_30 = local_t2p_l22_ac72df1520_28
        value_31 = value_30
        value_32 = -(1.0)
        value_33 = unit_bc6bfd611a40.Type_t2p_rt_dom_document_ts_JsDomNode_450____3dc3f0fa36(value_18, value_19, value_20, value_21, value_22, value_23, value_27, 0.0, value_31, value_32)
        local_t2p_l23_70c7383ef8_33 = _Cell(value_33)
        value_35 = local_t2p_l23_70c7383ef8_33
        value_36 = value_35
        value_37 = value_17.capacity
        try:
            value_17.cells.append(_Cell(value_36))
            value_38 = len(value_17.cells)
            value_17.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
            if value_17.capacity != value_37:
                value_17.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_39 = local_t2p_l20_414de710bd_12
        return value_39
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6 = False
def fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l25_e68f9c066f_1 = local_t2p_l25_e68f9c066f_1._value if not local_t2p_l25_e68f9c066f_1._state else local_t2p_l25_e68f9c066f_1.get()
        local_t2p_l26_3953cfda15_2 = local_t2p_l26_3953cfda15_2._value if not local_t2p_l26_3953cfda15_2._state else local_t2p_l26_3953cfda15_2.get()
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6 = True
    try:
        value_4 = local_t2p_l25_e68f9c066f_1
        value_5 = value_4 == ""
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l25_e68f9c066f_1
            value_8 = value_7 == "template"
            value_9 = value_8
            if value_8:
                value_10 = local_t2p_l26_3953cfda15_2
                value_11 = value_10 == "http://www.w3.org/1999/xhtml"
                value_9 = value_11
            value_6 = value_9
        if value_6:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: this normalized element needs its independent construction protocol", True)
            value_13 = -(1.0)
            return value_13
        else:
            pass
        value_14 = local_t2p_l24_80c640f929_0
        value_15 = local_t2p_l25_e68f9c066f_1
        value_16 = local_t2p_l25_e68f9c066f_1
        value_17 = local_t2p_l26_3953cfda15_2
        value_18 = fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1(state, value_14, value_15, value_16, value_17, "", True)
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_61982c832d = False
def fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_61982c832d(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_61982c832d"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
        local_t2p_l28_fa5f01525c_1 = local_t2p_l28_fa5f01525c_1._value if not local_t2p_l28_fa5f01525c_1._state else local_t2p_l28_fa5f01525c_1.get()
        local_t2p_l29_4c5d1997b2_2 = local_t2p_l29_4c5d1997b2_2._value if not local_t2p_l29_4c5d1997b2_2._state else local_t2p_l29_4c5d1997b2_2.get()
        local_t2p_l30_f4b3324412_3 = local_t2p_l30_f4b3324412_3._value if not local_t2p_l30_f4b3324412_3._state else local_t2p_l30_f4b3324412_3.get()
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_61982c832d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_61982c832d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_61982c832d = True
    try:
        value_5 = local_t2p_l29_4c5d1997b2_2
        value_6 = value_5 == ""
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l29_4c5d1997b2_2
            value_9 = value_8 == "template"
            value_10 = value_9
            if value_9:
                value_11 = local_t2p_l30_f4b3324412_3
                value_12 = value_11 == "http://www.w3.org/1999/xhtml"
                value_10 = value_12
            value_7 = value_10
        if value_7:
            value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: qualified element needs its independent construction protocol", True)
            value_14 = -(1.0)
            return value_14
        else:
            pass
        value_15 = local_t2p_l27_bbe1d21ecf_0
        value_16 = local_t2p_l28_fa5f01525c_1
        value_17 = local_t2p_l29_4c5d1997b2_2
        value_18 = local_t2p_l30_f4b3324412_3
        value_19 = fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1(state, value_15, value_16, value_17, value_18, "", True)
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_tree_ts_jsDomCreateText_1782__76331ba5d6(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCreateText_1782__76331ba5d6"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
        local_t2p_l32_adacdc6612_1 = local_t2p_l32_adacdc6612_1._value if not local_t2p_l32_adacdc6612_1._state else local_t2p_l32_adacdc6612_1.get()
    try:
        value_3 = local_t2p_l31_c45a39a612_0
        value_4 = local_t2p_l32_adacdc6612_1
        value_5 = fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1(state, value_3, "#text", "", "", value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_tree_ts_jsDomCreateFragment_1_bd3f7ed155(state, local_t2p_l33_2273933e52_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCreateFragment_1_bd3f7ed155"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
    try:
        value_2 = local_t2p_l33_2273933e52_0
        value_3 = fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1(state, value_2, "#document-fragment", "", "", "", True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2 = False
def fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
        local_t2p_l36_817f2a98e4_2 = local_t2p_l36_817f2a98e4_2._value if not local_t2p_l36_817f2a98e4_2._state else local_t2p_l36_817f2a98e4_2.get()
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2 = True
    try:
        value_4 = local_t2p_l34_ff37ecc8ca_0
        value_5 = local_t2p_l35_b2aa569bbd_1
        value_6 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_5, True)
        local_t2p_l37_91a9f6584d_6 = value_6
        value_8 = local_t2p_l37_91a9f6584d_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
        value_11 = value_10 == "#text"
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l37_91a9f6584d_6
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
            value_16 = value_15 == "#comment"
            value_12 = value_16
        if value_12:
            value_17 = local_t2p_l34_ff37ecc8ca_0
            value_18 = local_t2p_l35_b2aa569bbd_1
            value_19 = local_t2p_l36_817f2a98e4_2
            value_20 = fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef(state, value_17, value_18, value_19, True)
            return None
        else:
            pass
        value_21 = local_t2p_l37_91a9f6584d_6
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
        value_24 = value_23 == "#document"
        value_25 = value_24
        if not value_24:
            value_26 = local_t2p_l37_91a9f6584d_6
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
            value_29 = value_28 == "#documentType"
            value_25 = value_29
        if value_25:
            return None
        else:
            pass
        value_30 = local_t2p_l37_91a9f6584d_6
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
        value_33 = value_32 == ""
        value_34 = value_33
        if value_33:
            value_35 = local_t2p_l37_91a9f6584d_6
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
            value_38 = value_37 != "#document-fragment"
            value_34 = value_38
        if value_34:
            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: this node text replacement is not admitted", True)
            return None
        else:
            pass
        local_t2p_l38_1ba6fabe56_39 = 0.0
        while True:
            value_41 = local_t2p_l38_1ba6fabe56_39
            value_42 = local_t2p_l37_91a9f6584d_6
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = (value_43._fields[6].get() if value_43._addressed & (1 << 6) else value_43._fields[6])
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = len(value_45.cells)
            value_47 = int(value_46) & ((1 << 64) - 1)
            value_48 = float(value_47)
            value_49 = value_41 < value_48
            value_50 = value_49
            if not value_50:
                break
            try:
                value_51 = local_t2p_l34_ff37ecc8ca_0
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = (value_52._fields[7].get() if value_52._addressed & (1 << 7) else value_52._fields[7])
                value_54 = local_t2p_l37_91a9f6584d_6
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = (value_55._fields[6].get() if value_55._addressed & (1 << 6) else value_55._fields[6])
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56._value if not value_56._state else value_56.get()
                value_58 = local_t2p_l38_1ba6fabe56_39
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
                value_61 = value_57.cells[value_60]
                value_61 = value_61._value if not value_61._state else value_61.get()
                if value_53 is None:
                    raise PortableFault(1, None)
                value_62 = value_53.invoke(value_61)
                value_63 = None
                try:
                    value_65 = local_t2p_l34_ff37ecc8ca_0
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_64 = value_66
                except PortableFault as value_67:
                    value_63 = value_67
                    value_64 = None
                value_68 = local_t2p_l34_ff37ecc8ca_0
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68._value if not value_68._state else value_68.get()
                value_70 = (value_69._fields[5].get() if value_69._addressed & (1 << 5) else value_69._fields[5])
                value_71 = value_70 + 1.0
                if value_63 is not None:
                    raise value_63
                value_64._cell(5).value = value_71
                value_72 = None
                try:
                    value_74 = local_t2p_l34_ff37ecc8ca_0
                    value_75 = local_t2p_l37_91a9f6584d_6
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75._value if not value_75._state else value_75.get()
                    value_77 = (value_76._fields[6].get() if value_76._addressed & (1 << 6) else value_76._fields[6])
                    if value_77 is None:
                        raise PortableFault(1, None)
                    value_78 = value_77._value if not value_77._state else value_77.get()
                    value_79 = local_t2p_l38_1ba6fabe56_39
                    value_80 = value_79
                    if math.isnan(value_80):
                        value_80 = 0
                    elif math.isinf(value_80):
                        value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                    else:
                        value_80 = int(value_80)
                    value_81 = int(value_80) & ((1 << 64) - 1)
                    if value_81 < 0 or value_81 >= len(value_78.cells):
                        raise PortableFault(1, None)
                    value_82 = value_78.cells[value_81]
                    value_82 = value_82._value if not value_82._state else value_82.get()
                    value_83 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_74, value_82, True)
                    if value_83 is None:
                        raise PortableFault(1, None)
                    value_84 = value_83._value if not value_83._state else value_83.get()
                    value_73 = value_84
                except PortableFault as value_85:
                    value_72 = value_85
                    value_73 = None
                value_86 = -(1.0)
                if value_72 is not None:
                    raise value_72
                value_73._cell(5).value = value_86
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_87 = local_t2p_l38_1ba6fabe56_39
                value_88 = value_87 + 1.0
                local_t2p_l38_1ba6fabe56_39 = value_88
            except _Continue:
                continue
            except _Break:
                break
        value_89 = _Vector([], 0)
        local_t2p_l39_f5e4bdac94_89 = _Cell(value_89)
        value_91 = local_t2p_l39_f5e4bdac94_89
        value_92 = value_91
        local_t2p_l40_8779ef86a9_92 = value_92
        value_94 = local_t2p_l36_817f2a98e4_2
        value_95 = value_94 != ""
        if value_95:
            value_96 = local_t2p_l34_ff37ecc8ca_0
            value_97 = local_t2p_l36_817f2a98e4_2
            value_98 = fn_t2p_rt_dom_tree_ts_jsDomCreateText_1782__76331ba5d6(state, value_96, value_97, True)
            local_t2p_l41_2e65edf862_98 = value_98
            value_100 = None
            try:
                value_102 = local_t2p_l34_ff37ecc8ca_0
                value_103 = local_t2p_l41_2e65edf862_98
                value_104 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_102, value_103, True)
                if value_104 is None:
                    raise PortableFault(1, None)
                value_105 = value_104._value if not value_104._state else value_104.get()
                value_101 = value_105
            except PortableFault as value_106:
                value_100 = value_106
                value_101 = None
            value_107 = local_t2p_l35_b2aa569bbd_1
            if value_100 is not None:
                raise value_100
            value_101._cell(5).value = value_107
            value_108 = local_t2p_l40_8779ef86a9_92
            if value_108 is None:
                raise PortableFault(1, None)
            value_109 = value_108._value if not value_108._state else value_108.get()
            value_110 = local_t2p_l41_2e65edf862_98
            value_111 = value_109.capacity
            try:
                value_109.cells.append(_Cell(value_110))
                value_112 = len(value_109.cells)
                value_109.capacity = value_111 if value_112 <= value_111 else max(value_112, max(1, value_111 * 2))
                if value_109.capacity != value_111:
                    value_109.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_113 = local_t2p_l37_91a9f6584d_6
        if value_113 is None:
            raise PortableFault(1, None)
        value_114 = value_113._value if not value_113._state else value_113.get()
        value_115 = (value_114._fields[6].get() if value_114._addressed & (1 << 6) else value_114._fields[6])
        local_t2p_l42_cf6373f4d7_115 = value_115
        value_117 = None
        try:
            value_119 = local_t2p_l37_91a9f6584d_6
            if value_119 is None:
                raise PortableFault(1, None)
            value_120 = value_119._value if not value_119._state else value_119.get()
            value_118 = value_120
        except PortableFault as value_121:
            value_117 = value_121
            value_118 = None
        value_122 = local_t2p_l40_8779ef86a9_92
        if value_117 is not None:
            raise value_117
        value_118._cell(6).value = value_122
        value_123 = None
        try:
            value_125 = local_t2p_l34_ff37ecc8ca_0
            if value_125 is None:
                raise PortableFault(1, None)
            value_126 = value_125._value if not value_125._state else value_125.get()
            value_124 = value_126
        except PortableFault as value_127:
            value_123 = value_127
            value_124 = None
        value_128 = local_t2p_l34_ff37ecc8ca_0
        if value_128 is None:
            raise PortableFault(1, None)
        value_129 = value_128._value if not value_128._state else value_128.get()
        value_130 = (value_129._fields[5].get() if value_129._addressed & (1 << 5) else value_129._fields[5])
        value_131 = value_130 + 1.0
        if value_123 is not None:
            raise value_123
        value_124._cell(5).value = value_131
        value_132 = None
        try:
            value_134 = local_t2p_l34_ff37ecc8ca_0
            if value_134 is None:
                raise PortableFault(1, None)
            value_135 = value_134._value if not value_134._state else value_134.get()
            value_133 = value_135
        except PortableFault as value_136:
            value_132 = value_136
            value_133 = None
        value_137 = local_t2p_l34_ff37ecc8ca_0
        if value_137 is None:
            raise PortableFault(1, None)
        value_138 = value_137._value if not value_137._state else value_137.get()
        value_139 = (value_138._fields[4].get() if value_138._addressed & (1 << 4) else value_138._fields[4])
        value_140 = value_139 + 1.0
        if value_132 is not None:
            raise value_132
        value_133._cell(4).value = value_140
        value_141 = local_t2p_l34_ff37ecc8ca_0
        value_142 = local_t2p_l35_b2aa569bbd_1
        value_143 = local_t2p_l40_8779ef86a9_92
        value_144 = local_t2p_l42_cf6373f4d7_115
        value_145 = -(1.0)
        value_146 = -(1.0)
        value_147 = fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, value_141, value_142, value_143, value_144, value_145, value_146, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de = False
def fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de"
    if not _by_value:
        local_t2p_l43_afdf41e8b9_0 = local_t2p_l43_afdf41e8b9_0._value if not local_t2p_l43_afdf41e8b9_0._state else local_t2p_l43_afdf41e8b9_0.get()
        local_t2p_l44_98e87f3811_1 = local_t2p_l44_98e87f3811_1._value if not local_t2p_l44_98e87f3811_1._state else local_t2p_l44_98e87f3811_1.get()
        local_t2p_l45_43479e4ff3_2 = local_t2p_l45_43479e4ff3_2._value if not local_t2p_l45_43479e4ff3_2._state else local_t2p_l45_43479e4ff3_2.get()
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de = True
    try:
        value_4 = local_t2p_l43_afdf41e8b9_0
        value_5 = local_t2p_l44_98e87f3811_1
        value_6 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_5, True)
        local_t2p_l46_1d7e83e9bb_6 = value_6
        value_8 = local_t2p_l46_1d7e83e9bb_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
        value_11 = value_10 == "#text"
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l46_1d7e83e9bb_6
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
            value_16 = value_15 == "#comment"
            value_12 = value_16
        if value_12:
            value_17 = local_t2p_l43_afdf41e8b9_0
            value_18 = local_t2p_l44_98e87f3811_1
            value_19 = local_t2p_l45_43479e4ff3_2
            value_20 = fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef(state, value_17, value_18, value_19, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
    try:
        local_t2p_l49_dfa465f779_2 = 0.0
        while True:
            value_4 = local_t2p_l49_dfa465f779_2
            value_5 = local_t2p_l47_e24738c294_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_4 < value_9
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l47_e24738c294_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l49_dfa465f779_2
                value_15 = value_14
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_13.cells):
                    raise PortableFault(1, None)
                value_17 = value_13.cells[value_16]
                value_17 = value_17._value if not value_17._state else value_17.get()
                value_18 = local_t2p_l48_6e13c3f6c3_1
                value_19 = value_17 == value_18
                if value_19:
                    value_20 = local_t2p_l49_dfa465f779_2
                    return value_20
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_21 = local_t2p_l49_dfa465f779_2
                value_22 = value_21 + 1.0
                local_t2p_l49_dfa465f779_2 = value_22
            except _Continue:
                continue
            except _Break:
                break
        value_23 = -(1.0)
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4 = False
def fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4"
    if not _by_value:
        local_t2p_l50_a93244f920_0 = local_t2p_l50_a93244f920_0._value if not local_t2p_l50_a93244f920_0._state else local_t2p_l50_a93244f920_0.get()
        local_t2p_l51_495981ac44_1 = local_t2p_l51_495981ac44_1._value if not local_t2p_l51_495981ac44_1._state else local_t2p_l51_495981ac44_1.get()
        local_t2p_l52_4223434bf1_2 = local_t2p_l52_4223434bf1_2._value if not local_t2p_l52_4223434bf1_2._state else local_t2p_l52_4223434bf1_2.get()
    global _linked_fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4 = True
    try:
        value_4 = local_t2p_l50_a93244f920_0
        value_5 = local_t2p_l51_495981ac44_1
        value_6 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_5, True)
        local_t2p_l53_5fc9cb59f5_6 = value_6
        value_8 = local_t2p_l53_5fc9cb59f5_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
        value_11 = value_10 < 0.0
        if value_11:
            return None
        else:
            pass
        value_12 = local_t2p_l50_a93244f920_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[7].get() if value_13._addressed & (1 << 7) else value_13._fields[7])
        value_15 = local_t2p_l51_495981ac44_1
        if value_14 is None:
            raise PortableFault(1, None)
        value_16 = value_14.invoke(value_15)
        value_17 = local_t2p_l53_5fc9cb59f5_6
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
        value_20 = value_19 < 0.0
        if value_20:
            return None
        else:
            pass
        value_21 = local_t2p_l50_a93244f920_0
        value_22 = local_t2p_l53_5fc9cb59f5_6
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
        value_25 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_21, value_24, True)
        local_t2p_l54_0591951947_25 = value_25
        value_27 = _Vector([], 0)
        local_t2p_l55_88de113ff7_27 = _Cell(value_27)
        value_29 = local_t2p_l55_88de113ff7_27
        value_30 = value_29
        local_t2p_l56_3eec12e389_30 = value_30
        local_t2p_l57_b6d032597d_31 = 0.0
        while True:
            value_33 = local_t2p_l57_b6d032597d_31
            value_34 = local_t2p_l54_0591951947_25
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[6].get() if value_35._addressed & (1 << 6) else value_35._fields[6])
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = len(value_37.cells)
            value_39 = int(value_38) & ((1 << 64) - 1)
            value_40 = float(value_39)
            value_41 = value_33 < value_40
            value_42 = value_41
            if not value_42:
                break
            try:
                value_43 = local_t2p_l54_0591951947_25
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = (value_44._fields[6].get() if value_44._addressed & (1 << 6) else value_44._fields[6])
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = local_t2p_l57_b6d032597d_31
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
                value_50 = value_46.cells[value_49]
                value_50 = value_50._value if not value_50._state else value_50.get()
                value_51 = local_t2p_l51_495981ac44_1
                value_52 = value_50 != value_51
                if value_52:
                    value_53 = local_t2p_l56_3eec12e389_30
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = local_t2p_l54_0591951947_25
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = (value_56._fields[6].get() if value_56._addressed & (1 << 6) else value_56._fields[6])
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = local_t2p_l57_b6d032597d_31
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
                    value_62 = value_58.cells[value_61]
                    value_62 = value_62._value if not value_62._state else value_62.get()
                    value_63 = value_54.capacity
                    try:
                        value_54.cells.append(_Cell(value_62))
                        value_64 = len(value_54.cells)
                        value_54.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                        if value_54.capacity != value_63:
                            value_54.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_65 = local_t2p_l57_b6d032597d_31
                value_66 = value_65 + 1.0
                local_t2p_l57_b6d032597d_31 = value_66
            except _Continue:
                continue
            except _Break:
                break
        value_67 = local_t2p_l54_0591951947_25
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = (value_68._fields[6].get() if value_68._addressed & (1 << 6) else value_68._fields[6])
        local_t2p_l58_6c79e4146d_69 = value_69
        value_71 = local_t2p_l58_6c79e4146d_69
        value_72 = local_t2p_l51_495981ac44_1
        value_73 = fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, value_71, value_72, True)
        local_t2p_l59_1390630493_73 = value_73
        value_75 = None
        try:
            value_77 = local_t2p_l50_a93244f920_0
            if value_77 is None:
                raise PortableFault(1, None)
            value_78 = value_77._value if not value_77._state else value_77.get()
            value_76 = value_78
        except PortableFault as value_79:
            value_75 = value_79
            value_76 = None
        value_80 = local_t2p_l50_a93244f920_0
        if value_80 is None:
            raise PortableFault(1, None)
        value_81 = value_80._value if not value_80._state else value_80.get()
        value_82 = (value_81._fields[5].get() if value_81._addressed & (1 << 5) else value_81._fields[5])
        value_83 = value_82 + 1.0
        if value_75 is not None:
            raise value_75
        value_76._cell(5).value = value_83
        value_84 = None
        try:
            value_86 = local_t2p_l54_0591951947_25
            if value_86 is None:
                raise PortableFault(1, None)
            value_87 = value_86._value if not value_86._state else value_86.get()
            value_85 = value_87
        except PortableFault as value_88:
            value_84 = value_88
            value_85 = None
        value_89 = local_t2p_l56_3eec12e389_30
        if value_84 is not None:
            raise value_84
        value_85._cell(6).value = value_89
        value_90 = None
        try:
            value_92 = local_t2p_l53_5fc9cb59f5_6
            if value_92 is None:
                raise PortableFault(1, None)
            value_93 = value_92._value if not value_92._state else value_92.get()
            value_91 = value_93
        except PortableFault as value_94:
            value_90 = value_94
            value_91 = None
        value_95 = -(1.0)
        if value_90 is not None:
            raise value_90
        value_91._cell(5).value = value_95
        value_96 = local_t2p_l52_4223434bf1_2
        if value_96:
            value_97 = local_t2p_l50_a93244f920_0
            value_98 = local_t2p_l54_0591951947_25
            if value_98 is None:
                raise PortableFault(1, None)
            value_99 = value_98._value if not value_98._state else value_98.get()
            value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
            value_101 = _Vector([], 0)
            local_t2p_l60_9f8a8b22eb_101 = _Cell(value_101)
            value_103 = local_t2p_l60_9f8a8b22eb_101
            value_104 = value_103
            value_105 = local_t2p_l51_495981ac44_1
            value_106 = _Cell(value_105)
            value_107 = _Vector([value_106], 1)
            local_t2p_l61_2f58a2b6a6_107 = _Cell(value_107)
            value_109 = local_t2p_l61_2f58a2b6a6_107
            value_110 = value_109
            value_111 = local_t2p_l59_1390630493_73
            value_112 = value_111 > 0.0
            if value_112:
                value_114 = local_t2p_l58_6c79e4146d_69
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_116 = local_t2p_l59_1390630493_73
                value_117 = value_116 - 1.0
                value_118 = value_117
                if math.isnan(value_118):
                    value_118 = 0
                elif math.isinf(value_118):
                    value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                else:
                    value_118 = int(value_118)
                value_119 = int(value_118) & ((1 << 64) - 1)
                if value_119 < 0 or value_119 >= len(value_115.cells):
                    raise PortableFault(1, None)
                value_120 = value_115.cells[value_119]
                value_120 = value_120._value if not value_120._state else value_120.get()
                value_113 = value_120
            else:
                value_121 = -(1.0)
                value_113 = value_121
            value_122 = local_t2p_l59_1390630493_73
            value_123 = value_122 + 1.0
            value_124 = local_t2p_l58_6c79e4146d_69
            if value_124 is None:
                raise PortableFault(1, None)
            value_125 = value_124._value if not value_124._state else value_124.get()
            value_126 = len(value_125.cells)
            value_127 = int(value_126) & ((1 << 64) - 1)
            value_128 = float(value_127)
            value_129 = value_123 < value_128
            if value_129:
                value_131 = local_t2p_l58_6c79e4146d_69
                if value_131 is None:
                    raise PortableFault(1, None)
                value_132 = value_131._value if not value_131._state else value_131.get()
                value_133 = local_t2p_l59_1390630493_73
                value_134 = value_133 + 1.0
                value_135 = value_134
                if math.isnan(value_135):
                    value_135 = 0
                elif math.isinf(value_135):
                    value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                else:
                    value_135 = int(value_135)
                value_136 = int(value_135) & ((1 << 64) - 1)
                if value_136 < 0 or value_136 >= len(value_132.cells):
                    raise PortableFault(1, None)
                value_137 = value_132.cells[value_136]
                value_137 = value_137._value if not value_137._state else value_137.get()
                value_130 = value_137
            else:
                value_138 = -(1.0)
                value_130 = value_138
            value_139 = fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, value_97, value_100, value_104, value_110, value_113, value_130, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4 = False
def fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4"
    if not _by_value:
        local_t2p_l62_b3013a9588_0 = local_t2p_l62_b3013a9588_0._value if not local_t2p_l62_b3013a9588_0._state else local_t2p_l62_b3013a9588_0.get()
        local_t2p_l63_db453540ac_1 = local_t2p_l63_db453540ac_1._value if not local_t2p_l63_db453540ac_1._state else local_t2p_l63_db453540ac_1.get()
    global _linked_fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4 = True
    try:
        while True:
            value_4 = local_t2p_l64_adcd6ff785_2._value if not local_t2p_l64_adcd6ff785_2._state else local_t2p_l64_adcd6ff785_2.get()
            value_5 = value_4 >= 0.0
            value_6 = value_5
            if not value_6:
                break
            try:
                value_7 = local_t2p_l64_adcd6ff785_2._value if not local_t2p_l64_adcd6ff785_2._state else local_t2p_l64_adcd6ff785_2.get()
                value_8 = local_t2p_l63_db453540ac_1
                value_9 = value_7 == value_8
                if value_9:
                    return True
                else:
                    pass
                value_10 = local_t2p_l62_b3013a9588_0
                value_11 = local_t2p_l64_adcd6ff785_2._value if not local_t2p_l64_adcd6ff785_2._state else local_t2p_l64_adcd6ff785_2.get()
                value_12 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_10, value_11, True)
                local_t2p_l65_f9c133897b_12 = value_12
                value_14 = local_t2p_l65_f9c133897b_12
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[5].get() if value_15._addressed & (1 << 5) else value_15._fields[5])
                value_17 = value_16 >= 0.0
                if value_17:
                    value_18 = local_t2p_l65_f9c133897b_12
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18._value if not value_18._state else value_18.get()
                    value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                    local_t2p_l64_adcd6ff785_2._value = value_20
                    local_t2p_l64_adcd6ff785_2._state = 0
                else:
                    value_21 = -(1.0)
                    local_t2p_l66_5e235f308e_21 = value_21
                    local_t2p_l67_c324e1f797_22 = 0.0
                    while True:
                        value_24 = local_t2p_l67_c324e1f797_22
                        value_25 = local_t2p_l62_b3013a9588_0
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25._value if not value_25._state else value_25.get()
                        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27._value if not value_27._state else value_27.get()
                        value_29 = len(value_28.cells)
                        value_30 = int(value_29) & ((1 << 64) - 1)
                        value_31 = float(value_30)
                        value_32 = value_24 < value_31
                        value_33 = value_32
                        if not value_33:
                            break
                        try:
                            value_34 = local_t2p_l62_b3013a9588_0
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34._value if not value_34._state else value_34.get()
                            value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36._value if not value_36._state else value_36.get()
                            value_38 = local_t2p_l67_c324e1f797_22
                            value_39 = value_38
                            if math.isnan(value_39):
                                value_39 = 0
                            elif math.isinf(value_39):
                                value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                            else:
                                value_39 = int(value_39)
                            value_40 = int(value_39) & ((1 << 64) - 1)
                            if value_40 < 0 or value_40 >= len(value_37.cells):
                                raise PortableFault(1, None)
                            value_41 = value_37.cells[value_40]
                            value_41 = value_41._value if not value_41._state else value_41.get()
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_42 = value_41._value if not value_41._state else value_41.get()
                            value_43 = (value_42._fields[9].get() if value_42._addressed & (1 << 9) else value_42._fields[9])
                            value_44 = local_t2p_l64_adcd6ff785_2._value if not local_t2p_l64_adcd6ff785_2._state else local_t2p_l64_adcd6ff785_2.get()
                            value_45 = value_43 == value_44
                            if value_45:
                                value_46 = local_t2p_l67_c324e1f797_22
                                local_t2p_l66_5e235f308e_21 = value_46
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_47 = local_t2p_l67_c324e1f797_22
                            value_48 = value_47 + 1.0
                            local_t2p_l67_c324e1f797_22 = value_48
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_49 = local_t2p_l66_5e235f308e_21
                    local_t2p_l64_adcd6ff785_2._value = value_49
                    local_t2p_l64_adcd6ff785_2._state = 0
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
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc = False
def fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_0 = local_t2p_l68_7c1e8a52bd_0._value if not local_t2p_l68_7c1e8a52bd_0._state else local_t2p_l68_7c1e8a52bd_0.get()
        local_t2p_l69_b7c6e616fa_1 = local_t2p_l69_b7c6e616fa_1._value if not local_t2p_l69_b7c6e616fa_1._state else local_t2p_l69_b7c6e616fa_1.get()
        local_t2p_l70_df915044d4_2 = local_t2p_l70_df915044d4_2._value if not local_t2p_l70_df915044d4_2._state else local_t2p_l70_df915044d4_2.get()
        local_t2p_l71_410ee583b3_3 = local_t2p_l71_410ee583b3_3._value if not local_t2p_l71_410ee583b3_3._state else local_t2p_l71_410ee583b3_3.get()
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc = True
    try:
        value_5 = local_t2p_l68_7c1e8a52bd_0
        value_6 = local_t2p_l69_b7c6e616fa_1
        value_7 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_6, True)
        local_t2p_l72_8a8b358134_7 = value_7
        value_9 = local_t2p_l68_7c1e8a52bd_0
        value_10 = local_t2p_l70_df915044d4_2
        value_11 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_9, value_10, True)
        local_t2p_l73_0c46b7f83c_11 = value_11
        value_13 = local_t2p_l72_8a8b358134_7
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
        value_16 = value_15 == "#document"
        if value_16:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Document child cardinality and adoption need a separate insertion protocol", True)
            return ""
        else:
            pass
        value_18 = local_t2p_l72_8a8b358134_7
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
        value_21 = value_20 == ""
        value_22 = value_21
        if value_21:
            value_23 = local_t2p_l72_8a8b358134_7
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
            value_26 = value_25 != "#document-fragment"
            value_22 = value_26
        if value_22:
            return "HierarchyRequestError"
        else:
            pass
        value_27 = local_t2p_l68_7c1e8a52bd_0
        value_28 = local_t2p_l70_df915044d4_2
        value_29 = local_t2p_l69_b7c6e616fa_1
        value_30 = _Cell(value_29)
        value_31 = fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4(state, value_27, value_28, value_30, True)
        if value_31:
            return "HierarchyRequestError"
        else:
            pass
        value_32 = local_t2p_l71_410ee583b3_3
        value_33 = value_32 >= 0.0
        value_34 = value_33
        if value_33:
            value_35 = local_t2p_l72_8a8b358134_7
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
            value_38 = local_t2p_l71_410ee583b3_3
            value_39 = fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, value_37, value_38, True)
            value_40 = value_39 < 0.0
            value_34 = value_40
        if value_34:
            return "NotFoundError"
        else:
            pass
        value_41 = local_t2p_l73_0c46b7f83c_11
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
        value_44 = value_43 == ""
        value_45 = value_44
        if value_44:
            value_46 = local_t2p_l73_0c46b7f83c_11
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
            value_49 = value_48 != "#text"
            value_45 = value_49
        value_50 = value_45
        if value_45:
            value_51 = local_t2p_l73_0c46b7f83c_11
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
            value_54 = value_53 != "#comment"
            value_50 = value_54
        value_55 = value_50
        if value_50:
            value_56 = local_t2p_l73_0c46b7f83c_11
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
            value_59 = value_58 != "#document-fragment"
            value_55 = value_59
        if value_55:
            return "HierarchyRequestError"
        else:
            pass
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf = False
def fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
        local_t2p_l75_8904cfc5f1_1 = local_t2p_l75_8904cfc5f1_1._value if not local_t2p_l75_8904cfc5f1_1._state else local_t2p_l75_8904cfc5f1_1.get()
        local_t2p_l76_7abea40ec6_2 = local_t2p_l76_7abea40ec6_2._value if not local_t2p_l76_7abea40ec6_2._state else local_t2p_l76_7abea40ec6_2.get()
        local_t2p_l77_93acd82ba8_3 = local_t2p_l77_93acd82ba8_3._value if not local_t2p_l77_93acd82ba8_3._state else local_t2p_l77_93acd82ba8_3.get()
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf = True
    try:
        value_5 = local_t2p_l74_dfd2936577_0
        value_6 = local_t2p_l75_8904cfc5f1_1
        value_7 = local_t2p_l76_7abea40ec6_2
        value_8 = local_t2p_l77_93acd82ba8_3
        value_9 = fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc(state, value_5, value_6, value_7, value_8, True)
        local_t2p_l78_74f2c69a00_9 = value_9
        value_11 = local_t2p_l78_74f2c69a00_9
        value_12 = value_11 != ""
        if value_12:
            value_13 = local_t2p_l78_74f2c69a00_9
            return value_13
        else:
            pass
        value_14 = local_t2p_l74_dfd2936577_0
        value_15 = local_t2p_l75_8904cfc5f1_1
        value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_14, value_15, True)
        local_t2p_l79_e582939d8a_16 = value_16
        value_18 = local_t2p_l74_dfd2936577_0
        value_19 = local_t2p_l76_7abea40ec6_2
        value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_18, value_19, True)
        local_t2p_l80_57d75c6e32_20 = value_20
        value_22 = local_t2p_l77_93acd82ba8_3
        local_t2p_l81_ac80d6242e_22 = value_22
        value_24 = local_t2p_l81_ac80d6242e_22
        value_25 = local_t2p_l76_7abea40ec6_2
        value_26 = value_24 == value_25
        if value_26:
            value_27 = local_t2p_l79_e582939d8a_16
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[6].get() if value_28._addressed & (1 << 6) else value_28._fields[6])
            value_30 = local_t2p_l76_7abea40ec6_2
            value_31 = fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, value_29, value_30, True)
            local_t2p_l82_620cd159b2_31 = value_31
            value_33 = local_t2p_l82_620cd159b2_31
            value_34 = value_33 + 1.0
            value_35 = local_t2p_l79_e582939d8a_16
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = len(value_38.cells)
            value_40 = int(value_39) & ((1 << 64) - 1)
            value_41 = float(value_40)
            value_42 = value_34 < value_41
            if value_42:
                value_44 = local_t2p_l79_e582939d8a_16
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = (value_45._fields[6].get() if value_45._addressed & (1 << 6) else value_45._fields[6])
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = local_t2p_l82_620cd159b2_31
                value_49 = value_48 + 1.0
                value_50 = value_49
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 64) - 1)
                if value_51 < 0 or value_51 >= len(value_47.cells):
                    raise PortableFault(1, None)
                value_52 = value_47.cells[value_51]
                value_52 = value_52._value if not value_52._state else value_52.get()
                value_43 = value_52
            else:
                value_53 = -(1.0)
                value_43 = value_53
            local_t2p_l81_ac80d6242e_22 = value_43
        else:
            pass
        value_54 = _Vector([], 0)
        local_t2p_l83_8862fa430a_54 = _Cell(value_54)
        value_56 = local_t2p_l83_8862fa430a_54
        value_57 = value_56
        local_t2p_l84_b80febd6a6_57 = value_57
        value_59 = local_t2p_l80_57d75c6e32_20
        if value_59 is None:
            raise PortableFault(1, None)
        value_60 = value_59._value if not value_59._state else value_59.get()
        value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
        value_62 = value_61 == "#document-fragment"
        if value_62:
            local_t2p_l85_d19e62c43f_62 = 0.0
            while True:
                value_64 = local_t2p_l85_d19e62c43f_62
                value_65 = local_t2p_l80_57d75c6e32_20
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65._value if not value_65._state else value_65.get()
                value_67 = (value_66._fields[6].get() if value_66._addressed & (1 << 6) else value_66._fields[6])
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = len(value_68.cells)
                value_70 = int(value_69) & ((1 << 64) - 1)
                value_71 = float(value_70)
                value_72 = value_64 < value_71
                value_73 = value_72
                if not value_73:
                    break
                try:
                    value_74 = local_t2p_l84_b80febd6a6_57
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74._value if not value_74._state else value_74.get()
                    value_76 = local_t2p_l80_57d75c6e32_20
                    if value_76 is None:
                        raise PortableFault(1, None)
                    value_77 = value_76._value if not value_76._state else value_76.get()
                    value_78 = (value_77._fields[6].get() if value_77._addressed & (1 << 6) else value_77._fields[6])
                    if value_78 is None:
                        raise PortableFault(1, None)
                    value_79 = value_78._value if not value_78._state else value_78.get()
                    value_80 = local_t2p_l85_d19e62c43f_62
                    value_81 = value_80
                    if math.isnan(value_81):
                        value_81 = 0
                    elif math.isinf(value_81):
                        value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                    else:
                        value_81 = int(value_81)
                    value_82 = int(value_81) & ((1 << 64) - 1)
                    if value_82 < 0 or value_82 >= len(value_79.cells):
                        raise PortableFault(1, None)
                    value_83 = value_79.cells[value_82]
                    value_83 = value_83._value if not value_83._state else value_83.get()
                    value_84 = value_75.capacity
                    try:
                        value_75.cells.append(_Cell(value_83))
                        value_85 = len(value_75.cells)
                        value_75.capacity = value_84 if value_85 <= value_84 else max(value_85, max(1, value_84 * 2))
                        if value_75.capacity != value_84:
                            value_75.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_86 = local_t2p_l85_d19e62c43f_62
                    value_87 = value_86 + 1.0
                    local_t2p_l85_d19e62c43f_62 = value_87
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            value_88 = local_t2p_l84_b80febd6a6_57
            if value_88 is None:
                raise PortableFault(1, None)
            value_89 = value_88._value if not value_88._state else value_88.get()
            value_90 = local_t2p_l76_7abea40ec6_2
            value_91 = value_89.capacity
            try:
                value_89.cells.append(_Cell(value_90))
                value_92 = len(value_89.cells)
                value_89.capacity = value_91 if value_92 <= value_91 else max(value_92, max(1, value_91 * 2))
                if value_89.capacity != value_91:
                    value_89.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        local_t2p_l86_e42fdd540d_92 = 0.0
        while True:
            value_94 = local_t2p_l86_e42fdd540d_92
            value_95 = local_t2p_l84_b80febd6a6_57
            if value_95 is None:
                raise PortableFault(1, None)
            value_96 = value_95._value if not value_95._state else value_95.get()
            value_97 = len(value_96.cells)
            value_98 = int(value_97) & ((1 << 64) - 1)
            value_99 = float(value_98)
            value_100 = value_94 < value_99
            value_101 = value_100
            if not value_101:
                break
            try:
                value_102 = local_t2p_l74_dfd2936577_0
                value_103 = local_t2p_l84_b80febd6a6_57
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103._value if not value_103._state else value_103.get()
                value_105 = local_t2p_l86_e42fdd540d_92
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
                value_108 = value_104.cells[value_107]
                value_108 = value_108._value if not value_108._state else value_108.get()
                value_109 = local_t2p_l80_57d75c6e32_20
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109._value if not value_109._state else value_109.get()
                value_111 = (value_110._fields[1].get() if value_110._addressed & (1 << 1) else value_110._fields[1])
                value_112 = value_111 != "#document-fragment"
                value_113 = fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4(state, value_102, value_108, value_112, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_114 = local_t2p_l86_e42fdd540d_92
                value_115 = value_114 + 1.0
                local_t2p_l86_e42fdd540d_92 = value_115
            except _Continue:
                continue
            except _Break:
                break
        value_116 = local_t2p_l80_57d75c6e32_20
        if value_116 is None:
            raise PortableFault(1, None)
        value_117 = value_116._value if not value_116._state else value_116.get()
        value_118 = (value_117._fields[1].get() if value_117._addressed & (1 << 1) else value_117._fields[1])
        value_119 = value_118 == "#document-fragment"
        if value_119:
            value_120 = local_t2p_l74_dfd2936577_0
            value_121 = local_t2p_l76_7abea40ec6_2
            value_122 = _Vector([], 0)
            local_t2p_l87_b8501ed3b0_122 = _Cell(value_122)
            value_124 = local_t2p_l87_b8501ed3b0_122
            value_125 = value_124
            value_126 = local_t2p_l84_b80febd6a6_57
            value_127 = -(1.0)
            value_128 = -(1.0)
            value_129 = fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, value_120, value_121, value_125, value_126, value_127, value_128, True)
        else:
            pass
        value_130 = _Vector([], 0)
        local_t2p_l88_53a4f681e3_130 = _Cell(value_130)
        value_132 = local_t2p_l88_53a4f681e3_130
        value_133 = value_132
        local_t2p_l89_8ab40717a2_133 = value_133
        local_t2p_l90_7eadb0def4_134 = False
        local_t2p_l91_73f9084c56_135 = 0.0
        while True:
            value_137 = local_t2p_l91_73f9084c56_135
            value_138 = local_t2p_l79_e582939d8a_16
            if value_138 is None:
                raise PortableFault(1, None)
            value_139 = value_138._value if not value_138._state else value_138.get()
            value_140 = (value_139._fields[6].get() if value_139._addressed & (1 << 6) else value_139._fields[6])
            if value_140 is None:
                raise PortableFault(1, None)
            value_141 = value_140._value if not value_140._state else value_140.get()
            value_142 = len(value_141.cells)
            value_143 = int(value_142) & ((1 << 64) - 1)
            value_144 = float(value_143)
            value_145 = value_137 < value_144
            value_146 = value_145
            if not value_146:
                break
            try:
                value_147 = local_t2p_l79_e582939d8a_16
                if value_147 is None:
                    raise PortableFault(1, None)
                value_148 = value_147._value if not value_147._state else value_147.get()
                value_149 = (value_148._fields[6].get() if value_148._addressed & (1 << 6) else value_148._fields[6])
                if value_149 is None:
                    raise PortableFault(1, None)
                value_150 = value_149._value if not value_149._state else value_149.get()
                value_151 = local_t2p_l91_73f9084c56_135
                value_152 = value_151
                if math.isnan(value_152):
                    value_152 = 0
                elif math.isinf(value_152):
                    value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                else:
                    value_152 = int(value_152)
                value_153 = int(value_152) & ((1 << 64) - 1)
                if value_153 < 0 or value_153 >= len(value_150.cells):
                    raise PortableFault(1, None)
                value_154 = value_150.cells[value_153]
                value_154 = value_154._value if not value_154._state else value_154.get()
                value_155 = local_t2p_l81_ac80d6242e_22
                value_156 = value_154 == value_155
                if value_156:
                    local_t2p_l92_887e886a3b_156 = 0.0
                    while True:
                        value_158 = local_t2p_l92_887e886a3b_156
                        value_159 = local_t2p_l84_b80febd6a6_57
                        if value_159 is None:
                            raise PortableFault(1, None)
                        value_160 = value_159._value if not value_159._state else value_159.get()
                        value_161 = len(value_160.cells)
                        value_162 = int(value_161) & ((1 << 64) - 1)
                        value_163 = float(value_162)
                        value_164 = value_158 < value_163
                        value_165 = value_164
                        if not value_165:
                            break
                        try:
                            value_166 = local_t2p_l89_8ab40717a2_133
                            if value_166 is None:
                                raise PortableFault(1, None)
                            value_167 = value_166._value if not value_166._state else value_166.get()
                            value_168 = local_t2p_l84_b80febd6a6_57
                            if value_168 is None:
                                raise PortableFault(1, None)
                            value_169 = value_168._value if not value_168._state else value_168.get()
                            value_170 = local_t2p_l92_887e886a3b_156
                            value_171 = value_170
                            if math.isnan(value_171):
                                value_171 = 0
                            elif math.isinf(value_171):
                                value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
                            else:
                                value_171 = int(value_171)
                            value_172 = int(value_171) & ((1 << 64) - 1)
                            if value_172 < 0 or value_172 >= len(value_169.cells):
                                raise PortableFault(1, None)
                            value_173 = value_169.cells[value_172]
                            value_173 = value_173._value if not value_173._state else value_173.get()
                            value_174 = value_167.capacity
                            try:
                                value_167.cells.append(_Cell(value_173))
                                value_175 = len(value_167.cells)
                                value_167.capacity = value_174 if value_175 <= value_174 else max(value_175, max(1, value_174 * 2))
                                if value_167.capacity != value_174:
                                    value_167.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_176 = local_t2p_l92_887e886a3b_156
                            value_177 = value_176 + 1.0
                            local_t2p_l92_887e886a3b_156 = value_177
                        except _Continue:
                            continue
                        except _Break:
                            break
                    local_t2p_l90_7eadb0def4_134 = True
                else:
                    pass
                value_178 = local_t2p_l89_8ab40717a2_133
                if value_178 is None:
                    raise PortableFault(1, None)
                value_179 = value_178._value if not value_178._state else value_178.get()
                value_180 = local_t2p_l79_e582939d8a_16
                if value_180 is None:
                    raise PortableFault(1, None)
                value_181 = value_180._value if not value_180._state else value_180.get()
                value_182 = (value_181._fields[6].get() if value_181._addressed & (1 << 6) else value_181._fields[6])
                if value_182 is None:
                    raise PortableFault(1, None)
                value_183 = value_182._value if not value_182._state else value_182.get()
                value_184 = local_t2p_l91_73f9084c56_135
                value_185 = value_184
                if math.isnan(value_185):
                    value_185 = 0
                elif math.isinf(value_185):
                    value_185 = ((1 << 64) - 1) if value_185 > 0 else 0
                else:
                    value_185 = int(value_185)
                value_186 = int(value_185) & ((1 << 64) - 1)
                if value_186 < 0 or value_186 >= len(value_183.cells):
                    raise PortableFault(1, None)
                value_187 = value_183.cells[value_186]
                value_187 = value_187._value if not value_187._state else value_187.get()
                value_188 = value_179.capacity
                try:
                    value_179.cells.append(_Cell(value_187))
                    value_189 = len(value_179.cells)
                    value_179.capacity = value_188 if value_189 <= value_188 else max(value_189, max(1, value_188 * 2))
                    if value_179.capacity != value_188:
                        value_179.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_190 = local_t2p_l91_73f9084c56_135
                value_191 = value_190 + 1.0
                local_t2p_l91_73f9084c56_135 = value_191
            except _Continue:
                continue
            except _Break:
                break
        value_192 = local_t2p_l90_7eadb0def4_134
        value_193 = not (value_192)
        if value_193:
            local_t2p_l93_bae8f70828_193 = 0.0
            while True:
                value_195 = local_t2p_l93_bae8f70828_193
                value_196 = local_t2p_l84_b80febd6a6_57
                if value_196 is None:
                    raise PortableFault(1, None)
                value_197 = value_196._value if not value_196._state else value_196.get()
                value_198 = len(value_197.cells)
                value_199 = int(value_198) & ((1 << 64) - 1)
                value_200 = float(value_199)
                value_201 = value_195 < value_200
                value_202 = value_201
                if not value_202:
                    break
                try:
                    value_203 = local_t2p_l89_8ab40717a2_133
                    if value_203 is None:
                        raise PortableFault(1, None)
                    value_204 = value_203._value if not value_203._state else value_203.get()
                    value_205 = local_t2p_l84_b80febd6a6_57
                    if value_205 is None:
                        raise PortableFault(1, None)
                    value_206 = value_205._value if not value_205._state else value_205.get()
                    value_207 = local_t2p_l93_bae8f70828_193
                    value_208 = value_207
                    if math.isnan(value_208):
                        value_208 = 0
                    elif math.isinf(value_208):
                        value_208 = ((1 << 64) - 1) if value_208 > 0 else 0
                    else:
                        value_208 = int(value_208)
                    value_209 = int(value_208) & ((1 << 64) - 1)
                    if value_209 < 0 or value_209 >= len(value_206.cells):
                        raise PortableFault(1, None)
                    value_210 = value_206.cells[value_209]
                    value_210 = value_210._value if not value_210._state else value_210.get()
                    value_211 = value_204.capacity
                    try:
                        value_204.cells.append(_Cell(value_210))
                        value_212 = len(value_204.cells)
                        value_204.capacity = value_211 if value_212 <= value_211 else max(value_212, max(1, value_211 * 2))
                        if value_204.capacity != value_211:
                            value_204.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_213 = local_t2p_l93_bae8f70828_193
                    value_214 = value_213 + 1.0
                    local_t2p_l93_bae8f70828_193 = value_214
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_215 = None
        try:
            value_217 = local_t2p_l79_e582939d8a_16
            if value_217 is None:
                raise PortableFault(1, None)
            value_218 = value_217._value if not value_217._state else value_217.get()
            value_216 = value_218
        except PortableFault as value_219:
            value_215 = value_219
            value_216 = None
        value_220 = local_t2p_l89_8ab40717a2_133
        if value_215 is not None:
            raise value_215
        value_216._cell(6).value = value_220
        local_t2p_l94_457d2acd90_220 = 0.0
        while True:
            value_222 = local_t2p_l94_457d2acd90_220
            value_223 = local_t2p_l84_b80febd6a6_57
            if value_223 is None:
                raise PortableFault(1, None)
            value_224 = value_223._value if not value_223._state else value_223.get()
            value_225 = len(value_224.cells)
            value_226 = int(value_225) & ((1 << 64) - 1)
            value_227 = float(value_226)
            value_228 = value_222 < value_227
            value_229 = value_228
            if not value_229:
                break
            try:
                value_230 = None
                try:
                    value_232 = local_t2p_l74_dfd2936577_0
                    value_233 = local_t2p_l84_b80febd6a6_57
                    if value_233 is None:
                        raise PortableFault(1, None)
                    value_234 = value_233._value if not value_233._state else value_233.get()
                    value_235 = local_t2p_l94_457d2acd90_220
                    value_236 = value_235
                    if math.isnan(value_236):
                        value_236 = 0
                    elif math.isinf(value_236):
                        value_236 = ((1 << 64) - 1) if value_236 > 0 else 0
                    else:
                        value_236 = int(value_236)
                    value_237 = int(value_236) & ((1 << 64) - 1)
                    if value_237 < 0 or value_237 >= len(value_234.cells):
                        raise PortableFault(1, None)
                    value_238 = value_234.cells[value_237]
                    value_238 = value_238._value if not value_238._state else value_238.get()
                    value_239 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_232, value_238, True)
                    if value_239 is None:
                        raise PortableFault(1, None)
                    value_240 = value_239._value if not value_239._state else value_239.get()
                    value_231 = value_240
                except PortableFault as value_241:
                    value_230 = value_241
                    value_231 = None
                value_242 = local_t2p_l75_8904cfc5f1_1
                if value_230 is not None:
                    raise value_230
                value_231._cell(5).value = value_242
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_243 = local_t2p_l94_457d2acd90_220
                value_244 = value_243 + 1.0
                local_t2p_l94_457d2acd90_220 = value_244
            except _Continue:
                continue
            except _Break:
                break
        value_245 = None
        try:
            value_247 = local_t2p_l74_dfd2936577_0
            if value_247 is None:
                raise PortableFault(1, None)
            value_248 = value_247._value if not value_247._state else value_247.get()
            value_246 = value_248
        except PortableFault as value_249:
            value_245 = value_249
            value_246 = None
        value_250 = local_t2p_l74_dfd2936577_0
        if value_250 is None:
            raise PortableFault(1, None)
        value_251 = value_250._value if not value_250._state else value_250.get()
        value_252 = (value_251._fields[5].get() if value_251._addressed & (1 << 5) else value_251._fields[5])
        value_253 = value_252 + 1.0
        if value_245 is not None:
            raise value_245
        value_246._cell(5).value = value_253
        value_254 = None
        try:
            value_256 = local_t2p_l74_dfd2936577_0
            if value_256 is None:
                raise PortableFault(1, None)
            value_257 = value_256._value if not value_256._state else value_256.get()
            value_255 = value_257
        except PortableFault as value_258:
            value_254 = value_258
            value_255 = None
        value_259 = local_t2p_l74_dfd2936577_0
        if value_259 is None:
            raise PortableFault(1, None)
        value_260 = value_259._value if not value_259._state else value_259.get()
        value_261 = (value_260._fields[4].get() if value_260._addressed & (1 << 4) else value_260._fields[4])
        value_262 = value_261 + 1.0
        if value_254 is not None:
            raise value_254
        value_255._cell(4).value = value_262
        value_263 = local_t2p_l84_b80febd6a6_57
        if value_263 is None:
            raise PortableFault(1, None)
        value_264 = value_263._value if not value_263._state else value_263.get()
        value_265 = len(value_264.cells)
        value_266 = int(value_265) & ((1 << 64) - 1)
        value_267 = float(value_266)
        value_268 = value_267 == 0.0
        if value_268:
            value_270 = -(1.0)
            value_269 = value_270
        else:
            value_271 = local_t2p_l89_8ab40717a2_133
            value_272 = local_t2p_l84_b80febd6a6_57
            if value_272 is None:
                raise PortableFault(1, None)
            value_273 = value_272._value if not value_272._state else value_272.get()
            value_274 = 0.0
            if math.isnan(value_274):
                value_274 = 0
            elif math.isinf(value_274):
                value_274 = ((1 << 64) - 1) if value_274 > 0 else 0
            else:
                value_274 = int(value_274)
            value_275 = int(value_274) & ((1 << 64) - 1)
            if value_275 < 0 or value_275 >= len(value_273.cells):
                raise PortableFault(1, None)
            value_276 = value_273.cells[value_275]
            value_276 = value_276._value if not value_276._state else value_276.get()
            value_277 = fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, value_271, value_276, True)
            value_269 = value_277
        local_t2p_l95_83189293b8_277 = value_269
        value_279 = local_t2p_l74_dfd2936577_0
        value_280 = local_t2p_l75_8904cfc5f1_1
        value_281 = local_t2p_l84_b80febd6a6_57
        value_282 = _Vector([], 0)
        local_t2p_l96_15cb31a92e_282 = _Cell(value_282)
        value_284 = local_t2p_l96_15cb31a92e_282
        value_285 = value_284
        value_286 = local_t2p_l95_83189293b8_277
        value_287 = value_286 > 0.0
        if value_287:
            value_289 = local_t2p_l89_8ab40717a2_133
            if value_289 is None:
                raise PortableFault(1, None)
            value_290 = value_289._value if not value_289._state else value_289.get()
            value_291 = local_t2p_l95_83189293b8_277
            value_292 = value_291 - 1.0
            value_293 = value_292
            if math.isnan(value_293):
                value_293 = 0
            elif math.isinf(value_293):
                value_293 = ((1 << 64) - 1) if value_293 > 0 else 0
            else:
                value_293 = int(value_293)
            value_294 = int(value_293) & ((1 << 64) - 1)
            if value_294 < 0 or value_294 >= len(value_290.cells):
                raise PortableFault(1, None)
            value_295 = value_290.cells[value_294]
            value_295 = value_295._value if not value_295._state else value_295.get()
            value_288 = value_295
        else:
            value_296 = -(1.0)
            value_288 = value_296
        value_297 = local_t2p_l81_ac80d6242e_22
        value_298 = fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, value_279, value_280, value_281, value_285, value_288, value_297, True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5 = False
def fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5(state, local_t2p_l97_710aa6b62f_0, local_t2p_l98_fb80d8a83a_1, local_t2p_l99_92f082e013_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5"
    if not _by_value:
        local_t2p_l97_710aa6b62f_0 = local_t2p_l97_710aa6b62f_0._value if not local_t2p_l97_710aa6b62f_0._state else local_t2p_l97_710aa6b62f_0.get()
        local_t2p_l98_fb80d8a83a_1 = local_t2p_l98_fb80d8a83a_1._value if not local_t2p_l98_fb80d8a83a_1._state else local_t2p_l98_fb80d8a83a_1.get()
        local_t2p_l99_92f082e013_2 = local_t2p_l99_92f082e013_2._value if not local_t2p_l99_92f082e013_2._state else local_t2p_l99_92f082e013_2.get()
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5 = True
    try:
        value_4 = local_t2p_l97_710aa6b62f_0
        value_5 = local_t2p_l98_fb80d8a83a_1
        value_6 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_5, True)
        local_t2p_l100_b145b592de_6 = value_6
        value_8 = local_t2p_l97_710aa6b62f_0
        value_9 = local_t2p_l99_92f082e013_2
        value_10 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_8, value_9, True)
        value_11 = local_t2p_l100_b145b592de_6
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
        value_14 = local_t2p_l99_92f082e013_2
        value_15 = fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, value_13, value_14, True)
        value_16 = value_15 < 0.0
        if value_16:
            return "NotFoundError"
        else:
            pass
        value_17 = local_t2p_l97_710aa6b62f_0
        value_18 = local_t2p_l99_92f082e013_2
        value_19 = fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4(state, value_17, value_18, True, True)
        value_20 = None
        try:
            value_22 = local_t2p_l97_710aa6b62f_0
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_21 = value_23
        except PortableFault as value_24:
            value_20 = value_24
            value_21 = None
        value_25 = local_t2p_l97_710aa6b62f_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
        value_28 = value_27 + 1.0
        if value_20 is not None:
            raise value_20
        value_21._cell(5).value = value_28
        value_29 = None
        try:
            value_31 = local_t2p_l97_710aa6b62f_0
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_30 = value_32
        except PortableFault as value_33:
            value_29 = value_33
            value_30 = None
        value_34 = local_t2p_l97_710aa6b62f_0
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
        value_37 = value_36 + 1.0
        if value_29 is not None:
            raise value_29
        value_30._cell(4).value = value_37
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomImportNode_7308__050ba2555b = False
def fn_t2p_rt_dom_tree_ts_jsDomImportNode_7308__050ba2555b(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomImportNode_7308__050ba2555b"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
        local_t2p_l102_cfdbf1cea5_1 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
        local_t2p_l103_c6600a5705_2 = local_t2p_l103_c6600a5705_2._value if not local_t2p_l103_c6600a5705_2._state else local_t2p_l103_c6600a5705_2.get()
        local_t2p_l104_7e36effbcb_3 = local_t2p_l104_7e36effbcb_3._value if not local_t2p_l104_7e36effbcb_3._state else local_t2p_l104_7e36effbcb_3.get()
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomImportNode_7308__050ba2555b, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomImportNode_7308__050ba2555b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomImportNode_7308__050ba2555b = True
    try:
        value_5 = local_t2p_l103_c6600a5705_2
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_6], 1)
        local_t2p_l105_94afa48e74_7 = _Cell(value_7)
        value_9 = local_t2p_l105_94afa48e74_7
        value_10 = value_9
        local_t2p_l106_ce297db04e_10 = value_10
        value_12 = -(1.0)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l107_4e12ac27c8_14 = _Cell(value_14)
        value_16 = local_t2p_l107_4e12ac27c8_14
        value_17 = value_16
        local_t2p_l108_d9cd7b3475_17 = value_17
        value_19 = -(1.0)
        local_t2p_l109_9cb708f1bd_19 = value_19
        local_t2p_l110_ea352cdc7a_20 = 0.0
        while True:
            value_22 = local_t2p_l110_ea352cdc7a_20
            value_23 = local_t2p_l106_ce297db04e_10
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_28 = value_22 < value_27
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l102_cfdbf1cea5_1
                value_31 = local_t2p_l106_ce297db04e_10
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l110_ea352cdc7a_20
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
                value_36 = value_32.cells[value_35]
                value_36 = value_36._value if not value_36._state else value_36.get()
                value_37 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_30, value_36, True)
                local_t2p_l111_90fcc95819_37 = value_37
                value_39 = local_t2p_l111_90fcc95819_37
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                value_42 = value_41 == "#document"
                value_43 = value_42
                if not value_42:
                    value_44 = local_t2p_l111_90fcc95819_37
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                    value_47 = value_46 == "#documentType"
                    value_43 = value_47
                value_48 = value_43
                if not value_43:
                    value_49 = local_t2p_l111_90fcc95819_37
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = (value_50._fields[9].get() if value_50._addressed & (1 << 9) else value_50._fields[9])
                    value_52 = value_51 >= 0.0
                    value_48 = value_52
                if value_48:
                    value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: importNode needs a selected document type or template owner", True)
                    value_54 = -(1.0)
                    return value_54
                else:
                    pass
                value_55 = local_t2p_l101_11840e347f_0
                value_56 = local_t2p_l111_90fcc95819_37
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56._value if not value_56._state else value_56.get()
                value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                value_59 = local_t2p_l111_90fcc95819_37
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = (value_60._fields[2].get() if value_60._addressed & (1 << 2) else value_60._fields[2])
                value_62 = local_t2p_l111_90fcc95819_37
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                value_65 = local_t2p_l111_90fcc95819_37
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65._value if not value_65._state else value_65.get()
                value_67 = (value_66._fields[4].get() if value_66._addressed & (1 << 4) else value_66._fields[4])
                value_68 = fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1(state, value_55, value_58, value_61, value_64, value_67, True)
                local_t2p_l112_d2555c70f0_68 = value_68
                value_70 = local_t2p_l101_11840e347f_0
                value_71 = local_t2p_l112_d2555c70f0_68
                value_72 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_70, value_71, True)
                local_t2p_l113_2af19f2002_72 = value_72
                value_74 = local_t2p_l110_ea352cdc7a_20
                value_75 = value_74 == 0.0
                if value_75:
                    value_76 = local_t2p_l112_d2555c70f0_68
                    local_t2p_l109_9cb708f1bd_19 = value_76
                else:
                    value_77 = None
                    try:
                        value_79 = local_t2p_l113_2af19f2002_72
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_80 = value_79._value if not value_79._state else value_79.get()
                        value_78 = value_80
                    except PortableFault as value_81:
                        value_77 = value_81
                        value_78 = None
                    value_82 = local_t2p_l108_d9cd7b3475_17
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82._value if not value_82._state else value_82.get()
                    value_84 = local_t2p_l110_ea352cdc7a_20
                    value_85 = value_84
                    if math.isnan(value_85):
                        value_85 = 0
                    elif math.isinf(value_85):
                        value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                    else:
                        value_85 = int(value_85)
                    value_86 = int(value_85) & ((1 << 64) - 1)
                    if value_86 < 0 or value_86 >= len(value_83.cells):
                        raise PortableFault(1, None)
                    value_87 = value_83.cells[value_86]
                    value_87 = value_87._value if not value_87._state else value_87.get()
                    if value_77 is not None:
                        raise value_77
                    value_78._cell(5).value = value_87
                    value_88 = local_t2p_l101_11840e347f_0
                    value_89 = local_t2p_l108_d9cd7b3475_17
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89._value if not value_89._state else value_89.get()
                    value_91 = local_t2p_l110_ea352cdc7a_20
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
                    value_94 = value_90.cells[value_93]
                    value_94 = value_94._value if not value_94._state else value_94.get()
                    value_95 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_88, value_94, True)
                    if value_95 is None:
                        raise PortableFault(1, None)
                    value_96 = value_95._value if not value_95._state else value_95.get()
                    value_97 = (value_96._fields[6].get() if value_96._addressed & (1 << 6) else value_96._fields[6])
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_98 = value_97._value if not value_97._state else value_97.get()
                    value_99 = local_t2p_l112_d2555c70f0_68
                    value_100 = value_98.capacity
                    try:
                        value_98.cells.append(_Cell(value_99))
                        value_101 = len(value_98.cells)
                        value_98.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                        if value_98.capacity != value_100:
                            value_98.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                local_t2p_l114_c1b047f1d0_101 = 0.0
                while True:
                    value_103 = local_t2p_l114_c1b047f1d0_101
                    value_104 = local_t2p_l111_90fcc95819_37
                    if value_104 is None:
                        raise PortableFault(1, None)
                    value_105 = value_104._value if not value_104._state else value_104.get()
                    value_106 = (value_105._fields[8].get() if value_105._addressed & (1 << 8) else value_105._fields[8])
                    if value_106 is None:
                        raise PortableFault(1, None)
                    value_107 = value_106._value if not value_106._state else value_106.get()
                    value_108 = len(value_107.cells)
                    value_109 = int(value_108) & ((1 << 64) - 1)
                    value_110 = float(value_109)
                    value_111 = value_103 < value_110
                    value_112 = value_111
                    if not value_112:
                        break
                    try:
                        value_113 = local_t2p_l111_90fcc95819_37
                        if value_113 is None:
                            raise PortableFault(1, None)
                        value_114 = value_113._value if not value_113._state else value_113.get()
                        value_115 = (value_114._fields[8].get() if value_114._addressed & (1 << 8) else value_114._fields[8])
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_116 = value_115._value if not value_115._state else value_115.get()
                        value_117 = local_t2p_l114_c1b047f1d0_101
                        value_118 = value_117
                        if math.isnan(value_118):
                            value_118 = 0
                        elif math.isinf(value_118):
                            value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                        else:
                            value_118 = int(value_118)
                        value_119 = int(value_118) & ((1 << 64) - 1)
                        if value_119 < 0 or value_119 >= len(value_116.cells):
                            raise PortableFault(1, None)
                        value_120 = value_116.cells[value_119]
                        value_120 = value_120._value if not value_120._state else value_120.get()
                        local_t2p_l115_7d3eede67d_120 = value_120
                        value_122 = local_t2p_l113_2af19f2002_72
                        if value_122 is None:
                            raise PortableFault(1, None)
                        value_123 = value_122._value if not value_122._state else value_122.get()
                        value_124 = (value_123._fields[8].get() if value_123._addressed & (1 << 8) else value_123._fields[8])
                        if value_124 is None:
                            raise PortableFault(1, None)
                        value_125 = value_124._value if not value_124._state else value_124.get()
                        value_126 = local_t2p_l115_7d3eede67d_120
                        if value_126 is None:
                            raise PortableFault(1, None)
                        value_127 = value_126._value if not value_126._state else value_126.get()
                        value_128 = (value_127._fields[0].get() if value_127._addressed & (1 << 0) else value_127._fields[0])
                        value_129 = local_t2p_l115_7d3eede67d_120
                        if value_129 is None:
                            raise PortableFault(1, None)
                        value_130 = value_129._value if not value_129._state else value_129.get()
                        value_131 = (value_130._fields[1].get() if value_130._addressed & (1 << 1) else value_130._fields[1])
                        value_132 = local_t2p_l115_7d3eede67d_120
                        if value_132 is None:
                            raise PortableFault(1, None)
                        value_133 = value_132._value if not value_132._state else value_132.get()
                        value_134 = (value_133._fields[2].get() if value_133._addressed & (1 << 2) else value_133._fields[2])
                        value_135 = local_t2p_l115_7d3eede67d_120
                        if value_135 is None:
                            raise PortableFault(1, None)
                        value_136 = value_135._value if not value_135._state else value_135.get()
                        value_137 = (value_136._fields[3].get() if value_136._addressed & (1 << 3) else value_136._fields[3])
                        value_138 = unit_bc6bfd611a40.Type_t2p_rt_dom_document_ts_JsDomAttribute_33_69cce6807d(value_128, value_131, value_134, value_137, 0.0)
                        local_t2p_l116_1b5eaeac14_138 = _Cell(value_138)
                        value_140 = local_t2p_l116_1b5eaeac14_138
                        value_141 = value_140
                        value_142 = value_125.capacity
                        try:
                            value_125.cells.append(_Cell(value_141))
                            value_143 = len(value_125.cells)
                            value_125.capacity = value_142 if value_143 <= value_142 else max(value_143, max(1, value_142 * 2))
                            if value_125.capacity != value_142:
                                value_125.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_144 = local_t2p_l114_c1b047f1d0_101
                        value_145 = value_144 + 1.0
                        local_t2p_l114_c1b047f1d0_101 = value_145
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_146 = local_t2p_l104_7e36effbcb_3
                if value_146:
                    local_t2p_l117_eddef7ff3e_146 = 0.0
                    while True:
                        value_148 = local_t2p_l117_eddef7ff3e_146
                        value_149 = local_t2p_l111_90fcc95819_37
                        if value_149 is None:
                            raise PortableFault(1, None)
                        value_150 = value_149._value if not value_149._state else value_149.get()
                        value_151 = (value_150._fields[6].get() if value_150._addressed & (1 << 6) else value_150._fields[6])
                        if value_151 is None:
                            raise PortableFault(1, None)
                        value_152 = value_151._value if not value_151._state else value_151.get()
                        value_153 = len(value_152.cells)
                        value_154 = int(value_153) & ((1 << 64) - 1)
                        value_155 = float(value_154)
                        value_156 = value_148 < value_155
                        value_157 = value_156
                        if not value_157:
                            break
                        try:
                            value_158 = local_t2p_l106_ce297db04e_10
                            if value_158 is None:
                                raise PortableFault(1, None)
                            value_159 = value_158._value if not value_158._state else value_158.get()
                            value_160 = local_t2p_l111_90fcc95819_37
                            if value_160 is None:
                                raise PortableFault(1, None)
                            value_161 = value_160._value if not value_160._state else value_160.get()
                            value_162 = (value_161._fields[6].get() if value_161._addressed & (1 << 6) else value_161._fields[6])
                            if value_162 is None:
                                raise PortableFault(1, None)
                            value_163 = value_162._value if not value_162._state else value_162.get()
                            value_164 = local_t2p_l117_eddef7ff3e_146
                            value_165 = value_164
                            if math.isnan(value_165):
                                value_165 = 0
                            elif math.isinf(value_165):
                                value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                            else:
                                value_165 = int(value_165)
                            value_166 = int(value_165) & ((1 << 64) - 1)
                            if value_166 < 0 or value_166 >= len(value_163.cells):
                                raise PortableFault(1, None)
                            value_167 = value_163.cells[value_166]
                            value_167 = value_167._value if not value_167._state else value_167.get()
                            value_168 = value_159.capacity
                            try:
                                value_159.cells.append(_Cell(value_167))
                                value_169 = len(value_159.cells)
                                value_159.capacity = value_168 if value_169 <= value_168 else max(value_169, max(1, value_168 * 2))
                                if value_159.capacity != value_168:
                                    value_159.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                            value_170 = local_t2p_l108_d9cd7b3475_17
                            if value_170 is None:
                                raise PortableFault(1, None)
                            value_171 = value_170._value if not value_170._state else value_170.get()
                            value_172 = local_t2p_l112_d2555c70f0_68
                            value_173 = value_171.capacity
                            try:
                                value_171.cells.append(_Cell(value_172))
                                value_174 = len(value_171.cells)
                                value_171.capacity = value_173 if value_174 <= value_173 else max(value_174, max(1, value_173 * 2))
                                if value_171.capacity != value_173:
                                    value_171.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_175 = local_t2p_l117_eddef7ff3e_146
                            value_176 = value_175 + 1.0
                            local_t2p_l117_eddef7ff3e_146 = value_176
                        except _Continue:
                            continue
                        except _Break:
                            break
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_177 = local_t2p_l110_ea352cdc7a_20
                value_178 = value_177 + 1.0
                local_t2p_l110_ea352cdc7a_20 = value_178
            except _Continue:
                continue
            except _Break:
                break
        value_179 = local_t2p_l109_9cb708f1bd_19
        return value_179
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dom_tree_ts_jsDomReplaceChild_841_3e73a165d5 = False
def fn_t2p_rt_dom_tree_ts_jsDomReplaceChild_841_3e73a165d5(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomReplaceChild_841_3e73a165d5"
    if not _by_value:
        local_t2p_l118_0f6ac37989_0 = local_t2p_l118_0f6ac37989_0._value if not local_t2p_l118_0f6ac37989_0._state else local_t2p_l118_0f6ac37989_0.get()
        local_t2p_l119_ee62bc8e3f_1 = local_t2p_l119_ee62bc8e3f_1._value if not local_t2p_l119_ee62bc8e3f_1._state else local_t2p_l119_ee62bc8e3f_1.get()
        local_t2p_l120_83e9545801_2 = local_t2p_l120_83e9545801_2._value if not local_t2p_l120_83e9545801_2._state else local_t2p_l120_83e9545801_2.get()
        local_t2p_l121_e79894b9e9_3 = local_t2p_l121_e79894b9e9_3._value if not local_t2p_l121_e79894b9e9_3._state else local_t2p_l121_e79894b9e9_3.get()
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomReplaceChild_841_3e73a165d5, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomReplaceChild_841_3e73a165d5:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomReplaceChild_841_3e73a165d5 = True
    try:
        value_5 = local_t2p_l118_0f6ac37989_0
        value_6 = local_t2p_l119_ee62bc8e3f_1
        value_7 = local_t2p_l120_83e9545801_2
        value_8 = local_t2p_l121_e79894b9e9_3
        value_9 = fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc(state, value_5, value_6, value_7, value_8, True)
        local_t2p_l122_6062ad4e09_9 = value_9
        value_11 = local_t2p_l122_6062ad4e09_9
        value_12 = value_11 != ""
        if value_12:
            value_13 = local_t2p_l122_6062ad4e09_9
            return value_13
        else:
            pass
        value_14 = local_t2p_l118_0f6ac37989_0
        value_15 = local_t2p_l119_ee62bc8e3f_1
        value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_14, value_15, True)
        local_t2p_l123_b768544202_16 = value_16
        value_18 = local_t2p_l118_0f6ac37989_0
        value_19 = local_t2p_l120_83e9545801_2
        value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_18, value_19, True)
        local_t2p_l124_90f030d837_20 = value_20
        value_22 = _Vector([], 0)
        local_t2p_l125_dfc203f750_22 = _Cell(value_22)
        value_24 = local_t2p_l125_dfc203f750_22
        value_25 = value_24
        local_t2p_l126_a538c967b7_25 = value_25
        value_27 = local_t2p_l124_90f030d837_20
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
        value_30 = value_29 == "#document-fragment"
        if value_30:
            local_t2p_l127_ca7e0756c7_30 = 0.0
            while True:
                value_32 = local_t2p_l127_ca7e0756c7_30
                value_33 = local_t2p_l124_90f030d837_20
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[6].get() if value_34._addressed & (1 << 6) else value_34._fields[6])
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = len(value_36.cells)
                value_38 = int(value_37) & ((1 << 64) - 1)
                value_39 = float(value_38)
                value_40 = value_32 < value_39
                value_41 = value_40
                if not value_41:
                    break
                try:
                    value_42 = local_t2p_l126_a538c967b7_25
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = local_t2p_l124_90f030d837_20
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = (value_45._fields[6].get() if value_45._addressed & (1 << 6) else value_45._fields[6])
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = local_t2p_l127_ca7e0756c7_30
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
                    value_51 = value_47.cells[value_50]
                    value_51 = value_51._value if not value_51._state else value_51.get()
                    value_52 = value_43.capacity
                    try:
                        value_43.cells.append(_Cell(value_51))
                        value_53 = len(value_43.cells)
                        value_43.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                        if value_43.capacity != value_52:
                            value_43.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_54 = local_t2p_l127_ca7e0756c7_30
                    value_55 = value_54 + 1.0
                    local_t2p_l127_ca7e0756c7_30 = value_55
                except _Continue:
                    continue
                except _Break:
                    break
            local_t2p_l128_3a025aedb1_55 = 0.0
            while True:
                value_57 = local_t2p_l128_3a025aedb1_55
                value_58 = local_t2p_l126_a538c967b7_25
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = len(value_59.cells)
                value_61 = int(value_60) & ((1 << 64) - 1)
                value_62 = float(value_61)
                value_63 = value_57 < value_62
                value_64 = value_63
                if not value_64:
                    break
                try:
                    value_65 = local_t2p_l118_0f6ac37989_0
                    value_66 = local_t2p_l126_a538c967b7_25
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66._value if not value_66._state else value_66.get()
                    value_68 = local_t2p_l128_3a025aedb1_55
                    value_69 = value_68
                    if math.isnan(value_69):
                        value_69 = 0
                    elif math.isinf(value_69):
                        value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                    else:
                        value_69 = int(value_69)
                    value_70 = int(value_69) & ((1 << 64) - 1)
                    if value_70 < 0 or value_70 >= len(value_67.cells):
                        raise PortableFault(1, None)
                    value_71 = value_67.cells[value_70]
                    value_71 = value_71._value if not value_71._state else value_71.get()
                    value_72 = fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4(state, value_65, value_71, False, True)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_73 = local_t2p_l128_3a025aedb1_55
                    value_74 = value_73 + 1.0
                    local_t2p_l128_3a025aedb1_55 = value_74
                except _Continue:
                    continue
                except _Break:
                    break
            value_75 = local_t2p_l118_0f6ac37989_0
            value_76 = local_t2p_l120_83e9545801_2
            value_77 = _Vector([], 0)
            local_t2p_l129_56603719a4_77 = _Cell(value_77)
            value_79 = local_t2p_l129_56603719a4_77
            value_80 = value_79
            value_81 = local_t2p_l126_a538c967b7_25
            value_82 = -(1.0)
            value_83 = -(1.0)
            value_84 = fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, value_75, value_76, value_80, value_81, value_82, value_83, True)
        else:
            value_85 = local_t2p_l120_83e9545801_2
            value_86 = local_t2p_l121_e79894b9e9_3
            value_87 = value_85 != value_86
            if value_87:
                value_88 = local_t2p_l118_0f6ac37989_0
                value_89 = local_t2p_l120_83e9545801_2
                value_90 = fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4(state, value_88, value_89, True, True)
            else:
                pass
            value_91 = local_t2p_l126_a538c967b7_25
            if value_91 is None:
                raise PortableFault(1, None)
            value_92 = value_91._value if not value_91._state else value_91.get()
            value_93 = local_t2p_l120_83e9545801_2
            value_94 = value_92.capacity
            try:
                value_92.cells.append(_Cell(value_93))
                value_95 = len(value_92.cells)
                value_92.capacity = value_94 if value_95 <= value_94 else max(value_95, max(1, value_94 * 2))
                if value_92.capacity != value_94:
                    value_92.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        value_96 = local_t2p_l123_b768544202_16
        if value_96 is None:
            raise PortableFault(1, None)
        value_97 = value_96._value if not value_96._state else value_96.get()
        value_98 = (value_97._fields[6].get() if value_97._addressed & (1 << 6) else value_97._fields[6])
        local_t2p_l130_57da4bd172_98 = value_98
        value_100 = local_t2p_l130_57da4bd172_98
        value_101 = local_t2p_l121_e79894b9e9_3
        value_102 = fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, value_100, value_101, True)
        local_t2p_l131_8161343142_102 = value_102
        value_104 = local_t2p_l131_8161343142_102
        value_105 = value_104 < 0.0
        if value_105:
            return "NotFoundError"
        else:
            pass
        value_106 = local_t2p_l131_8161343142_102
        value_107 = value_106 > 0.0
        if value_107:
            value_109 = local_t2p_l130_57da4bd172_98
            if value_109 is None:
                raise PortableFault(1, None)
            value_110 = value_109._value if not value_109._state else value_109.get()
            value_111 = local_t2p_l131_8161343142_102
            value_112 = value_111 - 1.0
            value_113 = value_112
            if math.isnan(value_113):
                value_113 = 0
            elif math.isinf(value_113):
                value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
            else:
                value_113 = int(value_113)
            value_114 = int(value_113) & ((1 << 64) - 1)
            if value_114 < 0 or value_114 >= len(value_110.cells):
                raise PortableFault(1, None)
            value_115 = value_110.cells[value_114]
            value_115 = value_115._value if not value_115._state else value_115.get()
            value_108 = value_115
        else:
            value_116 = -(1.0)
            value_108 = value_116
        local_t2p_l132_5f21fb8a24_116 = value_108
        value_118 = local_t2p_l131_8161343142_102
        value_119 = value_118 + 1.0
        value_120 = local_t2p_l130_57da4bd172_98
        if value_120 is None:
            raise PortableFault(1, None)
        value_121 = value_120._value if not value_120._state else value_120.get()
        value_122 = len(value_121.cells)
        value_123 = int(value_122) & ((1 << 64) - 1)
        value_124 = float(value_123)
        value_125 = value_119 < value_124
        if value_125:
            value_127 = local_t2p_l130_57da4bd172_98
            if value_127 is None:
                raise PortableFault(1, None)
            value_128 = value_127._value if not value_127._state else value_127.get()
            value_129 = local_t2p_l131_8161343142_102
            value_130 = value_129 + 1.0
            value_131 = value_130
            if math.isnan(value_131):
                value_131 = 0
            elif math.isinf(value_131):
                value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
            else:
                value_131 = int(value_131)
            value_132 = int(value_131) & ((1 << 64) - 1)
            if value_132 < 0 or value_132 >= len(value_128.cells):
                raise PortableFault(1, None)
            value_133 = value_128.cells[value_132]
            value_133 = value_133._value if not value_133._state else value_133.get()
            value_126 = value_133
        else:
            value_134 = -(1.0)
            value_126 = value_134
        local_t2p_l133_93c8fd8dd5_134 = value_126
        value_136 = local_t2p_l118_0f6ac37989_0
        value_137 = local_t2p_l121_e79894b9e9_3
        value_138 = fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4(state, value_136, value_137, False, True)
        value_139 = _Vector([], 0)
        local_t2p_l134_a802cd0be7_139 = _Cell(value_139)
        value_141 = local_t2p_l134_a802cd0be7_139
        value_142 = value_141
        local_t2p_l135_096085a258_142 = value_142
        local_t2p_l136_ae846fa7aa_143 = 0.0
        while True:
            value_145 = local_t2p_l136_ae846fa7aa_143
            value_146 = local_t2p_l130_57da4bd172_98
            if value_146 is None:
                raise PortableFault(1, None)
            value_147 = value_146._value if not value_146._state else value_146.get()
            value_148 = len(value_147.cells)
            value_149 = int(value_148) & ((1 << 64) - 1)
            value_150 = float(value_149)
            value_151 = value_145 < value_150
            value_152 = value_151
            if not value_152:
                break
            try:
                value_153 = local_t2p_l136_ae846fa7aa_143
                value_154 = local_t2p_l131_8161343142_102
                value_155 = value_153 != value_154
                if value_155:
                    value_156 = local_t2p_l135_096085a258_142
                    if value_156 is None:
                        raise PortableFault(1, None)
                    value_157 = value_156._value if not value_156._state else value_156.get()
                    value_158 = local_t2p_l130_57da4bd172_98
                    if value_158 is None:
                        raise PortableFault(1, None)
                    value_159 = value_158._value if not value_158._state else value_158.get()
                    value_160 = local_t2p_l136_ae846fa7aa_143
                    value_161 = value_160
                    if math.isnan(value_161):
                        value_161 = 0
                    elif math.isinf(value_161):
                        value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
                    else:
                        value_161 = int(value_161)
                    value_162 = int(value_161) & ((1 << 64) - 1)
                    if value_162 < 0 or value_162 >= len(value_159.cells):
                        raise PortableFault(1, None)
                    value_163 = value_159.cells[value_162]
                    value_163 = value_163._value if not value_163._state else value_163.get()
                    value_164 = value_157.capacity
                    try:
                        value_157.cells.append(_Cell(value_163))
                        value_165 = len(value_157.cells)
                        value_157.capacity = value_164 if value_165 <= value_164 else max(value_165, max(1, value_164 * 2))
                        if value_157.capacity != value_164:
                            value_157.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    local_t2p_l137_81d478ef98_165 = 0.0
                    while True:
                        value_167 = local_t2p_l137_81d478ef98_165
                        value_168 = local_t2p_l126_a538c967b7_25
                        if value_168 is None:
                            raise PortableFault(1, None)
                        value_169 = value_168._value if not value_168._state else value_168.get()
                        value_170 = len(value_169.cells)
                        value_171 = int(value_170) & ((1 << 64) - 1)
                        value_172 = float(value_171)
                        value_173 = value_167 < value_172
                        value_174 = value_173
                        if not value_174:
                            break
                        try:
                            value_175 = local_t2p_l135_096085a258_142
                            if value_175 is None:
                                raise PortableFault(1, None)
                            value_176 = value_175._value if not value_175._state else value_175.get()
                            value_177 = local_t2p_l126_a538c967b7_25
                            if value_177 is None:
                                raise PortableFault(1, None)
                            value_178 = value_177._value if not value_177._state else value_177.get()
                            value_179 = local_t2p_l137_81d478ef98_165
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
                            value_182 = value_178.cells[value_181]
                            value_182 = value_182._value if not value_182._state else value_182.get()
                            value_183 = value_176.capacity
                            try:
                                value_176.cells.append(_Cell(value_182))
                                value_184 = len(value_176.cells)
                                value_176.capacity = value_183 if value_184 <= value_183 else max(value_184, max(1, value_183 * 2))
                                if value_176.capacity != value_183:
                                    value_176.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                            value_185 = None
                            try:
                                value_187 = local_t2p_l118_0f6ac37989_0
                                value_188 = local_t2p_l126_a538c967b7_25
                                if value_188 is None:
                                    raise PortableFault(1, None)
                                value_189 = value_188._value if not value_188._state else value_188.get()
                                value_190 = local_t2p_l137_81d478ef98_165
                                value_191 = value_190
                                if math.isnan(value_191):
                                    value_191 = 0
                                elif math.isinf(value_191):
                                    value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                                else:
                                    value_191 = int(value_191)
                                value_192 = int(value_191) & ((1 << 64) - 1)
                                if value_192 < 0 or value_192 >= len(value_189.cells):
                                    raise PortableFault(1, None)
                                value_193 = value_189.cells[value_192]
                                value_193 = value_193._value if not value_193._state else value_193.get()
                                value_194 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_187, value_193, True)
                                if value_194 is None:
                                    raise PortableFault(1, None)
                                value_195 = value_194._value if not value_194._state else value_194.get()
                                value_186 = value_195
                            except PortableFault as value_196:
                                value_185 = value_196
                                value_186 = None
                            value_197 = local_t2p_l119_ee62bc8e3f_1
                            if value_185 is not None:
                                raise value_185
                            value_186._cell(5).value = value_197
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_198 = local_t2p_l137_81d478ef98_165
                            value_199 = value_198 + 1.0
                            local_t2p_l137_81d478ef98_165 = value_199
                        except _Continue:
                            continue
                        except _Break:
                            break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_200 = local_t2p_l136_ae846fa7aa_143
                value_201 = value_200 + 1.0
                local_t2p_l136_ae846fa7aa_143 = value_201
            except _Continue:
                continue
            except _Break:
                break
        value_202 = None
        try:
            value_204 = local_t2p_l123_b768544202_16
            if value_204 is None:
                raise PortableFault(1, None)
            value_205 = value_204._value if not value_204._state else value_204.get()
            value_203 = value_205
        except PortableFault as value_206:
            value_202 = value_206
            value_203 = None
        value_207 = local_t2p_l135_096085a258_142
        if value_202 is not None:
            raise value_202
        value_203._cell(6).value = value_207
        value_208 = None
        try:
            value_210 = local_t2p_l118_0f6ac37989_0
            if value_210 is None:
                raise PortableFault(1, None)
            value_211 = value_210._value if not value_210._state else value_210.get()
            value_209 = value_211
        except PortableFault as value_212:
            value_208 = value_212
            value_209 = None
        value_213 = local_t2p_l118_0f6ac37989_0
        if value_213 is None:
            raise PortableFault(1, None)
        value_214 = value_213._value if not value_213._state else value_213.get()
        value_215 = (value_214._fields[5].get() if value_214._addressed & (1 << 5) else value_214._fields[5])
        value_216 = value_215 + 1.0
        if value_208 is not None:
            raise value_208
        value_209._cell(5).value = value_216
        value_217 = None
        try:
            value_219 = local_t2p_l118_0f6ac37989_0
            if value_219 is None:
                raise PortableFault(1, None)
            value_220 = value_219._value if not value_219._state else value_219.get()
            value_218 = value_220
        except PortableFault as value_221:
            value_217 = value_221
            value_218 = None
        value_222 = local_t2p_l118_0f6ac37989_0
        if value_222 is None:
            raise PortableFault(1, None)
        value_223 = value_222._value if not value_222._state else value_222.get()
        value_224 = (value_223._fields[4].get() if value_223._addressed & (1 << 4) else value_223._fields[4])
        value_225 = value_224 + 1.0
        if value_217 is not None:
            raise value_217
        value_218._cell(4).value = value_225
        value_226 = local_t2p_l118_0f6ac37989_0
        value_227 = local_t2p_l119_ee62bc8e3f_1
        value_228 = local_t2p_l126_a538c967b7_25
        value_229 = local_t2p_l121_e79894b9e9_3
        value_230 = _Cell(value_229)
        value_231 = _Vector([value_230], 1)
        local_t2p_l138_ca7e7b6362_231 = _Cell(value_231)
        value_233 = local_t2p_l138_ca7e7b6362_231
        value_234 = value_233
        value_235 = local_t2p_l132_5f21fb8a24_116
        value_236 = local_t2p_l133_93c8fd8dd5_134
        value_237 = fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, value_226, value_227, value_228, value_234, value_235, value_236, True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
