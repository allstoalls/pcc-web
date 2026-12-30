# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847 = False
def fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847 = True
    try:
        value_3 = local_t2p_l1_135d58562b_1
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l2_2f5406a576_5 = _Cell(value_5)
        value_7 = local_t2p_l2_2f5406a576_5
        value_8 = value_7
        local_t2p_l3_4724bf89c3_8 = value_8
        while True:
            value_10 = local_t2p_l3_4724bf89c3_8
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = value_14 != 0.0
            value_16 = value_15
            if not value_16:
                break
            try:
                value_17 = local_t2p_l3_4724bf89c3_8
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l3_4724bf89c3_8
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_23 - 1.0
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_27 = value_18.cells[value_26]
                value_27 = value_27._value if not value_27._state else value_27.get()
                local_t2p_l4_683efe3e44_27 = value_27
                value_29 = local_t2p_l3_4724bf89c3_8
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = len(value_30.cells)
                value_32 = int(value_31) & ((1 << 64) - 1)
                value_33 = value_32 > 0
                if value_33:
                    value_34 = local_t2p_l3_4724bf89c3_8
                    value_35 = local_t2p_l3_4724bf89c3_8
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = len(value_36.cells)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    value_39 = value_38 - 1
                    value_40 = int(value_39) & ((1 << 64) - 1)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_41 = value_34._value if not value_34._state else value_34.get()
                    if value_40 < 0 or value_40 > len(value_41.cells):
                        raise PortableFault(1, None)
                    for value_42 in value_41.cells[value_40:]:
                        value_42.clear()
                    del value_41.cells[value_40:]
                else:
                    pass
                value_43 = local_t2p_l0_f2d30b3280_0
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                value_46 = local_t2p_l4_683efe3e44_27
                value_47 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_45, value_46, True)
                local_t2p_l5_b0cb50bf84_47 = value_47
                value_49 = local_t2p_l5_b0cb50bf84_47
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = (value_50._fields[3].get() if value_50._addressed & (1 << 3) else value_50._fields[3])
                value_52 = value_51 == "http://www.w3.org/1999/xhtml"
                value_53 = value_52
                if value_52:
                    value_54 = local_t2p_l5_b0cb50bf84_47
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54._value if not value_54._state else value_54.get()
                    value_56 = (value_55._fields[2].get() if value_55._addressed & (1 << 2) else value_55._fields[2])
                    value_57 = value_56 == "title"
                    value_53 = value_57
                if value_53:
                    value_58 = local_t2p_l4_683efe3e44_27
                    return value_58
                else:
                    pass
                value_59 = local_t2p_l5_b0cb50bf84_47
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = (value_60._fields[6].get() if value_60._addressed & (1 << 6) else value_60._fields[6])
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61._value if not value_61._state else value_61.get()
                value_63 = len(value_62.cells)
                value_64 = int(value_63) & ((1 << 64) - 1)
                value_65 = float(value_64)
                value_66 = value_65 - 1.0
                local_t2p_l6_67104717c4_66 = value_66
                while True:
                    value_68 = local_t2p_l6_67104717c4_66
                    value_69 = value_68 >= 0.0
                    value_70 = value_69
                    if not value_70:
                        break
                    try:
                        value_71 = local_t2p_l3_4724bf89c3_8
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71._value if not value_71._state else value_71.get()
                        value_73 = local_t2p_l5_b0cb50bf84_47
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73._value if not value_73._state else value_73.get()
                        value_75 = (value_74._fields[6].get() if value_74._addressed & (1 << 6) else value_74._fields[6])
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75._value if not value_75._state else value_75.get()
                        value_77 = local_t2p_l6_67104717c4_66
                        value_78 = value_77
                        if math.isnan(value_78):
                            value_78 = 0
                        elif math.isinf(value_78):
                            value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                        else:
                            value_78 = int(value_78)
                        value_79 = int(value_78) & ((1 << 64) - 1)
                        if value_79 < 0 or value_79 >= len(value_76.cells):
                            raise PortableFault(1, None)
                        value_80 = value_76.cells[value_79]
                        value_80 = value_80._value if not value_80._state else value_80.get()
                        value_81 = value_72.capacity
                        try:
                            value_72.cells.append(_Cell(value_80))
                            value_82 = len(value_72.cells)
                            value_72.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                            if value_72.capacity != value_81:
                                value_72.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_83 = local_t2p_l6_67104717c4_66
                        value_84 = value_83 - 1.0
                        local_t2p_l6_67104717c4_66 = value_84
                    except _Continue:
                        continue
                    except _Break:
                        break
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
        value_85 = -(1.0)
        return value_85
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87(state, local_t2p_l180_1b5db7117d_0, local_t2p_l181_d33c509333_1, local_t2p_l182_cadb927072_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87"
    if not _by_value:
        local_t2p_l180_1b5db7117d_0 = local_t2p_l180_1b5db7117d_0._value if not local_t2p_l180_1b5db7117d_0._state else local_t2p_l180_1b5db7117d_0.get()
        local_t2p_l181_d33c509333_1 = local_t2p_l181_d33c509333_1._value if not local_t2p_l181_d33c509333_1._state else local_t2p_l181_d33c509333_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87, unit_59335cdda90e
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_6 as unit_59335cdda90e
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87 = True
    try:
        value_4 = local_t2p_l180_1b5db7117d_0
        value_5 = local_t2p_l181_d33c509333_1
        value_6 = unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e(state, value_4, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602(state, local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2, local_t2p_l274_814c01004e_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602"
    if not _by_value:
        local_t2p_l271_bf8de92c10_0 = local_t2p_l271_bf8de92c10_0._value if not local_t2p_l271_bf8de92c10_0._state else local_t2p_l271_bf8de92c10_0.get()
        local_t2p_l272_de3e04135b_1 = local_t2p_l272_de3e04135b_1._value if not local_t2p_l272_de3e04135b_1._state else local_t2p_l272_de3e04135b_1.get()
        local_t2p_l273_599ca134c8_2 = local_t2p_l273_599ca134c8_2._value if not local_t2p_l273_599ca134c8_2._state else local_t2p_l273_599ca134c8_2.get()
        local_t2p_l274_814c01004e_3 = local_t2p_l274_814c01004e_3._value if not local_t2p_l274_814c01004e_3._state else local_t2p_l274_814c01004e_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602, unit_557cc4ea44b0, unit_8be3088411c7, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_2 as unit_8be3088411c7
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602 = True
    try:
        value_5 = local_t2p_l271_bf8de92c10_0
        value_6 = local_t2p_l273_599ca134c8_2
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36(state, value_5, value_6, True)
        local_t2p_l275_13f950b6f8_7 = value_7
        value_9 = local_t2p_l275_13f950b6f8_7
        value_10 = local_t2p_l273_599ca134c8_2
        value_11 = local_t2p_l272_de3e04135b_1
        value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_9, value_10, value_11, True)
        local_t2p_l276_55f02fefb6_12 = value_12
        value_14 = local_t2p_l272_de3e04135b_1
        value_15 = "Failed to execute 'querySelectorAll' on '" + value_14
        value_16 = value_15 + "': "
        local_t2p_l277_0aa4415d08_16 = value_16
        value_18 = local_t2p_l274_814c01004e_3
        value_19 = local_t2p_l277_0aa4415d08_16
        value_20 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_18, 1.0, value_19, True)
        value_21 = local_t2p_l275_13f950b6f8_7
        value_22 = local_t2p_l275_13f950b6f8_7
        value_23 = local_t2p_l276_55f02fefb6_12
        value_24 = local_t2p_l274_814c01004e_3
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = 0.0
        if math.isnan(value_26):
            value_26 = 0
        elif math.isinf(value_26):
            value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
        else:
            value_26 = int(value_26)
        value_27 = int(value_26) & ((1 << 64) - 1)
        if value_27 < 0 or value_27 >= len(value_25.cells):
            raise PortableFault(1, None)
        value_28 = value_25.cells[value_27]
        value_28 = value_28._value if not value_28._state else value_28.get()
        value_29 = local_t2p_l277_0aa4415d08_16
        value_30 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_28, value_29, True)
        value_31 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserQueryIndi_3fcbbedc82(state, value_22, value_23, value_30, False, True)
        value_32 = unit_8be3088411c7.fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42(state, value_21, value_31, True)
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a(state, local_t2p_l347_8684e3be51_0, local_t2p_l348_5ae7dcd2e8_1, local_t2p_l349_5e2d6d5316_2, local_t2p_l350_8dda48208b_3) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a = True
    try:
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: NamedNodeMap expando properties are not admitted", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21(state, local_t2p_l485_5c45851d91_0, local_t2p_l486_cac44bebe9_1, local_t2p_l487_b0a398fc1c_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21"
    if not _by_value:
        local_t2p_l485_5c45851d91_0 = local_t2p_l485_5c45851d91_0._value if not local_t2p_l485_5c45851d91_0._state else local_t2p_l485_5c45851d91_0.get()
        local_t2p_l486_cac44bebe9_1 = local_t2p_l486_cac44bebe9_1._value if not local_t2p_l486_cac44bebe9_1._state else local_t2p_l486_cac44bebe9_1.get()
        local_t2p_l487_b0a398fc1c_2 = local_t2p_l487_b0a398fc1c_2._value if not local_t2p_l487_b0a398fc1c_2._state else local_t2p_l487_b0a398fc1c_2.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21, unit_557cc4ea44b0, unit_d4a918f8e741, unit_ddc2b1196e06
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21 = True
    try:
        value_4 = local_t2p_l485_5c45851d91_0
        value_5 = local_t2p_l486_cac44bebe9_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        local_t2p_l488_78b76163f2_6 = value_6
        local_t2p_l489_42336b02b8_7 = "Failed to execute 'namedItem' on 'HTMLCollection': "
        value_9 = local_t2p_l487_b0a398fc1c_2
        value_10 = local_t2p_l489_42336b02b8_7
        value_11 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_9, 1.0, value_10, True)
        value_12 = local_t2p_l488_78b76163f2_6
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
        value_15 = local_t2p_l488_78b76163f2_6
        value_16 = local_t2p_l487_b0a398fc1c_2
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = 0.0
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        if value_19 < 0 or value_19 >= len(value_17.cells):
            raise PortableFault(1, None)
        value_20 = value_17.cells[value_19]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l489_42336b02b8_7
        value_22 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_20, value_21, True)
        value_23 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58(state, value_15, value_22, True)
        value_24 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_14, value_23, True)
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
