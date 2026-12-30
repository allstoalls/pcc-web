# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    _leaf_result = None
    value_3 = local_t2p_l1_135d58562b_1
    value_4 = "Failed to execute '" + value_3
    value_5 = value_4 + "' on '"
    value_6 = local_t2p_l0_f2d30b3280_0
    value_7 = value_5 + value_6
    value_8 = value_7 + "': "
    _leaf_result = value_8
    return _leaf_result

_linked_fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613 = False
def fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, local_t2p_l4_683efe3e44_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
        local_t2p_l4_683efe3e44_2 = local_t2p_l4_683efe3e44_2._value if not local_t2p_l4_683efe3e44_2._state else local_t2p_l4_683efe3e44_2.get()
    global _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613 = True
    try:
        value_4 = local_t2p_l2_2f5406a576_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = local_t2p_l3_4724bf89c3_1
        value_10 = value_8 < value_9
        if value_10:
            value_11 = local_t2p_l4_683efe3e44_2
            value_12 = local_t2p_l3_4724bf89c3_1
            local_t2p_l5_b0cb50bf84_12 = value_12
            value_14 = local_t2p_l5_b0cb50bf84_12
            value_15 = value_14 == 0.0
            if value_15:
                value_16 = "0"
            else:
                value_17 = local_t2p_l5_b0cb50bf84_12
                value_18 = _t2p_float_text(value_17, 64, "Decimal")
                value_16 = value_18
            value_19 = value_16
            value_20 = value_11 + value_19
            value_21 = local_t2p_l3_4724bf89c3_1
            value_22 = value_21 == 1.0
            if value_22:
                value_23 = " argument required"
            else:
                value_23 = " arguments required"
            value_24 = value_20 + value_23
            value_25 = value_24 + ", but only "
            value_26 = local_t2p_l2_2f5406a576_0
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = len(value_27.cells)
            value_29 = int(value_28) & ((1 << 64) - 1)
            value_30 = float(value_29)
            local_t2p_l6_67104717c4_30 = value_30
            value_32 = local_t2p_l6_67104717c4_30
            value_33 = value_32 == 0.0
            if value_33:
                value_34 = "0"
            else:
                value_35 = local_t2p_l6_67104717c4_30
                value_36 = _t2p_float_text(value_35, 64, "Decimal")
                value_34 = value_36
            value_37 = value_34
            value_38 = value_25 + value_37
            value_39 = value_38 + " present."
            value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_39, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90 = False
def fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
    global _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90 = True
    try:
        value_3 = local_t2p_l7_cf2c831fd4_0
        value_4 = local_t2p_l8_73d7c64049_1
        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755(state, value_3, "string", value_4, True)
        local_t2p_l9_48b1474cb7_5 = value_5
        value_7 = local_t2p_l9_48b1474cb7_5
        value_8 = value_7.tag
        value_9 = value_8 == 6
        if value_9:
            value_10 = local_t2p_l8_73d7c64049_1
            value_11 = value_10 + "Cannot convert a Symbol value to a string"
            value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11, True)
            return ""
        else:
            pass
        value_13 = local_t2p_l9_48b1474cb7_5
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_13, True)
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb = False
def fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb(state, local_t2p_l10_bfb1783f2d_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
    global _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb, unit_3e8550d7330a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb = True
    try:
        value_2 = local_t2p_l10_bfb1783f2d_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l11_3de17e38ad_5 = _Cell(value_5)
        value_7 = local_t2p_l11_3de17e38ad_5
        value_8 = value_7
        local_t2p_l12_ce5cecb714_8 = value_8
        value_10 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domAsciiA_b4c43201e3(state)
        local_t2p_l13_7c5e0b83ce_10 = value_10
        value_12 = local_t2p_l12_ce5cecb714_8
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = len(value_13.cells)
        value_15 = int(value_14) & ((1 << 64) - 1)
        value_16 = float(value_15)
        value_17 = value_16 == 0.0
        if value_17:
            return False
        else:
            pass
        local_t2p_l14_1e0578a88a_17 = 0.0
        while True:
            value_19 = local_t2p_l14_1e0578a88a_17
            value_20 = local_t2p_l12_ce5cecb714_8
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_19 < value_24
            value_26 = value_25
            if not value_26:
                break
            try:
                value_27 = local_t2p_l12_ce5cecb714_8
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l14_1e0578a88a_17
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
                value_33 = value_32 > 127.0
                if value_33:
                    value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: non-ASCII attribute name validation needs the original browser profile", True)
                    return False
                else:
                    pass
                value_35 = local_t2p_l13_7c5e0b83ce_10
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = local_t2p_l12_ce5cecb714_8
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = local_t2p_l14_1e0578a88a_17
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
                value_43 = value_42
                if math.isnan(value_43):
                    value_43 = 0
                elif math.isinf(value_43):
                    value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                else:
                    value_43 = int(value_43)
                value_44 = int(value_43) & ((1 << 64) - 1)
                if value_44 < 0 or value_44 >= len(value_36.cells):
                    raise PortableFault(1, None)
                value_45 = value_36.cells[value_44]
                value_45 = value_45._value if not value_45._state else value_45.get()
                value_46 = not (value_45)
                if value_46:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_47 = local_t2p_l14_1e0578a88a_17
                value_48 = value_47 + 1.0
                local_t2p_l14_1e0578a88a_17 = value_48
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f = False
def fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f(state, local_t2p_l15_c11a0aeb31_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
    global _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f, unit_3e8550d7330a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f = True
    try:
        value_2 = local_t2p_l15_c11a0aeb31_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l16_0ee134e0ea_5 = _Cell(value_5)
        value_7 = local_t2p_l16_0ee134e0ea_5
        value_8 = value_7
        local_t2p_l17_abcbcd630c_8 = value_8
        value_10 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domAsciiT_cff186b4b8(state)
        local_t2p_l18_8601e4b9fd_10 = value_10
        value_12 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domAsciiT_6f5f384871(state)
        local_t2p_l19_4c1a73dcb3_12 = value_12
        value_14 = local_t2p_l17_abcbcd630c_8
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = len(value_15.cells)
        value_17 = int(value_16) & ((1 << 64) - 1)
        value_18 = float(value_17)
        value_19 = value_18 == 0.0
        if value_19:
            return False
        else:
            pass
        local_t2p_l20_414de710bd_19 = 0.0
        while True:
            value_21 = local_t2p_l20_414de710bd_19
            value_22 = local_t2p_l17_abcbcd630c_8
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_21 < value_26
            value_28 = value_27
            if not value_28:
                break
            try:
                value_29 = local_t2p_l17_abcbcd630c_8
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = local_t2p_l20_414de710bd_19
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
                value_34 = value_30.cells[value_33]
                value_34 = value_34._value if not value_34._state else value_34.get()
                value_35 = value_34 > 127.0
                if value_35:
                    value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: non-ASCII element name validation needs the original browser profile", True)
                    return False
                else:
                    pass
                value_37 = local_t2p_l20_414de710bd_19
                value_38 = value_37 == 0.0
                if value_38:
                    value_40 = local_t2p_l18_8601e4b9fd_10
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = local_t2p_l17_abcbcd630c_8
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = local_t2p_l20_414de710bd_19
                    value_45 = value_44
                    if math.isnan(value_45):
                        value_45 = 0
                    elif math.isinf(value_45):
                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                    else:
                        value_45 = int(value_45)
                    value_46 = int(value_45) & ((1 << 64) - 1)
                    if value_46 < 0 or value_46 >= len(value_43.cells):
                        raise PortableFault(1, None)
                    value_47 = value_43.cells[value_46]
                    value_47 = value_47._value if not value_47._state else value_47.get()
                    value_48 = value_47
                    if math.isnan(value_48):
                        value_48 = 0
                    elif math.isinf(value_48):
                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                    else:
                        value_48 = int(value_48)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    if value_49 < 0 or value_49 >= len(value_41.cells):
                        raise PortableFault(1, None)
                    value_50 = value_41.cells[value_49]
                    value_50 = value_50._value if not value_50._state else value_50.get()
                    value_39 = value_50
                else:
                    value_51 = local_t2p_l19_4c1a73dcb3_12
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = local_t2p_l17_abcbcd630c_8
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = local_t2p_l20_414de710bd_19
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
                    value_59 = value_58
                    if math.isnan(value_59):
                        value_59 = 0
                    elif math.isinf(value_59):
                        value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                    else:
                        value_59 = int(value_59)
                    value_60 = int(value_59) & ((1 << 64) - 1)
                    if value_60 < 0 or value_60 >= len(value_52.cells):
                        raise PortableFault(1, None)
                    value_61 = value_52.cells[value_60]
                    value_61 = value_61._value if not value_61._state else value_61.get()
                    value_39 = value_61
                value_62 = not (value_39)
                if value_62:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_63 = local_t2p_l20_414de710bd_19
                value_64 = value_63 + 1.0
                local_t2p_l20_414de710bd_19 = value_64
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
