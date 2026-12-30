# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_css_animation_style_ts_CssAnimati_994dd181ed(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f616e696d6174696f6e5f7374796c655f7473_s437373416e696d6174696f6e53656c656374696f6e5f343339"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_spec_d4f02eaafd(self):
        return self._cell(0)

    @property
    def _slot_keyframe_d4b9bf321d(self):
        return self._cell(1)

    @property
    def _slot_position_5a45245950(self):
        return self._cell(2)

_linked_fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f = False
def fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, local_t2p_l3_4724bf89c3_3, local_t2p_l4_683efe3e44_4, local_t2p_l5_b0cb50bf84_5, _by_value=False):
    "Generated function: fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
        local_t2p_l3_4724bf89c3_3 = local_t2p_l3_4724bf89c3_3._value if not local_t2p_l3_4724bf89c3_3._state else local_t2p_l3_4724bf89c3_3.get()
        local_t2p_l4_683efe3e44_4 = local_t2p_l4_683efe3e44_4._value if not local_t2p_l4_683efe3e44_4._state else local_t2p_l4_683efe3e44_4.get()
        local_t2p_l5_b0cb50bf84_5 = local_t2p_l5_b0cb50bf84_5._value if not local_t2p_l5_b0cb50bf84_5._state else local_t2p_l5_b0cb50bf84_5.get()
    global _linked_fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f, unit_2a43c07b2c6b, unit_79b938eedb28, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f:
        from pcc_web.runtime.units.runtime_source import css_animation_values_05f1d5d21f as unit_2a43c07b2c6b
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f = True
    try:
        value_7 = local_t2p_l5_b0cb50bf84_5
        value_8 = value_7 > 128.0
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: inherited animation property exceeds its source depth profile", True)
        else:
            pass
        value_10 = unit_2a43c07b2c6b.fn_t2p_rt_css_animation_values_ts_cssAnimat_0bfe9de917(state)
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l6_67104717c4_12 = _Cell(value_12)
        value_14 = local_t2p_l6_67104717c4_12
        value_15 = value_14
        local_t2p_l7_cf2c831fd4_15 = value_15
        value_17 = local_t2p_l0_f2d30b3280_0
        value_18 = local_t2p_l1_135d58562b_1
        value_19 = local_t2p_l2_2f5406a576_2
        value_20 = local_t2p_l3_4724bf89c3_3
        value_21 = local_t2p_l4_683efe3e44_4
        value_22 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354(state, value_17, value_18, value_19, value_20, value_21, True)
        local_t2p_l8_73d7c64049_22 = value_22
        value_24 = local_t2p_l8_73d7c64049_22
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
        value_27 = not (value_26)
        if value_27:
            value_28 = local_t2p_l7_cf2c831fd4_15
            return value_28
        else:
            pass
        value_29 = local_t2p_l8_73d7c64049_22
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
        value_32 = local_t2p_l8_73d7c64049_22
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
        value_35 = unit_2a43c07b2c6b.fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6(state, value_31, value_34, True)
        local_t2p_l9_48b1474cb7_35 = value_35
        value_37 = local_t2p_l9_48b1474cb7_35
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
        value_40 = not (value_39)
        if value_40:
            value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid animation declaration reached computed-value selection", True)
        else:
            pass
        value_42 = local_t2p_l9_48b1474cb7_35
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
        value_45 = value_44 == "initial"
        value_46 = value_45
        if not value_45:
            value_47 = local_t2p_l9_48b1474cb7_35
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
            value_50 = value_49 == "unset"
            value_46 = value_50
        if value_46:
            value_51 = local_t2p_l7_cf2c831fd4_15
            return value_51
        else:
            pass
        value_52 = local_t2p_l9_48b1474cb7_35
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
        value_55 = value_54 == "inherit"
        if value_55:
            value_56 = local_t2p_l1_135d58562b_1
            value_57 = local_t2p_l2_2f5406a576_2
            value_58 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_56, value_57, True)
            if value_58 is None:
                raise PortableFault(1, None)
            value_59 = value_58._value if not value_58._state else value_58.get()
            value_60 = (value_59._fields[5].get() if value_59._addressed & (1 << 5) else value_59._fields[5])
            local_t2p_l10_bfb1783f2d_60 = value_60
            value_62 = local_t2p_l10_bfb1783f2d_60
            value_63 = value_62 >= 0.0
            value_64 = value_63
            if value_63:
                value_65 = local_t2p_l1_135d58562b_1
                value_66 = local_t2p_l10_bfb1783f2d_60
                value_67 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_65, value_66, True)
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = (value_68._fields[2].get() if value_68._addressed & (1 << 2) else value_68._fields[2])
                value_70 = value_69 != ""
                value_64 = value_70
            if value_64:
                value_72 = local_t2p_l0_f2d30b3280_0
                value_73 = local_t2p_l1_135d58562b_1
                value_74 = local_t2p_l10_bfb1783f2d_60
                value_75 = local_t2p_l3_4724bf89c3_3
                value_76 = local_t2p_l4_683efe3e44_4
                value_77 = local_t2p_l5_b0cb50bf84_5
                value_78 = value_77 + 1.0
                value_79 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_72, value_73, value_74, value_75, value_76, value_78, True)
                value_71 = value_79
            else:
                value_80 = local_t2p_l7_cf2c831fd4_15
                value_71 = value_80
            return value_71
        else:
            pass
        value_81 = local_t2p_l9_48b1474cb7_35
        if value_81 is None:
            raise PortableFault(1, None)
        value_82 = value_81._value if not value_81._state else value_81.get()
        value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
        return value_83
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841 = False
def fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
        local_t2p_l13_7c5e0b83ce_2 = local_t2p_l13_7c5e0b83ce_2._value if not local_t2p_l13_7c5e0b83ce_2._state else local_t2p_l13_7c5e0b83ce_2.get()
        local_t2p_l14_1e0578a88a_3 = local_t2p_l14_1e0578a88a_3._value if not local_t2p_l14_1e0578a88a_3._state else local_t2p_l14_1e0578a88a_3.get()
    global _linked_fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841, unit_0e067794d24b, unit_79b938eedb28, unit_978244ecfe9e, unit_bc6bfd611a40, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841 = True
    try:
        value_5 = local_t2p_l13_7c5e0b83ce_2
        local_t2p_l15_c11a0aeb31_5 = value_5
        while True:
            value_7 = local_t2p_l15_c11a0aeb31_5
            value_8 = value_7 >= 0.0
            value_9 = value_8
            if not value_9:
                break
            try:
                value_10 = local_t2p_l12_ce5cecb714_1
                value_11 = local_t2p_l15_c11a0aeb31_5
                value_12 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_10, value_11, True)
                local_t2p_l16_0ee134e0ea_12 = value_12
                value_14 = local_t2p_l16_0ee134e0ea_12
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                value_17 = value_16 != ""
                if value_17:
                    value_18 = local_t2p_l11_3de17e38ad_0
                    value_19 = local_t2p_l12_ce5cecb714_1
                    value_20 = local_t2p_l15_c11a0aeb31_5
                    value_21 = local_t2p_l14_1e0578a88a_3
                    value_22 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354(state, value_18, value_19, value_20, "display", value_21, True)
                    local_t2p_l17_abcbcd630c_22 = value_22
                    value_24 = local_t2p_l17_abcbcd630c_22
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24._value if not value_24._state else value_24.get()
                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                    if value_26:
                        value_27 = local_t2p_l17_abcbcd630c_22
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27._value if not value_27._state else value_27.get()
                        value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                        value_30 = local_t2p_l17_abcbcd630c_22
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30._value if not value_30._state else value_30.get()
                        value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                        value_33 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_29, value_32, "value", True)
                        local_t2p_l18_8601e4b9fd_33 = value_33
                        value_35 = local_t2p_l17_abcbcd630c_22
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35._value if not value_35._state else value_35.get()
                        value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                        value_38 = local_t2p_l17_abcbcd630c_22
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38._value if not value_38._state else value_38.get()
                        value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                        value_41 = local_t2p_l18_8601e4b9fd_33
                        value_42 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_40, value_41, "children", True)
                        value_43 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_37, value_42, True)
                        local_t2p_l19_4c1a73dcb3_43 = value_43
                        value_45 = local_t2p_l19_4c1a73dcb3_43
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45._value if not value_45._state else value_45.get()
                        value_47 = len(value_46.cells)
                        value_48 = int(value_47) & ((1 << 64) - 1)
                        value_49 = float(value_48)
                        value_50 = value_49 != 1.0
                        value_51 = value_50
                        if not value_50:
                            value_52 = local_t2p_l17_abcbcd630c_22
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52._value if not value_52._state else value_52.get()
                            value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                            value_55 = local_t2p_l19_4c1a73dcb3_43
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55._value if not value_55._state else value_55.get()
                            value_57 = 0.0
                            if math.isnan(value_57):
                                value_57 = 0
                            elif math.isinf(value_57):
                                value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                            else:
                                value_57 = int(value_57)
                            value_58 = int(value_57) & ((1 << 64) - 1)
                            if value_58 < 0 or value_58 >= len(value_56.cells):
                                raise PortableFault(1, None)
                            value_59 = value_56.cells[value_58]
                            value_59 = value_59._value if not value_59._state else value_59.get()
                            value_60 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_54, value_59, "type", True)
                            value_61 = value_60 != "Identifier"
                            value_51 = value_61
                        if value_51:
                            value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: display requires its original computed-value profile", True)
                        else:
                            pass
                        value_63 = local_t2p_l17_abcbcd630c_22
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63._value if not value_63._state else value_63.get()
                        value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
                        value_66 = local_t2p_l19_4c1a73dcb3_43
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66._value if not value_66._state else value_66.get()
                        value_68 = 0.0
                        if math.isnan(value_68):
                            value_68 = 0
                        elif math.isinf(value_68):
                            value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                        else:
                            value_68 = int(value_68)
                        value_69 = int(value_68) & ((1 << 64) - 1)
                        if value_69 < 0 or value_69 >= len(value_67.cells):
                            raise PortableFault(1, None)
                        value_70 = value_67.cells[value_69]
                        value_70 = value_70._value if not value_70._state else value_70.get()
                        value_71 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_65, value_70, "name", True)
                        value_72 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_71, True)
                        local_t2p_l20_414de710bd_72 = value_72
                        value_74 = local_t2p_l20_414de710bd_72
                        value_75 = value_74 == "none"
                        if value_75:
                            return False
                        else:
                            pass
                        value_76 = local_t2p_l20_414de710bd_72
                        value_77 = value_76 != "block"
                        value_78 = value_77
                        if value_77:
                            value_79 = local_t2p_l20_414de710bd_72
                            value_80 = value_79 != "inline"
                            value_78 = value_80
                        value_81 = value_78
                        if value_78:
                            value_82 = local_t2p_l20_414de710bd_72
                            value_83 = value_82 != "inline-block"
                            value_81 = value_83
                        value_84 = value_81
                        if value_81:
                            value_85 = local_t2p_l20_414de710bd_72
                            value_86 = value_85 != "flex"
                            value_84 = value_86
                        value_87 = value_84
                        if value_84:
                            value_88 = local_t2p_l20_414de710bd_72
                            value_89 = value_88 != "inline-flex"
                            value_87 = value_89
                        value_90 = value_87
                        if value_87:
                            value_91 = local_t2p_l20_414de710bd_72
                            value_92 = value_91 != "grid"
                            value_90 = value_92
                        value_93 = value_90
                        if value_90:
                            value_94 = local_t2p_l20_414de710bd_72
                            value_95 = value_94 != "initial"
                            value_93 = value_95
                        value_96 = value_93
                        if value_93:
                            value_97 = local_t2p_l20_414de710bd_72
                            value_98 = value_97 != "unset"
                            value_96 = value_98
                        value_99 = value_96
                        if value_96:
                            value_100 = local_t2p_l20_414de710bd_72
                            value_101 = value_100 != "inherit"
                            value_99 = value_101
                        if value_99:
                            value_102 = local_t2p_l20_414de710bd_72
                            value_103 = "t2p: CSS display value requires admission: " + value_102
                            value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_103, True)
                        else:
                            pass
                    else:
                        value_105 = local_t2p_l16_0ee134e0ea_12
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_106 = value_105._value if not value_105._state else value_105.get()
                        value_107 = (value_106._fields[3].get() if value_106._addressed & (1 << 3) else value_106._fields[3])
                        value_108 = value_107 == "http://www.w3.org/1999/xhtml"
                        value_109 = value_108
                        if value_108:
                            value_110 = local_t2p_l16_0ee134e0ea_12
                            if value_110 is None:
                                raise PortableFault(1, None)
                            value_111 = value_110._value if not value_110._state else value_110.get()
                            value_112 = (value_111._fields[2].get() if value_111._addressed & (1 << 2) else value_111._fields[2])
                            value_113 = value_112 == "head"
                            value_114 = value_113
                            if not value_113:
                                value_115 = local_t2p_l16_0ee134e0ea_12
                                if value_115 is None:
                                    raise PortableFault(1, None)
                                value_116 = value_115._value if not value_115._state else value_115.get()
                                value_117 = (value_116._fields[2].get() if value_116._addressed & (1 << 2) else value_116._fields[2])
                                value_118 = value_117 == "style"
                                value_114 = value_118
                            value_119 = value_114
                            if not value_114:
                                value_120 = local_t2p_l16_0ee134e0ea_12
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120._value if not value_120._state else value_120.get()
                                value_122 = (value_121._fields[2].get() if value_121._addressed & (1 << 2) else value_121._fields[2])
                                value_123 = value_122 == "script"
                                value_119 = value_123
                            value_124 = value_119
                            if not value_119:
                                value_125 = local_t2p_l16_0ee134e0ea_12
                                if value_125 is None:
                                    raise PortableFault(1, None)
                                value_126 = value_125._value if not value_125._state else value_125.get()
                                value_127 = (value_126._fields[2].get() if value_126._addressed & (1 << 2) else value_126._fields[2])
                                value_128 = value_127 == "link"
                                value_124 = value_128
                            value_129 = value_124
                            if not value_124:
                                value_130 = local_t2p_l16_0ee134e0ea_12
                                if value_130 is None:
                                    raise PortableFault(1, None)
                                value_131 = value_130._value if not value_130._state else value_130.get()
                                value_132 = (value_131._fields[2].get() if value_131._addressed & (1 << 2) else value_131._fields[2])
                                value_133 = value_132 == "meta"
                                value_129 = value_133
                            value_134 = value_129
                            if not value_129:
                                value_135 = local_t2p_l16_0ee134e0ea_12
                                if value_135 is None:
                                    raise PortableFault(1, None)
                                value_136 = value_135._value if not value_135._state else value_135.get()
                                value_137 = (value_136._fields[2].get() if value_136._addressed & (1 << 2) else value_136._fields[2])
                                value_138 = value_137 == "title"
                                value_134 = value_138
                            value_109 = value_134
                        if value_109:
                            return False
                        else:
                            pass
                    value_139 = local_t2p_l11_3de17e38ad_0
                    value_140 = local_t2p_l12_ce5cecb714_1
                    value_141 = local_t2p_l15_c11a0aeb31_5
                    value_142 = local_t2p_l14_1e0578a88a_3
                    value_143 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354(state, value_139, value_140, value_141, "content-visibility", value_142, True)
                    local_t2p_l21_5df930dc86_143 = value_143
                    value_145 = local_t2p_l21_5df930dc86_143
                    if value_145 is None:
                        raise PortableFault(1, None)
                    value_146 = value_145._value if not value_145._state else value_145.get()
                    value_147 = (value_146._fields[0].get() if value_146._addressed & (1 << 0) else value_146._fields[0])
                    if value_147:
                        value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: content visibility requires its native rendering owner", True)
                    else:
                        pass
                else:
                    pass
                value_149 = local_t2p_l15_c11a0aeb31_5
                value_150 = value_149 == 0.0
                if value_150:
                    return True
                else:
                    pass
                value_151 = local_t2p_l16_0ee134e0ea_12
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151._value if not value_151._state else value_151.get()
                value_153 = (value_152._fields[5].get() if value_152._addressed & (1 << 5) else value_152._fields[5])
                local_t2p_l15_c11a0aeb31_5 = value_153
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
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9 = False
def fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, local_t2p_l25_e68f9c066f_3, _by_value=False):
    "Generated function: fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
        local_t2p_l24_80c640f929_2 = local_t2p_l24_80c640f929_2._value if not local_t2p_l24_80c640f929_2._state else local_t2p_l24_80c640f929_2.get()
        local_t2p_l25_e68f9c066f_3 = local_t2p_l25_e68f9c066f_3._value if not local_t2p_l25_e68f9c066f_3._state else local_t2p_l25_e68f9c066f_3.get()
    global _linked_fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9, unit_0e067794d24b, unit_2a43c07b2c6b, unit_79b938eedb28, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import css_animation_values_05f1d5d21f as unit_2a43c07b2c6b
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9 = True
    try:
        value_5 = _Vector([], 0)
        local_t2p_l26_3953cfda15_5 = _Cell(value_5)
        value_7 = local_t2p_l26_3953cfda15_5
        value_8 = value_7
        local_t2p_l27_bbe1d21ecf_8 = value_8
        value_10 = local_t2p_l22_ac72df1520_0
        value_11 = local_t2p_l23_70c7383ef8_1
        value_12 = local_t2p_l24_80c640f929_2
        value_13 = local_t2p_l25_e68f9c066f_3
        value_14 = fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841(state, value_10, value_11, value_12, value_13, True)
        value_15 = not (value_14)
        if value_15:
            value_16 = local_t2p_l27_bbe1d21ecf_8
            return value_16
        else:
            pass
        value_17 = local_t2p_l22_ac72df1520_0
        value_18 = local_t2p_l23_70c7383ef8_1
        value_19 = local_t2p_l24_80c640f929_2
        value_20 = local_t2p_l25_e68f9c066f_3
        value_21 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354(state, value_17, value_18, value_19, "transition", value_20, True)
        local_t2p_l28_fa5f01525c_21 = value_21
        value_23 = local_t2p_l28_fa5f01525c_21
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
        if value_25:
            value_26 = local_t2p_l28_fa5f01525c_21
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
            value_29 = local_t2p_l28_fa5f01525c_21
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
            value_32 = local_t2p_l28_fa5f01525c_21
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
            value_35 = local_t2p_l28_fa5f01525c_21
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
            value_38 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_34, value_37, "value", True)
            value_39 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_31, value_38, "children", True)
            value_40 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_28, value_39, True)
            local_t2p_l29_4c5d1997b2_40 = value_40
            value_42 = local_t2p_l29_4c5d1997b2_40
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = len(value_43.cells)
            value_45 = int(value_44) & ((1 << 64) - 1)
            value_46 = float(value_45)
            value_47 = value_46 != 1.0
            value_48 = value_47
            if not value_47:
                value_49 = local_t2p_l28_fa5f01525c_21
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                value_52 = local_t2p_l29_4c5d1997b2_40
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = 0.0
                if math.isnan(value_54):
                    value_54 = 0
                elif math.isinf(value_54):
                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                else:
                    value_54 = int(value_54)
                value_55 = int(value_54) & ((1 << 64) - 1)
                if value_55 < 0 or value_55 >= len(value_53.cells):
                    raise PortableFault(1, None)
                value_56 = value_53.cells[value_55]
                value_56 = value_56._value if not value_56._state else value_56.get()
                value_57 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_51, value_56, "type", True)
                value_58 = value_57 != "Identifier"
                value_48 = value_58
            value_59 = value_48
            if not value_48:
                value_60 = local_t2p_l28_fa5f01525c_21
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60._value if not value_60._state else value_60.get()
                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                value_63 = local_t2p_l29_4c5d1997b2_40
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63._value if not value_63._state else value_63.get()
                value_65 = 0.0
                if math.isnan(value_65):
                    value_65 = 0
                elif math.isinf(value_65):
                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                else:
                    value_65 = int(value_65)
                value_66 = int(value_65) & ((1 << 64) - 1)
                if value_66 < 0 or value_66 >= len(value_64.cells):
                    raise PortableFault(1, None)
                value_67 = value_64.cells[value_66]
                value_67 = value_67._value if not value_67._state else value_67.get()
                value_68 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_62, value_67, "name", True)
                value_69 = value_68 != "none"
                value_59 = value_69
            if value_59:
                value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS transitions require their original style-change protocol", True)
            else:
                pass
        else:
            pass
        value_71 = local_t2p_l22_ac72df1520_0
        value_72 = local_t2p_l23_70c7383ef8_1
        value_73 = local_t2p_l24_80c640f929_2
        value_74 = local_t2p_l25_e68f9c066f_3
        value_75 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_71, value_72, value_73, "animation-name", value_74, 0.0, True)
        local_t2p_l30_f4b3324412_75 = value_75
        value_77 = local_t2p_l22_ac72df1520_0
        value_78 = local_t2p_l23_70c7383ef8_1
        value_79 = local_t2p_l24_80c640f929_2
        value_80 = local_t2p_l25_e68f9c066f_3
        value_81 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_77, value_78, value_79, "animation-duration", value_80, 0.0, True)
        local_t2p_l31_c45a39a612_81 = value_81
        value_83 = local_t2p_l22_ac72df1520_0
        value_84 = local_t2p_l23_70c7383ef8_1
        value_85 = local_t2p_l24_80c640f929_2
        value_86 = local_t2p_l25_e68f9c066f_3
        value_87 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_83, value_84, value_85, "animation-delay", value_86, 0.0, True)
        local_t2p_l32_adacdc6612_87 = value_87
        value_89 = local_t2p_l22_ac72df1520_0
        value_90 = local_t2p_l23_70c7383ef8_1
        value_91 = local_t2p_l24_80c640f929_2
        value_92 = local_t2p_l25_e68f9c066f_3
        value_93 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_89, value_90, value_91, "animation-iteration-count", value_92, 0.0, True)
        local_t2p_l33_2273933e52_93 = value_93
        value_95 = local_t2p_l22_ac72df1520_0
        value_96 = local_t2p_l23_70c7383ef8_1
        value_97 = local_t2p_l24_80c640f929_2
        value_98 = local_t2p_l25_e68f9c066f_3
        value_99 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_95, value_96, value_97, "animation-direction", value_98, 0.0, True)
        local_t2p_l34_ff37ecc8ca_99 = value_99
        value_101 = local_t2p_l22_ac72df1520_0
        value_102 = local_t2p_l23_70c7383ef8_1
        value_103 = local_t2p_l24_80c640f929_2
        value_104 = local_t2p_l25_e68f9c066f_3
        value_105 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_101, value_102, value_103, "animation-fill-mode", value_104, 0.0, True)
        local_t2p_l35_b2aa569bbd_105 = value_105
        value_107 = local_t2p_l22_ac72df1520_0
        value_108 = local_t2p_l23_70c7383ef8_1
        value_109 = local_t2p_l24_80c640f929_2
        value_110 = local_t2p_l25_e68f9c066f_3
        value_111 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_107, value_108, value_109, "animation-timing-function", value_110, 0.0, True)
        local_t2p_l36_817f2a98e4_111 = value_111
        value_113 = local_t2p_l22_ac72df1520_0
        value_114 = local_t2p_l23_70c7383ef8_1
        value_115 = local_t2p_l24_80c640f929_2
        value_116 = local_t2p_l25_e68f9c066f_3
        value_117 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_113, value_114, value_115, "animation-play-state", value_116, 0.0, True)
        local_t2p_l37_91a9f6584d_117 = value_117
        local_t2p_l38_1ba6fabe56_118 = 0.0
        while True:
            value_120 = local_t2p_l38_1ba6fabe56_118
            value_121 = local_t2p_l30_f4b3324412_75
            if value_121 is None:
                raise PortableFault(1, None)
            value_122 = value_121._value if not value_121._state else value_121.get()
            value_123 = len(value_122.cells)
            value_124 = int(value_123) & ((1 << 64) - 1)
            value_125 = float(value_124)
            value_126 = value_120 < value_125
            value_127 = value_126
            if not value_127:
                break
            try:
                value_128 = local_t2p_l30_f4b3324412_75
                if value_128 is None:
                    raise PortableFault(1, None)
                value_129 = value_128._value if not value_128._state else value_128.get()
                value_130 = local_t2p_l38_1ba6fabe56_118
                value_131 = value_130
                if math.isnan(value_131):
                    value_131 = 0
                elif math.isinf(value_131):
                    value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                else:
                    value_131 = int(value_131)
                value_132 = int(value_131) & ((1 << 64) - 1)
                if value_132 < 0 or value_132 >= len(value_129.cells):
                    raise PortableFault(1, None)
                value_133 = value_129.cells[value_132]
                value_133 = value_133._value if not value_133._state else value_133.get()
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133._value if not value_133._state else value_133.get()
                value_135 = (value_134._fields[0].get() if value_134._addressed & (1 << 0) else value_134._fields[0])
                local_t2p_l39_f5e4bdac94_135 = value_135
                value_137 = local_t2p_l39_f5e4bdac94_135
                value_138 = value_137 == ""
                if value_138:
                    raise _Continue()
                else:
                    pass
                value_139 = local_t2p_l22_ac72df1520_0
                value_140 = local_t2p_l39_f5e4bdac94_135
                value_141 = local_t2p_l25_e68f9c066f_3
                value_142 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssKeyframe_10966__653c1bb2b8(state, value_139, value_140, value_141, True)
                local_t2p_l40_8779ef86a9_142 = value_142
                value_144 = local_t2p_l40_8779ef86a9_142
                value_145 = value_144 < 0.0
                if value_145:
                    raise _Continue()
                else:
                    pass
                value_146 = local_t2p_l39_f5e4bdac94_135
                value_147 = local_t2p_l31_c45a39a612_81
                if value_147 is None:
                    raise PortableFault(1, None)
                value_148 = value_147._value if not value_147._state else value_147.get()
                value_149 = local_t2p_l38_1ba6fabe56_118
                value_150 = local_t2p_l31_c45a39a612_81
                if value_150 is None:
                    raise PortableFault(1, None)
                value_151 = value_150._value if not value_150._state else value_150.get()
                value_152 = len(value_151.cells)
                value_153 = int(value_152) & ((1 << 64) - 1)
                value_154 = float(value_153)
                if value_154 == 0.0:
                    value_155 = float('nan')
                else:
                    try:
                        value_155 = math.fmod(value_149, value_154)
                    except ValueError:
                        value_155 = float('nan')
                value_156 = value_155
                if math.isnan(value_156):
                    value_156 = 0
                elif math.isinf(value_156):
                    value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                else:
                    value_156 = int(value_156)
                value_157 = int(value_156) & ((1 << 64) - 1)
                if value_157 < 0 or value_157 >= len(value_148.cells):
                    raise PortableFault(1, None)
                value_158 = value_148.cells[value_157]
                value_158 = value_158._value if not value_158._state else value_158.get()
                if value_158 is None:
                    raise PortableFault(1, None)
                value_159 = value_158._value if not value_158._state else value_158.get()
                value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                value_161 = local_t2p_l32_adacdc6612_87
                if value_161 is None:
                    raise PortableFault(1, None)
                value_162 = value_161._value if not value_161._state else value_161.get()
                value_163 = local_t2p_l38_1ba6fabe56_118
                value_164 = local_t2p_l32_adacdc6612_87
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164._value if not value_164._state else value_164.get()
                value_166 = len(value_165.cells)
                value_167 = int(value_166) & ((1 << 64) - 1)
                value_168 = float(value_167)
                if value_168 == 0.0:
                    value_169 = float('nan')
                else:
                    try:
                        value_169 = math.fmod(value_163, value_168)
                    except ValueError:
                        value_169 = float('nan')
                value_170 = value_169
                if math.isnan(value_170):
                    value_170 = 0
                elif math.isinf(value_170):
                    value_170 = ((1 << 64) - 1) if value_170 > 0 else 0
                else:
                    value_170 = int(value_170)
                value_171 = int(value_170) & ((1 << 64) - 1)
                if value_171 < 0 or value_171 >= len(value_162.cells):
                    raise PortableFault(1, None)
                value_172 = value_162.cells[value_171]
                value_172 = value_172._value if not value_172._state else value_172.get()
                if value_172 is None:
                    raise PortableFault(1, None)
                value_173 = value_172._value if not value_172._state else value_172.get()
                value_174 = (value_173._fields[2].get() if value_173._addressed & (1 << 2) else value_173._fields[2])
                value_175 = local_t2p_l33_2273933e52_93
                if value_175 is None:
                    raise PortableFault(1, None)
                value_176 = value_175._value if not value_175._state else value_175.get()
                value_177 = local_t2p_l38_1ba6fabe56_118
                value_178 = local_t2p_l33_2273933e52_93
                if value_178 is None:
                    raise PortableFault(1, None)
                value_179 = value_178._value if not value_178._state else value_178.get()
                value_180 = len(value_179.cells)
                value_181 = int(value_180) & ((1 << 64) - 1)
                value_182 = float(value_181)
                if value_182 == 0.0:
                    value_183 = float('nan')
                else:
                    try:
                        value_183 = math.fmod(value_177, value_182)
                    except ValueError:
                        value_183 = float('nan')
                value_184 = value_183
                if math.isnan(value_184):
                    value_184 = 0
                elif math.isinf(value_184):
                    value_184 = ((1 << 64) - 1) if value_184 > 0 else 0
                else:
                    value_184 = int(value_184)
                value_185 = int(value_184) & ((1 << 64) - 1)
                if value_185 < 0 or value_185 >= len(value_176.cells):
                    raise PortableFault(1, None)
                value_186 = value_176.cells[value_185]
                value_186 = value_186._value if not value_186._state else value_186.get()
                if value_186 is None:
                    raise PortableFault(1, None)
                value_187 = value_186._value if not value_186._state else value_186.get()
                value_188 = (value_187._fields[3].get() if value_187._addressed & (1 << 3) else value_187._fields[3])
                value_189 = local_t2p_l34_ff37ecc8ca_99
                if value_189 is None:
                    raise PortableFault(1, None)
                value_190 = value_189._value if not value_189._state else value_189.get()
                value_191 = local_t2p_l38_1ba6fabe56_118
                value_192 = local_t2p_l34_ff37ecc8ca_99
                if value_192 is None:
                    raise PortableFault(1, None)
                value_193 = value_192._value if not value_192._state else value_192.get()
                value_194 = len(value_193.cells)
                value_195 = int(value_194) & ((1 << 64) - 1)
                value_196 = float(value_195)
                if value_196 == 0.0:
                    value_197 = float('nan')
                else:
                    try:
                        value_197 = math.fmod(value_191, value_196)
                    except ValueError:
                        value_197 = float('nan')
                value_198 = value_197
                if math.isnan(value_198):
                    value_198 = 0
                elif math.isinf(value_198):
                    value_198 = ((1 << 64) - 1) if value_198 > 0 else 0
                else:
                    value_198 = int(value_198)
                value_199 = int(value_198) & ((1 << 64) - 1)
                if value_199 < 0 or value_199 >= len(value_190.cells):
                    raise PortableFault(1, None)
                value_200 = value_190.cells[value_199]
                value_200 = value_200._value if not value_200._state else value_200.get()
                if value_200 is None:
                    raise PortableFault(1, None)
                value_201 = value_200._value if not value_200._state else value_200.get()
                value_202 = (value_201._fields[4].get() if value_201._addressed & (1 << 4) else value_201._fields[4])
                value_203 = local_t2p_l35_b2aa569bbd_105
                if value_203 is None:
                    raise PortableFault(1, None)
                value_204 = value_203._value if not value_203._state else value_203.get()
                value_205 = local_t2p_l38_1ba6fabe56_118
                value_206 = local_t2p_l35_b2aa569bbd_105
                if value_206 is None:
                    raise PortableFault(1, None)
                value_207 = value_206._value if not value_206._state else value_206.get()
                value_208 = len(value_207.cells)
                value_209 = int(value_208) & ((1 << 64) - 1)
                value_210 = float(value_209)
                if value_210 == 0.0:
                    value_211 = float('nan')
                else:
                    try:
                        value_211 = math.fmod(value_205, value_210)
                    except ValueError:
                        value_211 = float('nan')
                value_212 = value_211
                if math.isnan(value_212):
                    value_212 = 0
                elif math.isinf(value_212):
                    value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                else:
                    value_212 = int(value_212)
                value_213 = int(value_212) & ((1 << 64) - 1)
                if value_213 < 0 or value_213 >= len(value_204.cells):
                    raise PortableFault(1, None)
                value_214 = value_204.cells[value_213]
                value_214 = value_214._value if not value_214._state else value_214.get()
                if value_214 is None:
                    raise PortableFault(1, None)
                value_215 = value_214._value if not value_214._state else value_214.get()
                value_216 = (value_215._fields[5].get() if value_215._addressed & (1 << 5) else value_215._fields[5])
                value_217 = local_t2p_l36_817f2a98e4_111
                if value_217 is None:
                    raise PortableFault(1, None)
                value_218 = value_217._value if not value_217._state else value_217.get()
                value_219 = local_t2p_l38_1ba6fabe56_118
                value_220 = local_t2p_l36_817f2a98e4_111
                if value_220 is None:
                    raise PortableFault(1, None)
                value_221 = value_220._value if not value_220._state else value_220.get()
                value_222 = len(value_221.cells)
                value_223 = int(value_222) & ((1 << 64) - 1)
                value_224 = float(value_223)
                if value_224 == 0.0:
                    value_225 = float('nan')
                else:
                    try:
                        value_225 = math.fmod(value_219, value_224)
                    except ValueError:
                        value_225 = float('nan')
                value_226 = value_225
                if math.isnan(value_226):
                    value_226 = 0
                elif math.isinf(value_226):
                    value_226 = ((1 << 64) - 1) if value_226 > 0 else 0
                else:
                    value_226 = int(value_226)
                value_227 = int(value_226) & ((1 << 64) - 1)
                if value_227 < 0 or value_227 >= len(value_218.cells):
                    raise PortableFault(1, None)
                value_228 = value_218.cells[value_227]
                value_228 = value_228._value if not value_228._state else value_228.get()
                if value_228 is None:
                    raise PortableFault(1, None)
                value_229 = value_228._value if not value_228._state else value_228.get()
                value_230 = (value_229._fields[6].get() if value_229._addressed & (1 << 6) else value_229._fields[6])
                value_231 = local_t2p_l37_91a9f6584d_117
                if value_231 is None:
                    raise PortableFault(1, None)
                value_232 = value_231._value if not value_231._state else value_231.get()
                value_233 = local_t2p_l38_1ba6fabe56_118
                value_234 = local_t2p_l37_91a9f6584d_117
                if value_234 is None:
                    raise PortableFault(1, None)
                value_235 = value_234._value if not value_234._state else value_234.get()
                value_236 = len(value_235.cells)
                value_237 = int(value_236) & ((1 << 64) - 1)
                value_238 = float(value_237)
                if value_238 == 0.0:
                    value_239 = float('nan')
                else:
                    try:
                        value_239 = math.fmod(value_233, value_238)
                    except ValueError:
                        value_239 = float('nan')
                value_240 = value_239
                if math.isnan(value_240):
                    value_240 = 0
                elif math.isinf(value_240):
                    value_240 = ((1 << 64) - 1) if value_240 > 0 else 0
                else:
                    value_240 = int(value_240)
                value_241 = int(value_240) & ((1 << 64) - 1)
                if value_241 < 0 or value_241 >= len(value_232.cells):
                    raise PortableFault(1, None)
                value_242 = value_232.cells[value_241]
                value_242 = value_242._value if not value_242._state else value_242.get()
                if value_242 is None:
                    raise PortableFault(1, None)
                value_243 = value_242._value if not value_242._state else value_242.get()
                value_244 = (value_243._fields[7].get() if value_243._addressed & (1 << 7) else value_243._fields[7])
                value_245 = unit_2a43c07b2c6b.Type_t2p_rt_css_animation_values_ts_CssAnimat_de6fc25680(value_146, value_160, value_174, value_188, value_202, value_216, value_230, value_244)
                local_t2p_l41_2e65edf862_245 = _Cell(value_245)
                value_247 = local_t2p_l41_2e65edf862_245
                value_248 = value_247
                local_t2p_l42_cf6373f4d7_248 = value_248
                value_250 = local_t2p_l27_bbe1d21ecf_8
                if value_250 is None:
                    raise PortableFault(1, None)
                value_251 = value_250._value if not value_250._state else value_250.get()
                value_252 = local_t2p_l42_cf6373f4d7_248
                value_253 = local_t2p_l40_8779ef86a9_142
                value_254 = local_t2p_l38_1ba6fabe56_118
                value_255 = Type_t2p_rt_css_animation_style_ts_CssAnimati_994dd181ed(value_252, value_253, value_254)
                local_t2p_l43_afdf41e8b9_255 = _Cell(value_255)
                value_257 = local_t2p_l43_afdf41e8b9_255
                value_258 = value_257
                value_259 = value_251.capacity
                try:
                    value_251.cells.append(_Cell(value_258))
                    value_260 = len(value_251.cells)
                    value_251.capacity = value_259 if value_260 <= value_259 else max(value_260, max(1, value_259 * 2))
                    if value_251.capacity != value_259:
                        value_251.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_261 = local_t2p_l38_1ba6fabe56_118
                value_262 = value_261 + 1.0
                local_t2p_l38_1ba6fabe56_118 = value_262
            except _Continue:
                continue
            except _Break:
                break
        value_263 = local_t2p_l27_bbe1d21ecf_8
        return value_263
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
