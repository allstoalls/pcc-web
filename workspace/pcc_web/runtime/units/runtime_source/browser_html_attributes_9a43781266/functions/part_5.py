# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_html_attributes_ts_attrib_aca35efc8b(state, local_t2p_l100_b145b592de_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_attrib_aca35efc8b"
    if not _by_value:
        local_t2p_l100_b145b592de_0 = local_t2p_l100_b145b592de_0._value if not local_t2p_l100_b145b592de_0._state else local_t2p_l100_b145b592de_0.get()
    try:
        value_2 = local_t2p_l100_b145b592de_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
        value_5 = value_4 == ""
        if value_5:
            value_7 = local_t2p_l100_b145b592de_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
            value_6 = value_9
        else:
            value_10 = local_t2p_l100_b145b592de_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[3].get() if value_11._addressed & (1 << 3) else value_11._fields[3])
            value_13 = value_12 + ":"
            value_14 = local_t2p_l100_b145b592de_0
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

def fn_t2p_rt_browser_html_attributes_ts_t2p_st_b86a2554fa(state, local_t2p_l340_8671252379_0, local_t2p_l341_e05c5baa67_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_b86a2554fa"
    if not _by_value:
        local_t2p_l340_8671252379_0 = local_t2p_l340_8671252379_0._value if not local_t2p_l340_8671252379_0._state else local_t2p_l340_8671252379_0.get()
        local_t2p_l341_e05c5baa67_1 = local_t2p_l341_e05c5baa67_1._value if not local_t2p_l341_e05c5baa67_1._state else local_t2p_l341_e05c5baa67_1.get()
    try:
        value_3 = _Vector([], 0)
        local_t2p_l342_b343c6b969_3 = _Cell(value_3)
        value_5 = local_t2p_l342_b343c6b969_3
        value_6 = value_5
        local_t2p_l343_a5205c3b57_6 = value_6
        local_t2p_l344_14dfc5db96_7 = 0.0
        while True:
            value_9 = local_t2p_l344_14dfc5db96_7
            value_10 = local_t2p_l340_8671252379_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_9 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l343_a5205c3b57_6
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l344_14dfc5db96_7
                local_t2p_l345_3f7dd99a61_23 = value_23
                value_25 = local_t2p_l345_3f7dd99a61_23
                value_26 = value_25 == 0.0
                if value_26:
                    value_27 = "0"
                else:
                    value_28 = local_t2p_l345_3f7dd99a61_23
                    value_29 = _t2p_float_text(value_28, 64, "Decimal")
                    value_27 = value_29
                value_30 = value_27
                value_31 = "" + value_30
                value_32 = value_22.capacity
                try:
                    value_22.cells.append(_Cell(value_31))
                    value_33 = len(value_22.cells)
                    value_22.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                    if value_22.capacity != value_32:
                        value_22.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_34 = local_t2p_l344_14dfc5db96_7
                value_35 = value_34 + 1.0
                local_t2p_l344_14dfc5db96_7 = value_35
            except _Continue:
                continue
            except _Break:
                break
        value_36 = local_t2p_l341_e05c5baa67_1
        value_37 = not (value_36)
        if value_37:
            local_t2p_l346_6915abd1f2_37 = 0.0
            while True:
                value_39 = local_t2p_l346_6915abd1f2_37
                value_40 = local_t2p_l340_8671252379_0
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[8].get() if value_43._addressed & (1 << 8) else value_43._fields[8])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = len(value_45.cells)
                value_47 = int(value_46) & ((1 << 64) - 1)
                value_48 = float(value_47)
                value_49 = value_39 < value_48
                value_50 = value_49
                if not value_50:
                    break
                try:
                    value_51 = local_t2p_l343_a5205c3b57_6
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = local_t2p_l340_8671252379_0
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = (value_56._fields[8].get() if value_56._addressed & (1 << 8) else value_56._fields[8])
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = local_t2p_l346_6915abd1f2_37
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
                    value_63 = fn_t2p_rt_browser_html_attributes_ts_attrib_aca35efc8b(state, value_62, True)
                    value_64 = value_52.capacity
                    try:
                        value_52.cells.append(_Cell(value_63))
                        value_65 = len(value_52.cells)
                        value_52.capacity = value_64 if value_65 <= value_64 else max(value_65, max(1, value_64 * 2))
                        if value_52.capacity != value_64:
                            value_52.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_66 = local_t2p_l346_6915abd1f2_37
                    value_67 = value_66 + 1.0
                    local_t2p_l346_6915abd1f2_37 = value_67
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_68 = local_t2p_l343_a5205c3b57_6
        return value_68
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
