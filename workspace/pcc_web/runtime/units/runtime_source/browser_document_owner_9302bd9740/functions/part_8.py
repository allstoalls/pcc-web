# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73(state, local_t2p_l218_d0778f7314_0, local_t2p_l219_02df5149c4_1, local_t2p_l220_e44eb8cb0e_2, local_t2p_l221_d6c300ab65_3, local_t2p_l222_6f0d581dde_4, local_t2p_l223_5ab93ccfa9_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73"
    if not _by_value:
        local_t2p_l218_d0778f7314_0 = local_t2p_l218_d0778f7314_0._value if not local_t2p_l218_d0778f7314_0._state else local_t2p_l218_d0778f7314_0.get()
        local_t2p_l219_02df5149c4_1 = local_t2p_l219_02df5149c4_1._value if not local_t2p_l219_02df5149c4_1._state else local_t2p_l219_02df5149c4_1.get()
        local_t2p_l220_e44eb8cb0e_2 = local_t2p_l220_e44eb8cb0e_2._value if not local_t2p_l220_e44eb8cb0e_2._state else local_t2p_l220_e44eb8cb0e_2.get()
        local_t2p_l221_d6c300ab65_3 = local_t2p_l221_d6c300ab65_3._value if not local_t2p_l221_d6c300ab65_3._state else local_t2p_l221_d6c300ab65_3.get()
        local_t2p_l222_6f0d581dde_4 = local_t2p_l222_6f0d581dde_4._value if not local_t2p_l222_6f0d581dde_4._state else local_t2p_l222_6f0d581dde_4.get()
        local_t2p_l223_5ab93ccfa9_5 = local_t2p_l223_5ab93ccfa9_5._value if not local_t2p_l223_5ab93ccfa9_5._state else local_t2p_l223_5ab93ccfa9_5.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73, unit_557cc4ea44b0, unit_8a5ee0abde68
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_a as unit_8a5ee0abde68
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73 = True
    try:
        value_7 = local_t2p_l223_5ab93ccfa9_5
        value_8 = value_7 == "structuredClone"
        if value_8:
            value_9 = local_t2p_l219_02df5149c4_1
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = local_t2p_l222_6f0d581dde_4
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b(state, value_10, value_12, True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l223_5ab93ccfa9_5
        value_15 = value_14 == "Image"
        if value_15:
            value_16 = local_t2p_l220_e44eb8cb0e_2
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
            return value_19
        else:
            pass
        value_20 = local_t2p_l223_5ab93ccfa9_5
        value_21 = value_20 == "Crypto"
        if value_21:
            value_22 = local_t2p_l221_d6c300ab65_3
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            return value_23
        else:
            pass
        local_t2p_l224_cf6aece5de_23 = 0.0
        while True:
            value_25 = local_t2p_l224_cf6aece5de_23
            value_26 = local_t2p_l219_02df5149c4_1
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = value_25 < value_33
            value_35 = value_34
            if not value_35:
                break
            try:
                value_36 = local_t2p_l219_02df5149c4_1
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = local_t2p_l224_cf6aece5de_23
                value_42 = value_41
                if math.isnan(value_42):
                    value_42 = 0
                elif math.isinf(value_42):
                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                else:
                    value_42 = int(value_42)
                value_43 = int(value_42) & ((1 << 64) - 1)
                if value_43 < 0 or value_43 >= len(value_40.cells):
                    raise PortableFault(1, None)
                value_44 = value_40.cells[value_43]
                value_44 = value_44._value if not value_44._state else value_44.get()
                value_45 = local_t2p_l223_5ab93ccfa9_5
                value_46 = value_44 == value_45
                if value_46:
                    value_47 = local_t2p_l219_02df5149c4_1
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = local_t2p_l223_5ab93ccfa9_5
                    value_50 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_48, value_49, False, True)
                    return value_50
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_51 = local_t2p_l224_cf6aece5de_23
                value_52 = value_51 + 1.0
                local_t2p_l224_cf6aece5de_23 = value_52
            except _Continue:
                continue
            except _Break:
                break
        value_53 = local_t2p_l218_d0778f7314_0
        value_54 = local_t2p_l223_5ab93ccfa9_5
        if value_53 is None:
            raise PortableFault(1, None)
        value_55 = value_53.invoke(value_54)
        return value_55
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5(state, local_t2p_l225_a8efe57cb0_0, local_t2p_l226_6c9e9c148d_1, local_t2p_l227_2d4d13c241_2, local_t2p_l228_6a7fb1bc94_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5"
    if not _by_value:
        local_t2p_l225_a8efe57cb0_0 = local_t2p_l225_a8efe57cb0_0._value if not local_t2p_l225_a8efe57cb0_0._state else local_t2p_l225_a8efe57cb0_0.get()
        local_t2p_l226_6c9e9c148d_1 = local_t2p_l226_6c9e9c148d_1._value if not local_t2p_l226_6c9e9c148d_1._state else local_t2p_l226_6c9e9c148d_1.get()
        local_t2p_l227_2d4d13c241_2 = local_t2p_l227_2d4d13c241_2._value if not local_t2p_l227_2d4d13c241_2._state else local_t2p_l227_2d4d13c241_2.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5 = True
    try:
        value_5 = local_t2p_l225_a8efe57cb0_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = local_t2p_l227_2d4d13c241_2
        value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_6, value_7, "Document", True)
        value_9 = local_t2p_l226_6c9e9c148d_1
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4a548b3d3e = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_4a548b3d3e(state, local_t2p_l238_82cc8a8f4f_0, local_t2p_l239_4a1fc9c484_1, local_t2p_l240_b2de68daa3_2, local_t2p_l241_ea025e53d8_3, local_t2p_l242_b6edf2537f_4, local_t2p_l243_ca8ea9adc4_5, local_t2p_l244_a1c0e986e2_6, local_t2p_l245_2dbae27358_7, local_t2p_l246_0cb76d6b74_8, local_t2p_l247_8ba40fafca_9, local_t2p_l248_babe08786a_10, local_t2p_l249_fdaedc4341_11, local_t2p_l250_56655f14ae_12, local_t2p_l251_ee109d0e5e_13, local_t2p_l252_8ef0626be3_14, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_4a548b3d3e"
    if not _by_value:
        local_t2p_l238_82cc8a8f4f_0 = local_t2p_l238_82cc8a8f4f_0._value if not local_t2p_l238_82cc8a8f4f_0._state else local_t2p_l238_82cc8a8f4f_0.get()
        local_t2p_l239_4a1fc9c484_1 = local_t2p_l239_4a1fc9c484_1._value if not local_t2p_l239_4a1fc9c484_1._state else local_t2p_l239_4a1fc9c484_1.get()
        local_t2p_l240_b2de68daa3_2 = local_t2p_l240_b2de68daa3_2._value if not local_t2p_l240_b2de68daa3_2._state else local_t2p_l240_b2de68daa3_2.get()
        local_t2p_l241_ea025e53d8_3 = local_t2p_l241_ea025e53d8_3._value if not local_t2p_l241_ea025e53d8_3._state else local_t2p_l241_ea025e53d8_3.get()
        local_t2p_l242_b6edf2537f_4 = local_t2p_l242_b6edf2537f_4._value if not local_t2p_l242_b6edf2537f_4._state else local_t2p_l242_b6edf2537f_4.get()
        local_t2p_l243_ca8ea9adc4_5 = local_t2p_l243_ca8ea9adc4_5._value if not local_t2p_l243_ca8ea9adc4_5._state else local_t2p_l243_ca8ea9adc4_5.get()
        local_t2p_l244_a1c0e986e2_6 = local_t2p_l244_a1c0e986e2_6._value if not local_t2p_l244_a1c0e986e2_6._state else local_t2p_l244_a1c0e986e2_6.get()
        local_t2p_l245_2dbae27358_7 = local_t2p_l245_2dbae27358_7._value if not local_t2p_l245_2dbae27358_7._state else local_t2p_l245_2dbae27358_7.get()
        local_t2p_l246_0cb76d6b74_8 = local_t2p_l246_0cb76d6b74_8._value if not local_t2p_l246_0cb76d6b74_8._state else local_t2p_l246_0cb76d6b74_8.get()
        local_t2p_l247_8ba40fafca_9 = local_t2p_l247_8ba40fafca_9._value if not local_t2p_l247_8ba40fafca_9._state else local_t2p_l247_8ba40fafca_9.get()
        local_t2p_l248_babe08786a_10 = local_t2p_l248_babe08786a_10._value if not local_t2p_l248_babe08786a_10._state else local_t2p_l248_babe08786a_10.get()
        local_t2p_l249_fdaedc4341_11 = local_t2p_l249_fdaedc4341_11._value if not local_t2p_l249_fdaedc4341_11._state else local_t2p_l249_fdaedc4341_11.get()
        local_t2p_l250_56655f14ae_12 = local_t2p_l250_56655f14ae_12._value if not local_t2p_l250_56655f14ae_12._state else local_t2p_l250_56655f14ae_12.get()
        local_t2p_l251_ee109d0e5e_13 = local_t2p_l251_ee109d0e5e_13._value if not local_t2p_l251_ee109d0e5e_13._state else local_t2p_l251_ee109d0e5e_13.get()
        local_t2p_l252_8ef0626be3_14 = local_t2p_l252_8ef0626be3_14._value if not local_t2p_l252_8ef0626be3_14._state else local_t2p_l252_8ef0626be3_14.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4a548b3d3e, unit_1724ceb56ad6, unit_4e0e3de72375, unit_5194114b9483, unit_58fc1b143dd3, unit_6035fb4eccae, unit_6ae9d39a37b1, unit_bc7c2d5d6e50, unit_c5355aa02fa6, unit_c5fed1039dd5, unit_e90ebee151f7, unit_e956c8cc423e, unit_ec3a391ded23
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4a548b3d3e:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_web.runtime.units.runtime_source import browser_media_c10fec1b50 as unit_4e0e3de72375
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source import browser_images_7984f087ec as unit_58fc1b143dd3
        from pcc_web.runtime.units.runtime_source import browser_inputs_fe08f3d5e5 as unit_6035fb4eccae
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_abort_3d53a5b540 as unit_bc7c2d5d6e50
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
        from pcc_web.runtime.units.runtime_source import browser_handlers_00d7e8a2c6 as unit_e956c8cc423e
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4a548b3d3e = True
    try:
        value_16 = local_t2p_l250_56655f14ae_12
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18.invoke()
        value_20 = local_t2p_l249_fdaedc4341_11
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20.invoke()
        value_22 = local_t2p_l248_babe08786a_10
        value_23 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b(state, value_22, True)
        value_24 = None
        try:
            value_26 = local_t2p_l238_82cc8a8f4f_0
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_25 = value_28
        except PortableFault as value_29:
            value_24 = value_29
            value_25 = None
        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        if value_24 is not None:
            raise value_24
        value_25._cell(6).value = value_30
        local_t2p_l253_976a7ba71d_30 = 0.0
        while True:
            value_32 = local_t2p_l253_976a7ba71d_30
            value_33 = local_t2p_l252_8ef0626be3_14
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = len(value_34.cells)
            value_36 = int(value_35) & ((1 << 64) - 1)
            value_37 = float(value_36)
            value_38 = value_32 < value_37
            value_39 = value_38
            if not value_39:
                break
            try:
                value_40 = None
                try:
                    value_42 = local_t2p_l252_8ef0626be3_14
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = local_t2p_l253_976a7ba71d_30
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
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_41 = value_48
                except PortableFault as value_49:
                    value_40 = value_49
                    value_41 = None
                value_50 = _Vector([], 0)
                local_t2p_l254_9eb1c5a67d_50 = _Cell(value_50)
                value_52 = local_t2p_l254_9eb1c5a67d_50
                value_53 = value_52
                if value_40 is not None:
                    raise value_40
                value_41._cell(3).value = value_53
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_54 = local_t2p_l253_976a7ba71d_30
                value_55 = value_54 + 1.0
                local_t2p_l253_976a7ba71d_30 = value_55
            except _Continue:
                continue
            except _Break:
                break
        value_56 = local_t2p_l245_2dbae27358_7
        value_57 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsBrow_343abe02d4(state, value_56, True)
        value_58 = local_t2p_l243_ca8ea9adc4_5
        value_59 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocusRe_cf01e48816(state, value_58, True)
        value_60 = local_t2p_l242_b6edf2537f_4
        value_61 = unit_e956c8cc423e.fn_t2p_rt_browser_handlers_ts_jsBrowserHand_03507f5611(state, value_60, True)
        value_62 = local_t2p_l241_ea025e53d8_3
        value_63 = unit_6035fb4eccae.fn_t2p_rt_browser_inputs_ts_jsBrowserInputs_3b1663dbbb(state, value_62, True)
        value_64 = local_t2p_l239_4a1fc9c484_1
        if value_64 is None:
            raise PortableFault(1, None)
        value_65 = value_64._value if not value_64._state else value_64.get()
        value_66 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImages_9baaf076e7(state, value_65, True)
        value_67 = local_t2p_l246_0cb76d6b74_8
        value_68 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_jsBrowserPortsRe_13253882a4(state, value_67, True)
        value_69 = local_t2p_l247_8ba40fafca_9
        value_70 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_jsBrowserStylesR_d95ef3a9b3(state, value_69, True)
        local_t2p_l255_f3b5395029_70 = 0.0
        while True:
            value_72 = local_t2p_l255_f3b5395029_70
            value_73 = local_t2p_l251_ee109d0e5e_13
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = len(value_74.cells)
            value_76 = int(value_75) & ((1 << 64) - 1)
            value_77 = float(value_76)
            value_78 = value_72 < value_77
            value_79 = value_78
            if not value_79:
                break
            try:
                value_80 = local_t2p_l251_ee109d0e5e_13
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80._value if not value_80._state else value_80.get()
                value_82 = local_t2p_l255_f3b5395029_70
                value_83 = value_82
                if math.isnan(value_83):
                    value_83 = 0
                elif math.isinf(value_83):
                    value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                else:
                    value_83 = int(value_83)
                value_84 = int(value_83) & ((1 << 64) - 1)
                if value_84 < 0 or value_84 >= len(value_81.cells):
                    raise PortableFault(1, None)
                value_85 = value_81.cells[value_84]
                value_85 = value_85._value if not value_85._state else value_85.get()
                value_86 = unit_4e0e3de72375.fn_t2p_rt_browser_media_ts_jsBrowserMediaRe_bdb79ba1fb(state, value_85, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_87 = local_t2p_l255_f3b5395029_70
                value_88 = value_87 + 1.0
                local_t2p_l255_f3b5395029_70 = value_88
            except _Continue:
                continue
            except _Break:
                break
        value_89 = local_t2p_l244_a1c0e986e2_6
        value_90 = unit_bc7c2d5d6e50.fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b(state, value_89, True)
        value_91 = local_t2p_l240_b2de68daa3_2
        value_92 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad(state, value_91, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1a27f0c0e2 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_1a27f0c0e2(state, local_t2p_l259_a965fa378c_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_1a27f0c0e2"
    if not _by_value:
        local_t2p_l259_a965fa378c_0 = local_t2p_l259_a965fa378c_0._value if not local_t2p_l259_a965fa378c_0._state else local_t2p_l259_a965fa378c_0.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1a27f0c0e2, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1a27f0c0e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1a27f0c0e2 = True
    try:
        value_2 = local_t2p_l259_a965fa378c_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
        local_t2p_l260_14554628c3_4 = value_4
        value_6 = None
        try:
            value_8 = local_t2p_l259_a965fa378c_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_7 = value_9
        except PortableFault as value_10:
            value_6 = value_10
            value_7 = None
        value_11 = _Vector([], 0)
        local_t2p_l261_2cf8e99793_11 = _Cell(value_11)
        value_13 = local_t2p_l261_2cf8e99793_11
        value_14 = value_13
        if value_6 is not None:
            raise value_6
        value_7._cell(3).value = value_14
        value_15 = local_t2p_l260_14554628c3_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_15, True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
