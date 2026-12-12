# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _reference_identity, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding
from pcc_web import _values as _storage
from pcc_js.units import text_units as unit_5a862511f9f3
def fn_pcc_web_semantics_browser_ascii_ts_jsBro_fd8f353653(state, local_t2p_l0_f2d30b3280_0) -> str:
    "Generated function: fn_pcc_web_semantics_browser_ascii_ts_jsBro_fd8f353653"
    value_2 = local_t2p_l0_f2d30b3280_0.get()
    value_3 = _Cell(value_2)
    value_4 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Unit_3c738b4fff(state, value_3)
    local_t2p_l1_135d58562b_4 = _Cell(value_4)
    value_6 = 0.0
    local_t2p_l2_2f5406a576_6 = _Cell(value_6)
    while True:
        value_8 = local_t2p_l2_2f5406a576_6.get()
        value_9 = local_t2p_l1_135d58562b_4.get()
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_8 < value_13
        if not value_14:
            break
        try:
            value_15 = local_t2p_l1_135d58562b_4.get()
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15.get()
            value_17 = local_t2p_l2_2f5406a576_6.get()
            value_18 = value_17
            if math.isnan(value_18):
                value_18 = 0
            elif math.isinf(value_18):
                value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
            else:
                value_18 = int(value_18)
            value_19 = int(value_18) & ((1 << 64) - 1)
            if value_19 < 0 or value_19 >= len(value_16.cells):
                raise PortableFault(1, None)
            value_20 = value_16.cells[value_19].get()
            value_21 = 65.0
            value_22 = value_20 >= value_21
            value_23 = value_22
            if value_22:
                value_24 = local_t2p_l1_135d58562b_4.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                value_26 = local_t2p_l2_2f5406a576_6.get()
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
                value_29 = value_25.cells[value_28].get()
                value_30 = 90.0
                value_31 = value_29 <= value_30
                value_23 = value_31
            if value_23:
                value_32 = None
                try:
                    value_34 = local_t2p_l1_135d58562b_4.get()
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    value_33 = value_35
                except PortableFault as value_36:
                    value_32 = value_36
                    value_33 = None
                value_37 = local_t2p_l2_2f5406a576_6.get()
                value_38 = value_37
                if math.isnan(value_38):
                    value_38 = 0
                elif math.isinf(value_38):
                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                else:
                    value_38 = int(value_38)
                value_39 = int(value_38) & ((1 << 64) - 1)
                value_40 = local_t2p_l1_135d58562b_4.get()
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                value_42 = local_t2p_l2_2f5406a576_6.get()
                value_43 = value_42
                if math.isnan(value_43):
                    value_43 = 0
                elif math.isinf(value_43):
                    value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                else:
                    value_43 = int(value_43)
                value_44 = int(value_43) & ((1 << 64) - 1)
                if value_44 < 0 or value_44 >= len(value_41.cells):
                    raise PortableFault(1, None)
                value_45 = value_41.cells[value_44].get()
                value_46 = 32.0
                value_47 = value_45 + value_46
                if value_32 is not None:
                    raise value_32
                if value_39 < 0 or value_39 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_33.cells[value_39].value = value_47
            else:
                pass
        except _Continue:
            pass
        except _Break:
            break
        try:
            value_48 = local_t2p_l2_2f5406a576_6.get()
            value_49 = 1.0
            value_50 = value_48 + value_49
            local_t2p_l2_2f5406a576_6.value = value_50
        except _Continue:
            continue
        except _Break:
            break
    value_51 = local_t2p_l1_135d58562b_4.get()
    value_52 = _Cell(value_51)
    value_53 = 0.0
    value_54 = _Cell(value_53)
    value_55 = local_t2p_l1_135d58562b_4.get()
    if value_55 is None:
        raise PortableFault(1, None)
    value_56 = value_55.get()
    value_57 = len(value_56.cells)
    value_58 = int(value_57) & ((1 << 64) - 1)
    value_59 = float(value_58)
    value_60 = _Cell(value_59)
    value_61 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Stri_642b9d4860(state, value_52, value_54, value_60)
    return value_61
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_web_semantics_browser_ascii_ts_jsBro_d5cf225457(state, local_t2p_l3_4724bf89c3_0) -> str:
    "Generated function: fn_pcc_web_semantics_browser_ascii_ts_jsBro_d5cf225457"
    value_2 = local_t2p_l3_4724bf89c3_0.get()
    value_3 = _Cell(value_2)
    value_4 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Unit_3c738b4fff(state, value_3)
    local_t2p_l4_683efe3e44_4 = _Cell(value_4)
    value_6 = 0.0
    local_t2p_l5_b0cb50bf84_6 = _Cell(value_6)
    while True:
        value_8 = local_t2p_l5_b0cb50bf84_6.get()
        value_9 = local_t2p_l4_683efe3e44_4.get()
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_8 < value_13
        if not value_14:
            break
        try:
            value_15 = local_t2p_l4_683efe3e44_4.get()
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15.get()
            value_17 = local_t2p_l5_b0cb50bf84_6.get()
            value_18 = value_17
            if math.isnan(value_18):
                value_18 = 0
            elif math.isinf(value_18):
                value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
            else:
                value_18 = int(value_18)
            value_19 = int(value_18) & ((1 << 64) - 1)
            if value_19 < 0 or value_19 >= len(value_16.cells):
                raise PortableFault(1, None)
            value_20 = value_16.cells[value_19].get()
            value_21 = 97.0
            value_22 = value_20 >= value_21
            value_23 = value_22
            if value_22:
                value_24 = local_t2p_l4_683efe3e44_4.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                value_26 = local_t2p_l5_b0cb50bf84_6.get()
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
                value_29 = value_25.cells[value_28].get()
                value_30 = 122.0
                value_31 = value_29 <= value_30
                value_23 = value_31
            if value_23:
                value_32 = None
                try:
                    value_34 = local_t2p_l4_683efe3e44_4.get()
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    value_33 = value_35
                except PortableFault as value_36:
                    value_32 = value_36
                    value_33 = None
                value_37 = local_t2p_l5_b0cb50bf84_6.get()
                value_38 = value_37
                if math.isnan(value_38):
                    value_38 = 0
                elif math.isinf(value_38):
                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                else:
                    value_38 = int(value_38)
                value_39 = int(value_38) & ((1 << 64) - 1)
                value_40 = local_t2p_l4_683efe3e44_4.get()
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                value_42 = local_t2p_l5_b0cb50bf84_6.get()
                value_43 = value_42
                if math.isnan(value_43):
                    value_43 = 0
                elif math.isinf(value_43):
                    value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                else:
                    value_43 = int(value_43)
                value_44 = int(value_43) & ((1 << 64) - 1)
                if value_44 < 0 or value_44 >= len(value_41.cells):
                    raise PortableFault(1, None)
                value_45 = value_41.cells[value_44].get()
                value_46 = 32.0
                value_47 = value_45 - value_46
                if value_32 is not None:
                    raise value_32
                if value_39 < 0 or value_39 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_33.cells[value_39].value = value_47
            else:
                pass
        except _Continue:
            pass
        except _Break:
            break
        try:
            value_48 = local_t2p_l5_b0cb50bf84_6.get()
            value_49 = 1.0
            value_50 = value_48 + value_49
            local_t2p_l5_b0cb50bf84_6.value = value_50
        except _Continue:
            continue
        except _Break:
            break
    value_51 = local_t2p_l4_683efe3e44_4.get()
    value_52 = _Cell(value_51)
    value_53 = 0.0
    value_54 = _Cell(value_53)
    value_55 = local_t2p_l4_683efe3e44_4.get()
    if value_55 is None:
        raise PortableFault(1, None)
    value_56 = value_55.get()
    value_57 = len(value_56.cells)
    value_58 = int(value_57) & ((1 << 64) - 1)
    value_59 = float(value_58)
    value_60 = _Cell(value_59)
    value_61 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Stri_642b9d4860(state, value_52, value_54, value_60)
    return value_61
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None
