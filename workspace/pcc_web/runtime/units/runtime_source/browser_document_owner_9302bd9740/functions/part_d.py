# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_f6c29ba49b = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_f6c29ba49b(state, local_t2p_l373_fd1ef3ff75_0, local_t2p_l374_9ec5c4477e_1, local_t2p_l375_d66d67585e_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_f6c29ba49b"
    if not _by_value:
        local_t2p_l373_fd1ef3ff75_0 = local_t2p_l373_fd1ef3ff75_0._value if not local_t2p_l373_fd1ef3ff75_0._state else local_t2p_l373_fd1ef3ff75_0.get()
        local_t2p_l374_9ec5c4477e_1 = local_t2p_l374_9ec5c4477e_1._value if not local_t2p_l374_9ec5c4477e_1._state else local_t2p_l374_9ec5c4477e_1.get()
        local_t2p_l375_d66d67585e_2 = local_t2p_l375_d66d67585e_2._value if not local_t2p_l375_d66d67585e_2._state else local_t2p_l375_d66d67585e_2.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_f6c29ba49b, unit_51fda80c043a, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_f6c29ba49b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_f6c29ba49b = True
    try:
        value_4 = local_t2p_l374_9ec5c4477e_1
        value_5 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, "ResizeObserver", value_4, True)
        local_t2p_l376_fb16f85676_5 = value_5
        value_7 = local_t2p_l375_d66d67585e_2
        value_8 = local_t2p_l376_fb16f85676_5
        value_9 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_7, 1.0, value_8, True)
        value_10 = local_t2p_l375_d66d67585e_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        local_t2p_l377_3c3776ac74_11 = value_11
        value_13 = local_t2p_l377_3c3776ac74_11
        value_14 = value_13.tag
        value_15 = value_14 != 7
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l377_3c3776ac74_11
            if value_17.tag != 7:
                raise PortableFault(1, None)
            value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[6].get() if value_19._addressed & (1 << 6) else value_19._fields[6])
            value_21 = _storage._read_tag_f170232bf178d6(value_20, None)
            value_22 = value_21 != 37
            value_16 = value_22
        value_23 = value_16
        if not value_16:
            value_24 = local_t2p_l373_fd1ef3ff75_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
            value_27 = local_t2p_l373_fd1ef3ff75_0
            value_28 = local_t2p_l377_3c3776ac74_11
            value_29 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_27, value_28, "Node", True)
            value_30 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_26, value_29, True)
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
            value_33 = value_32 == ""
            value_23 = value_33
        if value_23:
            value_34 = local_t2p_l376_fb16f85676_5
            value_35 = value_34 + "parameter 1 is not of type 'Element'."
            value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_35, True)
            value_37 = -(1.0)
            return value_37
        else:
            pass
        value_38 = local_t2p_l373_fd1ef3ff75_0
        value_39 = local_t2p_l377_3c3776ac74_11
        value_40 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_38, value_39, "Element", True)
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_8125d0915c(state, local_t2p_l431_a3c7a6ae7b_0, local_t2p_l432_a407c87dff_1, local_t2p_l433_9754cc4ce1_2, local_t2p_l434_82ee72bd7a_3, local_t2p_l435_db9aa165d2_4, local_t2p_l436_f9299e6a57_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_8125d0915c"
    if not _by_value:
        local_t2p_l431_a3c7a6ae7b_0 = local_t2p_l431_a3c7a6ae7b_0._value if not local_t2p_l431_a3c7a6ae7b_0._state else local_t2p_l431_a3c7a6ae7b_0.get()
        local_t2p_l432_a407c87dff_1 = local_t2p_l432_a407c87dff_1._value if not local_t2p_l432_a407c87dff_1._state else local_t2p_l432_a407c87dff_1.get()
        local_t2p_l433_9754cc4ce1_2 = local_t2p_l433_9754cc4ce1_2._value if not local_t2p_l433_9754cc4ce1_2._state else local_t2p_l433_9754cc4ce1_2.get()
        local_t2p_l434_82ee72bd7a_3 = local_t2p_l434_82ee72bd7a_3._value if not local_t2p_l434_82ee72bd7a_3._state else local_t2p_l434_82ee72bd7a_3.get()
        local_t2p_l435_db9aa165d2_4 = local_t2p_l435_db9aa165d2_4._value if not local_t2p_l435_db9aa165d2_4._state else local_t2p_l435_db9aa165d2_4.get()
        local_t2p_l436_f9299e6a57_5 = local_t2p_l436_f9299e6a57_5._value if not local_t2p_l436_f9299e6a57_5._state else local_t2p_l436_f9299e6a57_5.get()
    try:
        value_7 = local_t2p_l432_a407c87dff_1
        value_8 = local_t2p_l433_9754cc4ce1_2
        if value_7 is None:
            raise PortableFault(1, None)
        value_9 = value_7.invoke(value_8, 0.0, 0.0, 0.0)
        local_t2p_l437_889804e607_9 = value_9
        value_11 = local_t2p_l432_a407c87dff_1
        value_12 = local_t2p_l433_9754cc4ce1_2
        value_13 = local_t2p_l434_82ee72bd7a_3
        value_14 = local_t2p_l435_db9aa165d2_4
        value_15 = local_t2p_l436_f9299e6a57_5
        if value_11 is None:
            raise PortableFault(1, None)
        value_16 = value_11.invoke(value_12, value_13, value_14, value_15)
        local_t2p_l438_aa2616c465_16 = value_16
        value_18 = local_t2p_l437_889804e607_9
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = 2.0
        if math.isnan(value_20):
            value_20 = 0
        elif math.isinf(value_20):
            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
        else:
            value_20 = int(value_20)
        value_21 = int(value_20) & ((1 << 64) - 1)
        if value_21 < 0 or value_21 >= len(value_19.cells):
            raise PortableFault(1, None)
        value_22 = value_19.cells[value_21]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = local_t2p_l438_aa2616c465_16
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = 2.0
        if math.isnan(value_25):
            value_25 = 0
        elif math.isinf(value_25):
            value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
        else:
            value_25 = int(value_25)
        value_26 = int(value_25) & ((1 << 64) - 1)
        if value_26 < 0 or value_26 >= len(value_24.cells):
            raise PortableFault(1, None)
        value_27 = value_24.cells[value_26]
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = value_22 == value_27
        value_29 = value_28
        if value_28:
            value_30 = local_t2p_l437_889804e607_9
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = 3.0
            if math.isnan(value_32):
                value_32 = 0
            elif math.isinf(value_32):
                value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
            else:
                value_32 = int(value_32)
            value_33 = int(value_32) & ((1 << 64) - 1)
            if value_33 < 0 or value_33 >= len(value_31.cells):
                raise PortableFault(1, None)
            value_34 = value_31.cells[value_33]
            value_34 = value_34._value if not value_34._state else value_34.get()
            value_35 = local_t2p_l438_aa2616c465_16
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = 3.0
            if math.isnan(value_37):
                value_37 = 0
            elif math.isinf(value_37):
                value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
            else:
                value_37 = int(value_37)
            value_38 = int(value_37) & ((1 << 64) - 1)
            if value_38 < 0 or value_38 >= len(value_36.cells):
                raise PortableFault(1, None)
            value_39 = value_36.cells[value_38]
            value_39 = value_39._value if not value_39._state else value_39.get()
            value_40 = value_34 == value_39
            value_29 = value_40
        if value_29:
            return None
        else:
            pass
        local_t2p_l439_3c123da189_40 = 0.0
        while True:
            value_42 = local_t2p_l439_3c123da189_40
            value_43 = local_t2p_l431_a3c7a6ae7b_0
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = (value_44._fields[4].get() if value_44._addressed & (1 << 4) else value_44._fields[4])
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = len(value_46.cells)
            value_48 = int(value_47) & ((1 << 64) - 1)
            value_49 = float(value_48)
            value_50 = value_42 < value_49
            value_51 = value_50
            if not value_51:
                break
            try:
                value_52 = local_t2p_l431_a3c7a6ae7b_0
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = (value_53._fields[4].get() if value_53._addressed & (1 << 4) else value_53._fields[4])
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = local_t2p_l439_3c123da189_40
                value_57 = value_56
                if math.isnan(value_57):
                    value_57 = 0
                elif math.isinf(value_57):
                    value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                else:
                    value_57 = int(value_57)
                value_58 = int(value_57) & ((1 << 64) - 1)
                if value_58 < 0 or value_58 >= len(value_55.cells):
                    raise PortableFault(1, None)
                value_59 = value_55.cells[value_58]
                value_59 = value_59._value if not value_59._state else value_59.get()
                value_60 = local_t2p_l433_9754cc4ce1_2
                value_61 = value_59 == value_60
                if value_61:
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_62 = local_t2p_l439_3c123da189_40
                value_63 = value_62 + 1.0
                local_t2p_l439_3c123da189_40 = value_63
            except _Continue:
                continue
            except _Break:
                break
        value_64 = local_t2p_l431_a3c7a6ae7b_0
        if value_64 is None:
            raise PortableFault(1, None)
        value_65 = value_64._value if not value_64._state else value_64.get()
        value_66 = (value_65._fields[4].get() if value_65._addressed & (1 << 4) else value_65._fields[4])
        if value_66 is None:
            raise PortableFault(1, None)
        value_67 = value_66._value if not value_66._state else value_66.get()
        value_68 = local_t2p_l433_9754cc4ce1_2
        value_69 = value_67.capacity
        try:
            value_67.cells.append(_Cell(value_68))
            value_70 = len(value_67.cells)
            value_67.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
            if value_67.capacity != value_69:
                value_67.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7babdf4b3 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7babdf4b3(state, local_t2p_l449_a4336b834a_0, local_t2p_l450_ac16e4845a_1, local_t2p_l451_be64301109_2, local_t2p_l452_bb5b1c697e_3, local_t2p_l453_89415d9cf4_4, local_t2p_l454_5c168e2a85_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7babdf4b3"
    if not _by_value:
        local_t2p_l449_a4336b834a_0 = local_t2p_l449_a4336b834a_0._value if not local_t2p_l449_a4336b834a_0._state else local_t2p_l449_a4336b834a_0.get()
        local_t2p_l450_ac16e4845a_1 = local_t2p_l450_ac16e4845a_1._value if not local_t2p_l450_ac16e4845a_1._state else local_t2p_l450_ac16e4845a_1.get()
        local_t2p_l451_be64301109_2 = local_t2p_l451_be64301109_2._value if not local_t2p_l451_be64301109_2._state else local_t2p_l451_be64301109_2.get()
        local_t2p_l452_bb5b1c697e_3 = local_t2p_l452_bb5b1c697e_3._value if not local_t2p_l452_bb5b1c697e_3._state else local_t2p_l452_bb5b1c697e_3.get()
        local_t2p_l453_89415d9cf4_4 = local_t2p_l453_89415d9cf4_4._value if not local_t2p_l453_89415d9cf4_4._state else local_t2p_l453_89415d9cf4_4.get()
        local_t2p_l454_5c168e2a85_5 = local_t2p_l454_5c168e2a85_5._value if not local_t2p_l454_5c168e2a85_5._state else local_t2p_l454_5c168e2a85_5.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7babdf4b3, unit_51fda80c043a, unit_557cc4ea44b0, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7babdf4b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7babdf4b3 = True
    try:
        value_7 = local_t2p_l449_a4336b834a_0
        value_8 = local_t2p_l453_89415d9cf4_4
        value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_7, value_8, "Element", True)
        local_t2p_l455_0676711305_9 = value_9
        value_11 = local_t2p_l451_be64301109_2
        value_12 = local_t2p_l454_5c168e2a85_5
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
        if value_11 is None:
            raise PortableFault(1, None)
        value_14 = value_11.invoke(value_13)
        local_t2p_l456_b9221b7e47_14 = value_14
        value_16 = local_t2p_l450_ac16e4845a_1
        value_17 = local_t2p_l455_0676711305_9
        value_18 = local_t2p_l452_bb5b1c697e_3
        value_19 = value_18 == 2.0
        if value_19:
            value_20 = 1.0
        else:
            value_20 = 2.0
        value_21 = local_t2p_l452_bb5b1c697e_3
        value_22 = value_21 == 2.0
        if value_22:
            value_24 = local_t2p_l456_b9221b7e47_14
            value_23 = value_24
        else:
            value_23 = 0.0
        value_25 = local_t2p_l452_bb5b1c697e_3
        value_26 = value_25 == 3.0
        if value_26:
            value_28 = local_t2p_l456_b9221b7e47_14
            value_27 = value_28
        else:
            value_27 = 0.0
        if value_16 is None:
            raise PortableFault(1, None)
        value_29 = value_16.invoke(value_17, value_20, value_23, value_27)
        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1a4e9003b = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1a4e9003b(state, local_t2p_l571_1d9b267f7c_0, local_t2p_l572_9c6a68fa26_1, local_t2p_l573_faea95a5e7_2, local_t2p_l574_0796ad2be3_3, local_t2p_l575_47f4bb310b_4, local_t2p_l576_40d0b7954d_5, local_t2p_l577_ad277bd12b_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1a4e9003b"
    if not _by_value:
        local_t2p_l571_1d9b267f7c_0 = local_t2p_l571_1d9b267f7c_0._value if not local_t2p_l571_1d9b267f7c_0._state else local_t2p_l571_1d9b267f7c_0.get()
        local_t2p_l572_9c6a68fa26_1 = local_t2p_l572_9c6a68fa26_1._value if not local_t2p_l572_9c6a68fa26_1._state else local_t2p_l572_9c6a68fa26_1.get()
        local_t2p_l573_faea95a5e7_2 = local_t2p_l573_faea95a5e7_2._value if not local_t2p_l573_faea95a5e7_2._state else local_t2p_l573_faea95a5e7_2.get()
        local_t2p_l574_0796ad2be3_3 = local_t2p_l574_0796ad2be3_3._value if not local_t2p_l574_0796ad2be3_3._state else local_t2p_l574_0796ad2be3_3.get()
        local_t2p_l575_47f4bb310b_4 = local_t2p_l575_47f4bb310b_4._value if not local_t2p_l575_47f4bb310b_4._state else local_t2p_l575_47f4bb310b_4.get()
        local_t2p_l576_40d0b7954d_5 = local_t2p_l576_40d0b7954d_5._value if not local_t2p_l576_40d0b7954d_5._state else local_t2p_l576_40d0b7954d_5.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1a4e9003b, unit_557cc4ea44b0, unit_978244ecfe9e, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1a4e9003b:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1a4e9003b = True
    try:
        value_8 = local_t2p_l571_1d9b267f7c_0
        value_9 = local_t2p_l576_40d0b7954d_5
        value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_8, value_9, "Element", True)
        local_t2p_l578_3cf192e1e4_10 = value_10
        value_12 = local_t2p_l571_1d9b267f7c_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
        value_15 = local_t2p_l578_3cf192e1e4_10
        value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_14, value_15, True)
        local_t2p_l579_5663c96628_16 = value_16
        value_18 = local_t2p_l574_0796ad2be3_3
        value_19 = value_18
        if value_18:
            value_20 = local_t2p_l579_5663c96628_16
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
            value_23 = value_22 != "http://www.w3.org/1999/xhtml"
            value_19 = value_23
        if value_19:
            value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_24
        else:
            pass
        value_25 = local_t2p_l578_3cf192e1e4_10
        local_t2p_l580_2e3b90f1e5_25 = value_25
        while True:
            value_27 = local_t2p_l580_2e3b90f1e5_25
            value_28 = value_27 > 0.0
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l571_1d9b267f7c_0
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                value_33 = local_t2p_l580_2e3b90f1e5_25
                value_34 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_32, value_33, True)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[5].get() if value_35._addressed & (1 << 5) else value_35._fields[5])
                local_t2p_l580_2e3b90f1e5_25 = value_36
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
        value_37 = local_t2p_l580_2e3b90f1e5_25
        value_38 = value_37 < 0.0
        if value_38:
            value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
            return value_39
        else:
            pass
        value_40 = local_t2p_l572_9c6a68fa26_1
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42.invoke()
        value_44 = local_t2p_l572_9c6a68fa26_1
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
        value_47 = local_t2p_l578_3cf192e1e4_10
        if value_46 is None:
            raise PortableFault(1, None)
        value_48 = value_46.invoke(value_47)
        local_t2p_l581_a21ccbd132_48 = value_48
        value_50 = local_t2p_l581_a21ccbd132_48
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = len(value_51.cells)
        value_53 = int(value_52) & ((1 << 64) - 1)
        value_54 = float(value_53)
        value_55 = value_54 != 1.0
        if value_55:
            value_56 = local_t2p_l573_faea95a5e7_2
            value_57 = "t2p: " + value_56
            value_58 = value_57 + " needs a measured element at "
            value_59 = local_t2p_l578_3cf192e1e4_10
            local_t2p_l582_9d7e92cd4c_59 = value_59
            value_61 = local_t2p_l582_9d7e92cd4c_59
            value_62 = value_61 == 0.0
            if value_62:
                value_63 = "0"
            else:
                value_64 = local_t2p_l582_9d7e92cd4c_59
                value_65 = _t2p_float_text(value_64, 64, "Decimal")
                value_63 = value_65
            value_66 = value_63
            value_67 = value_58 + value_66
            value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_67, True)
            return value_68
        else:
            pass
        value_69 = local_t2p_l581_a21ccbd132_48
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = 0.0
        if math.isnan(value_71):
            value_71 = 0
        elif math.isinf(value_71):
            value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
        else:
            value_71 = int(value_71)
        value_72 = int(value_71) & ((1 << 64) - 1)
        if value_72 < 0 or value_72 >= len(value_70.cells):
            raise PortableFault(1, None)
        value_73 = value_70.cells[value_72]
        value_73 = value_73._value if not value_73._state else value_73.get()
        local_t2p_l583_86a49d153c_73 = value_73
        value_75 = local_t2p_l574_0796ad2be3_3
        if value_75:
            value_77 = local_t2p_l575_47f4bb310b_4
            if value_77:
                value_79 = local_t2p_l583_86a49d153c_73
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = (value_80._fields[2].get() if value_80._addressed & (1 << 2) else value_80._fields[2])
                value_78 = value_81
            else:
                value_82 = local_t2p_l583_86a49d153c_73
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82._value if not value_82._state else value_82.get()
                value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                value_78 = value_84
            value_76 = value_78
        else:
            value_85 = local_t2p_l575_47f4bb310b_4
            if value_85:
                value_87 = local_t2p_l583_86a49d153c_73
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87._value if not value_87._state else value_87.get()
                value_89 = (value_88._fields[11].get() if value_88._addressed & (1 << 11) else value_88._fields[11])
                value_86 = value_89
            else:
                value_90 = local_t2p_l583_86a49d153c_73
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90._value if not value_90._state else value_90.get()
                value_92 = (value_91._fields[12].get() if value_91._addressed & (1 << 12) else value_91._fields[12])
                value_86 = value_92
            value_76 = value_86
        local_t2p_l584_57f02854f9_92 = value_76
        value_94 = local_t2p_l584_57f02854f9_92
        value_95 = value_94 + 0.5
        local_t2p_l585_ac66cdd81c_95 = value_95
        value_97 = local_t2p_l585_ac66cdd81c_95
        value_98 = local_t2p_l585_ac66cdd81c_95
        if 1.0 == 0.0:
            value_99 = float('nan')
        else:
            try:
                value_99 = math.fmod(value_98, 1.0)
            except ValueError:
                value_99 = float('nan')
        value_100 = value_97 - value_99
        value_101 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_100, True)
        return value_101
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2647522758 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_2647522758(state, local_t2p_l593_49880a0aff_0, local_t2p_l594_2eb9e74e20_1, local_t2p_l595_702cd2a90c_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_2647522758"
    if not _by_value:
        local_t2p_l593_49880a0aff_0 = local_t2p_l593_49880a0aff_0._value if not local_t2p_l593_49880a0aff_0._state else local_t2p_l593_49880a0aff_0.get()
        local_t2p_l594_2eb9e74e20_1 = local_t2p_l594_2eb9e74e20_1._value if not local_t2p_l594_2eb9e74e20_1._state else local_t2p_l594_2eb9e74e20_1.get()
        local_t2p_l595_702cd2a90c_2 = local_t2p_l595_702cd2a90c_2._value if not local_t2p_l595_702cd2a90c_2._state else local_t2p_l595_702cd2a90c_2.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2647522758, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2647522758:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2647522758 = True
    try:
        value_4 = local_t2p_l593_49880a0aff_0
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_5, True)
        local_t2p_l596_a29b823e1a_6 = value_6
        value_8 = None
        try:
            value_10 = local_t2p_l596_a29b823e1a_6
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        if value_8 is not None:
            raise value_8
        value_9._cell(10).value = True
        value_13 = local_t2p_l594_2eb9e74e20_1
        value_14 = local_t2p_l596_a29b823e1a_6
        value_15 = local_t2p_l595_702cd2a90c_2
        if not isinstance(value_13, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_13.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
        value_13.set_entry(value_14, value_15)
        value_16 = local_t2p_l596_a29b823e1a_6
        value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_16, True)
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
