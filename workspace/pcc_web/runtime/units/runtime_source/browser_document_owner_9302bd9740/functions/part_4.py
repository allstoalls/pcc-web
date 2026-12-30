# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b(state, local_t2p_l212_c44a312e45_0, local_t2p_l213_82c75efeee_1, local_t2p_l214_0cab2ba1c0_2, local_t2p_l215_d22d0faa12_3, local_t2p_l216_8c17a7d239_4, local_t2p_l217_b4ca42f6f8_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b"
    if not _by_value:
        local_t2p_l212_c44a312e45_0 = local_t2p_l212_c44a312e45_0._value if not local_t2p_l212_c44a312e45_0._state else local_t2p_l212_c44a312e45_0.get()
        local_t2p_l213_82c75efeee_1 = local_t2p_l213_82c75efeee_1._value if not local_t2p_l213_82c75efeee_1._state else local_t2p_l213_82c75efeee_1.get()
        local_t2p_l216_8c17a7d239_4 = local_t2p_l216_8c17a7d239_4._value if not local_t2p_l216_8c17a7d239_4._state else local_t2p_l216_8c17a7d239_4.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b = True
    try:
        value_7 = local_t2p_l216_8c17a7d239_4
        value_8 = value_7.tag
        value_9 = value_8 != 0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l216_8c17a7d239_4
            value_12 = value_11.tag
            value_13 = value_12 != 1
            value_10 = value_13
        value_14 = value_10
        if value_10:
            value_15 = local_t2p_l216_8c17a7d239_4
            value_16 = local_t2p_l212_c44a312e45_0
            value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_15, value_16, True)
            value_18 = not (value_17)
            value_14 = value_18
        if value_14:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l213_82c75efeee_1
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6db9b7528c = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_6db9b7528c(state, local_t2p_l279_6d31a1df08_0, local_t2p_l280_ccb2842d97_1, local_t2p_l281_864fd093f5_2, local_t2p_l282_eccd916f33_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_6db9b7528c"
    if not _by_value:
        local_t2p_l279_6d31a1df08_0 = local_t2p_l279_6d31a1df08_0._value if not local_t2p_l279_6d31a1df08_0._state else local_t2p_l279_6d31a1df08_0.get()
        local_t2p_l280_ccb2842d97_1 = local_t2p_l280_ccb2842d97_1._value if not local_t2p_l280_ccb2842d97_1._state else local_t2p_l280_ccb2842d97_1.get()
        local_t2p_l281_864fd093f5_2 = local_t2p_l281_864fd093f5_2._value if not local_t2p_l281_864fd093f5_2._state else local_t2p_l281_864fd093f5_2.get()
        local_t2p_l282_eccd916f33_3 = local_t2p_l282_eccd916f33_3._value if not local_t2p_l282_eccd916f33_3._state else local_t2p_l282_eccd916f33_3.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6db9b7528c, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6db9b7528c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6db9b7528c = True
    try:
        value_5 = local_t2p_l282_eccd916f33_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[4].get() if value_6._addressed & (1 << 4) else value_6._fields[4])
        value_8 = not (value_7)
        if value_8:
            value_9 = local_t2p_l279_6d31a1df08_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = local_t2p_l282_eccd916f33_3
            value_13 = value_11.capacity
            try:
                value_11.cells.append(_Cell(value_12))
                value_14 = len(value_11.cells)
                value_11.capacity = value_13 if value_14 <= value_13 else max(value_14, max(1, value_13 * 2))
                if value_11.capacity != value_13:
                    value_11.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_15 = None
            try:
                value_17 = local_t2p_l282_eccd916f33_3
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_16 = value_18
            except PortableFault as value_19:
                value_15 = value_19
                value_16 = None
            if value_15 is not None:
                raise value_15
            value_16._cell(4).value = True
        else:
            pass
        value_20 = local_t2p_l280_ccb2842d97_1
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = not (value_21)
        if value_22:
            value_23 = local_t2p_l280_ccb2842d97_1
            if value_23 is None:
                raise PortableFault(1, None)
            value_23._value = True
            value_23._state = 0
            value_24 = local_t2p_l281_864fd093f5_2
            value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210(state, value_24, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ca4add776(state, local_t2p_l349_5e2d6d5316_0, local_t2p_l350_8dda48208b_1, local_t2p_l351_b2d5fd1391_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_2ca4add776"
    if not _by_value:
        local_t2p_l349_5e2d6d5316_0 = local_t2p_l349_5e2d6d5316_0._value if not local_t2p_l349_5e2d6d5316_0._state else local_t2p_l349_5e2d6d5316_0.get()
        local_t2p_l350_8dda48208b_1 = local_t2p_l350_8dda48208b_1._value if not local_t2p_l350_8dda48208b_1._state else local_t2p_l350_8dda48208b_1.get()
    try:
        value_4 = local_t2p_l350_8dda48208b_1
        value_5 = value_4.tag
        value_6 = value_5 == 7
        if value_6:
            value_7 = None
            try:
                value_9 = local_t2p_l350_8dda48208b_1
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10._value if not value_10._state else value_10.get()
                value_8 = value_11
            except PortableFault as value_12:
                value_7 = value_12
                value_8 = None
            if value_7 is not None:
                raise value_7
            value_8._cell(10).value = True
            value_13 = local_t2p_l349_5e2d6d5316_0
            value_14 = local_t2p_l350_8dda48208b_1
            if value_14.tag != 7:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            if not isinstance(value_13, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_13.check(state._heap, value_15, 1, "t2p: invalid weak-table handle")
            value_13.set_entry(value_15, True)
        else:
            pass
        value_16 = local_t2p_l350_8dda48208b_1
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_28dd8ff6c4 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_28dd8ff6c4(state, local_t2p_l352_a99d0414e6_0, local_t2p_l353_e7ab0aad91_1, local_t2p_l354_3cc7795cc5_2, local_t2p_l355_f589554cb5_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_28dd8ff6c4"
    if not _by_value:
        local_t2p_l352_a99d0414e6_0 = local_t2p_l352_a99d0414e6_0._value if not local_t2p_l352_a99d0414e6_0._state else local_t2p_l352_a99d0414e6_0.get()
        local_t2p_l353_e7ab0aad91_1 = local_t2p_l353_e7ab0aad91_1._value if not local_t2p_l353_e7ab0aad91_1._state else local_t2p_l353_e7ab0aad91_1.get()
        local_t2p_l354_3cc7795cc5_2 = local_t2p_l354_3cc7795cc5_2._value if not local_t2p_l354_3cc7795cc5_2._state else local_t2p_l354_3cc7795cc5_2.get()
        local_t2p_l355_f589554cb5_3 = local_t2p_l355_f589554cb5_3._value if not local_t2p_l355_f589554cb5_3._state else local_t2p_l355_f589554cb5_3.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_28dd8ff6c4, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_c5fed1039dd5, unit_e4b3e2c7752e
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_28dd8ff6c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_namespace_379bd08760 as unit_e4b3e2c7752e
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_28dd8ff6c4 = True
    try:
        value_5 = local_t2p_l354_3cc7795cc5_2
        value_6 = value_5.tag
        value_7 = value_6 != 7
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l353_e7ab0aad91_1
            value_10 = local_t2p_l354_3cc7795cc5_2
            if value_10.tag != 7:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            if not isinstance(value_9, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
            value_12 = value_9.entries.get(id(value_11))
            if value_12 is None:
                value_13 = False
            else:
                value_13 = value_12[1]
            value_14 = value_13
            value_15 = not (value_14)
            value_8 = value_15
        if value_8:
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l355_f589554cb5_3
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = len(value_18.cells)
        value_20 = int(value_19) & ((1 << 64) - 1)
        value_21 = float(value_20)
        value_22 = value_21 < 2.0
        if value_22:
            value_23 = local_t2p_l355_f589554cb5_3
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            local_t2p_l356_bd67c8ae33_27 = value_27
            value_29 = local_t2p_l356_bd67c8ae33_27
            value_30 = value_29 == 0.0
            if value_30:
                value_31 = "0"
            else:
                value_32 = local_t2p_l356_bd67c8ae33_27
                value_33 = _t2p_float_text(value_32, 64, "Decimal")
                value_31 = value_33
            value_34 = value_31
            value_35 = "Failed to execute 'parseFromString' on 'DOMParser': 2 arguments required, but only " + value_34
            value_36 = value_35 + " present."
            value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_36, True)
            return value_37
        else:
            pass
        value_38 = local_t2p_l355_f589554cb5_3
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = 0.0
        if math.isnan(value_40):
            value_40 = 0
        elif math.isinf(value_40):
            value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
        else:
            value_40 = int(value_40)
        value_41 = int(value_40) & ((1 << 64) - 1)
        if value_41 < 0 or value_41 >= len(value_39.cells):
            raise PortableFault(1, None)
        value_42 = value_39.cells[value_41]
        value_42 = value_42._value if not value_42._state else value_42.get()
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_42, True)
        local_t2p_l357_942e417ea2_43 = value_43
        value_45 = local_t2p_l355_f589554cb5_3
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = 1.0
        if math.isnan(value_47):
            value_47 = 0
        elif math.isinf(value_47):
            value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
        else:
            value_47 = int(value_47)
        value_48 = int(value_47) & ((1 << 64) - 1)
        if value_48 < 0 or value_48 >= len(value_46.cells):
            raise PortableFault(1, None)
        value_49 = value_46.cells[value_48]
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_49, True)
        local_t2p_l358_0a0b7adb78_50 = value_50
        value_52 = local_t2p_l358_0a0b7adb78_50
        value_53 = value_52 != "image/svg+xml"
        if value_53:
            value_54 = local_t2p_l358_0a0b7adb78_50
            value_55 = "t2p: DOMParser needs its selected document type: " + value_54
            value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_55, True)
            return value_56
        else:
            pass
        value_57 = local_t2p_l352_a99d0414e6_0
        value_58 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserXmlDocume_dd6b626e42(state, value_57, True)
        local_t2p_l359_4d42653e51_58 = value_58
        value_60 = local_t2p_l359_4d42653e51_58
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
        value_63 = local_t2p_l357_942e417ea2_43
        value_64 = unit_e4b3e2c7752e.fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0(state, value_62, value_63, True)
        value_65 = local_t2p_l359_4d42653e51_58
        value_66 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_65, 0.0, True)
        return value_66
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881(state, local_t2p_l378_4cbf8bf8ea_0, local_t2p_l379_bc5cb47596_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'ResizeObserver': Please use the 'new' operator, this DOM object constructor cannot be called as a function.", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
