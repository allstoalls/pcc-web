# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881(state, local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1, local_t2p_l359_4d42653e51_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881, unit_232313f05355, unit_c5fed1039dd5, unit_d4a918f8e741, unit_eb829ee37b31, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5ccd697881 = True
    with state._heap.frame(state, (local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1, local_t2p_l359_4d42653e51_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l360_0fb3d2e78f_3 = "Failed to construct 'ResizeObserver': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l359_4d42653e51_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l360_0fb3d2e78f_3
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_6, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l359_4d42653e51_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l361_5f6d7b4964_14 = value_14
                _roots.scopes[-1].append(local_t2p_l361_5f6d7b4964_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l361_5f6d7b4964_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_17)
                value_19 = not (value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l360_0fb3d2e78f_3
                        value_21 = value_20 + "parameter 1 is not of type 'Function'."
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_24 = local_t2p_l358_0a0b7adb78_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = value_24.tag
                value_26 = value_25 == 7
                if value_26:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_27 = local_t2p_l358_0a0b7adb78_1.get()
                                            _stmt_stack[-1].append(value_27)
                                            value_28 = local_t2p_l361_5f6d7b4964_14
                                            def value_29():
                                                nonlocal local_t2p_l360_0fb3d2e78f_3
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_30 = _Vector([], 0)
                                                        local_t2p_l362_879b73cb89_30 = _roots.bind(_Cell(value_30))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_32 = _roots.keep(local_t2p_l362_879b73cb89_30)
                                                    value_33 = value_32
                                                return value_33
                                            value_34 = _roots.keep(value_29())
                                            value_35 = _roots.keep(unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_ResizeS_fa42a0aef2(value_27, value_28, value_34))
                                            local_t2p_l363_609a962c3d_35 = _roots.bind(_Cell(value_35))
                                        value_37 = _roots.keep(local_t2p_l363_609a962c3d_35)
                                        value_38 = value_37
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _roots.keep(_Vector([value_39], 1))
                                    local_t2p_l364_986e6144f4_40 = _roots.bind(_Cell(value_40))
                                value_42 = _roots.keep(local_t2p_l364_986e6144f4_40)
                                value_43 = value_42
                            local_t2p_l365_dc11485d25_43 = value_43
                            _roots.scopes[-1].append(local_t2p_l365_dc11485d25_43)
                        try:
                            value_45 = None
                            try:
                                value_47 = local_t2p_l358_0a0b7adb78_1.get()
                                if value_47.tag != 7:
                                    raise PortableFault(1, None)
                                value_48 = value_47._read(0)
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                value_46 = value_49
                            except PortableFault as value_50:
                                value_45 = value_50
                                value_46 = None
                            if value_45 is not None:
                                raise value_45
                            value_46._cell(9).value = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l357_942e417ea2_0.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l358_0a0b7adb78_1.get()
                            _stmt_stack[-1].append(value_52)
                            if value_52.tag != 7:
                                raise PortableFault(1, None)
                            value_53 = value_52._read(0)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l365_dc11485d25_43
                            if not isinstance(value_51, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_51.check(state._heap, value_53, 1, "t2p: invalid weak-table handle")
                            value_51.set_entry(value_53, value_54)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            try:
                value_55 = local_t2p_l358_0a0b7adb78_1.get()
                _roots.operands[0].append(value_55)
                return value_55
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_2898f118aa(state, local_t2p_l405_1e5446f27f_0, local_t2p_l406_d8306e591d_1) -> float:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_2898f118aa"
    with state._heap.frame(state, (local_t2p_l405_1e5446f27f_0, local_t2p_l406_d8306e591d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l406_d8306e591d_1.get()
                value_4 = value_3 < 4.0
                if value_4:
                    try:
                        value_5 = local_t2p_l405_1e5446f27f_0.get()
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        value_7 = local_t2p_l406_d8306e591d_1.get()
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
                        value_10 = value_6.cells[value_9].get()
                        return value_10
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l406_d8306e591d_1.get()
                value_12 = value_11 == 4.0
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l406_d8306e591d_1.get()
                    value_15 = value_14 == 6.0
                    value_13 = value_15
                local_t2p_l407_abe4c55afc_15 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l405_1e5446f27f_0.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l407_abe4c55afc_15
                if value_19:
                    value_20 = 1.0
                else:
                    value_20 = 0.0
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_23 = value_18.cells[value_22].get()
                local_t2p_l408_0278637f05_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l405_1e5446f27f_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l407_abe4c55afc_15
                if value_27:
                    value_28 = 3.0
                else:
                    value_28 = 2.0
                value_29 = value_28
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                if value_30 < 0 or value_30 >= len(value_26.cells):
                    raise PortableFault(1, None)
                value_31 = value_26.cells[value_30].get()
                local_t2p_l409_9f61996219_31 = value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l409_9f61996219_31
                value_34 = local_t2p_l409_9f61996219_31
                value_35 = value_33 != value_34
                if value_35:
                    try:
                        value_36 = local_t2p_l409_9f61996219_31
                        return value_36
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_37 = local_t2p_l406_d8306e591d_1.get()
                value_38 = value_37 == 4.0
                value_39 = value_38
                if not value_38:
                    value_40 = local_t2p_l406_d8306e591d_1.get()
                    value_41 = value_40 == 7.0
                    value_39 = value_41
                local_t2p_l410_988862de5b_41 = value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l410_988862de5b_41
                value_44 = local_t2p_l409_9f61996219_31
                value_45 = value_44 < 0.0
                value_46 = value_43 == value_45
                if value_46:
                    value_48 = local_t2p_l408_0278637f05_23
                    value_49 = local_t2p_l409_9f61996219_31
                    value_50 = value_48 + value_49
                    value_47 = value_50
                else:
                    value_51 = local_t2p_l408_0278637f05_23
                    value_47 = value_51
                return value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a370525013 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_a370525013(state, local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_a370525013"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a370525013, unit_0d29f8aebc7c, unit_1b146fe98089, unit_53e69988cd49, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a370525013:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_e as unit_0d29f8aebc7c
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_7 as unit_53e69988cd49
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a370525013 = True
    with state._heap.frame(state, (local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l505_c54c4e8bce_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l506_edb8dfdf9f_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_5, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l508_c00033ee7a_9 = value_9
                _roots.scopes[-1].append(local_t2p_l508_c00033ee7a_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l509_30ff9f5cf5_11 = value_11
                _roots.scopes[-1].append(local_t2p_l509_30ff9f5cf5_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l510_f728cb540b_12 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_14 = local_t2p_l510_f728cb540b_12
                            value_15 = local_t2p_l507_974132fc1e_2.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = len(value_16.cells)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            value_19 = float(value_18)
                            value_20 = value_14 < value_19
                            value_21 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            try:
                                value_22 = local_t2p_l510_f728cb540b_12
                                local_t2p_l511_fda375da5f_22 = value_22
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l508_c00033ee7a_9
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l506_edb8dfdf9f_1.get()
                                value_27 = value_26 + ".prototype"
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l507_974132fc1e_2.get()
                                _stmt_stack[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l511_fda375da5f_22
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
                                value_34 = value_30.cells[value_33].get()
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell("get")
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l509_30ff9f5cf5_11
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l511_fda375da5f_22
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                def value_41(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8e9658e7fa(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_42 = capture0.get()
                                        value_43 = _Cell(value_42)
                                        value_44 = capture1.get()
                                        value_45 = _Cell(value_44)
                                        return value_41(value_43, value_45)
                                    return _Function(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8e9658e7fa, invoke, clone, state._function_code(unit_0d29f8aebc7c.fn_t2p_rt_browser_document_owner_ts_t2p_sta_8e9658e7fa), (state, capture0, capture1,))
                                value_46 = _roots.keep(value_41(value_38, value_40))
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_25, value_28, value_35, value_36, value_47)
                                _stmt_stack[-1].append(value_48)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_49 = local_t2p_l510_f728cb540b_12
                                value_50 = value_49 + 1.0
                                local_t2p_l510_f728cb540b_12 = value_50
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l508_c00033ee7a_9
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l509_30ff9f5cf5_11
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1):
                    def invoke(argument2):
                        return unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2fe75a2317(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                        value_58 = _Cell(value_57)
                        value_59 = capture1.get()
                        value_60 = _Cell(value_59)
                        return value_55(value_58, value_60)
                    return _Function(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2fe75a2317, invoke, clone, state._function_code(unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2fe75a2317), (state, capture0, capture1,))
                value_61 = _roots.keep(value_55(value_52, value_54))
                _roots.operands[0].append(value_61)
                return value_61
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_602ab30f8d = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_602ab30f8d(state, local_t2p_l518_0660c091ee_0, local_t2p_l519_8cffd8b1b1_1, local_t2p_l520_24a0ed1c81_2, local_t2p_l521_fb7dbd9e24_3, local_t2p_l522_60f1e343f3_4, local_t2p_l523_dc52ff6926_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_602ab30f8d"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_602ab30f8d, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_602ab30f8d:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_602ab30f8d = True
    with state._heap.frame(state, (local_t2p_l518_0660c091ee_0, local_t2p_l519_8cffd8b1b1_1, local_t2p_l520_24a0ed1c81_2, local_t2p_l521_fb7dbd9e24_3, local_t2p_l522_60f1e343f3_4, local_t2p_l523_dc52ff6926_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l519_8cffd8b1b1_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l523_dc52ff6926_5.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
                value_13 = local_t2p_l523_dc52ff6926_5.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                value_16 = local_t2p_l523_dc52ff6926_5.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[9].get() if value_17._addressed & (1 << 9) else value_17._fields[9])
                value_19 = local_t2p_l523_dc52ff6926_5.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[10].get() if value_20._addressed & (1 << 10) else value_20._fields[10])
                if value_9 is None:
                    raise PortableFault(1, None)
                value_22 = value_9.invoke(True, value_12, value_15, value_18, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l524_fe15ee999e_22 = value_22
                _roots.scopes[-1].append(local_t2p_l524_fe15ee999e_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l520_24a0ed1c81_2.get()
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l518_0660c091ee_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l522_60f1e343f3_4.get()
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l524_fe15ee999e_22
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l521_fb7dbd9e24_3.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l523_dc52ff6926_5.get()
                        _stmt_stack[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = (value_35._fields[9].get() if value_35._addressed & (1 << 9) else value_35._fields[9])
                        value_37 = local_t2p_l523_dc52ff6926_5.get()
                        _stmt_stack[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = (value_38._fields[10].get() if value_38._addressed & (1 << 10) else value_38._fields[10])
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_40 = value_33.invoke(value_36, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l521_fb7dbd9e24_3.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l523_dc52ff6926_5.get()
                        _stmt_stack[-1].append(value_43)
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                        value_46 = local_t2p_l523_dc52ff6926_5.get()
                        _stmt_stack[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_49 = value_42.invoke(value_45, value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l521_fb7dbd9e24_3.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l523_dc52ff6926_5.get()
                        _stmt_stack[-1].append(value_52)
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = (value_53._fields[13].get() if value_53._addressed & (1 << 13) else value_53._fields[13])
                        value_55 = local_t2p_l523_dc52ff6926_5.get()
                        _stmt_stack[-1].append(value_55)
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = (value_56._fields[14].get() if value_56._addressed & (1 << 14) else value_56._fields[14])
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_58 = value_51.invoke(value_54, value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _roots.keep(_Vector([value_30, value_32, value_41, value_50, value_59], 5))
                        local_t2p_l525_a3d70e171d_60 = _roots.bind(_Cell(value_60))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = _roots.keep(local_t2p_l525_a3d70e171d_60)
                    value_63 = value_62
                if value_24 is None:
                    raise PortableFault(1, None)
                value_64 = value_24.invoke(value_63)
                _stmt_stack[-1].append(value_64)
                _roots.operands[0].append(value_64)
                return value_64
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
