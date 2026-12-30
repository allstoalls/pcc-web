# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a00571756f = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_a00571756f(state, local_t2p_l256_f6bd75e590_0, local_t2p_l257_5f50f1db47_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_a00571756f"
    if not _by_value:
        local_t2p_l256_f6bd75e590_0 = local_t2p_l256_f6bd75e590_0._value if not local_t2p_l256_f6bd75e590_0._state else local_t2p_l256_f6bd75e590_0.get()
        local_t2p_l257_5f50f1db47_1 = local_t2p_l257_5f50f1db47_1._value if not local_t2p_l257_5f50f1db47_1._state else local_t2p_l257_5f50f1db47_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a00571756f, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a00571756f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a00571756f = True
    try:
        local_t2p_l258_e93f55970c_2 = 0.0
        while True:
            value_4 = local_t2p_l258_e93f55970c_2
            value_5 = local_t2p_l256_f6bd75e590_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_4 < value_9
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l257_5f50f1db47_1
                value_13 = local_t2p_l256_f6bd75e590_0
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = local_t2p_l258_e93f55970c_2
                value_16 = value_15
                if math.isnan(value_16):
                    value_16 = 0
                elif math.isinf(value_16):
                    value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                else:
                    value_16 = int(value_16)
                value_17 = int(value_16) & ((1 << 64) - 1)
                if value_17 < 0 or value_17 >= len(value_14.cells):
                    raise PortableFault(1, None)
                value_18 = value_14.cells[value_17]
                value_18 = value_18._value if not value_18._state else value_18.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_12, value_20, True)
                if value_21:
                    value_22 = local_t2p_l256_f6bd75e590_0
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_24 = local_t2p_l258_e93f55970c_2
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
                    return value_27
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_28 = local_t2p_l258_e93f55970c_2
                value_29 = value_28 + 1.0
                local_t2p_l258_e93f55970c_2 = value_29
            except _Continue:
                continue
            except _Break:
                break
        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        value_31 = local_t2p_l256_f6bd75e590_0
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = 0.0
        if math.isnan(value_33):
            value_33 = 0
        elif math.isinf(value_33):
            value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
        else:
            value_33 = int(value_33)
        value_34 = int(value_33) & ((1 << 64) - 1)
        if value_34 < 0 or value_34 >= len(value_32.cells):
            raise PortableFault(1, None)
        value_35 = value_32.cells[value_34]
        value_35 = value_35._value if not value_35._state else value_35.get()
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff6bcaaa3a = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff6bcaaa3a(state, local_t2p_l292_88a9b18506_0, local_t2p_l293_f687b2b006_1, local_t2p_l294_45012bf809_2, local_t2p_l295_2000fa4f39_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff6bcaaa3a"
    if not _by_value:
        local_t2p_l292_88a9b18506_0 = local_t2p_l292_88a9b18506_0._value if not local_t2p_l292_88a9b18506_0._state else local_t2p_l292_88a9b18506_0.get()
        local_t2p_l293_f687b2b006_1 = local_t2p_l293_f687b2b006_1._value if not local_t2p_l293_f687b2b006_1._state else local_t2p_l293_f687b2b006_1.get()
        local_t2p_l294_45012bf809_2 = local_t2p_l294_45012bf809_2._value if not local_t2p_l294_45012bf809_2._state else local_t2p_l294_45012bf809_2.get()
        local_t2p_l295_2000fa4f39_3 = local_t2p_l295_2000fa4f39_3._value if not local_t2p_l295_2000fa4f39_3._state else local_t2p_l295_2000fa4f39_3.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff6bcaaa3a, unit_51fda80c043a, unit_557cc4ea44b0, unit_f1690520dd71, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff6bcaaa3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_9 as unit_f1690520dd71
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ff6bcaaa3a = True
    try:
        value_5 = local_t2p_l293_f687b2b006_1
        value_6 = local_t2p_l294_45012bf809_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_7 = value_5.invoke(value_6)
        local_t2p_l296_e9b6d1fa5b_7 = value_7
        value_9 = local_t2p_l292_88a9b18506_0
        value_10 = local_t2p_l295_2000fa4f39_3
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_9, value_11, "Node", True)
        local_t2p_l297_2848b409cc_12 = value_12
        value_14 = local_t2p_l297_2848b409cc_12
        value_15 = local_t2p_l295_2000fa4f39_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_f1690520dd71.fn_t2p_rt_browser_document_owner_ts_mutatio_ea31f80949(state, value_14, value_16, True)
        local_t2p_l298_485020c907_17 = value_17
        local_t2p_l299_75376850f1_18 = 0.0
        while True:
            value_20 = local_t2p_l299_75376850f1_18
            value_21 = local_t2p_l296_e9b6d1fa5b_7
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_28 = value_20 < value_27
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l296_e9b6d1fa5b_7
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = local_t2p_l299_75376850f1_18
                value_35 = value_34
                if math.isnan(value_35):
                    value_35 = 0
                elif math.isinf(value_35):
                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                else:
                    value_35 = int(value_35)
                value_36 = int(value_35) & ((1 << 64) - 1)
                if value_36 < 0 or value_36 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_37 = value_33.cells[value_36]
                value_37 = value_37._value if not value_37._state else value_37.get()
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                value_40 = local_t2p_l297_2848b409cc_12
                value_41 = value_39 == value_40
                if value_41:
                    value_42 = None
                    try:
                        value_44 = local_t2p_l296_e9b6d1fa5b_7
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44._value if not value_44._state else value_44.get()
                        value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46._value if not value_46._state else value_46.get()
                        value_43 = value_47
                    except PortableFault as value_48:
                        value_42 = value_48
                        value_43 = None
                    value_49 = local_t2p_l299_75376850f1_18
                    value_50 = value_49
                    if math.isnan(value_50):
                        value_50 = 0
                    elif math.isinf(value_50):
                        value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                    else:
                        value_50 = int(value_50)
                    value_51 = int(value_50) & ((1 << 64) - 1)
                    value_52 = local_t2p_l298_485020c907_17
                    if value_42 is not None:
                        raise value_42
                    if value_51 < 0 or value_51 >= len(value_43.cells):
                        raise PortableFault(1, None)
                    value_43.cells[value_51].value = value_52
                    value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    return value_53
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_54 = local_t2p_l299_75376850f1_18
                value_55 = value_54 + 1.0
                local_t2p_l299_75376850f1_18 = value_55
            except _Continue:
                continue
            except _Break:
                break
        value_56 = local_t2p_l296_e9b6d1fa5b_7
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
        if value_58 is None:
            raise PortableFault(1, None)
        value_59 = value_58._value if not value_58._state else value_58.get()
        value_60 = local_t2p_l298_485020c907_17
        value_61 = value_59.capacity
        try:
            value_59.cells.append(_Cell(value_60))
            value_62 = len(value_59.cells)
            value_59.capacity = value_61 if value_62 <= value_61 else max(value_62, max(1, value_61 * 2))
            if value_59.capacity != value_61:
                value_59.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_63
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb0a217018 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb0a217018(state, local_t2p_l405_1e5446f27f_0, local_t2p_l406_d8306e591d_1, local_t2p_l407_abe4c55afc_2, local_t2p_l408_0278637f05_3, local_t2p_l409_9f61996219_4, local_t2p_l410_988862de5b_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb0a217018"
    if not _by_value:
        local_t2p_l405_1e5446f27f_0 = local_t2p_l405_1e5446f27f_0._value if not local_t2p_l405_1e5446f27f_0._state else local_t2p_l405_1e5446f27f_0.get()
        local_t2p_l406_d8306e591d_1 = local_t2p_l406_d8306e591d_1._value if not local_t2p_l406_d8306e591d_1._state else local_t2p_l406_d8306e591d_1.get()
        local_t2p_l407_abe4c55afc_2 = local_t2p_l407_abe4c55afc_2._value if not local_t2p_l407_abe4c55afc_2._state else local_t2p_l407_abe4c55afc_2.get()
        local_t2p_l408_0278637f05_3 = local_t2p_l408_0278637f05_3._value if not local_t2p_l408_0278637f05_3._state else local_t2p_l408_0278637f05_3.get()
        local_t2p_l409_9f61996219_4 = local_t2p_l409_9f61996219_4._value if not local_t2p_l409_9f61996219_4._state else local_t2p_l409_9f61996219_4.get()
        local_t2p_l410_988862de5b_5 = local_t2p_l410_988862de5b_5._value if not local_t2p_l410_988862de5b_5._state else local_t2p_l410_988862de5b_5.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb0a217018, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb0a217018:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb0a217018 = True
    try:
        value_7 = local_t2p_l405_1e5446f27f_0
        value_8 = local_t2p_l409_9f61996219_4
        if value_7 is None:
            raise PortableFault(1, None)
        value_9 = value_7.invoke(value_8)
        local_t2p_l411_d1da75cbbd_9 = value_9
        value_11 = local_t2p_l408_0278637f05_3
        value_12 = local_t2p_l410_988862de5b_5
        if value_11 is None:
            raise PortableFault(1, None)
        value_13 = value_11.invoke("unobserve", value_12)
        local_t2p_l412_d6f2a82f83_13 = value_13
        local_t2p_l413_db0194291d_14 = 0.0
        while True:
            value_16 = local_t2p_l413_db0194291d_14
            value_17 = local_t2p_l411_d1da75cbbd_9
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_16 < value_23
            value_25 = value_24
            if not value_25:
                break
            try:
                value_26 = local_t2p_l411_d1da75cbbd_9
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = local_t2p_l413_db0194291d_14
                value_31 = value_30
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_29.cells):
                    raise PortableFault(1, None)
                value_33 = value_29.cells[value_32]
                value_33 = value_33._value if not value_33._state else value_33.get()
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                value_36 = local_t2p_l412_d6f2a82f83_13
                value_37 = value_35 == value_36
                if value_37:
                    value_38 = local_t2p_l407_abe4c55afc_2
                    value_39 = local_t2p_l411_d1da75cbbd_9
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                    value_42 = local_t2p_l413_db0194291d_14
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_43 = value_38.invoke(value_41, value_42)
                    raise _Break()
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l413_db0194291d_14
                value_45 = value_44 + 1.0
                local_t2p_l413_db0194291d_14 = value_45
            except _Continue:
                continue
            except _Break:
                break
        value_46 = local_t2p_l411_d1da75cbbd_9
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
        value_50 = len(value_49.cells)
        value_51 = int(value_50) & ((1 << 64) - 1)
        value_52 = float(value_51)
        value_53 = value_52 == 0.0
        if value_53:
            value_54 = local_t2p_l406_d8306e591d_1
            value_55 = local_t2p_l411_d1da75cbbd_9
            if value_54 is None:
                raise PortableFault(1, None)
            value_56 = value_54.invoke(value_55)
        else:
            pass
        value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_57
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e9927896c3 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_e9927896c3(state, local_t2p_l474_1c07885d0b_0, local_t2p_l475_7e914a0058_1, local_t2p_l476_ffeb3cef7b_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_e9927896c3"
    if not _by_value:
        local_t2p_l474_1c07885d0b_0 = local_t2p_l474_1c07885d0b_0._value if not local_t2p_l474_1c07885d0b_0._state else local_t2p_l474_1c07885d0b_0.get()
        local_t2p_l475_7e914a0058_1 = local_t2p_l475_7e914a0058_1._value if not local_t2p_l475_7e914a0058_1._state else local_t2p_l475_7e914a0058_1.get()
        local_t2p_l476_ffeb3cef7b_2 = local_t2p_l476_ffeb3cef7b_2._value if not local_t2p_l476_ffeb3cef7b_2._state else local_t2p_l476_ffeb3cef7b_2.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e9927896c3, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e9927896c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e9927896c3 = True
    try:
        value_4 = _Vector([], 0)
        local_t2p_l477_c38470c0d3_4 = _Cell(value_4)
        value_6 = local_t2p_l477_c38470c0d3_4
        value_7 = value_6
        local_t2p_l478_ae37251f97_7 = value_7
        value_9 = local_t2p_l475_7e914a0058_1
        value_10 = value_9.tag
        value_11 = value_10 == 7
        if value_11:
            value_13 = local_t2p_l474_1c07885d0b_0
            value_14 = local_t2p_l475_7e914a0058_1
            if value_14.tag != 7:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            value_16 = local_t2p_l478_ae37251f97_7
            if not isinstance(value_13, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_13.check(state._heap, value_15, 1, "t2p: invalid weak-table handle")
            value_17 = value_13.entries.get(id(value_15))
            if value_17 is None:
                value_18 = value_16
            else:
                value_18 = value_17[1]
            value_19 = value_18
            value_12 = value_19
        else:
            value_20 = local_t2p_l478_ae37251f97_7
            value_12 = value_20
        local_t2p_l479_05409d6a8c_20 = value_12
        value_22 = local_t2p_l479_05409d6a8c_20
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = len(value_23.cells)
        value_25 = int(value_24) & ((1 << 64) - 1)
        value_26 = float(value_25)
        value_27 = value_26 == 0.0
        value_28 = value_27
        if not value_27:
            value_29 = local_t2p_l476_ffeb3cef7b_2
            value_30 = value_29
            if value_29:
                value_31 = local_t2p_l479_05409d6a8c_20
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = 0.0
                if math.isnan(value_33):
                    value_33 = 0
                elif math.isinf(value_33):
                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                else:
                    value_33 = int(value_33)
                value_34 = int(value_33) & ((1 << 64) - 1)
                if value_34 < 0 or value_34 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_35 = value_32.cells[value_34]
                value_35 = value_35._value if not value_35._state else value_35.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                value_38 = not (value_37)
                value_30 = value_38
            value_28 = value_30
        if value_28:
            value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            value_40 = _Vector([], 0)
            local_t2p_l480_3616a0eccc_40 = _Cell(value_40)
            value_42 = local_t2p_l480_3616a0eccc_40
            value_43 = value_42
            return value_43
        else:
            pass
        value_44 = local_t2p_l479_05409d6a8c_20
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = 0.0
        if math.isnan(value_46):
            value_46 = 0
        elif math.isinf(value_46):
            value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
        else:
            value_46 = int(value_46)
        value_47 = int(value_46) & ((1 << 64) - 1)
        if value_47 < 0 or value_47 >= len(value_45.cells):
            raise PortableFault(1, None)
        value_48 = value_45.cells[value_47]
        value_48 = value_48._value if not value_48._state else value_48.get()
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
        value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
