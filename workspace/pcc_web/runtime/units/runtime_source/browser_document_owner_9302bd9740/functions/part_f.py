# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91(state, local_t2p_l182_cadb927072_0, local_t2p_l183_c8ce4b4dfb_1, local_t2p_l184_b59a86a168_2, local_t2p_l185_cf50a3ed13_3, local_t2p_l186_9ff616a9ae_4, local_t2p_l187_a8ac76b31e_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91"
    if not _by_value:
        local_t2p_l182_cadb927072_0 = local_t2p_l182_cadb927072_0._value if not local_t2p_l182_cadb927072_0._state else local_t2p_l182_cadb927072_0.get()
        local_t2p_l183_c8ce4b4dfb_1 = local_t2p_l183_c8ce4b4dfb_1._value if not local_t2p_l183_c8ce4b4dfb_1._state else local_t2p_l183_c8ce4b4dfb_1.get()
        local_t2p_l186_9ff616a9ae_4 = local_t2p_l186_9ff616a9ae_4._value if not local_t2p_l186_9ff616a9ae_4._state else local_t2p_l186_9ff616a9ae_4.get()
        local_t2p_l187_a8ac76b31e_5 = local_t2p_l187_a8ac76b31e_5._value if not local_t2p_l187_a8ac76b31e_5._state else local_t2p_l187_a8ac76b31e_5.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91, unit_15889def3e77, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91 = True
    try:
        value_7 = local_t2p_l186_9ff616a9ae_4
        value_8 = value_7.tag
        value_9 = value_8 != 0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l186_9ff616a9ae_4
            value_12 = value_11.tag
            value_13 = value_12 != 1
            value_10 = value_13
        value_14 = value_10
        if value_10:
            value_15 = local_t2p_l186_9ff616a9ae_4
            value_16 = local_t2p_l183_c8ce4b4dfb_1
            value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_15, value_16, True)
            value_18 = not (value_17)
            value_14 = value_18
        if value_14:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            raise _Return(value_19)
        else:
            pass
        local_t2p_l188_42f5e9db0d_19 = "Failed to execute 'structuredClone' on 'Window': "
        value_21 = local_t2p_l187_a8ac76b31e_5
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = len(value_22.cells)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = float(value_24)
        value_26 = value_25 == 0.0
        if value_26:
            value_27 = local_t2p_l188_42f5e9db0d_19
            value_28 = value_27 + "1 argument required, but only 0 present."
            value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_28, True)
            raise _Return(value_29)
        else:
            pass
        value_30 = local_t2p_l187_a8ac76b31e_5
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_30, 1.0, True)
        local_t2p_l189_8a5c294126_31 = value_31
        value_33 = local_t2p_l189_8a5c294126_31
        value_34 = value_33.tag
        value_35 = value_34 != 0
        value_36 = value_35
        if value_35:
            value_37 = local_t2p_l189_8a5c294126_31
            value_38 = value_37.tag
            value_39 = value_38 != 1
            value_36 = value_39
        if value_36:
            value_40 = local_t2p_l189_8a5c294126_31
            value_41 = value_40.tag
            value_42 = value_41 != 7
            if value_42:
                value_43 = local_t2p_l188_42f5e9db0d_19
                value_44 = value_43 + "Options cannot be converted to a dictionary."
                value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_44, True)
                raise _Return(value_45)
            else:
                pass
            value_46 = local_t2p_l189_8a5c294126_31
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "transfer", True)
            value_48 = value_47.tag
            value_49 = value_48 != 0
            if value_49:
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Window structuredClone transfer requires transferable ownership", True)
                raise _Return(value_50)
            else:
                pass
        else:
            pass
        value_51 = local_t2p_l187_a8ac76b31e_5
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_51, 0.0, True)
        value_53 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_ef7bdcafe0(state, value_52, True)
        local_t2p_l190_f685e4f0ec_53 = value_53
        value_55 = local_t2p_l190_f685e4f0ec_53
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
        value_58 = not (value_57)
        if value_58:
            value_59 = local_t2p_l182_cadb927072_0
            value_60 = local_t2p_l188_42f5e9db0d_19
            value_61 = local_t2p_l190_f685e4f0ec_53
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
            value_64 = value_60 + value_63
            value_65 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_59, "DataCloneError", value_64, True)
            raise _Thrown("_exception_e18b50ad06c684", value_65, True)
        else:
            pass
        value_66 = local_t2p_l190_f685e4f0ec_53
        if value_66 is None:
            raise PortableFault(1, None)
        value_67 = value_66._value if not value_66._state else value_66.get()
        value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
        value_69 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6(state, value_68, True)
        raise _Return(value_69)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_36f9f456fd = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_36f9f456fd(state, local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_36f9f456fd"
    if not _by_value:
        local_t2p_l365_dc11485d25_0 = local_t2p_l365_dc11485d25_0._value if not local_t2p_l365_dc11485d25_0._state else local_t2p_l365_dc11485d25_0.get()
        local_t2p_l366_a68c10f84e_1 = local_t2p_l366_a68c10f84e_1._value if not local_t2p_l366_a68c10f84e_1._state else local_t2p_l366_a68c10f84e_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_36f9f456fd, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_36f9f456fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_36f9f456fd = True
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l366_a68c10f84e_1
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_4 = value_6
        except PortableFault as value_7:
            value_3 = value_7
            value_4 = None
        value_8 = _Vector([], 0)
        local_t2p_l367_14d9630820_8 = _Cell(value_8)
        value_10 = local_t2p_l367_14d9630820_8
        value_11 = value_10
        if value_3 is not None:
            raise value_3
        value_4._cell(2).value = value_11
        local_t2p_l368_362cc58a57_11 = 0.0
        while True:
            value_13 = local_t2p_l368_362cc58a57_11
            value_14 = local_t2p_l365_dc11485d25_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l366_a68c10f84e_1
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = local_t2p_l365_dc11485d25_0
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l368_362cc58a57_11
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
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_23, value_31, True)
                if value_32:
                    value_33 = local_t2p_l368_362cc58a57_11
                    value_34 = value_33 + 1.0
                    local_t2p_l369_94f30f14f9_34 = value_34
                    while True:
                        value_36 = local_t2p_l369_94f30f14f9_34
                        value_37 = local_t2p_l365_dc11485d25_0
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37._value if not value_37._state else value_37.get()
                        value_39 = len(value_38.cells)
                        value_40 = int(value_39) & ((1 << 64) - 1)
                        value_41 = float(value_40)
                        value_42 = value_36 < value_41
                        value_43 = value_42
                        if not value_43:
                            break
                        try:
                            value_44 = None
                            try:
                                value_46 = local_t2p_l365_dc11485d25_0
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46._value if not value_46._state else value_46.get()
                                value_45 = value_47
                            except PortableFault as value_48:
                                value_44 = value_48
                                value_45 = None
                            value_49 = local_t2p_l369_94f30f14f9_34
                            value_50 = value_49 - 1.0
                            value_51 = value_50
                            if math.isnan(value_51):
                                value_51 = 0
                            elif math.isinf(value_51):
                                value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                            else:
                                value_51 = int(value_51)
                            value_52 = int(value_51) & ((1 << 64) - 1)
                            value_53 = local_t2p_l365_dc11485d25_0
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53._value if not value_53._state else value_53.get()
                            value_55 = local_t2p_l369_94f30f14f9_34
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
                            if value_44 is not None:
                                raise value_44
                            if value_52 < 0 or value_52 >= len(value_45.cells):
                                raise PortableFault(1, None)
                            value_45.cells[value_52].value = value_58
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_59 = local_t2p_l369_94f30f14f9_34
                            value_60 = value_59 + 1.0
                            local_t2p_l369_94f30f14f9_34 = value_60
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_61 = local_t2p_l365_dc11485d25_0
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61._value if not value_61._state else value_61.get()
                    value_63 = len(value_62.cells)
                    value_64 = int(value_63) & ((1 << 64) - 1)
                    value_65 = value_64 > 0
                    if value_65:
                        value_66 = local_t2p_l365_dc11485d25_0
                        value_67 = local_t2p_l365_dc11485d25_0
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67._value if not value_67._state else value_67.get()
                        value_69 = len(value_68.cells)
                        value_70 = int(value_69) & ((1 << 64) - 1)
                        value_71 = value_70 - 1
                        value_72 = int(value_71) & ((1 << 64) - 1)
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_73 = value_66._value if not value_66._state else value_66.get()
                        if value_72 < 0 or value_72 > len(value_73.cells):
                            raise PortableFault(1, None)
                        for value_74 in value_73.cells[value_72:]:
                            value_74.clear()
                        del value_73.cells[value_72:]
                    else:
                        pass
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_75 = local_t2p_l368_362cc58a57_11
                value_76 = value_75 + 1.0
                local_t2p_l368_362cc58a57_11 = value_76
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5b9020d6e7 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_5b9020d6e7(state, local_t2p_l597_1c17ea01e4_0, local_t2p_l598_9c43c683aa_1, local_t2p_l599_5709d435a3_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_5b9020d6e7"
    if not _by_value:
        local_t2p_l597_1c17ea01e4_0 = local_t2p_l597_1c17ea01e4_0._value if not local_t2p_l597_1c17ea01e4_0._state else local_t2p_l597_1c17ea01e4_0.get()
        local_t2p_l598_9c43c683aa_1 = local_t2p_l598_9c43c683aa_1._value if not local_t2p_l598_9c43c683aa_1._state else local_t2p_l598_9c43c683aa_1.get()
        local_t2p_l599_5709d435a3_2 = local_t2p_l599_5709d435a3_2._value if not local_t2p_l599_5709d435a3_2._state else local_t2p_l599_5709d435a3_2.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5b9020d6e7, unit_0aa4b586337d, unit_1b146fe98089, unit_1d66af220867, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5b9020d6e7:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_5 as unit_0aa4b586337d
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_d as unit_1d66af220867
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5b9020d6e7 = True
    try:
        value_4 = local_t2p_l597_1c17ea01e4_0
        value_5 = local_t2p_l598_9c43c683aa_1
        value_6 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_4, value_5, True, True)
        local_t2p_l600_fe6a3b0fe8_6 = value_6
        value_8 = _WeakMap(state._heap)
        local_t2p_l601_17bd24895f_8 = value_8
        local_t2p_l602_35ad8f350d_9 = 0.0
        while True:
            value_11 = local_t2p_l602_35ad8f350d_9
            value_12 = local_t2p_l599_5709d435a3_2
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
                value_19 = local_t2p_l602_35ad8f350d_9
                local_t2p_l603_659002e41b_19 = value_19
                value_21 = local_t2p_l600_fe6a3b0fe8_6
                value_22 = local_t2p_l598_9c43c683aa_1
                value_23 = value_22 + ".prototype"
                value_24 = local_t2p_l599_5709d435a3_2
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l603_659002e41b_19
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
                value_30 = local_t2p_l601_17bd24895f_8
                value_31 = _Cell(value_30)
                value_32 = local_t2p_l603_659002e41b_19
                value_33 = _Cell(value_32)
                def value_34(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_84fa732965(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_35 = capture0._value if not capture0._state else capture0.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture1._value if not capture1._state else capture1.get()
                        value_38 = _Cell(value_37)
                        return value_34(value_36, value_38)
                    return _Function(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_84fa732965, invoke, clone, state._function_code(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_84fa732965), (state, capture0, capture1,))
                value_39 = value_34(value_31, value_33)
                value_40 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_21, value_23, value_29, "get", value_39, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_41 = local_t2p_l602_35ad8f350d_9
                value_42 = value_41 + 1.0
                local_t2p_l602_35ad8f350d_9 = value_42
            except _Continue:
                continue
            except _Break:
                break
        value_43 = local_t2p_l600_fe6a3b0fe8_6
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l601_17bd24895f_8
        value_46 = _Cell(value_45)
        def value_47(capture0, capture1):
            def invoke(argument2):
                return unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2647522758(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_48 = capture0._value if not capture0._state else capture0.get()
                value_49 = _storage._copy_e18b50ad06c684(value_48, True)
                value_50 = _Cell(value_49)
                value_51 = capture1._value if not capture1._state else capture1.get()
                value_52 = _Cell(value_51)
                return value_47(value_50, value_52)
            return _Function(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2647522758, invoke, clone, state._function_code(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2647522758), (state, capture0, capture1,))
        value_53 = value_47(value_44, value_46)
        return value_53
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
