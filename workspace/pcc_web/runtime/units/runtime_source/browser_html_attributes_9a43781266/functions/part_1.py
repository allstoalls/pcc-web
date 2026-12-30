# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_html_attributes_ts_collap_d17b64a1be(state, local_t2p_l7_cf2c831fd4_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_collap_d17b64a1be"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
    try:
        value_2 = local_t2p_l7_cf2c831fd4_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l8_73d7c64049_5 = _Cell(value_5)
        value_7 = local_t2p_l8_73d7c64049_5
        value_8 = value_7
        local_t2p_l9_48b1474cb7_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l10_bfb1783f2d_10 = _Cell(value_10)
        value_12 = local_t2p_l10_bfb1783f2d_10
        value_13 = value_12
        local_t2p_l11_3de17e38ad_13 = value_13
        local_t2p_l12_ce5cecb714_14 = False
        local_t2p_l13_7c5e0b83ce_15 = 0.0
        while True:
            value_17 = local_t2p_l13_7c5e0b83ce_15
            value_18 = local_t2p_l9_48b1474cb7_8
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_17 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l9_48b1474cb7_8
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l13_7c5e0b83ce_15
                value_28 = value_27
                if math.isnan(value_28):
                    value_28 = 0
                elif math.isinf(value_28):
                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                else:
                    value_28 = int(value_28)
                value_29 = int(value_28) & ((1 << 64) - 1)
                if value_29 < 0 or value_29 >= len(value_26.cells):
                    raise PortableFault(1, None)
                value_30 = value_26.cells[value_29]
                value_30 = value_30._value if not value_30._state else value_30.get()
                local_t2p_l14_1e0578a88a_30 = value_30
                value_32 = local_t2p_l14_1e0578a88a_30
                value_33 = value_32 == 9.0
                value_34 = value_33
                if not value_33:
                    value_35 = local_t2p_l14_1e0578a88a_30
                    value_36 = value_35 == 10.0
                    value_34 = value_36
                value_37 = value_34
                if not value_34:
                    value_38 = local_t2p_l14_1e0578a88a_30
                    value_39 = value_38 == 12.0
                    value_37 = value_39
                value_40 = value_37
                if not value_37:
                    value_41 = local_t2p_l14_1e0578a88a_30
                    value_42 = value_41 == 13.0
                    value_40 = value_42
                value_43 = value_40
                if not value_40:
                    value_44 = local_t2p_l14_1e0578a88a_30
                    value_45 = value_44 == 32.0
                    value_43 = value_45
                if value_43:
                    value_46 = local_t2p_l11_3de17e38ad_13
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = len(value_47.cells)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    value_50 = float(value_49)
                    value_51 = value_50 != 0.0
                    local_t2p_l12_ce5cecb714_14 = value_51
                    raise _Continue()
                else:
                    pass
                value_52 = local_t2p_l12_ce5cecb714_14
                if value_52:
                    value_53 = local_t2p_l11_3de17e38ad_13
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = value_54.capacity
                    try:
                        value_54.cells.append(_Cell(32.0))
                        value_56 = len(value_54.cells)
                        value_54.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                        if value_54.capacity != value_55:
                            value_54.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
                local_t2p_l12_ce5cecb714_14 = False
                value_57 = local_t2p_l11_3de17e38ad_13
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = local_t2p_l14_1e0578a88a_30
                value_60 = value_58.capacity
                try:
                    value_58.cells.append(_Cell(value_59))
                    value_61 = len(value_58.cells)
                    value_58.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                    if value_58.capacity != value_60:
                        value_58.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_62 = local_t2p_l13_7c5e0b83ce_15
                value_63 = value_62 + 1.0
                local_t2p_l13_7c5e0b83ce_15 = value_63
            except _Continue:
                continue
            except _Break:
                break
        value_64 = local_t2p_l11_3de17e38ad_13
        if value_64 is None:
            raise PortableFault(1, None)
        value_65 = value_64._value if not value_64._state else value_64.get()
        value_66 = 0.0
        if math.isnan(value_66):
            value_66 = 0
        elif math.isinf(value_66):
            value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
        else:
            value_66 = int(value_66)
        value_67 = int(value_66) & ((1 << 64) - 1)
        value_68 = local_t2p_l11_3de17e38ad_13
        if value_68 is None:
            raise PortableFault(1, None)
        value_69 = value_68._value if not value_68._state else value_68.get()
        value_70 = len(value_69.cells)
        value_71 = int(value_70) & ((1 << 64) - 1)
        value_72 = float(value_71)
        value_73 = value_72
        if math.isnan(value_73):
            value_73 = 0
        elif math.isinf(value_73):
            value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
        else:
            value_73 = int(value_73)
        value_74 = int(value_73) & ((1 << 64) - 1)
        if value_67 < 0 or value_74 < value_67 or value_74 > len(value_65.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_75 = bytearray()
        for value_76 in range(value_67, value_74):
            value_77 = value_65.cells[value_76]
            value_77 = value_77._value if not value_77._state else value_77.get()
            if not (0 <= value_77 <= 65535) or int(value_77) != value_77:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_78 = int(value_77)
            value_75.append(value_78 & 255)
            value_75.append(value_78 >> 8)
        try:
            value_79 = value_75.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_79
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e"
    if not _by_value:
        local_t2p_l165_e9f40e69ab_0 = local_t2p_l165_e9f40e69ab_0._value if not local_t2p_l165_e9f40e69ab_0._state else local_t2p_l165_e9f40e69ab_0.get()
        local_t2p_l166_17780fbaaa_1 = local_t2p_l166_17780fbaaa_1._value if not local_t2p_l166_17780fbaaa_1._state else local_t2p_l166_17780fbaaa_1.get()
        local_t2p_l167_539316a31d_2 = local_t2p_l167_539316a31d_2._value if not local_t2p_l167_539316a31d_2._state else local_t2p_l167_539316a31d_2.get()
        local_t2p_l168_b0cb593167_3 = local_t2p_l168_b0cb593167_3._value if not local_t2p_l168_b0cb593167_3._state else local_t2p_l168_b0cb593167_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e, unit_557cc4ea44b0, unit_978244ecfe9e, unit_bc6bfd611a40, unit_c234f01b7e3f, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e = True
    try:
        value_5 = local_t2p_l167_539316a31d_2
        value_6 = value_5.tag
        value_7 = value_6 != 4
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: DOMStringMap symbol assignment needs expando storage", True)
            raise _Return(None)
        else:
            pass
        value_9 = local_t2p_l168_b0cb593167_3
        value_10 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_9, "Failed to set a named property on 'DOMStringMap': ", True)
        local_t2p_l169_cfb1510321_10 = value_10
        value_12 = local_t2p_l167_539316a31d_2
        if value_12.tag != 4:
            raise PortableFault(1, None)
        value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
        value_14 = unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_dataNa_4d5b21dbe2(state, value_13, True)
        local_t2p_l170_ee05324780_14 = value_14
        value_16 = local_t2p_l170_ee05324780_14
        value_17 = value_16 == ""
        if value_17:
            value_18 = local_t2p_l165_e9f40e69ab_0
            value_19 = local_t2p_l167_539316a31d_2
            if value_19.tag != 4:
                raise PortableFault(1, None)
            value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
            value_21 = "Failed to set a named property '" + value_20
            value_22 = value_21 + "' on 'DOMStringMap': '"
            value_23 = local_t2p_l167_539316a31d_2
            if value_23.tag != 4:
                raise PortableFault(1, None)
            value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
            value_25 = value_22 + value_24
            value_26 = value_25 + "' is not a valid property name."
            value_27 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_18, "SyntaxError", value_26, True)
            raise _Thrown("_exception_e18b50ad06c684", value_27, True)
        else:
            pass
        value_28 = local_t2p_l170_ee05324780_14
        value_29 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb(state, value_28, True)
        value_30 = not (value_29)
        if value_30:
            value_31 = local_t2p_l165_e9f40e69ab_0
            value_32 = local_t2p_l170_ee05324780_14
            value_33 = "Invalid data attribute name: " + value_32
            value_34 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_31, "InvalidCharacterError", value_33, True)
            raise _Thrown("_exception_e18b50ad06c684", value_34, True)
        else:
            pass
        value_35 = local_t2p_l165_e9f40e69ab_0
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
        value_38 = local_t2p_l166_17780fbaaa_1
        value_39 = local_t2p_l170_ee05324780_14
        value_40 = local_t2p_l169_cfb1510321_10
        value_41 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_37, value_38, value_39, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af(state, local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1, local_t2p_l217_b4ca42f6f8_2, local_t2p_l218_d0778f7314_3, local_t2p_l219_02df5149c4_4, local_t2p_l220_e44eb8cb0e_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af"
    if not _by_value:
        local_t2p_l215_d22d0faa12_0 = local_t2p_l215_d22d0faa12_0._value if not local_t2p_l215_d22d0faa12_0._state else local_t2p_l215_d22d0faa12_0.get()
        local_t2p_l216_8c17a7d239_1 = local_t2p_l216_8c17a7d239_1._value if not local_t2p_l216_8c17a7d239_1._state else local_t2p_l216_8c17a7d239_1.get()
        local_t2p_l217_b4ca42f6f8_2 = local_t2p_l217_b4ca42f6f8_2._value if not local_t2p_l217_b4ca42f6f8_2._state else local_t2p_l217_b4ca42f6f8_2.get()
        local_t2p_l218_d0778f7314_3 = local_t2p_l218_d0778f7314_3._value if not local_t2p_l218_d0778f7314_3._state else local_t2p_l218_d0778f7314_3.get()
        local_t2p_l219_02df5149c4_4 = local_t2p_l219_02df5149c4_4._value if not local_t2p_l219_02df5149c4_4._state else local_t2p_l219_02df5149c4_4.get()
        local_t2p_l220_e44eb8cb0e_5 = local_t2p_l220_e44eb8cb0e_5._value if not local_t2p_l220_e44eb8cb0e_5._state else local_t2p_l220_e44eb8cb0e_5.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af = True
    try:
        value_7 = local_t2p_l216_8c17a7d239_1
        value_8 = local_t2p_l219_02df5149c4_4
        if value_7 is None:
            raise PortableFault(1, None)
        value_9 = value_7.invoke(value_8)
        local_t2p_l221_d6c300ab65_9 = value_9
        value_11 = local_t2p_l220_e44eb8cb0e_5
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        value_16 = value_15 == 0.0
        if value_16:
            value_17 = local_t2p_l217_b4ca42f6f8_2
            value_18 = "Failed to set the '" + value_17
            value_19 = value_18 + "' property on 'HTMLMetaElement': 1 argument required, but only 0 present."
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19, True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l215_d22d0faa12_0
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
        value_24 = local_t2p_l221_d6c300ab65_9
        value_25 = local_t2p_l218_d0778f7314_3
        value_26 = local_t2p_l220_e44eb8cb0e_5
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = 0.0
        if math.isnan(value_28):
            value_28 = 0
        elif math.isinf(value_28):
            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
        else:
            value_28 = int(value_28)
        value_29 = int(value_28) & ((1 << 64) - 1)
        if value_29 < 0 or value_29 >= len(value_27.cells):
            raise PortableFault(1, None)
        value_30 = value_27.cells[value_29]
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = local_t2p_l217_b4ca42f6f8_2
        value_32 = "Failed to set the '" + value_31
        value_33 = value_32 + "' property on 'HTMLMetaElement': "
        value_34 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_30, value_33, True)
        value_35 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_23, value_24, value_25, value_34, True)
        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0(state, local_t2p_l244_a1c0e986e2_0, local_t2p_l245_2dbae27358_1, local_t2p_l246_0cb76d6b74_2, local_t2p_l247_8ba40fafca_3) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0 = True
    try:
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: defining properties on a NodeList requires WebIDL expando storage", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853(state, local_t2p_l423_fc274b76e1_0, local_t2p_l424_7b20a309d4_1, local_t2p_l425_ecf64a3b95_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853"
    if not _by_value:
        local_t2p_l423_fc274b76e1_0 = local_t2p_l423_fc274b76e1_0._value if not local_t2p_l423_fc274b76e1_0._state else local_t2p_l423_fc274b76e1_0.get()
        local_t2p_l424_7b20a309d4_1 = local_t2p_l424_7b20a309d4_1._value if not local_t2p_l424_7b20a309d4_1._state else local_t2p_l424_7b20a309d4_1.get()
        local_t2p_l425_ecf64a3b95_2 = local_t2p_l425_ecf64a3b95_2._value if not local_t2p_l425_ecf64a3b95_2._state else local_t2p_l425_ecf64a3b95_2.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853, unit_557cc4ea44b0, unit_7dbcdaa0f0fa, unit_ac73ed8aef22, unit_ddc2b1196e06, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853 = True
    try:
        value_4 = local_t2p_l425_ecf64a3b95_2
        value_5 = value_4.tag
        value_6 = value_5 != 4
        if value_6:
            value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_7
        else:
            pass
        value_8 = local_t2p_l425_ecf64a3b95_2
        if value_8.tag != 4:
            raise PortableFault(1, None)
        value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_9, True)
        local_t2p_l426_7af04a8f4d_10 = value_10
        value_12 = local_t2p_l424_7b20a309d4_1
        value_13 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_12, True)
        local_t2p_l427_7597dba74e_13 = value_13
        value_15 = local_t2p_l426_7af04a8f4d_10
        value_16 = value_15 >= 0.0
        if value_16:
            value_17 = local_t2p_l426_7af04a8f4d_10
            value_18 = local_t2p_l427_7597dba74e_13
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_17 < value_22
            if value_23:
                value_25 = local_t2p_l423_fc274b76e1_0
                value_26 = local_t2p_l427_7597dba74e_13
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = local_t2p_l426_7af04a8f4d_10
                value_29 = value_28
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                if value_30 < 0 or value_30 >= len(value_27.cells):
                    raise PortableFault(1, None)
                value_31 = value_27.cells[value_30]
                value_31 = value_31._value if not value_31._state else value_31.get()
                value_32 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_25, value_31, True)
                value_24 = value_32
            else:
                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_24 = value_33
            return value_24
        else:
            pass
        value_34 = local_t2p_l425_ecf64a3b95_2
        if value_34.tag != 4:
            raise PortableFault(1, None)
        value_35 = (value_34._payload[0] if type(value_34._payload) is tuple else value_34._payload[0].get())
        value_36 = value_35 == "item"
        value_37 = value_36
        if not value_36:
            value_38 = local_t2p_l425_ecf64a3b95_2
            if value_38.tag != 4:
                raise PortableFault(1, None)
            value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
            value_40 = value_39 == "length"
            value_37 = value_40
        value_41 = value_37
        if not value_37:
            value_42 = local_t2p_l425_ecf64a3b95_2
            if value_42.tag != 4:
                raise PortableFault(1, None)
            value_43 = (value_42._payload[0] if type(value_42._payload) is tuple else value_42._payload[0].get())
            value_44 = value_43 == "namedItem"
            value_41 = value_44
        value_45 = value_41
        if not value_41:
            value_46 = local_t2p_l425_ecf64a3b95_2
            if value_46.tag != 4:
                raise PortableFault(1, None)
            value_47 = (value_46._payload[0] if type(value_46._payload) is tuple else value_46._payload[0].get())
            value_48 = value_47 == "constructor"
            value_45 = value_48
        if value_45:
            value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_49
        else:
            pass
        value_50 = local_t2p_l424_7b20a309d4_1
        value_51 = local_t2p_l425_ecf64a3b95_2
        if value_51.tag != 4:
            raise PortableFault(1, None)
        value_52 = (value_51._payload[0] if type(value_51._payload) is tuple else value_51._payload[0].get())
        value_53 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58(state, value_50, value_52, True)
        local_t2p_l428_bb839307d8_53 = value_53
        value_55 = local_t2p_l428_bb839307d8_53
        value_56 = value_55 < 0.0
        if value_56:
            value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_57 = value_58
        else:
            value_59 = local_t2p_l423_fc274b76e1_0
            value_60 = local_t2p_l428_bb839307d8_53
            value_61 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_59, value_60, True)
            value_57 = value_61
        return value_57
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e(state, local_t2p_l467_77efe3b9a4_0, local_t2p_l468_2160f67ed6_1, local_t2p_l469_aa49a37ac2_2, local_t2p_l470_0dc2b312c2_3, local_t2p_l471_c83676c4ec_4, local_t2p_l472_0e053d156a_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e"
    if not _by_value:
        local_t2p_l467_77efe3b9a4_0 = local_t2p_l467_77efe3b9a4_0._value if not local_t2p_l467_77efe3b9a4_0._state else local_t2p_l467_77efe3b9a4_0.get()
        local_t2p_l468_2160f67ed6_1 = local_t2p_l468_2160f67ed6_1._value if not local_t2p_l468_2160f67ed6_1._state else local_t2p_l468_2160f67ed6_1.get()
        local_t2p_l469_aa49a37ac2_2 = local_t2p_l469_aa49a37ac2_2._value if not local_t2p_l469_aa49a37ac2_2._state else local_t2p_l469_aa49a37ac2_2.get()
        local_t2p_l470_0dc2b312c2_3 = local_t2p_l470_0dc2b312c2_3._value if not local_t2p_l470_0dc2b312c2_3._state else local_t2p_l470_0dc2b312c2_3.get()
        local_t2p_l471_c83676c4ec_4 = local_t2p_l471_c83676c4ec_4._value if not local_t2p_l471_c83676c4ec_4._state else local_t2p_l471_c83676c4ec_4.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e, unit_557cc4ea44b0, unit_7dbcdaa0f0fa, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e = True
    try:
        value_7 = local_t2p_l468_2160f67ed6_1
        value_8 = local_t2p_l471_c83676c4ec_4
        value_9 = local_t2p_l469_aa49a37ac2_2
        if value_7 is None:
            raise PortableFault(1, None)
        value_10 = value_7.invoke(value_8, value_9)
        local_t2p_l473_c953517ffb_10 = value_10
        value_12 = local_t2p_l470_0dc2b312c2_3
        value_13 = value_12 == "children"
        if value_13:
            value_14 = local_t2p_l473_c953517ffb_10
            return value_14
        else:
            pass
        value_15 = local_t2p_l467_77efe3b9a4_0
        value_16 = local_t2p_l473_c953517ffb_10
        if value_15 is None:
            raise PortableFault(1, None)
        value_17 = value_15.invoke(value_16)
        local_t2p_l474_1c07885d0b_17 = value_17
        value_19 = local_t2p_l474_1c07885d0b_17
        value_20 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_19, True)
        local_t2p_l475_7e914a0058_20 = value_20
        value_22 = local_t2p_l470_0dc2b312c2_3
        value_23 = value_22 == "childElementCount"
        if value_23:
            value_24 = local_t2p_l475_7e914a0058_20
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = len(value_25.cells)
            value_27 = int(value_26) & ((1 << 64) - 1)
            value_28 = float(value_27)
            value_29 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_28, True)
            return value_29
        else:
            pass
        value_30 = local_t2p_l474_1c07885d0b_17
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
        value_33 = local_t2p_l475_7e914a0058_20
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = len(value_34.cells)
        value_36 = int(value_35) & ((1 << 64) - 1)
        value_37 = float(value_36)
        value_38 = value_37 == 0.0
        if value_38:
            value_40 = -(1.0)
            value_39 = value_40
        else:
            value_41 = local_t2p_l475_7e914a0058_20
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = local_t2p_l470_0dc2b312c2_3
            value_44 = value_43 == "firstElementChild"
            if value_44:
                value_45 = 0.0
            else:
                value_46 = local_t2p_l475_7e914a0058_20
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = len(value_47.cells)
                value_49 = int(value_48) & ((1 << 64) - 1)
                value_50 = float(value_49)
                value_51 = value_50 - 1.0
                value_45 = value_51
            value_52 = value_45
            if math.isnan(value_52):
                value_52 = 0
            elif math.isinf(value_52):
                value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
            else:
                value_52 = int(value_52)
            value_53 = int(value_52) & ((1 << 64) - 1)
            if value_53 < 0 or value_53 >= len(value_42.cells):
                raise PortableFault(1, None)
            value_54 = value_42.cells[value_53]
            value_54 = value_54._value if not value_54._state else value_54.get()
            value_39 = value_54
        value_55 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_32, value_39, True)
        return value_55
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
