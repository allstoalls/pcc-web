# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_put_7687____064277be36 = False
def fn_t2p_rt_browser_style_ts_put_7687____064277be36(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_put_7687____064277be36"
    if not _by_value:
        local_t2p_l63_db453540ac_0 = local_t2p_l63_db453540ac_0._value if not local_t2p_l63_db453540ac_0._state else local_t2p_l63_db453540ac_0.get()
        local_t2p_l64_adcd6ff785_1 = local_t2p_l64_adcd6ff785_1._value if not local_t2p_l64_adcd6ff785_1._state else local_t2p_l64_adcd6ff785_1.get()
        local_t2p_l65_f9c133897b_2 = local_t2p_l65_f9c133897b_2._value if not local_t2p_l65_f9c133897b_2._state else local_t2p_l65_f9c133897b_2.get()
        local_t2p_l66_5e235f308e_3 = local_t2p_l66_5e235f308e_3._value if not local_t2p_l66_5e235f308e_3._state else local_t2p_l66_5e235f308e_3.get()
    global _linked_fn_t2p_rt_browser_style_ts_put_7687____064277be36, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_put_7687____064277be36:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_put_7687____064277be36 = True
    try:
        local_t2p_l67_c324e1f797_4 = 0.0
        while True:
            value_6 = local_t2p_l67_c324e1f797_4
            value_7 = local_t2p_l63_db453540ac_0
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
                value_14 = local_t2p_l63_db453540ac_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = local_t2p_l67_c324e1f797_4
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
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                value_22 = local_t2p_l64_adcd6ff785_1
                value_23 = value_21 == value_22
                if value_23:
                    value_24 = None
                    try:
                        value_26 = local_t2p_l63_db453540ac_0
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26._value if not value_26._state else value_26.get()
                        value_25 = value_27
                    except PortableFault as value_28:
                        value_24 = value_28
                        value_25 = None
                    value_29 = local_t2p_l67_c324e1f797_4
                    value_30 = value_29
                    if math.isnan(value_30):
                        value_30 = 0
                    elif math.isinf(value_30):
                        value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                    else:
                        value_30 = int(value_30)
                    value_31 = int(value_30) & ((1 << 64) - 1)
                    value_32 = local_t2p_l64_adcd6ff785_1
                    value_33 = local_t2p_l65_f9c133897b_2
                    value_34 = local_t2p_l66_5e235f308e_3
                    value_35 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_Declaration_1647_ecb98acd84(value_32, value_33, value_34)
                    local_t2p_l68_7c1e8a52bd_35 = _Cell(value_35)
                    value_37 = local_t2p_l68_7c1e8a52bd_35
                    value_38 = value_37
                    if value_24 is not None:
                        raise value_24
                    if value_31 < 0 or value_31 >= len(value_25.cells):
                        raise PortableFault(1, None)
                    value_25.cells[value_31].value = value_38
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_39 = local_t2p_l67_c324e1f797_4
                value_40 = value_39 + 1.0
                local_t2p_l67_c324e1f797_4 = value_40
            except _Continue:
                continue
            except _Break:
                break
        value_41 = local_t2p_l63_db453540ac_0
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = local_t2p_l64_adcd6ff785_1
        value_44 = local_t2p_l65_f9c133897b_2
        value_45 = local_t2p_l66_5e235f308e_3
        value_46 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_Declaration_1647_ecb98acd84(value_43, value_44, value_45)
        local_t2p_l69_b7c6e616fa_46 = _Cell(value_46)
        value_48 = local_t2p_l69_b7c6e616fa_46
        value_49 = value_48
        value_50 = value_42.capacity
        try:
            value_42.cells.append(_Cell(value_49))
            value_51 = len(value_42.cells)
            value_42.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
            if value_42.capacity != value_50:
                value_42.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_publish_9586____05451b341a = False
def fn_t2p_rt_browser_style_ts_publish_9586____05451b341a(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_publish_9586____05451b341a"
    if not _by_value:
        local_t2p_l99_92f082e013_0 = local_t2p_l99_92f082e013_0._value if not local_t2p_l99_92f082e013_0._state else local_t2p_l99_92f082e013_0.get()
        local_t2p_l100_b145b592de_1 = local_t2p_l100_b145b592de_1._value if not local_t2p_l100_b145b592de_1._state else local_t2p_l100_b145b592de_1.get()
    global _linked_fn_t2p_rt_browser_style_ts_publish_9586____05451b341a, unit_bc6bfd611a40, unit_ec3a391ded23
    if not _linked_fn_t2p_rt_browser_style_ts_publish_9586____05451b341a:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        _linked_fn_t2p_rt_browser_style_ts_publish_9586____05451b341a = True
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l100_b145b592de_1
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_4 = value_6
        except PortableFault as value_7:
            value_3 = value_7
            value_4 = None
        value_8 = local_t2p_l100_b145b592de_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
        value_11 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b(state, value_10, True)
        if value_3 is not None:
            raise value_3
        value_4._cell(3).value = value_11
        value_12 = local_t2p_l99_92f082e013_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
        value_19 = local_t2p_l100_b145b592de_1
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
        value_22 = local_t2p_l100_b145b592de_1
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
        value_25 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_18, value_21, "style", value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_surfaceRelation__fa5a47c0d6 = False
def fn_t2p_rt_browser_style_ts_surfaceRelation__fa5a47c0d6(state, local_t2p_l178_3fae759af4_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceRelation__fa5a47c0d6"
    if not _by_value:
        local_t2p_l178_3fae759af4_0 = local_t2p_l178_3fae759af4_0._value if not local_t2p_l178_3fae759af4_0._state else local_t2p_l178_3fae759af4_0.get()
    global _linked_fn_t2p_rt_browser_style_ts_surfaceRelation__fa5a47c0d6, unit_ca9d0aa8d6b4
    if not _linked_fn_t2p_rt_browser_style_ts_surfaceRelation__fa5a47c0d6:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        _linked_fn_t2p_rt_browser_style_ts_surfaceRelation__fa5a47c0d6 = True
    try:
        local_t2p_l179_3f91bb9e57_1 = 0.0
        local_t2p_l180_1b5db7117d_2 = 0.0
        value_4 = -(1.0)
        local_t2p_l181_d33c509333_4 = value_4
        local_t2p_l182_cadb927072_5 = 0.0
        while True:
            value_7 = local_t2p_l182_cadb927072_5
            value_8 = local_t2p_l178_3fae759af4_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = len(value_9.cells)
            value_11 = int(value_10) & ((1 << 64) - 1)
            value_12 = float(value_11)
            value_13 = value_7 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l178_3fae759af4_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = local_t2p_l182_cadb927072_5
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
                value_20 = value_16.cells[value_19]
                value_20 = value_20._value if not value_20._state else value_20.get()
                local_t2p_l183_c8ce4b4dfb_20 = value_20
                value_22 = local_t2p_l183_c8ce4b4dfb_20
                value_23 = value_22 == 92.0
                if value_23:
                    value_24 = local_t2p_l182_cadb927072_5
                    value_25 = value_24 + 1.0
                    local_t2p_l182_cadb927072_5 = value_25
                    raise _Continue()
                else:
                    pass
                value_26 = local_t2p_l179_3f91bb9e57_1
                value_27 = value_26 != 0.0
                if value_27:
                    value_28 = local_t2p_l179_3f91bb9e57_1
                    value_29 = local_t2p_l183_c8ce4b4dfb_20
                    value_30 = value_28 == value_29
                    if value_30:
                        local_t2p_l179_3f91bb9e57_1 = 0.0
                    else:
                        pass
                    raise _Continue()
                else:
                    pass
                value_31 = local_t2p_l183_c8ce4b4dfb_20
                value_32 = value_31 == 34.0
                value_33 = value_32
                if not value_32:
                    value_34 = local_t2p_l183_c8ce4b4dfb_20
                    value_35 = value_34 == 39.0
                    value_33 = value_35
                if value_33:
                    value_36 = local_t2p_l183_c8ce4b4dfb_20
                    local_t2p_l179_3f91bb9e57_1 = value_36
                    raise _Continue()
                else:
                    pass
                value_37 = local_t2p_l183_c8ce4b4dfb_20
                value_38 = value_37 == 40.0
                value_39 = value_38
                if not value_38:
                    value_40 = local_t2p_l183_c8ce4b4dfb_20
                    value_41 = value_40 == 91.0
                    value_39 = value_41
                if value_39:
                    value_42 = local_t2p_l180_1b5db7117d_2
                    value_43 = value_42 + 1.0
                    local_t2p_l180_1b5db7117d_2 = value_43
                else:
                    pass
                value_44 = local_t2p_l183_c8ce4b4dfb_20
                value_45 = value_44 == 41.0
                value_46 = value_45
                if not value_45:
                    value_47 = local_t2p_l183_c8ce4b4dfb_20
                    value_48 = value_47 == 93.0
                    value_46 = value_48
                if value_46:
                    value_49 = local_t2p_l180_1b5db7117d_2
                    value_50 = value_49 - 1.0
                    local_t2p_l180_1b5db7117d_2 = value_50
                else:
                    pass
                value_51 = local_t2p_l180_1b5db7117d_2
                value_52 = value_51 == 0.0
                value_53 = value_52
                if value_52:
                    value_54 = local_t2p_l183_c8ce4b4dfb_20
                    value_55 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, value_54, True)
                    value_56 = value_55
                    if not value_55:
                        value_57 = local_t2p_l183_c8ce4b4dfb_20
                        value_58 = value_57 == 62.0
                        value_56 = value_58
                    value_59 = value_56
                    if not value_56:
                        value_60 = local_t2p_l183_c8ce4b4dfb_20
                        value_61 = value_60 == 43.0
                        value_59 = value_61
                    value_62 = value_59
                    if not value_59:
                        value_63 = local_t2p_l183_c8ce4b4dfb_20
                        value_64 = value_63 == 126.0
                        value_62 = value_64
                    value_53 = value_62
                if value_53:
                    value_65 = local_t2p_l182_cadb927072_5
                    local_t2p_l181_d33c509333_4 = value_65
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_66 = local_t2p_l182_cadb927072_5
                value_67 = value_66 + 1.0
                local_t2p_l182_cadb927072_5 = value_67
            except _Continue:
                continue
            except _Break:
                break
        value_68 = local_t2p_l181_d33c509333_4
        return value_68
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_jsBrowserSurface_8990c3e581 = False
def fn_t2p_rt_browser_style_ts_jsBrowserSurface_8990c3e581(state, local_t2p_l318_9016ab678c_0, local_t2p_l319_55f9447d0a_1, local_t2p_l320_011cf9de93_2, local_t2p_l321_fbd27d887b_3, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_jsBrowserSurface_8990c3e581"
    if not _by_value:
        local_t2p_l318_9016ab678c_0 = local_t2p_l318_9016ab678c_0._value if not local_t2p_l318_9016ab678c_0._state else local_t2p_l318_9016ab678c_0.get()
        local_t2p_l319_55f9447d0a_1 = local_t2p_l319_55f9447d0a_1._value if not local_t2p_l319_55f9447d0a_1._state else local_t2p_l319_55f9447d0a_1.get()
        local_t2p_l320_011cf9de93_2 = local_t2p_l320_011cf9de93_2._value if not local_t2p_l320_011cf9de93_2._state else local_t2p_l320_011cf9de93_2.get()
        local_t2p_l321_fbd27d887b_3 = local_t2p_l321_fbd27d887b_3._value if not local_t2p_l321_fbd27d887b_3._state else local_t2p_l321_fbd27d887b_3.get()
    global _linked_fn_t2p_rt_browser_style_ts_jsBrowserSurface_8990c3e581, unit_42e4f92d4c43, unit_6246d272c105, unit_bac604d1f20d
    if not _linked_fn_t2p_rt_browser_style_ts_jsBrowserSurface_8990c3e581:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_8 as unit_bac604d1f20d
        _linked_fn_t2p_rt_browser_style_ts_jsBrowserSurface_8990c3e581 = True
    try:
        value_5 = _Vector([], 0)
        local_t2p_l322_de35ee4485_5 = _Cell(value_5)
        value_7 = local_t2p_l322_de35ee4485_5
        value_8 = value_7
        local_t2p_l323_ed570822ba_8 = value_8
        value_10 = local_t2p_l318_9016ab678c_0
        value_11 = local_t2p_l319_55f9447d0a_1
        value_12 = local_t2p_l320_011cf9de93_2
        value_13 = local_t2p_l323_ed570822ba_8
        value_14 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478(state, value_10, value_11, value_12, value_13, True)
        value_15 = local_t2p_l323_ed570822ba_8
        value_16 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_15, "background-color", True)
        local_t2p_l324_b4cf9a5979_16 = value_16
        value_18 = local_t2p_l323_ed570822ba_8
        value_19 = local_t2p_l324_b4cf9a5979_16
        value_20 = value_19 == ""
        if value_20:
            value_22 = local_t2p_l321_fbd27d887b_3
            value_21 = value_22
        else:
            value_23 = local_t2p_l324_b4cf9a5979_16
            value_21 = value_23
        value_24 = _Vector([], 0)
        local_t2p_l325_70cef00322_24 = _Cell(value_24)
        value_26 = local_t2p_l325_70cef00322_24
        value_27 = value_26
        value_28 = unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66(state, value_18, value_21, value_27, True)
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_style_ts_emptySubject_505_8fcdee5154(state, local_t2p_l491_126243e8fb_0, local_t2p_l492_e3178678e3_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_emptySubject_505_8fcdee5154"
    if not _by_value:
        local_t2p_l491_126243e8fb_0 = local_t2p_l491_126243e8fb_0._value if not local_t2p_l491_126243e8fb_0._state else local_t2p_l491_126243e8fb_0.get()
        local_t2p_l492_e3178678e3_1 = local_t2p_l492_e3178678e3_1._value if not local_t2p_l492_e3178678e3_1._state else local_t2p_l492_e3178678e3_1.get()
    try:
        value_3 = local_t2p_l491_126243e8fb_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = local_t2p_l492_e3178678e3_1
        value_8 = value_7
        if math.isnan(value_8):
            value_8 = 0
        elif math.isinf(value_8):
            value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
        else:
            value_8 = int(value_8)
        value_9 = int(value_8) & ((1 << 64) - 1)
        if value_9 < 0 or value_9 >= len(value_6.cells):
            raise PortableFault(1, None)
        value_10 = value_6.cells[value_9]
        value_10 = value_10._value if not value_10._state else value_10.get()
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
        local_t2p_l493_fa8f39ed4f_12 = value_12
        local_t2p_l494_ab787e6efb_13 = 0.0
        while True:
            value_15 = local_t2p_l494_ab787e6efb_13
            value_16 = local_t2p_l493_fa8f39ed4f_12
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
                value_23 = local_t2p_l491_126243e8fb_0
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l493_fa8f39ed4f_12
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l494_ab787e6efb_13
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
                value_33 = value_32
                if math.isnan(value_33):
                    value_33 = 0
                elif math.isinf(value_33):
                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                else:
                    value_33 = int(value_33)
                value_34 = int(value_33) & ((1 << 64) - 1)
                if value_34 < 0 or value_34 >= len(value_26.cells):
                    raise PortableFault(1, None)
                value_35 = value_26.cells[value_34]
                value_35 = value_35._value if not value_35._state else value_35.get()
                local_t2p_l495_67f356c5ec_35 = value_35
                value_37 = local_t2p_l495_67f356c5ec_35
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                value_40 = value_39 != ""
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l495_67f356c5ec_35
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                    value_45 = value_44 == "#text"
                    value_46 = value_45
                    if value_45:
                        value_47 = local_t2p_l495_67f356c5ec_35
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47._value if not value_47._state else value_47.get()
                        value_49 = (value_48._fields[4].get() if value_48._addressed & (1 << 4) else value_48._fields[4])
                        value_50 = value_49 != ""
                        value_46 = value_50
                    value_41 = value_46
                if value_41:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_51 = local_t2p_l494_ab787e6efb_13
                value_52 = value_51 + 1.0
                local_t2p_l494_ab787e6efb_13 = value_52
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_35_84c07e7181 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_35_84c07e7181(state, local_t2p_l580_2e3b90f1e5_0, local_t2p_l581_a21ccbd132_1, local_t2p_l582_9d7e92cd4c_2, local_t2p_l583_86a49d153c_3, local_t2p_l584_57f02854f9_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_35_84c07e7181"
    if not _by_value:
        local_t2p_l580_2e3b90f1e5_0 = local_t2p_l580_2e3b90f1e5_0._value if not local_t2p_l580_2e3b90f1e5_0._state else local_t2p_l580_2e3b90f1e5_0.get()
        local_t2p_l581_a21ccbd132_1 = local_t2p_l581_a21ccbd132_1._value if not local_t2p_l581_a21ccbd132_1._state else local_t2p_l581_a21ccbd132_1.get()
        local_t2p_l582_9d7e92cd4c_2 = local_t2p_l582_9d7e92cd4c_2._value if not local_t2p_l582_9d7e92cd4c_2._state else local_t2p_l582_9d7e92cd4c_2.get()
        local_t2p_l583_86a49d153c_3 = local_t2p_l583_86a49d153c_3._value if not local_t2p_l583_86a49d153c_3._state else local_t2p_l583_86a49d153c_3.get()
        local_t2p_l584_57f02854f9_4 = local_t2p_l584_57f02854f9_4._value if not local_t2p_l584_57f02854f9_4._state else local_t2p_l584_57f02854f9_4.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_35_84c07e7181, unit_5d0161522735, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_35_84c07e7181:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_4 as unit_5d0161522735
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_35_84c07e7181 = True
    try:
        value_6 = local_t2p_l584_57f02854f9_4
        value_7 = local_t2p_l583_86a49d153c_3
        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_6, value_7, True)
        value_9 = not (value_8)
        if value_9:
            value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_10
        else:
            pass
        value_11 = local_t2p_l581_a21ccbd132_1
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        value_14 = local_t2p_l582_9d7e92cd4c_2
        value_15 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_13, value_14, True)
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
        value_18 = value_17 < 0.0
        if value_18:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l580_2e3b90f1e5_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = len(value_21.cells)
        value_23 = int(value_22) & ((1 << 64) - 1)
        value_24 = float(value_23)
        value_25 = value_24 > 0.0
        value_26 = value_25
        if value_25:
            value_27 = local_t2p_l580_2e3b90f1e5_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = 0.0
            if math.isnan(value_29):
                value_29 = 0
            elif math.isinf(value_29):
                value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
            else:
                value_29 = int(value_29)
            value_30 = int(value_29) & ((1 << 64) - 1)
            if value_30 < 0 or value_30 >= len(value_28.cells):
                raise PortableFault(1, None)
            value_31 = value_28.cells[value_30]
            value_31 = value_31._value if not value_31._state else value_31.get()
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
            value_26 = value_35
        local_t2p_l585_ac66cdd81c_35 = value_26
        value_37 = local_t2p_l581_a21ccbd132_1
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
        value_40 = local_t2p_l582_9d7e92cd4c_2
        value_41 = local_t2p_l585_ac66cdd81c_35
        value_42 = local_t2p_l580_2e3b90f1e5_0
        value_43 = local_t2p_l581_a21ccbd132_1
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
        value_46 = local_t2p_l582_9d7e92cd4c_2
        value_47 = unit_5d0161522735.fn_t2p_rt_browser_style_ts_authorBackground_45adde8899(state, value_42, value_45, value_46, True)
        value_48 = fn_t2p_rt_browser_style_ts_jsBrowserSurface_8990c3e581(state, value_39, value_40, value_41, value_47, True)
        value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_48, True)
        return value_49
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9b252a2a4e(state, local_t2p_l586_d888c7611e_0, local_t2p_l587_ef53ba7415_1, local_t2p_l588_bc059e6636_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9b252a2a4e"
    if not _by_value:
        local_t2p_l586_d888c7611e_0 = local_t2p_l586_d888c7611e_0._value if not local_t2p_l586_d888c7611e_0._state else local_t2p_l586_d888c7611e_0.get()
        local_t2p_l587_ef53ba7415_1 = local_t2p_l587_ef53ba7415_1._value if not local_t2p_l587_ef53ba7415_1._state else local_t2p_l587_ef53ba7415_1.get()
    try:
        value_4 = local_t2p_l586_d888c7611e_0
        value_5 = local_t2p_l587_ef53ba7415_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_style_ts_t2p_static_fn_37_f4104bcc21(state, local_t2p_l617_d121c3d9aa_0, local_t2p_l618_d76d2823e2_1, local_t2p_l619_1075a75d17_2, local_t2p_l620_e3a4465859_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_37_f4104bcc21"
    if not _by_value:
        local_t2p_l617_d121c3d9aa_0 = local_t2p_l617_d121c3d9aa_0._value if not local_t2p_l617_d121c3d9aa_0._state else local_t2p_l617_d121c3d9aa_0.get()
        local_t2p_l618_d76d2823e2_1 = local_t2p_l618_d76d2823e2_1._value if not local_t2p_l618_d76d2823e2_1._state else local_t2p_l618_d76d2823e2_1.get()
        local_t2p_l619_1075a75d17_2 = local_t2p_l619_1075a75d17_2._value if not local_t2p_l619_1075a75d17_2._state else local_t2p_l619_1075a75d17_2.get()
    try:
        value_5 = local_t2p_l617_d121c3d9aa_0
        value_6 = local_t2p_l619_1075a75d17_2
        value_7 = local_t2p_l618_d76d2823e2_1
        if value_5 is None:
            raise PortableFault(1, None)
        value_8 = value_5.invoke(value_6, value_7)
        return value_8
        return None
    except _Return as returned:
        return returned.value
