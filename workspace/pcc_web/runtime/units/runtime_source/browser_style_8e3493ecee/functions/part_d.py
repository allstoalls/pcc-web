# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_namedValue_10027_253a800ef9 = False
def fn_t2p_rt_browser_style_ts_namedValue_10027_253a800ef9(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_namedValue_10027_253a800ef9"
    if not _by_value:
        local_t2p_l105_94afa48e74_0 = local_t2p_l105_94afa48e74_0._value if not local_t2p_l105_94afa48e74_0._state else local_t2p_l105_94afa48e74_0.get()
        local_t2p_l106_ce297db04e_1 = local_t2p_l106_ce297db04e_1._value if not local_t2p_l106_ce297db04e_1._state else local_t2p_l106_ce297db04e_1.get()
    global _linked_fn_t2p_rt_browser_style_ts_namedValue_10027_253a800ef9, unit_6246d272c105, unit_ec3a391ded23
    if not _linked_fn_t2p_rt_browser_style_ts_namedValue_10027_253a800ef9:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        _linked_fn_t2p_rt_browser_style_ts_namedValue_10027_253a800ef9 = True
    try:
        value_3 = local_t2p_l106_ce297db04e_1
        value_4 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_gridAxis_1955____f6f21b95ae(state, value_3, True)
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l106_ce297db04e_1
            value_7 = value_6 == "grid-area"
            value_5 = value_7
        if value_5:
            value_8 = local_t2p_l105_94afa48e74_0
            value_9 = local_t2p_l106_ce297db04e_1
            value_10 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_placement_2524___03cd137729(state, value_8, value_9, False, True)
            local_t2p_l107_4e12ac27c8_10 = value_10
            value_12 = local_t2p_l107_4e12ac27c8_10
            value_13 = value_12 == ""
            if value_13:
                value_15 = local_t2p_l105_94afa48e74_0
                value_16 = local_t2p_l106_ce297db04e_1
                value_17 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_placement_2524___03cd137729(state, value_15, value_16, True, True)
                value_14 = value_17
            else:
                value_18 = local_t2p_l107_4e12ac27c8_10
                value_14 = value_18
            return value_14
        else:
            pass
        local_t2p_l108_d9cd7b3475_18 = ""
        local_t2p_l109_9cb708f1bd_19 = ""
        local_t2p_l110_ea352cdc7a_20 = 0.0
        while True:
            value_22 = local_t2p_l110_ea352cdc7a_20
            value_23 = local_t2p_l105_94afa48e74_0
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
                value_30 = local_t2p_l105_94afa48e74_0
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = local_t2p_l110_ea352cdc7a_20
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
                value_35 = value_31.cells[value_34]
                value_35 = value_35._value if not value_35._state else value_35.get()
                local_t2p_l111_90fcc95819_35 = value_35
                value_37 = local_t2p_l111_90fcc95819_35
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                value_40 = local_t2p_l106_ce297db04e_1
                value_41 = value_39 == value_40
                if value_41:
                    value_42 = local_t2p_l111_90fcc95819_35
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                    return value_44
                else:
                    pass
                value_45 = local_t2p_l111_90fcc95819_35
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                value_48 = value_47 == "overflow-x"
                if value_48:
                    value_49 = local_t2p_l111_90fcc95819_35
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                    local_t2p_l108_d9cd7b3475_18 = value_51
                else:
                    pass
                value_52 = local_t2p_l111_90fcc95819_35
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                value_55 = value_54 == "overflow-y"
                if value_55:
                    value_56 = local_t2p_l111_90fcc95819_35
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56._value if not value_56._state else value_56.get()
                    value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                    local_t2p_l109_9cb708f1bd_19 = value_58
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_59 = local_t2p_l110_ea352cdc7a_20
                value_60 = value_59 + 1.0
                local_t2p_l110_ea352cdc7a_20 = value_60
            except _Continue:
                continue
            except _Break:
                break
        value_61 = local_t2p_l106_ce297db04e_1
        value_62 = value_61 == "overflow"
        value_63 = value_62
        if value_62:
            value_64 = local_t2p_l108_d9cd7b3475_18
            value_65 = value_64 != ""
            value_63 = value_65
        value_66 = value_63
        if value_63:
            value_67 = local_t2p_l109_9cb708f1bd_19
            value_68 = value_67 != ""
            value_66 = value_68
        if value_66:
            value_70 = local_t2p_l108_d9cd7b3475_18
            value_71 = local_t2p_l109_9cb708f1bd_19
            value_72 = value_70 == value_71
            if value_72:
                value_74 = local_t2p_l108_d9cd7b3475_18
                value_73 = value_74
            else:
                value_75 = local_t2p_l108_d9cd7b3475_18
                value_76 = value_75 + " "
                value_77 = local_t2p_l109_9cb708f1bd_19
                value_78 = value_76 + value_77
                value_73 = value_78
            value_69 = value_73
        else:
            value_69 = ""
        return value_69
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_style_ts_t2p_static_fn_36_c5dd6f45e0(state, local_t2p_l602_35ad8f350d_0, local_t2p_l603_659002e41b_1, local_t2p_l604_5c73495b6a_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_36_c5dd6f45e0"
    if not _by_value:
        local_t2p_l602_35ad8f350d_0 = local_t2p_l602_35ad8f350d_0._value if not local_t2p_l602_35ad8f350d_0._state else local_t2p_l602_35ad8f350d_0.get()
        local_t2p_l603_659002e41b_1 = local_t2p_l603_659002e41b_1._value if not local_t2p_l603_659002e41b_1._state else local_t2p_l603_659002e41b_1.get()
    try:
        value_4 = local_t2p_l602_35ad8f350d_0
        value_5 = local_t2p_l603_659002e41b_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5, "scroll-padding-bottom")
        return value_6
        return None
    except _Return as returned:
        return returned.value
