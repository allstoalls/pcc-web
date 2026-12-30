# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_style_ts_boxProperty_3912_4ca47e92aa(state, local_t2p_l378_4cbf8bf8ea_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_boxProperty_3912_4ca47e92aa"
    if not _by_value:
        local_t2p_l378_4cbf8bf8ea_0 = local_t2p_l378_4cbf8bf8ea_0._value if not local_t2p_l378_4cbf8bf8ea_0._state else local_t2p_l378_4cbf8bf8ea_0.get()
    _leaf_result = None
    value_2 = local_t2p_l378_4cbf8bf8ea_0
    value_3 = value_2 == "scroll-padding-top"
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l378_4cbf8bf8ea_0
        value_6 = value_5 == "scroll-padding-bottom"
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l378_4cbf8bf8ea_0
        value_9 = value_8 == "height"
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l378_4cbf8bf8ea_0
        value_12 = value_11 == "width"
        value_10 = value_12
    value_13 = value_10
    if not value_10:
        value_14 = local_t2p_l378_4cbf8bf8ea_0
        value_15 = value_14 == "display"
        value_13 = value_15
    value_16 = value_13
    if not value_13:
        value_17 = local_t2p_l378_4cbf8bf8ea_0
        value_18 = value_17 == "position"
        value_16 = value_18
    value_19 = value_16
    if not value_16:
        value_20 = local_t2p_l378_4cbf8bf8ea_0
        value_21 = value_20 == "transform"
        value_19 = value_21
    value_22 = value_19
    if not value_19:
        value_23 = local_t2p_l378_4cbf8bf8ea_0
        value_24 = value_23 == "padding"
        value_22 = value_24
    value_25 = value_22
    if not value_22:
        value_26 = local_t2p_l378_4cbf8bf8ea_0
        value_27 = value_26 == "border"
        value_25 = value_27
    value_28 = value_25
    if not value_25:
        value_29 = local_t2p_l378_4cbf8bf8ea_0
        value_30 = value_29 == "margin"
        value_28 = value_30
    value_31 = value_28
    if not value_28:
        value_32 = local_t2p_l378_4cbf8bf8ea_0
        value_33 = value_32 == "box-sizing"
        value_31 = value_33
    value_34 = value_31
    if not value_31:
        value_35 = local_t2p_l378_4cbf8bf8ea_0
        value_36 = value_35 == "top"
        value_34 = value_36
    value_37 = value_34
    if not value_34:
        value_38 = local_t2p_l378_4cbf8bf8ea_0
        value_39 = value_38 == "left"
        value_37 = value_39
    value_40 = value_37
    if not value_37:
        value_41 = local_t2p_l378_4cbf8bf8ea_0
        value_42 = value_41 == "max-width"
        value_40 = value_42
    value_43 = value_40
    if not value_40:
        value_44 = local_t2p_l378_4cbf8bf8ea_0
        value_45 = value_44 == "max-height"
        value_43 = value_45
    value_46 = value_43
    if not value_43:
        value_47 = local_t2p_l378_4cbf8bf8ea_0
        value_48 = value_47 == "min-width"
        value_46 = value_48
    value_49 = value_46
    if not value_46:
        value_50 = local_t2p_l378_4cbf8bf8ea_0
        value_51 = value_50 == "min-height"
        value_49 = value_51
    value_52 = value_49
    if not value_49:
        value_53 = local_t2p_l378_4cbf8bf8ea_0
        value_54 = value_53 == "padding-top"
        value_52 = value_54
    value_55 = value_52
    if not value_52:
        value_56 = local_t2p_l378_4cbf8bf8ea_0
        value_57 = value_56 == "padding-right"
        value_55 = value_57
    value_58 = value_55
    if not value_55:
        value_59 = local_t2p_l378_4cbf8bf8ea_0
        value_60 = value_59 == "padding-bottom"
        value_58 = value_60
    value_61 = value_58
    if not value_58:
        value_62 = local_t2p_l378_4cbf8bf8ea_0
        value_63 = value_62 == "padding-left"
        value_61 = value_63
    value_64 = value_61
    if not value_61:
        value_65 = local_t2p_l378_4cbf8bf8ea_0
        value_66 = value_65 == "margin-top"
        value_64 = value_66
    value_67 = value_64
    if not value_64:
        value_68 = local_t2p_l378_4cbf8bf8ea_0
        value_69 = value_68 == "margin-right"
        value_67 = value_69
    value_70 = value_67
    if not value_67:
        value_71 = local_t2p_l378_4cbf8bf8ea_0
        value_72 = value_71 == "margin-bottom"
        value_70 = value_72
    value_73 = value_70
    if not value_70:
        value_74 = local_t2p_l378_4cbf8bf8ea_0
        value_75 = value_74 == "margin-left"
        value_73 = value_75
    value_76 = value_73
    if not value_73:
        value_77 = local_t2p_l378_4cbf8bf8ea_0
        value_78 = value_77 == "border-width"
        value_76 = value_78
    _leaf_result = value_76
    return _leaf_result

