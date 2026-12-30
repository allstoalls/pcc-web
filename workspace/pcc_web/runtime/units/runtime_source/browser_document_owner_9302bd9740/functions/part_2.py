# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_190b48d398 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_190b48d398(state, local_t2p_l304_f7bf752b09_0, local_t2p_l305_b60955803d_1, local_t2p_l306_e215249c92_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_190b48d398"
    if not _by_value:
        local_t2p_l304_f7bf752b09_0 = local_t2p_l304_f7bf752b09_0._value if not local_t2p_l304_f7bf752b09_0._state else local_t2p_l304_f7bf752b09_0.get()
        local_t2p_l305_b60955803d_1 = local_t2p_l305_b60955803d_1._value if not local_t2p_l305_b60955803d_1._state else local_t2p_l305_b60955803d_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_190b48d398, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_190b48d398:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_190b48d398 = True
    try:
        value_4 = local_t2p_l304_f7bf752b09_0
        value_5 = local_t2p_l305_b60955803d_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        local_t2p_l307_165bfd6498_6 = value_6
        value_8 = None
        try:
            value_10 = local_t2p_l307_165bfd6498_6
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        value_13 = _Vector([], 0)
        local_t2p_l308_3e54626ab3_13 = _Cell(value_13)
        value_15 = local_t2p_l308_3e54626ab3_13
        value_16 = value_15
        if value_8 is not None:
            raise value_8
        value_9._cell(3).value = value_16
        value_17 = None
        try:
            value_19 = local_t2p_l307_165bfd6498_6
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_18 = value_20
        except PortableFault as value_21:
            value_17 = value_21
            value_18 = None
        value_22 = _Vector([], 0)
        local_t2p_l309_1a90556cb8_22 = _Cell(value_22)
        value_24 = local_t2p_l309_1a90556cb8_22
        value_25 = value_24
        if value_17 is not None:
            raise value_17
        value_18._cell(2).value = value_25
        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_bf4f309d0a = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_bf4f309d0a(state, local_t2p_l347_8684e3be51_0, local_t2p_l348_5ae7dcd2e8_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_bf4f309d0a"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_bf4f309d0a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_bf4f309d0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_bf4f309d0a = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'DOMParser': Please use the 'new' operator, this DOM object constructor cannot be called as a function.", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_b794dfa7ce(state, local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_b794dfa7ce"
    if not _by_value:
        local_t2p_l370_2b87c65c33_0 = local_t2p_l370_2b87c65c33_0._value if not local_t2p_l370_2b87c65c33_0._state else local_t2p_l370_2b87c65c33_0.get()
        local_t2p_l371_6ecd3c440e_1 = local_t2p_l371_6ecd3c440e_1._value if not local_t2p_l371_6ecd3c440e_1._state else local_t2p_l371_6ecd3c440e_1.get()
    try:
        value_3 = local_t2p_l371_6ecd3c440e_1
        value_4 = value_3 + 1.0
        local_t2p_l372_e9c71ca793_4 = value_4
        while True:
            value_6 = local_t2p_l372_e9c71ca793_4
            value_7 = local_t2p_l370_2b87c65c33_0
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
                value_14 = None
                try:
                    value_16 = local_t2p_l370_2b87c65c33_0
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16._value if not value_16._state else value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                value_19 = local_t2p_l372_e9c71ca793_4
                value_20 = value_19 - 1.0
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = local_t2p_l370_2b87c65c33_0
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = local_t2p_l372_e9c71ca793_4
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
                if value_14 is not None:
                    raise value_14
                if value_22 < 0 or value_22 >= len(value_15.cells):
                    raise PortableFault(1, None)
                value_15.cells[value_22].value = value_28
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_29 = local_t2p_l372_e9c71ca793_4
                value_30 = value_29 + 1.0
                local_t2p_l372_e9c71ca793_4 = value_30
            except _Continue:
                continue
            except _Break:
                break
        value_31 = local_t2p_l370_2b87c65c33_0
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = len(value_32.cells)
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = value_34 > 0
        if value_35:
            value_36 = local_t2p_l370_2b87c65c33_0
            value_37 = local_t2p_l370_2b87c65c33_0
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = len(value_38.cells)
            value_40 = int(value_39) & ((1 << 64) - 1)
            value_41 = value_40 - 1
            value_42 = int(value_41) & ((1 << 64) - 1)
            if value_36 is None:
                raise PortableFault(1, None)
            value_43 = value_36._value if not value_36._state else value_36.get()
            if value_42 < 0 or value_42 > len(value_43.cells):
                raise PortableFault(1, None)
            for value_44 in value_43.cells[value_42:]:
                value_44.clear()
            del value_43.cells[value_42:]
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2b7abafd = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2b7abafd(state, local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1, local_t2p_l444_0c7325cf67_2, local_t2p_l445_8af2c7bced_3, local_t2p_l446_a340583acc_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2b7abafd"
    if not _by_value:
        local_t2p_l442_981916214f_0 = local_t2p_l442_981916214f_0._value if not local_t2p_l442_981916214f_0._state else local_t2p_l442_981916214f_0.get()
        local_t2p_l443_7cdff1acde_1 = local_t2p_l443_7cdff1acde_1._value if not local_t2p_l443_7cdff1acde_1._state else local_t2p_l443_7cdff1acde_1.get()
        local_t2p_l444_0c7325cf67_2 = local_t2p_l444_0c7325cf67_2._value if not local_t2p_l444_0c7325cf67_2._state else local_t2p_l444_0c7325cf67_2.get()
        local_t2p_l445_8af2c7bced_3 = local_t2p_l445_8af2c7bced_3._value if not local_t2p_l445_8af2c7bced_3._state else local_t2p_l445_8af2c7bced_3.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2b7abafd, unit_557cc4ea44b0, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2b7abafd:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2b7abafd = True
    try:
        value_6 = local_t2p_l443_7cdff1acde_1
        value_7 = local_t2p_l442_981916214f_0
        value_8 = local_t2p_l445_8af2c7bced_3
        value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_7, value_8, "Element", True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_10 = value_6.invoke(value_9, 0.0, 0.0, 0.0)
        local_t2p_l447_55e12650b7_10 = value_10
        value_12 = local_t2p_l447_55e12650b7_10
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = local_t2p_l444_0c7325cf67_2
        value_15 = value_14
        if math.isnan(value_15):
            value_15 = 0
        elif math.isinf(value_15):
            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
        else:
            value_15 = int(value_15)
        value_16 = int(value_15) & ((1 << 64) - 1)
        if value_16 < 0 or value_16 >= len(value_13.cells):
            raise PortableFault(1, None)
        value_17 = value_13.cells[value_16]
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = value_17 + 0.5
        local_t2p_l448_5962b1b3fa_18 = value_18
        value_20 = local_t2p_l444_0c7325cf67_2
        value_21 = value_20 < 2.0
        if value_21:
            value_23 = local_t2p_l448_5962b1b3fa_18
            value_24 = local_t2p_l448_5962b1b3fa_18
            if 1.0 == 0.0:
                value_25 = float('nan')
            else:
                try:
                    value_25 = math.fmod(value_24, 1.0)
                except ValueError:
                    value_25 = float('nan')
            value_26 = value_23 - value_25
            value_22 = value_26
        else:
            value_27 = local_t2p_l447_55e12650b7_10
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = local_t2p_l444_0c7325cf67_2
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
            value_22 = value_32
        value_33 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_22, True)
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
