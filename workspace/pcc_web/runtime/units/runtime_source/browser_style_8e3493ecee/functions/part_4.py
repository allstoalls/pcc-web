# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_state_10496____82d5921842 = False
def fn_t2p_rt_browser_style_ts_state_10496____82d5921842(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_state_10496____82d5921842"
    if not _by_value:
        local_t2p_l112_d2555c70f0_0 = local_t2p_l112_d2555c70f0_0._value if not local_t2p_l112_d2555c70f0_0._state else local_t2p_l112_d2555c70f0_0.get()
        local_t2p_l113_2af19f2002_1 = local_t2p_l113_2af19f2002_1._value if not local_t2p_l113_2af19f2002_1._state else local_t2p_l113_2af19f2002_1.get()
    global _linked_fn_t2p_rt_browser_style_ts_state_10496____82d5921842, unit_6246d272c105, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_style_ts_state_10496____82d5921842:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_style_ts_state_10496____82d5921842 = True
    try:
        local_t2p_l114_c1b047f1d0_2 = 0.0
        while True:
            value_4 = local_t2p_l114_c1b047f1d0_2
            value_5 = local_t2p_l112_d2555c70f0_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_4 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l112_d2555c70f0_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l114_c1b047f1d0_2
                value_19 = value_18
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_20 < 0 or value_20 >= len(value_17.cells):
                    raise PortableFault(1, None)
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = local_t2p_l113_2af19f2002_1
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_23, value_24, True)
                if value_25:
                    value_26 = local_t2p_l112_d2555c70f0_0
                    value_27 = local_t2p_l112_d2555c70f0_0
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = local_t2p_l114_c1b047f1d0_2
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
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                    value_37 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, value_26, value_36, True)
                    value_38 = local_t2p_l112_d2555c70f0_0
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = local_t2p_l114_c1b047f1d0_2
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
                    value_45 = value_41.cells[value_44]
                    value_45 = value_45._value if not value_45._state else value_45.get()
                    return value_45
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_46 = local_t2p_l114_c1b047f1d0_2
                value_47 = value_46 + 1.0
                local_t2p_l114_c1b047f1d0_2 = value_47
            except _Continue:
                continue
            except _Break:
                break
        value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        value_49 = local_t2p_l112_d2555c70f0_0
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = 0.0
        if math.isnan(value_53):
            value_53 = 0
        elif math.isinf(value_53):
            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
        else:
            value_53 = int(value_53)
        value_54 = int(value_53) & ((1 << 64) - 1)
        if value_54 < 0 or value_54 >= len(value_52.cells):
            raise PortableFault(1, None)
        value_55 = value_52.cells[value_54]
        value_55 = value_55._value if not value_55._state else value_55.get()
        return value_55
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_authorBackground_45adde8899 = False
def fn_t2p_rt_browser_style_ts_authorBackground_45adde8899(state, local_t2p_l326_c078a6d1d4_0, local_t2p_l327_e6eb69a503_1, local_t2p_l328_670452ffce_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_authorBackground_45adde8899"
    if not _by_value:
        local_t2p_l326_c078a6d1d4_0 = local_t2p_l326_c078a6d1d4_0._value if not local_t2p_l326_c078a6d1d4_0._state else local_t2p_l326_c078a6d1d4_0.get()
        local_t2p_l327_e6eb69a503_1 = local_t2p_l327_e6eb69a503_1._value if not local_t2p_l327_e6eb69a503_1._state else local_t2p_l327_e6eb69a503_1.get()
        local_t2p_l328_670452ffce_2 = local_t2p_l328_670452ffce_2._value if not local_t2p_l328_670452ffce_2._state else local_t2p_l328_670452ffce_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_authorBackground_45adde8899, unit_0e067794d24b, unit_79b938eedb28, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_style_ts_authorBackground_45adde8899:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_style_ts_authorBackground_45adde8899 = True
    try:
        value_4 = local_t2p_l326_c078a6d1d4_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_8 - 1.0
        local_t2p_l329_66e44cccec_9 = value_9
        while True:
            value_11 = local_t2p_l329_66e44cccec_9
            value_12 = value_11 >= 0.0
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l326_c078a6d1d4_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = local_t2p_l329_66e44cccec_9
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
                local_t2p_l330_a7a556d2e6_19 = value_19
                value_21 = local_t2p_l330_a7a556d2e6_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[4].get() if value_22._addressed & (1 << 4) else value_22._fields[4])
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.invoke()
                value_25 = local_t2p_l330_a7a556d2e6_19
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                value_28 = local_t2p_l327_e6eb69a503_1
                value_29 = local_t2p_l328_670452ffce_2
                value_30 = local_t2p_l330_a7a556d2e6_19
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                value_33 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinningAuthor_9_6352ba4549(state, value_27, value_28, value_29, "background-color", value_32, True)
                local_t2p_l331_04a0b96ad3_33 = value_33
                value_35 = local_t2p_l331_04a0b96ad3_33
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                value_38 = not (value_37)
                if value_38:
                    raise _Continue()
                else:
                    pass
                value_39 = local_t2p_l331_04a0b96ad3_33
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                local_t2p_l332_2e8e5cea2c_41 = value_41
                value_43 = local_t2p_l332_2e8e5cea2c_41
                value_44 = local_t2p_l331_04a0b96ad3_33
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                value_47 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_43, value_46, "value", True)
                local_t2p_l333_c4a0bbdee7_47 = value_47
                value_49 = local_t2p_l332_2e8e5cea2c_41
                value_50 = local_t2p_l332_2e8e5cea2c_41
                value_51 = local_t2p_l333_c4a0bbdee7_47
                value_52 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_50, value_51, "children", True)
                value_53 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_49, value_52, True)
                local_t2p_l334_b526001ead_53 = value_53
                value_55 = local_t2p_l334_b526001ead_53
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = len(value_56.cells)
                value_58 = int(value_57) & ((1 << 64) - 1)
                value_59 = float(value_58)
                value_60 = value_59 != 1.0
                if value_60:
                    value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: compound computed background-color requires color syntax", True)
                else:
                    pass
                value_62 = local_t2p_l334_b526001ead_53
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = 0.0
                if math.isnan(value_64):
                    value_64 = 0
                elif math.isinf(value_64):
                    value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                else:
                    value_64 = int(value_64)
                value_65 = int(value_64) & ((1 << 64) - 1)
                if value_65 < 0 or value_65 >= len(value_63.cells):
                    raise PortableFault(1, None)
                value_66 = value_63.cells[value_65]
                value_66 = value_66._value if not value_66._state else value_66.get()
                local_t2p_l335_a902c26e78_66 = value_66
                value_68 = local_t2p_l332_2e8e5cea2c_41
                value_69 = local_t2p_l335_a902c26e78_66
                value_70 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_68, value_69, "type", True)
                local_t2p_l336_38fbb941ca_70 = value_70
                value_72 = local_t2p_l336_38fbb941ca_70
                value_73 = value_72 == "Hash"
                if value_73:
                    value_74 = local_t2p_l332_2e8e5cea2c_41
                    value_75 = local_t2p_l335_a902c26e78_66
                    value_76 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_74, value_75, "value", True)
                    value_77 = "#" + value_76
                    return value_77
                else:
                    pass
                value_78 = local_t2p_l336_38fbb941ca_70
                value_79 = value_78 == "Identifier"
                if value_79:
                    value_80 = local_t2p_l332_2e8e5cea2c_41
                    value_81 = local_t2p_l335_a902c26e78_66
                    value_82 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_80, value_81, "name", True)
                    return value_82
                else:
                    pass
                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: linked background color token requires its computed value", True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_84 = local_t2p_l329_66e44cccec_9
                value_85 = value_84 - 1.0
                local_t2p_l329_66e44cccec_9 = value_85
            except _Continue:
                continue
            except _Break:
                break
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee(state, local_t2p_l536_9efe786c56_0, local_t2p_l537_b6bbef3564_1, local_t2p_l538_5b7157ca52_2, local_t2p_l539_8d81df9e6d_3, local_t2p_l540_bee0969299_4, local_t2p_l541_21c83f85b0_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee"
    if not _by_value:
        local_t2p_l536_9efe786c56_0 = local_t2p_l536_9efe786c56_0._value if not local_t2p_l536_9efe786c56_0._state else local_t2p_l536_9efe786c56_0.get()
        local_t2p_l537_b6bbef3564_1 = local_t2p_l537_b6bbef3564_1._value if not local_t2p_l537_b6bbef3564_1._state else local_t2p_l537_b6bbef3564_1.get()
        local_t2p_l538_5b7157ca52_2 = local_t2p_l538_5b7157ca52_2._value if not local_t2p_l538_5b7157ca52_2._state else local_t2p_l538_5b7157ca52_2.get()
        local_t2p_l539_8d81df9e6d_3 = local_t2p_l539_8d81df9e6d_3._value if not local_t2p_l539_8d81df9e6d_3._state else local_t2p_l539_8d81df9e6d_3.get()
        local_t2p_l540_bee0969299_4 = local_t2p_l540_bee0969299_4._value if not local_t2p_l540_bee0969299_4._state else local_t2p_l540_bee0969299_4.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee, unit_2287a2607fec, unit_557cc4ea44b0, unit_6246d272c105, unit_71732140551d, unit_98bdfc8f3ce0, unit_ac2a4879f67a, unit_b1718dedae56, unit_bac604d1f20d, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_ec3a391ded23, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_7 as unit_2287a2607fec
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_8 as unit_bac604d1f20d
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee = True
    try:
        value_7 = local_t2p_l537_b6bbef3564_1
        value_8 = local_t2p_l540_bee0969299_4
        value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_7, value_8, "Element", True)
        local_t2p_l542_38d677de85_9 = value_9
        value_11 = local_t2p_l537_b6bbef3564_1
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        value_14 = local_t2p_l542_38d677de85_9
        value_15 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_13, value_14, True)
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
        value_18 = local_t2p_l539_8d81df9e6d_3
        value_19 = value_17 != value_18
        if value_19:
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_20
        else:
            pass
        local_t2p_l543_2f6cc98940_20 = 0.0
        while True:
            value_22 = local_t2p_l543_2f6cc98940_20
            value_23 = local_t2p_l536_9efe786c56_0
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = len(value_26.cells)
            value_28 = int(value_27) & ((1 << 64) - 1)
            value_29 = float(value_28)
            value_30 = value_22 < value_29
            value_31 = value_30
            if not value_31:
                break
            try:
                value_32 = local_t2p_l536_9efe786c56_0
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = local_t2p_l543_2f6cc98940_20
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
                value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                value_42 = local_t2p_l542_38d677de85_9
                value_43 = value_41 == value_42
                if value_43:
                    value_44 = local_t2p_l536_9efe786c56_0
                    value_45 = local_t2p_l542_38d677de85_9
                    value_46 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, value_44, value_45, True)
                    value_47 = local_t2p_l536_9efe786c56_0
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = local_t2p_l543_2f6cc98940_20
                    value_52 = value_51
                    if math.isnan(value_52):
                        value_52 = 0
                    elif math.isinf(value_52):
                        value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                    else:
                        value_52 = int(value_52)
                    value_53 = int(value_52) & ((1 << 64) - 1)
                    if value_53 < 0 or value_53 >= len(value_50.cells):
                        raise PortableFault(1, None)
                    value_54 = value_50.cells[value_53]
                    value_54 = value_54._value if not value_54._state else value_54.get()
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54._value if not value_54._state else value_54.get()
                    value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                    return value_56
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_57 = local_t2p_l543_2f6cc98940_20
                value_58 = value_57 + 1.0
                local_t2p_l543_2f6cc98940_20 = value_58
            except _Continue:
                continue
            except _Break:
                break
        value_59 = local_t2p_l537_b6bbef3564_1
        if value_59 is None:
            raise PortableFault(1, None)
        value_60 = value_59._value if not value_59._state else value_59.get()
        value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
        value_62 = local_t2p_l542_38d677de85_9
        value_63 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_61, value_62, "style", True)
        local_t2p_l544_4bfd037262_63 = value_63
        value_65 = local_t2p_l544_4bfd037262_63
        value_66 = value_65.tag
        value_67 = value_66 == 4
        if value_67:
            value_69 = local_t2p_l544_4bfd037262_63
            if value_69.tag != 4:
                raise PortableFault(1, None)
            value_70 = (value_69._payload[0] if type(value_69._payload) is tuple else value_69._payload[0].get())
            value_68 = value_70
        else:
            value_68 = ""
        local_t2p_l545_923cc8f8e1_70 = value_68
        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_73 = local_t2p_l540_bee0969299_4
        value_74 = local_t2p_l542_38d677de85_9
        value_75 = local_t2p_l545_923cc8f8e1_70
        value_76 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36(state, value_75, True)
        value_77 = local_t2p_l545_923cc8f8e1_70
        value_78 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_Style_1714____12a3fc3cef(value_72, value_73, value_74, value_77, value_76)
        local_t2p_l546_a6850d7b55_78 = _Cell(value_78)
        value_80 = local_t2p_l546_a6850d7b55_78
        value_81 = value_80
        local_t2p_l547_9596fa1b52_81 = value_81
        value_83 = local_t2p_l538_5b7157ca52_2
        value_84 = local_t2p_l536_9efe786c56_0
        value_85 = _Cell(value_84)
        value_86 = local_t2p_l542_38d677de85_9
        value_87 = _Cell(value_86)
        def value_88(capture0, capture1):
            def invoke(argument2):
                return unit_71732140551d.fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_89 = capture0._value if not capture0._state else capture0.get()
                value_90 = _Cell(value_89)
                value_91 = capture1._value if not capture1._state else capture1.get()
                value_92 = _Cell(value_91)
                return value_88(value_90, value_92)
            return _Function(unit_71732140551d.fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790, invoke, clone, state._function_code(unit_71732140551d.fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790), (state, capture0, capture1,))
        value_93 = value_88(value_85, value_87)
        value_94 = value_93
        value_95 = local_t2p_l536_9efe786c56_0
        value_96 = _Cell(value_95)
        value_97 = local_t2p_l547_9596fa1b52_81
        value_98 = _Cell(value_97)
        def value_99(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_100 = capture0._value if not capture0._state else capture0.get()
                value_101 = _Cell(value_100)
                value_102 = capture1._value if not capture1._state else capture1.get()
                value_103 = _Cell(value_102)
                return value_99(value_101, value_103)
            return _Function(unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d, invoke, clone, state._function_code(unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d), (state, capture0, capture1,))
        value_104 = value_99(value_96, value_98)
        value_105 = value_104
        def value_106():
            def invoke(argument0):
                return unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d(state, _Cell(argument0))
            def clone():
                return value_106()
            return _Function(unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d, invoke, clone, state._function_code(unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d), (state, ))
        value_107 = value_106()
        value_108 = value_107
        value_109 = local_t2p_l536_9efe786c56_0
        value_110 = _Cell(value_109)
        value_111 = local_t2p_l542_38d677de85_9
        value_112 = _Cell(value_111)
        def value_113(capture0, capture1):
            def invoke(argument2):
                return unit_2287a2607fec.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_114 = capture0._value if not capture0._state else capture0.get()
                value_115 = _Cell(value_114)
                value_116 = capture1._value if not capture1._state else capture1.get()
                value_117 = _Cell(value_116)
                return value_113(value_115, value_117)
            return _Function(unit_2287a2607fec.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6, invoke, clone, state._function_code(unit_2287a2607fec.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6), (state, capture0, capture1,))
        value_118 = value_113(value_110, value_112)
        value_119 = value_118
        def value_120():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_120()
            return _Function(unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc, invoke, clone, state._function_code(unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc), (state, ))
        value_121 = value_120()
        value_122 = value_121
        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (value_94, value_105, value_108, value_119, value_122,))
        value_124 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_83, value_123, True)
        value_125 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_124, True)
        local_t2p_l548_ea772ff224_125 = value_125
        value_127 = local_t2p_l548_ea772ff224_125
        value_128 = value_127.tag
        value_129 = value_128 == 7
        if value_129:
            value_130 = None
            try:
                value_132 = local_t2p_l548_ea772ff224_125
                if value_132.tag != 7:
                    raise PortableFault(1, None)
                value_133 = (value_132._payload[0] if type(value_132._payload) is tuple else value_132._payload[0].get())
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133._value if not value_133._state else value_133.get()
                value_131 = value_134
            except PortableFault as value_135:
                value_130 = value_135
                value_131 = None
            if value_130 is not None:
                raise value_130
            value_131._cell(10).value = True
        else:
            pass
        value_136 = None
        try:
            value_138 = local_t2p_l547_9596fa1b52_81
            if value_138 is None:
                raise PortableFault(1, None)
            value_139 = value_138._value if not value_138._state else value_138.get()
            value_137 = value_139
        except PortableFault as value_140:
            value_136 = value_140
            value_137 = None
        value_141 = local_t2p_l548_ea772ff224_125
        if value_136 is not None:
            raise value_136
        value_137._cell(0).value = value_141
        value_142 = local_t2p_l536_9efe786c56_0
        if value_142 is None:
            raise PortableFault(1, None)
        value_143 = value_142._value if not value_142._state else value_142.get()
        value_144 = (value_143._fields[1].get() if value_143._addressed & (1 << 1) else value_143._fields[1])
        if value_144 is None:
            raise PortableFault(1, None)
        value_145 = value_144._value if not value_144._state else value_144.get()
        value_146 = local_t2p_l547_9596fa1b52_81
        value_147 = value_145.capacity
        try:
            value_145.cells.append(_Cell(value_146))
            value_148 = len(value_145.cells)
            value_145.capacity = value_147 if value_148 <= value_147 else max(value_148, max(1, value_147 * 2))
            if value_145.capacity != value_147:
                value_145.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_149 = local_t2p_l548_ea772ff224_125
        return value_149
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d(state, local_t2p_l556_15b400df29_0, local_t2p_l557_e2803761bd_1, local_t2p_l558_a50ee4c0e6_2, local_t2p_l559_2c535902bc_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d"
    if not _by_value:
        local_t2p_l556_15b400df29_0 = local_t2p_l556_15b400df29_0._value if not local_t2p_l556_15b400df29_0._state else local_t2p_l556_15b400df29_0.get()
        local_t2p_l557_e2803761bd_1 = local_t2p_l557_e2803761bd_1._value if not local_t2p_l557_e2803761bd_1._state else local_t2p_l557_e2803761bd_1.get()
        local_t2p_l558_a50ee4c0e6_2 = local_t2p_l558_a50ee4c0e6_2._value if not local_t2p_l558_a50ee4c0e6_2._state else local_t2p_l558_a50ee4c0e6_2.get()
        local_t2p_l559_2c535902bc_3 = local_t2p_l559_2c535902bc_3._value if not local_t2p_l559_2c535902bc_3._state else local_t2p_l559_2c535902bc_3.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d, unit_6246d272c105
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d = True
    try:
        value_5 = local_t2p_l556_15b400df29_0
        value_6 = local_t2p_l558_a50ee4c0e6_2
        value_7 = local_t2p_l557_e2803761bd_1
        value_8 = local_t2p_l559_2c535902bc_3
        value_9 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe(state, value_5, value_6, value_7, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95(state, local_t2p_l565_579a05e406_0, local_t2p_l566_9f1d9cc683_1, local_t2p_l567_87123bd059_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95"
    if not _by_value:
        local_t2p_l565_579a05e406_0 = local_t2p_l565_579a05e406_0._value if not local_t2p_l565_579a05e406_0._state else local_t2p_l565_579a05e406_0.get()
        local_t2p_l566_9f1d9cc683_1 = local_t2p_l566_9f1d9cc683_1._value if not local_t2p_l566_9f1d9cc683_1._state else local_t2p_l566_9f1d9cc683_1.get()
        local_t2p_l567_87123bd059_2 = local_t2p_l567_87123bd059_2._value if not local_t2p_l567_87123bd059_2._state else local_t2p_l567_87123bd059_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95, unit_ca9d0aa8d6b4, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95 = True
    try:
        value_4 = local_t2p_l565_579a05e406_0
        value_5 = local_t2p_l565_579a05e406_0
        value_6 = local_t2p_l566_9f1d9cc683_1
        value_7 = fn_t2p_rt_browser_style_ts_state_10496____82d5921842(state, value_5, value_6, True)
        value_8 = local_t2p_l567_87123bd059_2
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = 0.0
        if math.isnan(value_10):
            value_10 = 0
        elif math.isinf(value_10):
            value_10 = ((1 << 64) - 1) if value_10 > 0 else 0
        else:
            value_10 = int(value_10)
        value_11 = int(value_10) & ((1 << 64) - 1)
        if value_11 < 0 or value_11 >= len(value_9.cells):
            raise PortableFault(1, None)
        value_12 = value_9.cells[value_11]
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5(state, value_4, value_7, value_12, True)
        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
