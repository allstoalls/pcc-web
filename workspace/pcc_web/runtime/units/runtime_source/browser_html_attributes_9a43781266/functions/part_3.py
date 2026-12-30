# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_html_attributes_ts_dataNa_4d5b21dbe2(state, local_t2p_l18_8601e4b9fd_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_dataNa_4d5b21dbe2"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
    try:
        value_2 = local_t2p_l18_8601e4b9fd_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l19_4c1a73dcb3_5 = _Cell(value_5)
        value_7 = local_t2p_l19_4c1a73dcb3_5
        value_8 = value_7
        local_t2p_l20_414de710bd_8 = value_8
        value_10 = [_Cell(item) for item in (100.0, 97.0, 116.0, 97.0, 45.0,)]
        value_11 = _Vector(value_10, 5)
        local_t2p_l21_5df930dc86_11 = _Cell(value_11)
        value_13 = local_t2p_l21_5df930dc86_11
        value_14 = value_13
        local_t2p_l22_ac72df1520_14 = value_14
        local_t2p_l23_70c7383ef8_15 = 0.0
        while True:
            value_17 = local_t2p_l23_70c7383ef8_15
            value_18 = local_t2p_l20_414de710bd_8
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
                value_25 = local_t2p_l20_414de710bd_8
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l23_70c7383ef8_15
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
                local_t2p_l24_80c640f929_30 = value_30
                value_32 = local_t2p_l24_80c640f929_30
                value_33 = value_32 == 45.0
                value_34 = value_33
                if value_33:
                    value_35 = local_t2p_l23_70c7383ef8_15
                    value_36 = value_35 + 1.0
                    value_37 = local_t2p_l20_414de710bd_8
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = len(value_38.cells)
                    value_40 = int(value_39) & ((1 << 64) - 1)
                    value_41 = float(value_40)
                    value_42 = value_36 < value_41
                    value_34 = value_42
                value_43 = value_34
                if value_34:
                    value_44 = local_t2p_l20_414de710bd_8
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = local_t2p_l23_70c7383ef8_15
                    value_47 = value_46 + 1.0
                    value_48 = value_47
                    if math.isnan(value_48):
                        value_48 = 0
                    elif math.isinf(value_48):
                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                    else:
                        value_48 = int(value_48)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    if value_49 < 0 or value_49 >= len(value_45.cells):
                        raise PortableFault(1, None)
                    value_50 = value_45.cells[value_49]
                    value_50 = value_50._value if not value_50._state else value_50.get()
                    value_51 = value_50 >= 97.0
                    value_43 = value_51
                value_52 = value_43
                if value_43:
                    value_53 = local_t2p_l20_414de710bd_8
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = local_t2p_l23_70c7383ef8_15
                    value_56 = value_55 + 1.0
                    value_57 = value_56
                    if math.isnan(value_57):
                        value_57 = 0
                    elif math.isinf(value_57):
                        value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                    else:
                        value_57 = int(value_57)
                    value_58 = int(value_57) & ((1 << 64) - 1)
                    if value_58 < 0 or value_58 >= len(value_54.cells):
                        raise PortableFault(1, None)
                    value_59 = value_54.cells[value_58]
                    value_59 = value_59._value if not value_59._state else value_59.get()
                    value_60 = value_59 <= 122.0
                    value_52 = value_60
                if value_52:
                    return ""
                else:
                    pass
                value_61 = local_t2p_l24_80c640f929_30
                value_62 = value_61 >= 65.0
                value_63 = value_62
                if value_62:
                    value_64 = local_t2p_l24_80c640f929_30
                    value_65 = value_64 <= 90.0
                    value_63 = value_65
                if value_63:
                    value_66 = local_t2p_l22_ac72df1520_14
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66._value if not value_66._state else value_66.get()
                    value_68 = value_67.capacity
                    try:
                        value_67.cells.append(_Cell(45.0))
                        value_69 = len(value_67.cells)
                        value_67.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                        if value_67.capacity != value_68:
                            value_67.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_70 = local_t2p_l22_ac72df1520_14
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70._value if not value_70._state else value_70.get()
                    value_72 = local_t2p_l24_80c640f929_30
                    value_73 = value_72 + 32.0
                    value_74 = value_71.capacity
                    try:
                        value_71.cells.append(_Cell(value_73))
                        value_75 = len(value_71.cells)
                        value_71.capacity = value_74 if value_75 <= value_74 else max(value_75, max(1, value_74 * 2))
                        if value_71.capacity != value_74:
                            value_71.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_76 = local_t2p_l22_ac72df1520_14
                    if value_76 is None:
                        raise PortableFault(1, None)
                    value_77 = value_76._value if not value_76._state else value_76.get()
                    value_78 = local_t2p_l24_80c640f929_30
                    value_79 = value_77.capacity
                    try:
                        value_77.cells.append(_Cell(value_78))
                        value_80 = len(value_77.cells)
                        value_77.capacity = value_79 if value_80 <= value_79 else max(value_80, max(1, value_79 * 2))
                        if value_77.capacity != value_79:
                            value_77.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_81 = local_t2p_l23_70c7383ef8_15
                value_82 = value_81 + 1.0
                local_t2p_l23_70c7383ef8_15 = value_82
            except _Continue:
                continue
            except _Break:
                break
        value_83 = local_t2p_l22_ac72df1520_14
        if value_83 is None:
            raise PortableFault(1, None)
        value_84 = value_83._value if not value_83._state else value_83.get()
        value_85 = 0.0
        if math.isnan(value_85):
            value_85 = 0
        elif math.isinf(value_85):
            value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
        else:
            value_85 = int(value_85)
        value_86 = int(value_85) & ((1 << 64) - 1)
        value_87 = local_t2p_l22_ac72df1520_14
        if value_87 is None:
            raise PortableFault(1, None)
        value_88 = value_87._value if not value_87._state else value_87.get()
        value_89 = len(value_88.cells)
        value_90 = int(value_89) & ((1 << 64) - 1)
        value_91 = float(value_90)
        value_92 = value_91
        if math.isnan(value_92):
            value_92 = 0
        elif math.isinf(value_92):
            value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
        else:
            value_92 = int(value_92)
        value_93 = int(value_92) & ((1 << 64) - 1)
        if value_86 < 0 or value_93 < value_86 or value_93 > len(value_84.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_94 = bytearray()
        for value_95 in range(value_86, value_93):
            value_96 = value_84.cells[value_95]
            value_96 = value_96._value if not value_96._state else value_96.get()
            if not (0 <= value_96 <= 65535) or int(value_96) != value_96:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_97 = int(value_96)
            value_94.append(value_97 & 255)
            value_94.append(value_97 >> 8)
        try:
            value_98 = value_94.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_98
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33(state, local_t2p_l230_8e22a7c75d_0, local_t2p_l231_a364d5672e_1, local_t2p_l232_30d45adcf1_2, local_t2p_l233_e0ea624ee3_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33"
    if not _by_value:
        local_t2p_l230_8e22a7c75d_0 = local_t2p_l230_8e22a7c75d_0._value if not local_t2p_l230_8e22a7c75d_0._state else local_t2p_l230_8e22a7c75d_0.get()
        local_t2p_l231_a364d5672e_1 = local_t2p_l231_a364d5672e_1._value if not local_t2p_l231_a364d5672e_1._state else local_t2p_l231_a364d5672e_1.get()
        local_t2p_l232_30d45adcf1_2 = local_t2p_l232_30d45adcf1_2._value if not local_t2p_l232_30d45adcf1_2._state else local_t2p_l232_30d45adcf1_2.get()
        local_t2p_l233_e0ea624ee3_3 = local_t2p_l233_e0ea624ee3_3._value if not local_t2p_l233_e0ea624ee3_3._state else local_t2p_l233_e0ea624ee3_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33, unit_ac73ed8aef22, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33 = True
    try:
        value_5 = local_t2p_l233_e0ea624ee3_3
        value_6 = value_5.tag
        value_7 = value_6 == 4
        if value_7:
            value_9 = local_t2p_l233_e0ea624ee3_3
            if value_9.tag != 4:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_10, True)
            value_8 = value_11
        else:
            value_12 = -(1.0)
            value_8 = value_12
        local_t2p_l234_99f8724dff_12 = value_8
        value_14 = local_t2p_l234_99f8724dff_12
        value_15 = value_14 < 0.0
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l234_99f8724dff_12
            value_18 = local_t2p_l231_a364d5672e_1
            value_19 = value_18 < 0.0
            if value_19:
                value_21 = local_t2p_l232_30d45adcf1_2
                value_20 = value_21
            else:
                value_22 = local_t2p_l230_8e22a7c75d_0
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                value_25 = local_t2p_l231_a364d5672e_1
                value_26 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_24, value_25, True)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
                value_20 = value_28
            if value_20 is None:
                raise PortableFault(1, None)
            value_29 = value_20._value if not value_20._state else value_20.get()
            value_30 = len(value_29.cells)
            value_31 = int(value_30) & ((1 << 64) - 1)
            value_32 = float(value_31)
            value_33 = value_17 >= value_32
            value_16 = value_33
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a(state, local_t2p_l259_a965fa378c_0, local_t2p_l260_14554628c3_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a"
    if not _by_value:
        local_t2p_l259_a965fa378c_0 = local_t2p_l259_a965fa378c_0._value if not local_t2p_l259_a965fa378c_0._state else local_t2p_l259_a965fa378c_0.get()
        local_t2p_l260_14554628c3_1 = local_t2p_l260_14554628c3_1._value if not local_t2p_l260_14554628c3_1._state else local_t2p_l260_14554628c3_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a, unit_4d89f1d7a209, unit_557cc4ea44b0, unit_97cda5313dde, unit_c5fed1039dd5, unit_ddc2b1196e06
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_d as unit_97cda5313dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a = True
    try:
        value_3 = local_t2p_l259_a965fa378c_0
        value_4 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c(state, value_3, True)
        value_5 = unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e(state, value_4, True)
        local_t2p_l261_2cf8e99793_5 = value_5
        value_7 = local_t2p_l260_14554628c3_1
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = value_11 == 0.0
        if value_12:
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to execute 'item' on 'NodeList': 1 argument required, but only 0 present.", True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l260_14554628c3_1
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = 0.0
        if math.isnan(value_16):
            value_16 = 0
        elif math.isinf(value_16):
            value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
        else:
            value_16 = int(value_16)
        value_17 = int(value_16) & ((1 << 64) - 1)
        if value_17 < 0 or value_17 >= len(value_15.cells):
            raise PortableFault(1, None)
        value_18 = value_15.cells[value_17]
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_18, True)
        local_t2p_l262_1a84a42345_19 = value_19
        value_21 = local_t2p_l259_a965fa378c_0
        value_22 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c(state, value_21, True)
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
        value_25 = local_t2p_l262_1a84a42345_19
        value_26 = local_t2p_l261_2cf8e99793_5
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = len(value_27.cells)
        value_29 = int(value_28) & ((1 << 64) - 1)
        value_30 = float(value_29)
        value_31 = value_25 < value_30
        if value_31:
            value_33 = local_t2p_l261_2cf8e99793_5
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = local_t2p_l262_1a84a42345_19
            value_36 = value_35
            if math.isnan(value_36):
                value_36 = 0
            elif math.isinf(value_36):
                value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
            else:
                value_36 = int(value_36)
            value_37 = int(value_36) & ((1 << 64) - 1)
            if value_37 < 0 or value_37 >= len(value_34.cells):
                raise PortableFault(1, None)
            value_38 = value_34.cells[value_37]
            value_38 = value_38._value if not value_38._state else value_38.get()
            value_32 = value_38
        else:
            value_39 = -(1.0)
            value_32 = value_39
        value_40 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_24, value_32, True)
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1e3ce7b463 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_1e3ce7b463(state, local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_1e3ce7b463"
    if not _by_value:
        local_t2p_l367_14d9630820_0 = local_t2p_l367_14d9630820_0._value if not local_t2p_l367_14d9630820_0._state else local_t2p_l367_14d9630820_0.get()
        local_t2p_l368_362cc58a57_1 = local_t2p_l368_362cc58a57_1._value if not local_t2p_l368_362cc58a57_1._state else local_t2p_l368_362cc58a57_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1e3ce7b463, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1e3ce7b463:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1e3ce7b463 = True
    try:
        value_4 = local_t2p_l367_14d9630820_0
        value_5 = local_t2p_l368_362cc58a57_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[8].get() if value_9._addressed & (1 << 8) else value_9._fields[8])
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value
