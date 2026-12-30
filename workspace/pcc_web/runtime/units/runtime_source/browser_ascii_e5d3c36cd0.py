# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe = False
def fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe, unit_04ccfbf313c6
    if not _linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe:
        from pcc_js.runtime.units.runtime_source import text_units_9dae19c505 as unit_04ccfbf313c6
        _linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16Units_259____d78b651a03(state, value_2, True)
        local_t2p_l1_135d58562b_3 = value_3
        local_t2p_l2_2f5406a576_4 = 0.0
        while True:
            value_6 = local_t2p_l2_2f5406a576_4
            value_7 = local_t2p_l1_135d58562b_3
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_6 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l1_135d58562b_3
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = local_t2p_l2_2f5406a576_4
                value_17 = value_16
                if math.isnan(value_17):
                    value_17 = 0
                elif math.isinf(value_17):
                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                else:
                    value_17 = int(value_17)
                value_18 = int(value_17) & ((1 << 64) - 1)
                if value_18 < 0 or value_18 >= len(value_15.cells):
                    raise PortableFault(1, None)
                value_19 = value_15.cells[value_18]
                value_19 = value_19._value if not value_19._state else value_19.get()
                value_20 = value_19 >= 65.0
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l1_135d58562b_3
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_24 = local_t2p_l2_2f5406a576_4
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
                    value_28 = value_27 <= 90.0
                    value_21 = value_28
                if value_21:
                    value_29 = None
                    try:
                        value_31 = local_t2p_l1_135d58562b_3
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31._value if not value_31._state else value_31.get()
                        value_30 = value_32
                    except PortableFault as value_33:
                        value_29 = value_33
                        value_30 = None
                    value_34 = local_t2p_l2_2f5406a576_4
                    value_35 = value_34
                    if math.isnan(value_35):
                        value_35 = 0
                    elif math.isinf(value_35):
                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                    else:
                        value_35 = int(value_35)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    value_37 = local_t2p_l1_135d58562b_3
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = local_t2p_l2_2f5406a576_4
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
                    value_42 = value_38.cells[value_41]
                    value_42 = value_42._value if not value_42._state else value_42.get()
                    value_43 = value_42 + 32.0
                    if value_29 is not None:
                        raise value_29
                    if value_36 < 0 or value_36 >= len(value_30.cells):
                        raise PortableFault(1, None)
                    value_30.cells[value_36].value = value_43
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l2_2f5406a576_4
                value_45 = value_44 + 1.0
                local_t2p_l2_2f5406a576_4 = value_45
            except _Continue:
                continue
            except _Break:
                break
        value_46 = local_t2p_l1_135d58562b_3
        value_47 = local_t2p_l1_135d58562b_3
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = len(value_48.cells)
        value_50 = int(value_49) & ((1 << 64) - 1)
        value_51 = float(value_50)
        value_52 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16String_345____58710a00e5(state, value_46, 0.0, value_51, True)
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba = False
def fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba(state, local_t2p_l3_4724bf89c3_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
    global _linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba, unit_04ccfbf313c6
    if not _linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba:
        from pcc_js.runtime.units.runtime_source import text_units_9dae19c505 as unit_04ccfbf313c6
        _linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba = True
    try:
        value_2 = local_t2p_l3_4724bf89c3_0
        value_3 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16Units_259____d78b651a03(state, value_2, True)
        local_t2p_l4_683efe3e44_3 = value_3
        local_t2p_l5_b0cb50bf84_4 = 0.0
        while True:
            value_6 = local_t2p_l5_b0cb50bf84_4
            value_7 = local_t2p_l4_683efe3e44_3
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_6 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l4_683efe3e44_3
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = local_t2p_l5_b0cb50bf84_4
                value_17 = value_16
                if math.isnan(value_17):
                    value_17 = 0
                elif math.isinf(value_17):
                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                else:
                    value_17 = int(value_17)
                value_18 = int(value_17) & ((1 << 64) - 1)
                if value_18 < 0 or value_18 >= len(value_15.cells):
                    raise PortableFault(1, None)
                value_19 = value_15.cells[value_18]
                value_19 = value_19._value if not value_19._state else value_19.get()
                value_20 = value_19 >= 97.0
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l4_683efe3e44_3
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_24 = local_t2p_l5_b0cb50bf84_4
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
                    value_28 = value_27 <= 122.0
                    value_21 = value_28
                if value_21:
                    value_29 = None
                    try:
                        value_31 = local_t2p_l4_683efe3e44_3
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31._value if not value_31._state else value_31.get()
                        value_30 = value_32
                    except PortableFault as value_33:
                        value_29 = value_33
                        value_30 = None
                    value_34 = local_t2p_l5_b0cb50bf84_4
                    value_35 = value_34
                    if math.isnan(value_35):
                        value_35 = 0
                    elif math.isinf(value_35):
                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                    else:
                        value_35 = int(value_35)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    value_37 = local_t2p_l4_683efe3e44_3
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = local_t2p_l5_b0cb50bf84_4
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
                    value_42 = value_38.cells[value_41]
                    value_42 = value_42._value if not value_42._state else value_42.get()
                    value_43 = value_42 - 32.0
                    if value_29 is not None:
                        raise value_29
                    if value_36 < 0 or value_36 >= len(value_30.cells):
                        raise PortableFault(1, None)
                    value_30.cells[value_36].value = value_43
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l5_b0cb50bf84_4
                value_45 = value_44 + 1.0
                local_t2p_l5_b0cb50bf84_4 = value_45
            except _Continue:
                continue
            except _Break:
                break
        value_46 = local_t2p_l4_683efe3e44_3
        value_47 = local_t2p_l4_683efe3e44_3
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = len(value_48.cells)
        value_50 = int(value_49) & ((1 << 64) - 1)
        value_51 = float(value_50)
        value_52 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16String_345____58710a00e5(state, value_46, 0.0, value_51, True)
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
