# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718 = False
def fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718"
    if not _by_value:
        local_t2p_l64_adcd6ff785_0 = local_t2p_l64_adcd6ff785_0._value if not local_t2p_l64_adcd6ff785_0._state else local_t2p_l64_adcd6ff785_0.get()
        local_t2p_l65_f9c133897b_1 = local_t2p_l65_f9c133897b_1._value if not local_t2p_l65_f9c133897b_1._state else local_t2p_l65_f9c133897b_1.get()
        local_t2p_l66_5e235f308e_2 = local_t2p_l66_5e235f308e_2._value if not local_t2p_l66_5e235f308e_2._state else local_t2p_l66_5e235f308e_2.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718, unit_4f1e510ba41f, unit_557cc4ea44b0, unit_8be3088411c7, unit_a3d24487e414
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718:
        from pcc_web.runtime.units.runtime_source import browser_html_attributes_9a43781266 as unit_4f1e510ba41f
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_2 as unit_8be3088411c7
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266 import types as unit_a3d24487e414
        _linked_fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718 = True
    try:
        value_4 = local_t2p_l64_adcd6ff785_0
        value_5 = local_t2p_l65_f9c133897b_1
        value_6 = local_t2p_l64_adcd6ff785_0
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_6, "NodeList", True, True)
        value_8 = local_t2p_l66_5e235f308e_2
        value_9 = unit_8be3088411c7.fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125(state, value_4, value_5, value_7, value_8, True)
        local_t2p_l67_c324e1f797_9 = value_9
        value_11 = local_t2p_l64_adcd6ff785_0
        value_12 = local_t2p_l65_f9c133897b_1
        value_13 = local_t2p_l66_5e235f308e_2
        value_14 = unit_a3d24487e414.Type_t2p_rt_browser_html_attributes_ts_NodeSe_b67bf5517e(value_11, value_12, value_13)
        local_t2p_l68_7c1e8a52bd_14 = _Cell(value_14)
        value_16 = local_t2p_l68_7c1e8a52bd_14
        value_17 = value_16
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l69_b7c6e616fa_19 = _Cell(value_19)
        value_21 = local_t2p_l69_b7c6e616fa_19
        value_22 = value_21
        local_t2p_l70_df915044d4_22 = value_22
        value_24 = local_t2p_l67_c324e1f797_9
        value_25 = value_24.tag
        value_26 = value_25 == 7
        if value_26:
            value_27 = state.global_t2p_rt_browser_html_attributes_ts_sequen_36e96cf5c3
            value_27 = value_27._value if not value_27._state else value_27.get()
            value_28 = local_t2p_l67_c324e1f797_9
            if value_28.tag != 7:
                raise PortableFault(1, None)
            value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
            value_30 = local_t2p_l70_df915044d4_22
            if not isinstance(value_27, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_27.check(state._heap, value_29, 1, "t2p: invalid weak-table handle")
            value_27.set_entry(value_29, value_30)
        else:
            pass
        value_31 = local_t2p_l67_c324e1f797_9
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c = False
def fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c(state, local_t2p_l73_0c46b7f83c_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c"
    if not _by_value:
        local_t2p_l73_0c46b7f83c_0 = local_t2p_l73_0c46b7f83c_0._value if not local_t2p_l73_0c46b7f83c_0._state else local_t2p_l73_0c46b7f83c_0.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c, unit_4f1e510ba41f, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c:
        from pcc_web.runtime.units.runtime_source import browser_html_attributes_9a43781266 as unit_4f1e510ba41f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l74_dfd2936577_2 = _Cell(value_2)
        value_4 = local_t2p_l74_dfd2936577_2
        value_5 = value_4
        local_t2p_l75_8904cfc5f1_5 = value_5
        value_7 = local_t2p_l73_0c46b7f83c_0
        value_8 = value_7.tag
        value_9 = value_8 == 7
        if value_9:
            value_11 = state.global_t2p_rt_browser_html_attributes_ts_sequen_36e96cf5c3
            value_11 = value_11._value if not value_11._state else value_11.get()
            value_12 = local_t2p_l73_0c46b7f83c_0
            if value_12.tag != 7:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            value_14 = local_t2p_l75_8904cfc5f1_5
            if not isinstance(value_11, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_11.check(state._heap, value_13, 1, "t2p: invalid weak-table handle")
            value_15 = value_11.entries.get(id(value_13))
            if value_15 is None:
                value_16 = value_14
            else:
                value_16 = value_15[1]
            value_17 = value_16
            value_10 = value_17
        else:
            value_18 = local_t2p_l75_8904cfc5f1_5
            value_10 = value_18
        local_t2p_l76_7abea40ec6_18 = value_10
        value_20 = local_t2p_l76_7abea40ec6_18
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = len(value_21.cells)
        value_23 = int(value_22) & ((1 << 64) - 1)
        value_24 = float(value_23)
        value_25 = value_24 == 0.0
        if value_25:
            value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        else:
            pass
        value_27 = local_t2p_l76_7abea40ec6_18
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = 0.0
        if math.isnan(value_29):
            value_29 = 0
        elif math.isinf(value_29):
            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
        else:
            value_29 = int(value_29)
        value_30 = int(value_29) & ((1 << 64) - 1)
        if value_30 < 0 or value_30 >= len(value_28.cells):
            raise PortableFault(1, None)
        value_31 = value_28.cells[value_30]
        value_31 = value_31._value if not value_31._state else value_31.get()
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58 = False
def fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58"
    if not _by_value:
        local_t2p_l139_5521bc3a57_0 = local_t2p_l139_5521bc3a57_0._value if not local_t2p_l139_5521bc3a57_0._state else local_t2p_l139_5521bc3a57_0.get()
        local_t2p_l140_e536a2cffc_1 = local_t2p_l140_e536a2cffc_1._value if not local_t2p_l140_e536a2cffc_1._state else local_t2p_l140_e536a2cffc_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58, unit_7dbcdaa0f0fa, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58 = True
    try:
        value_3 = local_t2p_l140_e536a2cffc_1
        value_4 = value_3 == ""
        if value_4:
            value_5 = -(1.0)
            return value_5
        else:
            pass
        value_6 = local_t2p_l139_5521bc3a57_0
        value_7 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_6, True)
        local_t2p_l141_870182163f_7 = value_7
        value_9 = local_t2p_l139_5521bc3a57_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        local_t2p_l142_7614050236_13 = value_13
        local_t2p_l143_6d81c35155_14 = 0.0
        while True:
            value_16 = local_t2p_l143_6d81c35155_14
            value_17 = local_t2p_l141_870182163f_7
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_16 < value_21
            value_23 = value_22
            if not value_23:
                break
            try:
                value_24 = local_t2p_l141_870182163f_7
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l143_6d81c35155_14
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
                value_29 = value_25.cells[value_28]
                value_29 = value_29._value if not value_29._state else value_29.get()
                local_t2p_l144_afba9a0f90_29 = value_29
                value_31 = local_t2p_l142_7614050236_13
                value_32 = local_t2p_l144_afba9a0f90_29
                value_33 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_31, value_32, "id", True)
                local_t2p_l145_0cd52f4c23_33 = value_33
                value_35 = local_t2p_l145_0cd52f4c23_33
                value_36 = value_35.tag
                value_37 = value_36 == 4
                value_38 = value_37
                if value_37:
                    value_39 = local_t2p_l145_0cd52f4c23_33
                    if value_39.tag != 4:
                        raise PortableFault(1, None)
                    value_40 = (value_39._payload[0] if type(value_39._payload) is tuple else value_39._payload[0].get())
                    value_41 = local_t2p_l140_e536a2cffc_1
                    value_42 = value_40 == value_41
                    value_38 = value_42
                if value_38:
                    value_43 = local_t2p_l144_afba9a0f90_29
                    return value_43
                else:
                    pass
                value_44 = local_t2p_l142_7614050236_13
                value_45 = local_t2p_l144_afba9a0f90_29
                value_46 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_44, value_45, True)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
                value_49 = value_48 == "http://www.w3.org/1999/xhtml"
                if value_49:
                    value_50 = local_t2p_l142_7614050236_13
                    value_51 = local_t2p_l144_afba9a0f90_29
                    value_52 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_50, value_51, "name", True)
                    local_t2p_l146_e0c98ecf34_52 = value_52
                    value_54 = local_t2p_l146_e0c98ecf34_52
                    value_55 = value_54.tag
                    value_56 = value_55 == 4
                    value_57 = value_56
                    if value_56:
                        value_58 = local_t2p_l146_e0c98ecf34_52
                        if value_58.tag != 4:
                            raise PortableFault(1, None)
                        value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
                        value_60 = local_t2p_l140_e536a2cffc_1
                        value_61 = value_59 == value_60
                        value_57 = value_61
                    if value_57:
                        value_62 = local_t2p_l144_afba9a0f90_29
                        return value_62
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_63 = local_t2p_l143_6d81c35155_14
                value_64 = value_63 + 1.0
                local_t2p_l143_6d81c35155_14 = value_64
            except _Continue:
                continue
            except _Break:
                break
        value_65 = -(1.0)
        return value_65
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e(state, local_t2p_l176_e12fe5541c_0, local_t2p_l177_6943ff4e80_1, local_t2p_l178_3fae759af4_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e"
    if not _by_value:
        local_t2p_l176_e12fe5541c_0 = local_t2p_l176_e12fe5541c_0._value if not local_t2p_l176_e12fe5541c_0._state else local_t2p_l176_e12fe5541c_0.get()
        local_t2p_l177_6943ff4e80_1 = local_t2p_l177_6943ff4e80_1._value if not local_t2p_l177_6943ff4e80_1._state else local_t2p_l177_6943ff4e80_1.get()
        local_t2p_l178_3fae759af4_2 = local_t2p_l178_3fae759af4_2._value if not local_t2p_l178_3fae759af4_2._state else local_t2p_l178_3fae759af4_2.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e, unit_bc6bfd611a40, unit_c234f01b7e3f
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e = True
    try:
        value_4 = local_t2p_l178_3fae759af4_2
        value_5 = value_4.tag
        value_6 = value_5 == 4
        if value_6:
            value_7 = local_t2p_l178_3fae759af4_2
            if value_7.tag != 4:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            value_9 = unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_dataNa_4d5b21dbe2(state, value_8, True)
            local_t2p_l179_3f91bb9e57_9 = value_9
            value_11 = local_t2p_l179_3f91bb9e57_9
            value_12 = value_11 != ""
            if value_12:
                value_13 = local_t2p_l176_e12fe5541c_0
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                value_16 = local_t2p_l177_6943ff4e80_1
                value_17 = local_t2p_l179_3f91bb9e57_9
                value_18 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, value_15, value_16, value_17, True)
            else:
                pass
        else:
            pass
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb(state, local_t2p_l257_5f50f1db47_0, local_t2p_l258_e93f55970c_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb"
    if not _by_value:
        local_t2p_l257_5f50f1db47_0 = local_t2p_l257_5f50f1db47_0._value if not local_t2p_l257_5f50f1db47_0._state else local_t2p_l257_5f50f1db47_0.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb, unit_97cda5313dde, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_d as unit_97cda5313dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb = True
    try:
        value_3 = local_t2p_l257_5f50f1db47_0
        value_4 = fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c(state, value_3, True)
        value_5 = unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e(state, value_4, True)
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = len(value_6.cells)
        value_8 = int(value_7) & ((1 << 64) - 1)
        value_9 = float(value_8)
        value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_9, True)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