_linked_fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c = False
def fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c(state, local_t2p_l413_db0194291d_0, local_t2p_l414_2e85eb511f_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c"
    if not _by_value:
        local_t2p_l413_db0194291d_0 = local_t2p_l413_db0194291d_0._value if not local_t2p_l413_db0194291d_0._state else local_t2p_l413_db0194291d_0.get()
        local_t2p_l414_2e85eb511f_1 = local_t2p_l414_2e85eb511f_1._value if not local_t2p_l414_2e85eb511f_1._state else local_t2p_l414_2e85eb511f_1.get()
    global _linked_fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c, unit_3e8550d7330a, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c = True
    try:
        value_3 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_5222125790(state)
        local_t2p_l415_301f0c8f2d_3 = value_3
        value_5 = local_t2p_l415_301f0c8f2d_3
        value_6 = local_t2p_l413_db0194291d_0
        value_7 = value_5 * value_6
        value_8 = value_7 + 0.5
        local_t2p_l416_80449e707c_8 = value_8
        value_10 = local_t2p_l415_301f0c8f2d_3
        value_11 = local_t2p_l414_2e85eb511f_1
        value_12 = value_10 * value_11
        value_13 = value_12 + 0.5
        local_t2p_l417_d86c330bbb_13 = value_13
        value_15 = local_t2p_l413_db0194291d_0
        value_16 = local_t2p_l414_2e85eb511f_1
        value_17 = local_t2p_l413_db0194291d_0
        value_18 = local_t2p_l414_2e85eb511f_1
        value_19 = local_t2p_l413_db0194291d_0
        value_20 = local_t2p_l414_2e85eb511f_1
        value_21 = local_t2p_l416_80449e707c_8
        value_22 = local_t2p_l416_80449e707c_8
        if 1.0 == 0.0:
            value_23 = float('nan')
        else:
            try:
                value_23 = math.fmod(value_22, 1.0)
            except ValueError:
                value_23 = float('nan')
        value_24 = value_21 - value_23
        value_25 = local_t2p_l417_d86c330bbb_13
        value_26 = local_t2p_l417_d86c330bbb_13
        if 1.0 == 0.0:
            value_27 = float('nan')
        else:
            try:
                value_27 = math.fmod(value_26, 1.0)
            except ValueError:
                value_27 = float('nan')
        value_28 = value_25 - value_27
        value_29 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_JsBrowserBox_388_a131552af1(0.0, 0.0, value_15, value_16, 0.0, 0.0, 0.0, 0.0, 0.0, value_19, value_20, value_17, value_18, value_24, value_28)
        local_t2p_l418_86f5d81ddc_29 = _Cell(value_29)
        value_31 = local_t2p_l418_86f5d81ddc_29
        value_32 = value_31
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f = False
def fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f(state, local_t2p_l496_5b2a6fdfe1_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f"
    if not _by_value:
        local_t2p_l496_5b2a6fdfe1_0 = local_t2p_l496_5b2a6fdfe1_0._value if not local_t2p_l496_5b2a6fdfe1_0._state else local_t2p_l496_5b2a6fdfe1_0.get()
    global _linked_fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f, unit_6246d272c105
    if not _linked_fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        _linked_fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l497_ae6655a79d_2 = _Cell(value_2)
        value_4 = local_t2p_l497_ae6655a79d_2
        value_5 = value_4
        local_t2p_l498_469f77a78e_5 = _Cell(value_5)
        value_7 = -(1.0)
        local_t2p_l499_e1383f4d52_7 = _Cell(value_7)
        local_t2p_l500_93817ce5d7_8 = _Cell(False)
        value_10 = -(1.0)
        local_t2p_l501_1fb8749e80_10 = _Cell(value_10)
        value_12 = _Vector([], 0)
        local_t2p_l502_99e128b1e4_12 = _Cell(value_12)
        value_14 = local_t2p_l502_99e128b1e4_12
        value_15 = value_14
        local_t2p_l503_ed16e6bea3_15 = _Cell(value_15)
        value_17 = _Vector([], 0)
        local_t2p_l504_6040cb87d3_17 = _Cell(value_17)
        value_19 = local_t2p_l504_6040cb87d3_17
        value_20 = value_19
        value_21 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe(state, value_20, True)
        local_t2p_l505_c54c4e8bce_21 = _Cell(value_21)
        value_23 = _Vector([], 0)
        local_t2p_l506_edb8dfdf9f_23 = _Cell(value_23)
        value_25 = local_t2p_l506_edb8dfdf9f_23
        value_26 = value_25
        local_t2p_l507_974132fc1e_26 = value_26
        value_28 = local_t2p_l496_5b2a6fdfe1_0
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l498_469f77a78e_5
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l499_e1383f4d52_7
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l500_93817ce5d7_8
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l501_1fb8749e80_10
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l503_ed16e6bea3_15
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l505_c54c4e8bce_21
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l507_974132fc1e_26
        value_43 = _Cell(value_42)
        def value_44(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
            def invoke(argument8):
                return fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
            def clone():
                value_45 = capture0._value if not capture0._state else capture0.get()
                value_46 = _Cell(value_45)
                value_47 = capture1._value if not capture1._state else capture1.get()
                value_48 = _Cell(value_47)
                value_49 = capture2._value if not capture2._state else capture2.get()
                value_50 = _Cell(value_49)
                value_51 = capture3._value if not capture3._state else capture3.get()
                value_52 = _Cell(value_51)
                value_53 = capture4._value if not capture4._state else capture4.get()
                value_54 = _Cell(value_53)
                value_55 = capture5._value if not capture5._state else capture5.get()
                value_56 = _Cell(value_55)
                value_57 = capture6._value if not capture6._state else capture6.get()
                value_58 = _Cell(value_57)
                value_59 = capture7._value if not capture7._state else capture7.get()
                value_60 = _Cell(value_59)
                return value_44(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60)
            return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
        value_61 = value_44(value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43)
        return value_61
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7(state, local_t2p_l658_63d3135f75_0, local_t2p_l659_baca5b472a_1, local_t2p_l660_4f8a1c8e3f_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7"
    if not _by_value:
        local_t2p_l658_63d3135f75_0 = local_t2p_l658_63d3135f75_0._value if not local_t2p_l658_63d3135f75_0._state else local_t2p_l658_63d3135f75_0.get()
        local_t2p_l659_baca5b472a_1 = local_t2p_l659_baca5b472a_1._value if not local_t2p_l659_baca5b472a_1._state else local_t2p_l659_baca5b472a_1.get()
        local_t2p_l660_4f8a1c8e3f_2 = local_t2p_l660_4f8a1c8e3f_2._value if not local_t2p_l660_4f8a1c8e3f_2._state else local_t2p_l660_4f8a1c8e3f_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7, unit_42e4f92d4c43, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7 = True
    try:
        value_4 = local_t2p_l658_63d3135f75_0
        value_5 = local_t2p_l658_63d3135f75_0
        value_6 = local_t2p_l660_4f8a1c8e3f_2
        value_7 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_6, True)
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
        value_10 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_9, True)
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
        local_t2p_l661_e945fede9b_12 = value_12
        local_t2p_l662_a458eb8ed8_13 = 0.0
        while True:
            value_15 = local_t2p_l662_a458eb8ed8_13
            value_16 = local_t2p_l661_e945fede9b_12
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_15 < value_20
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l661_e945fede9b_12
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = local_t2p_l662_a458eb8ed8_13
                value_26 = value_25
                if math.isnan(value_26):
                    value_26 = 0
                elif math.isinf(value_26):
                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                else:
                    value_26 = int(value_26)
                value_27 = int(value_26) & ((1 << 64) - 1)
                if value_27 < 0 or value_27 >= len(value_24.cells):
                    raise PortableFault(1, None)
                value_28 = value_24.cells[value_27]
                value_28 = value_28._value if not value_28._state else value_28.get()
                local_t2p_l663_97fcd78a94_28 = value_28
                value_30 = local_t2p_l658_63d3135f75_0
                value_31 = local_t2p_l663_97fcd78a94_28
                value_32 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_30, value_31, True)
                local_t2p_l664_0e5f0726fa_32 = value_32
                value_34 = local_t2p_l663_97fcd78a94_28
                value_35 = local_t2p_l660_4f8a1c8e3f_2
                value_36 = value_34 == value_35
                if value_36:
                    return True
                else:
                    pass
                value_37 = local_t2p_l664_0e5f0726fa_32
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                value_40 = value_39 == ""
                value_41 = value_40
                if value_40:
                    value_42 = local_t2p_l664_0e5f0726fa_32
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                    value_45 = value_44 == "#text"
                    value_41 = value_45
                if value_41:
                    value_46 = local_t2p_l664_0e5f0726fa_32
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = (value_47._fields[4].get() if value_47._addressed & (1 << 4) else value_47._fields[4])
                    value_49 = value_48.encode('utf-16-le')
                    def value_50(raw):
                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                    value_51 = value_50(value_49)
                    local_t2p_l665_f03452befc_51 = _Cell(value_51)
                    value_53 = local_t2p_l665_f03452befc_51
                    value_54 = value_53
                    local_t2p_l666_e16dd55cc3_54 = value_54
                    value_56 = local_t2p_l666_e16dd55cc3_54
                    value_57 = local_t2p_l666_e16dd55cc3_54
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = len(value_58.cells)
                    value_60 = int(value_59) & ((1 << 64) - 1)
                    value_61 = float(value_60)
                    value_62 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_56, 0.0, value_61, True)
                    value_63 = value_62 != ""
                    if value_63:
                        return False
                    else:
                        pass
                else:
                    pass
                value_64 = local_t2p_l664_0e5f0726fa_32
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                value_67 = value_66 == ""
                value_68 = value_67
                if not value_67:
                    value_69 = local_t2p_l664_0e5f0726fa_32
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69._value if not value_69._state else value_69.get()
                    value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
                    value_72 = value_71 == "head"
                    value_68 = value_72
                value_73 = value_68
                if not value_68:
                    value_74 = local_t2p_l664_0e5f0726fa_32
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74._value if not value_74._state else value_74.get()
                    value_76 = (value_75._fields[2].get() if value_75._addressed & (1 << 2) else value_75._fields[2])
                    value_77 = value_76 == "script"
                    value_73 = value_77
                value_78 = value_73
                if not value_73:
                    value_79 = local_t2p_l664_0e5f0726fa_32
                    if value_79 is None:
                        raise PortableFault(1, None)
                    value_80 = value_79._value if not value_79._state else value_79.get()
                    value_81 = (value_80._fields[2].get() if value_80._addressed & (1 << 2) else value_80._fields[2])
                    value_82 = value_81 == "style"
                    value_78 = value_82
                value_83 = value_78
                if not value_78:
                    value_84 = local_t2p_l664_0e5f0726fa_32
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84._value if not value_84._state else value_84.get()
                    value_86 = (value_85._fields[2].get() if value_85._addressed & (1 << 2) else value_85._fields[2])
                    value_87 = value_86 == "link"
                    value_83 = value_87
                if value_83:
                    raise _Continue()
                else:
                    pass
                value_88 = local_t2p_l659_baca5b472a_1
                value_89 = local_t2p_l663_97fcd78a94_28
                if value_88 is None:
                    raise PortableFault(1, None)
                value_90 = value_88.invoke(value_89)
                local_t2p_l667_78a377b956_90 = value_90
                value_92 = local_t2p_l667_78a377b956_90
                value_93 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_92, "position", True)
                local_t2p_l668_105b601752_93 = value_93
                value_95 = local_t2p_l668_105b601752_93
                value_96 = value_95 != "absolute"
                value_97 = value_96
                if value_96:
                    value_98 = local_t2p_l668_105b601752_93
                    value_99 = value_98 != "fixed"
                    value_97 = value_99
                value_100 = value_97
                if value_97:
                    value_101 = local_t2p_l667_78a377b956_90
                    value_102 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_101, "display", True)
                    value_103 = value_102 != "none"
                    value_100 = value_103
                if value_100:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_104 = local_t2p_l662_a458eb8ed8_13
                value_105 = value_104 + 1.0
                local_t2p_l662_a458eb8ed8_13 = value_105
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d(state, local_t2p_l731_e461b371ea_0, local_t2p_l732_e28acc78b3_1, local_t2p_l733_6213e045f8_2, local_t2p_l734_5594816b35_3, local_t2p_l735_f2e3b34d93_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d"
    if not _by_value:
        local_t2p_l731_e461b371ea_0 = local_t2p_l731_e461b371ea_0._value if not local_t2p_l731_e461b371ea_0._state else local_t2p_l731_e461b371ea_0.get()
        local_t2p_l732_e28acc78b3_1 = local_t2p_l732_e28acc78b3_1._value if not local_t2p_l732_e28acc78b3_1._state else local_t2p_l732_e28acc78b3_1.get()
        local_t2p_l733_6213e045f8_2 = local_t2p_l733_6213e045f8_2._value if not local_t2p_l733_6213e045f8_2._state else local_t2p_l733_6213e045f8_2.get()
        local_t2p_l734_5594816b35_3 = local_t2p_l734_5594816b35_3._value if not local_t2p_l734_5594816b35_3._state else local_t2p_l734_5594816b35_3.get()
        local_t2p_l735_f2e3b34d93_4 = local_t2p_l735_f2e3b34d93_4._value if not local_t2p_l735_f2e3b34d93_4._state else local_t2p_l735_f2e3b34d93_4.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d, unit_71732140551d, unit_b1718dedae56, unit_ec3a391ded23
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d = True
    try:
        value_6 = local_t2p_l733_6213e045f8_2
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = len(value_7.cells)
        value_9 = int(value_8) & ((1 << 64) - 1)
        value_10 = float(value_9)
        local_t2p_l736_ceda6febf0_10 = value_10
        value_12 = local_t2p_l736_ceda6febf0_10
        value_13 = local_t2p_l731_e461b371ea_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = len(value_15.cells)
        value_17 = int(value_16) & ((1 << 64) - 1)
        value_18 = float(value_17)
        value_19 = value_12 < value_18
        value_20 = value_19
        if value_19:
            value_21 = local_t2p_l731_e461b371ea_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = local_t2p_l736_ceda6febf0_10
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
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
            value_30 = local_t2p_l735_f2e3b34d93_4
            value_31 = value_29 == value_30
            value_20 = value_31
        value_32 = value_20
        if value_20:
            value_33 = local_t2p_l731_e461b371ea_0
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = local_t2p_l736_ceda6febf0_10
            value_37 = value_36
            if math.isnan(value_37):
                value_37 = 0
            elif math.isinf(value_37):
                value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
            else:
                value_37 = int(value_37)
            value_38 = int(value_37) & ((1 << 64) - 1)
            if value_38 < 0 or value_38 >= len(value_35.cells):
                raise PortableFault(1, None)
            value_39 = value_35.cells[value_38]
            value_39 = value_39._value if not value_39._state else value_39.get()
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
            value_42 = local_t2p_l732_e28acc78b3_1
            value_43 = value_41 == value_42
            value_32 = value_43
        if value_32:
            value_44 = local_t2p_l733_6213e045f8_2
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = local_t2p_l731_e461b371ea_0
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = local_t2p_l736_ceda6febf0_10
            value_50 = value_49
            if math.isnan(value_50):
                value_50 = 0
            elif math.isinf(value_50):
                value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
            else:
                value_50 = int(value_50)
            value_51 = int(value_50) & ((1 << 64) - 1)
            if value_51 < 0 or value_51 >= len(value_48.cells):
                raise PortableFault(1, None)
            value_52 = value_48.cells[value_51]
            value_52 = value_52._value if not value_52._state else value_52.get()
            value_53 = value_45.capacity
            try:
                value_45.cells.append(_Cell(value_52))
                value_54 = len(value_45.cells)
                value_45.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                if value_45.capacity != value_53:
                    value_45.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            return None
        else:
            pass
        value_55 = local_t2p_l734_5594816b35_3
        if value_55 is None:
            raise PortableFault(1, None)
        value_55._value = True
        value_55._state = 0
        value_56 = _Vector([], 0)
        local_t2p_l737_ae3796d40f_56 = _Cell(value_56)
        value_58 = local_t2p_l737_ae3796d40f_56
        value_59 = value_58
        local_t2p_l738_fd51c84d26_59 = value_59
        value_61 = local_t2p_l735_f2e3b34d93_4
        value_62 = local_t2p_l732_e28acc78b3_1
        value_63 = local_t2p_l738_fd51c84d26_59
        value_64 = _Cell(value_63)
        def value_65(capture0):
            def invoke(argument1, argument2):
                return unit_71732140551d.fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_66 = capture0._value if not capture0._state else capture0.get()
                value_67 = _Cell(value_66)
                return value_65(value_67)
            return _Function(unit_71732140551d.fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6, invoke, clone, state._function_code(unit_71732140551d.fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6), (state, capture0,))
        value_68 = value_65(value_64)
        value_69 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5(state, value_61, value_62, value_68, True)
        value_70 = local_t2p_l733_6213e045f8_2
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70._value if not value_70._state else value_70.get()
        value_72 = local_t2p_l735_f2e3b34d93_4
        value_73 = local_t2p_l732_e28acc78b3_1
        value_74 = local_t2p_l738_fd51c84d26_59
        value_75 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_LiveSheet_46276__a52ffa77e2(value_72, value_73, value_74)
        local_t2p_l739_4aee615c49_75 = _Cell(value_75)
        value_77 = local_t2p_l739_4aee615c49_75
        value_78 = value_77
        value_79 = value_71.capacity
        try:
            value_71.cells.append(_Cell(value_78))
            value_80 = len(value_71.cells)
            value_71.capacity = value_79 if value_80 <= value_79 else max(value_80, max(1, value_79 * 2))
            if value_71.capacity != value_79:
                value_71.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c(state, local_t2p_l744_2ee26dfba0_0, local_t2p_l745_f8b0d923a9_1, local_t2p_l746_59fb67cb5d_2, local_t2p_l747_6887dac200_3, local_t2p_l748_c69dc87999_4, local_t2p_l749_43b5bcfde9_5, local_t2p_l750_a99328a5cb_6, local_t2p_l751_0ff01b33b6_7, local_t2p_l752_f592c34038_8, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c"
    if not _by_value:
        local_t2p_l744_2ee26dfba0_0 = local_t2p_l744_2ee26dfba0_0._value if not local_t2p_l744_2ee26dfba0_0._state else local_t2p_l744_2ee26dfba0_0.get()
        local_t2p_l745_f8b0d923a9_1 = local_t2p_l745_f8b0d923a9_1._value if not local_t2p_l745_f8b0d923a9_1._state else local_t2p_l745_f8b0d923a9_1.get()
        local_t2p_l746_59fb67cb5d_2 = local_t2p_l746_59fb67cb5d_2._value if not local_t2p_l746_59fb67cb5d_2._state else local_t2p_l746_59fb67cb5d_2.get()
        local_t2p_l747_6887dac200_3 = local_t2p_l747_6887dac200_3._value if not local_t2p_l747_6887dac200_3._state else local_t2p_l747_6887dac200_3.get()
        local_t2p_l748_c69dc87999_4 = local_t2p_l748_c69dc87999_4._value if not local_t2p_l748_c69dc87999_4._state else local_t2p_l748_c69dc87999_4.get()
        local_t2p_l749_43b5bcfde9_5 = local_t2p_l749_43b5bcfde9_5._value if not local_t2p_l749_43b5bcfde9_5._state else local_t2p_l749_43b5bcfde9_5.get()
        local_t2p_l750_a99328a5cb_6 = local_t2p_l750_a99328a5cb_6._value if not local_t2p_l750_a99328a5cb_6._state else local_t2p_l750_a99328a5cb_6.get()
        local_t2p_l751_0ff01b33b6_7 = local_t2p_l751_0ff01b33b6_7._value if not local_t2p_l751_0ff01b33b6_7._state else local_t2p_l751_0ff01b33b6_7.get()
        local_t2p_l752_f592c34038_8 = local_t2p_l752_f592c34038_8._value if not local_t2p_l752_f592c34038_8._state else local_t2p_l752_f592c34038_8.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c, unit_3aedb8bf3be5, unit_6246d272c105, unit_9c9d60352db0, unit_9d7bd3f8a7be, unit_abede5e06c06, unit_b1718dedae56, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c:
        from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_9 as unit_9d7bd3f8a7be
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_3 as unit_abede5e06c06
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c = True
    try:
        value_10 = local_t2p_l746_59fb67cb5d_2
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = local_t2p_l744_2ee26dfba0_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[4].get() if value_13._addressed & (1 << 4) else value_13._fields[4])
        value_15 = value_11 == value_14
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l747_6887dac200_3
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = local_t2p_l752_f592c34038_8
            value_20 = value_18 == value_19
            value_16 = value_20
        value_21 = value_16
        if value_16:
            value_22 = local_t2p_l749_43b5bcfde9_5
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_28 = local_t2p_l744_2ee26dfba0_0
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = len(value_31.cells)
            value_33 = int(value_32) & ((1 << 64) - 1)
            value_34 = float(value_33)
            value_35 = value_27 == value_34
            value_21 = value_35
        if value_21:
            value_36 = local_t2p_l749_43b5bcfde9_5
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            return value_37
        else:
            pass
        value_38 = _Vector([], 0)
        local_t2p_l753_373fe7cb50_38 = _Cell(value_38)
        value_40 = local_t2p_l753_373fe7cb50_38
        value_41 = value_40
        local_t2p_l754_13cbea76dc_41 = value_41
        value_43 = local_t2p_l746_59fb67cb5d_2
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = value_44 < 0.0
        value_46 = value_45
        if not value_45:
            value_47 = local_t2p_l747_6887dac200_3
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = local_t2p_l752_f592c34038_8
            value_50 = value_48 != value_49
            value_46 = value_50
        value_51 = value_46
        if not value_46:
            value_52 = local_t2p_l749_43b5bcfde9_5
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = len(value_54.cells)
            value_56 = int(value_55) & ((1 << 64) - 1)
            value_57 = float(value_56)
            value_58 = local_t2p_l744_2ee26dfba0_0
            if value_58 is None:
                raise PortableFault(1, None)
            value_59 = value_58._value if not value_58._state else value_58.get()
            value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = len(value_61.cells)
            value_63 = int(value_62) & ((1 << 64) - 1)
            value_64 = float(value_63)
            value_65 = value_57 > value_64
            value_51 = value_65
        local_t2p_l755_ee96717f92_65 = _Cell(value_51)
        value_67 = local_t2p_l744_2ee26dfba0_0
        value_68 = local_t2p_l745_f8b0d923a9_1
        value_69 = _Cell(value_68)
        value_70 = local_t2p_l752_f592c34038_8
        value_71 = _Cell(value_70)
        value_72 = local_t2p_l754_13cbea76dc_41
        value_73 = _Cell(value_72)
        value_74 = local_t2p_l755_ee96717f92_65
        value_75 = _Cell(value_74)
        def value_76(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_77 = capture0._value if not capture0._state else capture0.get()
                value_78 = _Cell(value_77)
                value_79 = capture1._value if not capture1._state else capture1.get()
                value_80 = _Cell(value_79)
                value_81 = capture2._value if not capture2._state else capture2.get()
                value_82 = _Cell(value_81)
                value_83 = capture3._value if not capture3._state else capture3.get()
                value_84 = _Cell(value_83)
                return value_76(value_78, value_80, value_82, value_84)
            return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d), (state, capture0, capture1, capture2, capture3,))
        value_85 = value_76(value_69, value_71, value_73, value_75)
        value_86 = unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d(state, value_67, value_85, True)
        value_87 = local_t2p_l754_13cbea76dc_41
        if value_87 is None:
            raise PortableFault(1, None)
        value_88 = value_87._value if not value_87._state else value_87.get()
        value_89 = len(value_88.cells)
        value_90 = int(value_89) & ((1 << 64) - 1)
        value_91 = float(value_90)
        value_92 = local_t2p_l745_f8b0d923a9_1
        if value_92 is None:
            raise PortableFault(1, None)
        value_93 = value_92._value if not value_92._state else value_92.get()
        if value_93 is None:
            raise PortableFault(1, None)
        value_94 = value_93._value if not value_93._state else value_93.get()
        value_95 = len(value_94.cells)
        value_96 = int(value_95) & ((1 << 64) - 1)
        value_97 = float(value_96)
        value_98 = value_91 != value_97
        if value_98:
            local_t2p_l755_ee96717f92_65._value = True
            local_t2p_l755_ee96717f92_65._state = 0
        else:
            pass
        value_99 = local_t2p_l755_ee96717f92_65._value if not local_t2p_l755_ee96717f92_65._state else local_t2p_l755_ee96717f92_65.get()
        if value_99:
            value_100 = local_t2p_l750_a99328a5cb_6
            value_101 = local_t2p_l754_13cbea76dc_41
            value_102 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe(state, value_101, True)
            if value_100 is None:
                raise PortableFault(1, None)
            value_100._value = value_102
            value_100._state = 0
        else:
            pass
        value_103 = _Vector([], 0)
        local_t2p_l756_af3588b420_103 = _Cell(value_103)
        value_105 = local_t2p_l756_af3588b420_103
        value_106 = value_105
        local_t2p_l757_7ae637eae5_106 = value_106
        value_108 = _Vector([], 0)
        local_t2p_l758_dbb6fcd482_108 = _Cell(value_108)
        value_110 = local_t2p_l758_dbb6fcd482_108
        value_111 = value_110
        local_t2p_l759_cb36c8a1f3_111 = value_111
        local_t2p_l760_affd952862_112 = 0.0
        while True:
            value_114 = local_t2p_l760_affd952862_112
            value_115 = local_t2p_l744_2ee26dfba0_0
            if value_115 is None:
                raise PortableFault(1, None)
            value_116 = value_115._value if not value_115._state else value_115.get()
            value_117 = (value_116._fields[1].get() if value_116._addressed & (1 << 1) else value_116._fields[1])
            if value_117 is None:
                raise PortableFault(1, None)
            value_118 = value_117._value if not value_117._state else value_117.get()
            value_119 = len(value_118.cells)
            value_120 = int(value_119) & ((1 << 64) - 1)
            value_121 = float(value_120)
            value_122 = value_114 < value_121
            value_123 = value_122
            if not value_123:
                break
            try:
                value_124 = local_t2p_l744_2ee26dfba0_0
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124._value if not value_124._state else value_124.get()
                value_126 = (value_125._fields[1].get() if value_125._addressed & (1 << 1) else value_125._fields[1])
                if value_126 is None:
                    raise PortableFault(1, None)
                value_127 = value_126._value if not value_126._state else value_126.get()
                value_128 = local_t2p_l760_affd952862_112
                value_129 = value_128
                if math.isnan(value_129):
                    value_129 = 0
                elif math.isinf(value_129):
                    value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                else:
                    value_129 = int(value_129)
                value_130 = int(value_129) & ((1 << 64) - 1)
                if value_130 < 0 or value_130 >= len(value_127.cells):
                    raise PortableFault(1, None)
                value_131 = value_127.cells[value_130]
                value_131 = value_131._value if not value_131._state else value_131.get()
                local_t2p_l761_f1fa3d661f_131 = value_131
                value_133 = local_t2p_l760_affd952862_112
                value_134 = local_t2p_l751_0ff01b33b6_7
                if value_134 is None:
                    raise PortableFault(1, None)
                value_135 = value_134._value if not value_134._state else value_134.get()
                value_136 = len(value_135.cells)
                value_137 = int(value_136) & ((1 << 64) - 1)
                value_138 = float(value_137)
                value_139 = value_133 >= value_138
                local_t2p_l762_958dc011ef_139 = value_139
                value_141 = local_t2p_l762_958dc011ef_139
                value_142 = value_141
                if not value_141:
                    value_143 = local_t2p_l748_c69dc87999_4
                    if value_143 is None:
                        raise PortableFault(1, None)
                    value_144 = value_143._value if not value_143._state else value_143.get()
                    value_145 = local_t2p_l744_2ee26dfba0_0
                    if value_145 is None:
                        raise PortableFault(1, None)
                    value_146 = value_145._value if not value_145._state else value_145.get()
                    value_147 = (value_146._fields[5].get() if value_146._addressed & (1 << 5) else value_146._fields[5])
                    value_148 = value_144 != value_147
                    value_142 = value_148
                if value_142:
                    value_150 = local_t2p_l744_2ee26dfba0_0
                    value_151 = local_t2p_l760_affd952862_112
                    value_152 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_emptySubject_505_8fcdee5154(state, value_150, value_151, True)
                    value_149 = value_152
                else:
                    value_153 = local_t2p_l751_0ff01b33b6_7
                    if value_153 is None:
                        raise PortableFault(1, None)
                    value_154 = value_153._value if not value_153._state else value_153.get()
                    value_155 = local_t2p_l760_affd952862_112
                    value_156 = value_155
                    if math.isnan(value_156):
                        value_156 = 0
                    elif math.isinf(value_156):
                        value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                    else:
                        value_156 = int(value_156)
                    value_157 = int(value_156) & ((1 << 64) - 1)
                    if value_157 < 0 or value_157 >= len(value_154.cells):
                        raise PortableFault(1, None)
                    value_158 = value_154.cells[value_157]
                    value_158 = value_158._value if not value_158._state else value_158.get()
                    if value_158 is None:
                        raise PortableFault(1, None)
                    value_159 = value_158._value if not value_158._state else value_158.get()
                    value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                    value_149 = value_160
                local_t2p_l763_8a8c0ae1d2_160 = value_149
                value_162 = local_t2p_l755_ee96717f92_65._value if not local_t2p_l755_ee96717f92_65._state else local_t2p_l755_ee96717f92_65.get()
                value_163 = value_162
                if not value_162:
                    value_164 = local_t2p_l762_958dc011ef_139
                    value_163 = value_164
                value_165 = value_163
                if not value_163:
                    value_166 = local_t2p_l751_0ff01b33b6_7
                    if value_166 is None:
                        raise PortableFault(1, None)
                    value_167 = value_166._value if not value_166._state else value_166.get()
                    value_168 = local_t2p_l760_affd952862_112
                    value_169 = value_168
                    if math.isnan(value_169):
                        value_169 = 0
                    elif math.isinf(value_169):
                        value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                    else:
                        value_169 = int(value_169)
                    value_170 = int(value_169) & ((1 << 64) - 1)
                    if value_170 < 0 or value_170 >= len(value_167.cells):
                        raise PortableFault(1, None)
                    value_171 = value_167.cells[value_170]
                    value_171 = value_171._value if not value_171._state else value_171.get()
                    if value_171 is None:
                        raise PortableFault(1, None)
                    value_172 = value_171._value if not value_171._state else value_171.get()
                    value_173 = (value_172._fields[0].get() if value_172._addressed & (1 << 0) else value_172._fields[0])
                    value_174 = local_t2p_l761_f1fa3d661f_131
                    if value_174 is None:
                        raise PortableFault(1, None)
                    value_175 = value_174._value if not value_174._state else value_174.get()
                    value_176 = (value_175._fields[5].get() if value_175._addressed & (1 << 5) else value_175._fields[5])
                    value_177 = value_173 != value_176
                    value_165 = value_177
                value_178 = value_165
                if not value_165:
                    value_179 = local_t2p_l751_0ff01b33b6_7
                    if value_179 is None:
                        raise PortableFault(1, None)
                    value_180 = value_179._value if not value_179._state else value_179.get()
                    value_181 = local_t2p_l760_affd952862_112
                    value_182 = value_181
                    if math.isnan(value_182):
                        value_182 = 0
                    elif math.isinf(value_182):
                        value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                    else:
                        value_182 = int(value_182)
                    value_183 = int(value_182) & ((1 << 64) - 1)
                    if value_183 < 0 or value_183 >= len(value_180.cells):
                        raise PortableFault(1, None)
                    value_184 = value_180.cells[value_183]
                    value_184 = value_184._value if not value_184._state else value_184.get()
                    if value_184 is None:
                        raise PortableFault(1, None)
                    value_185 = value_184._value if not value_184._state else value_184.get()
                    value_186 = (value_185._fields[1].get() if value_185._addressed & (1 << 1) else value_185._fields[1])
                    value_187 = local_t2p_l763_8a8c0ae1d2_160
                    value_188 = value_186 != value_187
                    value_178 = value_188
                value_189 = value_178
                if not value_178:
                    value_190 = local_t2p_l748_c69dc87999_4
                    if value_190 is None:
                        raise PortableFault(1, None)
                    value_191 = value_190._value if not value_190._state else value_190.get()
                    value_192 = local_t2p_l744_2ee26dfba0_0
                    if value_192 is None:
                        raise PortableFault(1, None)
                    value_193 = value_192._value if not value_192._state else value_192.get()
                    value_194 = (value_193._fields[5].get() if value_193._addressed & (1 << 5) else value_193._fields[5])
                    value_195 = value_191 != value_194
                    value_196 = value_195
                    if value_195:
                        value_197 = local_t2p_l761_f1fa3d661f_131
                        if value_197 is None:
                            raise PortableFault(1, None)
                        value_198 = value_197._value if not value_197._state else value_197.get()
                        value_199 = (value_198._fields[2].get() if value_198._addressed & (1 << 2) else value_198._fields[2])
                        value_200 = value_199 == "fieldset"
                        value_196 = value_200
                    value_189 = value_196
                local_t2p_l764_cc48d4c60a_200 = value_189
                value_202 = local_t2p_l759_cb36c8a1f3_111
                if value_202 is None:
                    raise PortableFault(1, None)
                value_203 = value_202._value if not value_202._state else value_202.get()
                value_204 = local_t2p_l764_cc48d4c60a_200
                value_205 = value_203.capacity
                try:
                    value_203.cells.append(_Cell(value_204))
                    value_206 = len(value_203.cells)
                    value_203.capacity = value_205 if value_206 <= value_205 else max(value_206, max(1, value_205 * 2))
                    if value_203.capacity != value_205:
                        value_203.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_207 = local_t2p_l762_958dc011ef_139
                if value_207:
                    value_208 = local_t2p_l751_0ff01b33b6_7
                    if value_208 is None:
                        raise PortableFault(1, None)
                    value_209 = value_208._value if not value_208._state else value_208.get()
                    value_210 = local_t2p_l761_f1fa3d661f_131
                    if value_210 is None:
                        raise PortableFault(1, None)
                    value_211 = value_210._value if not value_210._state else value_210.get()
                    value_212 = (value_211._fields[5].get() if value_211._addressed & (1 << 5) else value_211._fields[5])
                    value_213 = local_t2p_l763_8a8c0ae1d2_160
                    value_214 = _Vector([], 0)
                    local_t2p_l765_375e29e749_214 = _Cell(value_214)
                    value_216 = local_t2p_l765_375e29e749_214
                    value_217 = value_216
                    value_218 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_LiveSubject_4651_123db04ef7(value_212, value_213, value_217)
                    local_t2p_l766_b9767ceb6a_218 = _Cell(value_218)
                    value_220 = local_t2p_l766_b9767ceb6a_218
                    value_221 = value_220
                    value_222 = value_209.capacity
                    try:
                        value_209.cells.append(_Cell(value_221))
                        value_223 = len(value_209.cells)
                        value_209.capacity = value_222 if value_223 <= value_222 else max(value_223, max(1, value_222 * 2))
                        if value_209.capacity != value_222:
                            value_209.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_224 = local_t2p_l764_cc48d4c60a_200
                    if value_224:
                        value_225 = None
                        try:
                            value_227 = local_t2p_l751_0ff01b33b6_7
                            if value_227 is None:
                                raise PortableFault(1, None)
                            value_228 = value_227._value if not value_227._state else value_227.get()
                            value_229 = local_t2p_l760_affd952862_112
                            value_230 = value_229
                            if math.isnan(value_230):
                                value_230 = 0
                            elif math.isinf(value_230):
                                value_230 = ((1 << 64) - 1) if value_230 > 0 else 0
                            else:
                                value_230 = int(value_230)
                            value_231 = int(value_230) & ((1 << 64) - 1)
                            if value_231 < 0 or value_231 >= len(value_228.cells):
                                raise PortableFault(1, None)
                            value_232 = value_228.cells[value_231]
                            value_232 = value_232._value if not value_232._state else value_232.get()
                            if value_232 is None:
                                raise PortableFault(1, None)
                            value_233 = value_232._value if not value_232._state else value_232.get()
                            value_226 = value_233
                        except PortableFault as value_234:
                            value_225 = value_234
                            value_226 = None
                        value_235 = local_t2p_l761_f1fa3d661f_131
                        if value_235 is None:
                            raise PortableFault(1, None)
                        value_236 = value_235._value if not value_235._state else value_235.get()
                        value_237 = (value_236._fields[5].get() if value_236._addressed & (1 << 5) else value_236._fields[5])
                        if value_225 is not None:
                            raise value_225
                        value_226._cell(0).value = value_237
                        value_238 = None
                        try:
                            value_240 = local_t2p_l751_0ff01b33b6_7
                            if value_240 is None:
                                raise PortableFault(1, None)
                            value_241 = value_240._value if not value_240._state else value_240.get()
                            value_242 = local_t2p_l760_affd952862_112
                            value_243 = value_242
                            if math.isnan(value_243):
                                value_243 = 0
                            elif math.isinf(value_243):
                                value_243 = ((1 << 64) - 1) if value_243 > 0 else 0
                            else:
                                value_243 = int(value_243)
                            value_244 = int(value_243) & ((1 << 64) - 1)
                            if value_244 < 0 or value_244 >= len(value_241.cells):
                                raise PortableFault(1, None)
                            value_245 = value_241.cells[value_244]
                            value_245 = value_245._value if not value_245._state else value_245.get()
                            if value_245 is None:
                                raise PortableFault(1, None)
                            value_246 = value_245._value if not value_245._state else value_245.get()
                            value_239 = value_246
                        except PortableFault as value_247:
                            value_238 = value_247
                            value_239 = None
                        value_248 = local_t2p_l763_8a8c0ae1d2_160
                        if value_238 is not None:
                            raise value_238
                        value_239._cell(1).value = value_248
                    else:
                        pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_249 = local_t2p_l760_affd952862_112
                value_250 = value_249 + 1.0
                local_t2p_l760_affd952862_112 = value_250
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l767_4e0b331f2b_250 = 0.0
        while True:
            value_252 = local_t2p_l767_4e0b331f2b_250
            value_253 = local_t2p_l744_2ee26dfba0_0
            if value_253 is None:
                raise PortableFault(1, None)
            value_254 = value_253._value if not value_253._state else value_253.get()
            value_255 = (value_254._fields[1].get() if value_254._addressed & (1 << 1) else value_254._fields[1])
            if value_255 is None:
                raise PortableFault(1, None)
            value_256 = value_255._value if not value_255._state else value_255.get()
            value_257 = len(value_256.cells)
            value_258 = int(value_257) & ((1 << 64) - 1)
            value_259 = float(value_258)
            value_260 = value_252 < value_259
            value_261 = value_260
            if not value_261:
                break
            try:
                value_262 = local_t2p_l744_2ee26dfba0_0
                if value_262 is None:
                    raise PortableFault(1, None)
                value_263 = value_262._value if not value_262._state else value_262.get()
                value_264 = (value_263._fields[1].get() if value_263._addressed & (1 << 1) else value_263._fields[1])
                if value_264 is None:
                    raise PortableFault(1, None)
                value_265 = value_264._value if not value_264._state else value_264.get()
                value_266 = local_t2p_l767_4e0b331f2b_250
                value_267 = value_266
                if math.isnan(value_267):
                    value_267 = 0
                elif math.isinf(value_267):
                    value_267 = ((1 << 64) - 1) if value_267 > 0 else 0
                else:
                    value_267 = int(value_267)
                value_268 = int(value_267) & ((1 << 64) - 1)
                if value_268 < 0 or value_268 >= len(value_265.cells):
                    raise PortableFault(1, None)
                value_269 = value_265.cells[value_268]
                value_269 = value_269._value if not value_269._state else value_269.get()
                if value_269 is None:
                    raise PortableFault(1, None)
                value_270 = value_269._value if not value_269._state else value_269.get()
                value_271 = (value_270._fields[2].get() if value_270._addressed & (1 << 2) else value_270._fields[2])
                value_272 = value_271 == ""
                if value_272:
                    value_273 = local_t2p_l757_7ae637eae5_106
                    if value_273 is None:
                        raise PortableFault(1, None)
                    value_274 = value_273._value if not value_273._state else value_273.get()
                    value_275 = _Vector([], 0)
                    local_t2p_l768_78a200b398_275 = _Cell(value_275)
                    value_277 = local_t2p_l768_78a200b398_275
                    value_278 = value_277
                    value_279 = value_274.capacity
                    try:
                        value_274.cells.append(_Cell(value_278))
                        value_280 = len(value_274.cells)
                        value_274.capacity = value_279 if value_280 <= value_279 else max(value_280, max(1, value_279 * 2))
                        if value_274.capacity != value_279:
                            value_274.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    raise _Continue()
                else:
                    pass
                value_281 = local_t2p_l767_4e0b331f2b_250
                local_t2p_l769_9461ad846f_281 = value_281
                while True:
                    value_283 = local_t2p_l769_9461ad846f_281
                    value_284 = value_283 >= 0.0
                    value_285 = value_284
                    if value_284:
                        value_286 = local_t2p_l759_cb36c8a1f3_111
                        if value_286 is None:
                            raise PortableFault(1, None)
                        value_287 = value_286._value if not value_286._state else value_286.get()
                        value_288 = local_t2p_l769_9461ad846f_281
                        value_289 = value_288
                        if math.isnan(value_289):
                            value_289 = 0
                        elif math.isinf(value_289):
                            value_289 = ((1 << 64) - 1) if value_289 > 0 else 0
                        else:
                            value_289 = int(value_289)
                        value_290 = int(value_289) & ((1 << 64) - 1)
                        if value_290 < 0 or value_290 >= len(value_287.cells):
                            raise PortableFault(1, None)
                        value_291 = value_287.cells[value_290]
                        value_291 = value_291._value if not value_291._state else value_291.get()
                        value_292 = not (value_291)
                        value_285 = value_292
                    value_293 = value_285
                    if not value_293:
                        break
                    try:
                        value_294 = local_t2p_l744_2ee26dfba0_0
                        if value_294 is None:
                            raise PortableFault(1, None)
                        value_295 = value_294._value if not value_294._state else value_294.get()
                        value_296 = (value_295._fields[1].get() if value_295._addressed & (1 << 1) else value_295._fields[1])
                        if value_296 is None:
                            raise PortableFault(1, None)
                        value_297 = value_296._value if not value_296._state else value_296.get()
                        value_298 = local_t2p_l769_9461ad846f_281
                        value_299 = value_298
                        if math.isnan(value_299):
                            value_299 = 0
                        elif math.isinf(value_299):
                            value_299 = ((1 << 64) - 1) if value_299 > 0 else 0
                        else:
                            value_299 = int(value_299)
                        value_300 = int(value_299) & ((1 << 64) - 1)
                        if value_300 < 0 or value_300 >= len(value_297.cells):
                            raise PortableFault(1, None)
                        value_301 = value_297.cells[value_300]
                        value_301 = value_301._value if not value_301._state else value_301.get()
                        if value_301 is None:
                            raise PortableFault(1, None)
                        value_302 = value_301._value if not value_301._state else value_301.get()
                        value_303 = (value_302._fields[5].get() if value_302._addressed & (1 << 5) else value_302._fields[5])
                        local_t2p_l769_9461ad846f_281 = value_303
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
                value_304 = local_t2p_l769_9461ad846f_281
                value_305 = value_304 >= 0.0
                value_306 = value_305
                if not value_305:
                    value_307 = local_t2p_l744_2ee26dfba0_0
                    if value_307 is None:
                        raise PortableFault(1, None)
                    value_308 = value_307._value if not value_307._state else value_307.get()
                    value_309 = (value_308._fields[1].get() if value_308._addressed & (1 << 1) else value_308._fields[1])
                    if value_309 is None:
                        raise PortableFault(1, None)
                    value_310 = value_309._value if not value_309._state else value_309.get()
                    value_311 = local_t2p_l767_4e0b331f2b_250
                    value_312 = value_311
                    if math.isnan(value_312):
                        value_312 = 0
                    elif math.isinf(value_312):
                        value_312 = ((1 << 64) - 1) if value_312 > 0 else 0
                    else:
                        value_312 = int(value_312)
                    value_313 = int(value_312) & ((1 << 64) - 1)
                    if value_313 < 0 or value_313 >= len(value_310.cells):
                        raise PortableFault(1, None)
                    value_314 = value_310.cells[value_313]
                    value_314 = value_314._value if not value_314._state else value_314.get()
                    if value_314 is None:
                        raise PortableFault(1, None)
                    value_315 = value_314._value if not value_314._state else value_314.get()
                    value_316 = (value_315._fields[7].get() if value_315._addressed & (1 << 7) else value_315._fields[7])
                    value_317 = local_t2p_l746_59fb67cb5d_2
                    if value_317 is None:
                        raise PortableFault(1, None)
                    value_318 = value_317._value if not value_317._state else value_317.get()
                    value_319 = value_316 > value_318
                    value_306 = value_319
                local_t2p_l770_844ab64cac_319 = value_306
                value_321 = local_t2p_l751_0ff01b33b6_7
                if value_321 is None:
                    raise PortableFault(1, None)
                value_322 = value_321._value if not value_321._state else value_321.get()
                value_323 = local_t2p_l767_4e0b331f2b_250
                value_324 = value_323
                if math.isnan(value_324):
                    value_324 = 0
                elif math.isinf(value_324):
                    value_324 = ((1 << 64) - 1) if value_324 > 0 else 0
                else:
                    value_324 = int(value_324)
                value_325 = int(value_324) & ((1 << 64) - 1)
                if value_325 < 0 or value_325 >= len(value_322.cells):
                    raise PortableFault(1, None)
                value_326 = value_322.cells[value_325]
                value_326 = value_326._value if not value_326._state else value_326.get()
                if value_326 is None:
                    raise PortableFault(1, None)
                value_327 = value_326._value if not value_326._state else value_326.get()
                value_328 = (value_327._fields[2].get() if value_327._addressed & (1 << 2) else value_327._fields[2])
                local_t2p_l771_ef86241590_328 = value_328
                local_t2p_l772_01e028b4d2_329 = 0.0
                while True:
                    value_331 = local_t2p_l770_844ab64cac_319
                    value_332 = not (value_331)
                    value_333 = value_332
                    if value_332:
                        value_334 = local_t2p_l772_01e028b4d2_329
                        value_335 = local_t2p_l771_ef86241590_328
                        if value_335 is None:
                            raise PortableFault(1, None)
                        value_336 = value_335._value if not value_335._state else value_335.get()
                        value_337 = len(value_336.cells)
                        value_338 = int(value_337) & ((1 << 64) - 1)
                        value_339 = float(value_338)
                        value_340 = value_334 < value_339
                        value_333 = value_340
                    value_341 = value_333
                    if not value_341:
                        break
                    try:
                        value_342 = local_t2p_l771_ef86241590_328
                        if value_342 is None:
                            raise PortableFault(1, None)
                        value_343 = value_342._value if not value_342._state else value_342.get()
                        value_344 = local_t2p_l772_01e028b4d2_329
                        value_345 = value_344
                        if math.isnan(value_345):
                            value_345 = 0
                        elif math.isinf(value_345):
                            value_345 = ((1 << 64) - 1) if value_345 > 0 else 0
                        else:
                            value_345 = int(value_345)
                        value_346 = int(value_345) & ((1 << 64) - 1)
                        if value_346 < 0 or value_346 >= len(value_343.cells):
                            raise PortableFault(1, None)
                        value_347 = value_343.cells[value_346]
                        value_347 = value_347._value if not value_347._state else value_347.get()
                        local_t2p_l773_25a2d54c13_347 = value_347
                        value_349 = local_t2p_l744_2ee26dfba0_0
                        if value_349 is None:
                            raise PortableFault(1, None)
                        value_350 = value_349._value if not value_349._state else value_349.get()
                        value_351 = (value_350._fields[1].get() if value_350._addressed & (1 << 1) else value_350._fields[1])
                        if value_351 is None:
                            raise PortableFault(1, None)
                        value_352 = value_351._value if not value_351._state else value_351.get()
                        value_353 = local_t2p_l773_25a2d54c13_347
                        if value_353 is None:
                            raise PortableFault(1, None)
                        value_354 = value_353._value if not value_353._state else value_353.get()
                        value_355 = (value_354._fields[0].get() if value_354._addressed & (1 << 0) else value_354._fields[0])
                        value_356 = value_355
                        if math.isnan(value_356):
                            value_356 = 0
                        elif math.isinf(value_356):
                            value_356 = ((1 << 64) - 1) if value_356 > 0 else 0
                        else:
                            value_356 = int(value_356)
                        value_357 = int(value_356) & ((1 << 64) - 1)
                        if value_357 < 0 or value_357 >= len(value_352.cells):
                            raise PortableFault(1, None)
                        value_358 = value_352.cells[value_357]
                        value_358 = value_358._value if not value_358._state else value_358.get()
                        if value_358 is None:
                            raise PortableFault(1, None)
                        value_359 = value_358._value if not value_358._state else value_358.get()
                        value_360 = (value_359._fields[7].get() if value_359._addressed & (1 << 7) else value_359._fields[7])
                        value_361 = local_t2p_l746_59fb67cb5d_2
                        if value_361 is None:
                            raise PortableFault(1, None)
                        value_362 = value_361._value if not value_361._state else value_361.get()
                        value_363 = value_360 > value_362
                        value_364 = value_363
                        if value_363:
                            value_365 = local_t2p_l744_2ee26dfba0_0
                            value_366 = local_t2p_l773_25a2d54c13_347
                            if value_366 is None:
                                raise PortableFault(1, None)
                            value_367 = value_366._value if not value_366._state else value_366.get()
                            value_368 = (value_367._fields[0].get() if value_367._addressed & (1 << 0) else value_367._fields[0])
                            value_369 = local_t2p_l773_25a2d54c13_347
                            if value_369 is None:
                                raise PortableFault(1, None)
                            value_370 = value_369._value if not value_369._state else value_369.get()
                            value_371 = (value_370._fields[1].get() if value_370._addressed & (1 << 1) else value_370._fields[1])
                            value_372 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomAttributeRev_3abf667d6b(state, value_365, value_368, value_371, True)
                            value_373 = local_t2p_l773_25a2d54c13_347
                            if value_373 is None:
                                raise PortableFault(1, None)
                            value_374 = value_373._value if not value_373._state else value_373.get()
                            value_375 = (value_374._fields[2].get() if value_374._addressed & (1 << 2) else value_374._fields[2])
                            value_376 = value_372 != value_375
                            value_364 = value_376
                        if value_364:
                            local_t2p_l770_844ab64cac_319 = True
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_377 = local_t2p_l772_01e028b4d2_329
                        value_378 = value_377 + 1.0
                        local_t2p_l772_01e028b4d2_329 = value_378
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_379 = local_t2p_l770_844ab64cac_319
                if value_379:
                    value_380 = local_t2p_l767_4e0b331f2b_250
                    value_381 = _Vector([], 0)
                    local_t2p_l774_f1bfee5ad1_381 = _Cell(value_381)
                    value_383 = local_t2p_l774_f1bfee5ad1_381
                    value_384 = value_383
                    value_385 = _Vector([], 0)
                    local_t2p_l775_706758f197_385 = _Cell(value_385)
                    value_387 = local_t2p_l775_706758f197_385
                    value_388 = value_387
                    value_389 = _Vector([], 0)
                    local_t2p_l776_8a3d472d54_389 = _Cell(value_389)
                    value_391 = local_t2p_l776_8a3d472d54_389
                    value_392 = value_391
                    value_393 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssSelectorReads_df7c510418(value_380, value_384, value_388, value_392)
                    local_t2p_l777_73013fae5a_393 = _Cell(value_393)
                    value_395 = local_t2p_l777_73013fae5a_393
                    value_396 = value_395
                    local_t2p_l778_53aa33fb10_396 = value_396
                    value_398 = local_t2p_l767_4e0b331f2b_250
                    local_t2p_l779_c8c1da2317_398 = value_398
                    value_400 = local_t2p_l778_53aa33fb10_396
                    value_401 = local_t2p_l744_2ee26dfba0_0
                    value_402 = _Cell(value_401)
                    value_403 = local_t2p_l750_a99328a5cb_6
                    value_404 = _Cell(value_403)
                    value_405 = local_t2p_l757_7ae637eae5_106
                    value_406 = _Cell(value_405)
                    value_407 = local_t2p_l779_c8c1da2317_398
                    value_408 = _Cell(value_407)
                    def value_409(capture0, capture1, capture2, capture3):
                        def invoke():
                            return unit_abede5e06c06.fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9(state, capture0, capture1, capture2, capture3)
                        def clone():
                            value_410 = capture0._value if not capture0._state else capture0.get()
                            value_411 = _Cell(value_410)
                            value_412 = capture1._value if not capture1._state else capture1.get()
                            value_413 = _Cell(value_412)
                            value_414 = capture2._value if not capture2._state else capture2.get()
                            value_415 = _Cell(value_414)
                            value_416 = capture3._value if not capture3._state else capture3.get()
                            value_417 = _Cell(value_416)
                            return value_409(value_411, value_413, value_415, value_417)
                        return _Function(unit_abede5e06c06.fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9, invoke, clone, state._function_code(unit_abede5e06c06.fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9), (state, capture0, capture1, capture2, capture3,))
                    value_418 = value_409(value_402, value_404, value_406, value_408)
                    value_419 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssWithSelectorR_0fa0072e0e(state, value_400, value_418, True)
                    value_420 = None
                    try:
                        value_422 = local_t2p_l751_0ff01b33b6_7
                        if value_422 is None:
                            raise PortableFault(1, None)
                        value_423 = value_422._value if not value_422._state else value_422.get()
                        value_424 = local_t2p_l767_4e0b331f2b_250
                        value_425 = value_424
                        if math.isnan(value_425):
                            value_425 = 0
                        elif math.isinf(value_425):
                            value_425 = ((1 << 64) - 1) if value_425 > 0 else 0
                        else:
                            value_425 = int(value_425)
                        value_426 = int(value_425) & ((1 << 64) - 1)
                        if value_426 < 0 or value_426 >= len(value_423.cells):
                            raise PortableFault(1, None)
                        value_427 = value_423.cells[value_426]
                        value_427 = value_427._value if not value_427._state else value_427.get()
                        if value_427 is None:
                            raise PortableFault(1, None)
                        value_428 = value_427._value if not value_427._state else value_427.get()
                        value_421 = value_428
                    except PortableFault as value_429:
                        value_420 = value_429
                        value_421 = None
                    value_430 = local_t2p_l778_53aa33fb10_396
                    if value_430 is None:
                        raise PortableFault(1, None)
                    value_431 = value_430._value if not value_430._state else value_430.get()
                    value_432 = (value_431._fields[1].get() if value_431._addressed & (1 << 1) else value_431._fields[1])
                    if value_420 is not None:
                        raise value_420
                    value_421._cell(2).value = value_432
                else:
                    value_433 = local_t2p_l757_7ae637eae5_106
                    if value_433 is None:
                        raise PortableFault(1, None)
                    value_434 = value_433._value if not value_433._state else value_433.get()
                    value_435 = local_t2p_l749_43b5bcfde9_5
                    if value_435 is None:
                        raise PortableFault(1, None)
                    value_436 = value_435._value if not value_435._state else value_435.get()
                    if value_436 is None:
                        raise PortableFault(1, None)
                    value_437 = value_436._value if not value_436._state else value_436.get()
                    value_438 = local_t2p_l767_4e0b331f2b_250
                    value_439 = value_438
                    if math.isnan(value_439):
                        value_439 = 0
                    elif math.isinf(value_439):
                        value_439 = ((1 << 64) - 1) if value_439 > 0 else 0
                    else:
                        value_439 = int(value_439)
                    value_440 = int(value_439) & ((1 << 64) - 1)
                    if value_440 < 0 or value_440 >= len(value_437.cells):
                        raise PortableFault(1, None)
                    value_441 = value_437.cells[value_440]
                    value_441 = value_441._value if not value_441._state else value_441.get()
                    value_442 = value_434.capacity
                    try:
                        value_434.cells.append(_Cell(value_441))
                        value_443 = len(value_434.cells)
                        value_434.capacity = value_442 if value_443 <= value_442 else max(value_443, max(1, value_442 * 2))
                        if value_434.capacity != value_442:
                            value_434.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_444 = local_t2p_l767_4e0b331f2b_250
                value_445 = value_444 + 1.0
                local_t2p_l767_4e0b331f2b_250 = value_445
            except _Continue:
                continue
            except _Break:
                break
        value_446 = local_t2p_l745_f8b0d923a9_1
        value_447 = local_t2p_l754_13cbea76dc_41
        if value_446 is None:
            raise PortableFault(1, None)
        value_446._value = value_447
        value_446._state = 0
        value_448 = local_t2p_l746_59fb67cb5d_2
        value_449 = local_t2p_l744_2ee26dfba0_0
        if value_449 is None:
            raise PortableFault(1, None)
        value_450 = value_449._value if not value_449._state else value_449.get()
        value_451 = (value_450._fields[4].get() if value_450._addressed & (1 << 4) else value_450._fields[4])
        if value_448 is None:
            raise PortableFault(1, None)
        value_448._value = value_451
        value_448._state = 0
        value_452 = local_t2p_l747_6887dac200_3
        value_453 = local_t2p_l752_f592c34038_8
        if value_452 is None:
            raise PortableFault(1, None)
        value_452._value = value_453
        value_452._state = 0
        value_454 = local_t2p_l749_43b5bcfde9_5
        value_455 = local_t2p_l757_7ae637eae5_106
        if value_454 is None:
            raise PortableFault(1, None)
        value_454._value = value_455
        value_454._state = 0
        value_456 = local_t2p_l748_c69dc87999_4
        value_457 = local_t2p_l744_2ee26dfba0_0
        if value_457 is None:
            raise PortableFault(1, None)
        value_458 = value_457._value if not value_457._state else value_457.get()
        value_459 = (value_458._fields[5].get() if value_458._addressed & (1 << 5) else value_458._fields[5])
        if value_456 is None:
            raise PortableFault(1, None)
        value_456._value = value_459
        value_456._state = 0
        value_460 = local_t2p_l757_7ae637eae5_106
        return value_460
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
