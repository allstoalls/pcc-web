# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_xmlPars_a16bdb64e7 = False
def fn_t2p_rt_browser_document_owner_ts_xmlPars_a16bdb64e7(state, local_t2p_l90_7eadb0def4_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_xmlPars_a16bdb64e7"
    global _linked_fn_t2p_rt_browser_document_owner_ts_xmlPars_a16bdb64e7, unit_01f1acaed127, unit_1b146fe98089, unit_2df50d0e8abb, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_document_owner_ts_xmlPars_a16bdb64e7:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_f as unit_01f1acaed127
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_1 as unit_2df50d0e8abb
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_document_owner_ts_xmlPars_a16bdb64e7 = True
    with state._heap.frame(state, (local_t2p_l90_7eadb0def4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l90_7eadb0def4_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("DOMParser")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_3, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l91_73f9084c56_6 = value_6
                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_6)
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
                value_8 = local_t2p_l90_7eadb0def4_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("DOMParser")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l92_887e886a3b_12 = value_12
                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_12)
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
                value_14 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l93_bae8f70828_14 = value_14
                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_14)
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
                value_16 = local_t2p_l91_73f9084c56_6
                value_17 = value_16.tag
                value_18 = value_17 == 7
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = None
                        try:
                            value_21 = local_t2p_l91_73f9084c56_6
                            if value_21.tag != 7:
                                raise PortableFault(1, None)
                            value_22 = value_21._read(0)
                            _stmt_stack[-1].append(value_22)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_20 = value_23
                        except PortableFault as value_24:
                            value_19 = value_24
                            value_20 = None
                        value_25 = _Cell("DOMParser")
                        _stmt_stack[-1].append(value_25)
                        def value_26():
                            def invoke(argument0, argument1):
                                return unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1ab8580ca8(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_26()
                            return _Function(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1ab8580ca8, invoke, clone, state._function_code(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_1ab8580ca8), (state, ))
                        value_27 = _roots.keep(value_26())
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l93_bae8f70828_14
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        def value_31(capture0):
                            def invoke(argument1, argument2):
                                return unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9c67bc5d68(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_32 = capture0.get()
                                value_33 = _Cell(value_32)
                                return value_31(value_33)
                            return _Function(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9c67bc5d68, invoke, clone, state._function_code(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_9c67bc5d68), (state, capture0,))
                        value_34 = _roots.keep(value_31(value_30))
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("DOMParser")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_eb6345e9da(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_25, value_28, value_35, value_40])
                        _stmt_stack[-1].append(value_41)
                        if value_19 is not None:
                            raise value_19
                        value_20._cell(5).value = _storage._store_1ace6f09ebc9cd(value_20._cell(5).value, value_41)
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
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l92_887e886a3b_12
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("DOMParser.prototype")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("parseFromString")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("value")
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l90_7eadb0def4_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l93_bae8f70828_14
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ef7b8ac839(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture1.get()
                        value_55 = _Cell(value_54)
                        return value_51(value_53, value_55)
                    return _Function(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ef7b8ac839, invoke, clone, state._function_code(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_ef7b8ac839), (state, capture0, capture1,))
                value_56 = _roots.keep(value_51(value_48, value_50))
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_43, value_44, value_45, value_46, value_57)
                _stmt_stack[-1].append(value_58)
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_67e8a1381e = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_67e8a1381e(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1) -> float:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_67e8a1381e"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_67e8a1381e, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_67e8a1381e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_67e8a1381e = True
    with state._heap.frame(state, (local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l209_724b6680cc_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l208_22c452a454_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l210_0f00f135c2_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l210_0f00f135c2_7)
                    value_10 = value_9
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_4, value_6, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l211_804722c2e7_12 = value_12
                _roots.scopes[-1].append(local_t2p_l211_804722c2e7_12)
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
                value_14 = local_t2p_l211_804722c2e7_12
                value_15 = value_14.tag
                value_16 = value_15 == 3
                if value_16:
                    try:
                        value_17 = local_t2p_l211_804722c2e7_12
                        if value_17.tag != 3:
                            raise PortableFault(1, None)
                        value_18 = value_17._read(0)
                        value_19 = value_18 * 1000.0
                        local_t2p_l212_c44a312e45_19 = value_19
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_21 = local_t2p_l212_c44a312e45_19
                        value_22 = local_t2p_l212_c44a312e45_19
                        if 1.0 == 0.0:
                            value_23 = float('nan')
                        else:
                            try:
                                value_23 = math.fmod(value_22, 1.0)
                            except ValueError:
                                value_23 = float('nan')
                        value_24 = value_21 - value_23
                        if 1000.0 == 0.0:
                            value_25 = float('nan') if value_24 == 0.0 or math.isnan(value_24) else math.copysign(float('inf'), value_24 * math.copysign(1.0, 1000.0))
                        else:
                            value_25 = value_24 / 1000.0
                        return value_25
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
            _stmt_stack.append([])
            try:
                value_26 = _Cell("t2p: original document clock did not return a number")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_26)
                _stmt_stack[-1].append(value_27)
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
                return 0.0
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cc7bf25e8 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cc7bf25e8(state, local_t2p_l297_2848b409cc_0, local_t2p_l298_485020c907_1, local_t2p_l299_75376850f1_2, local_t2p_l300_5837fcac6d_3, local_t2p_l301_ffbfeb1fe0_4, local_t2p_l302_10e8864d93_5) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cc7bf25e8"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cc7bf25e8, unit_232313f05355, unit_8be3088411c7, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_d79bc5f7d0bd, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cc7bf25e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_2 as unit_8be3088411c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cc7bf25e8 = True
    with state._heap.frame(state, (local_t2p_l297_2848b409cc_0, local_t2p_l298_485020c907_1, local_t2p_l299_75376850f1_2, local_t2p_l300_5837fcac6d_3, local_t2p_l301_ffbfeb1fe0_4, local_t2p_l302_10e8864d93_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l303_3e82642130_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_8 = local_t2p_l303_3e82642130_6
                            value_9 = local_t2p_l299_75376850f1_2.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_8 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_16 = local_t2p_l299_75376850f1_2.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = local_t2p_l303_3e82642130_6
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
                                    value_21 = value_17.cells[value_20].get()
                                    local_t2p_l304_f7bf752b09_21 = _roots.bind(_Cell(value_21))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l305_b60955803d_22 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l306_e215249c92_23 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l307_165bfd6498_24 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_26 = local_t2p_l307_165bfd6498_24
                                                value_27 = local_t2p_l304_f7bf752b09_21.get()
                                                if value_27 is None:
                                                    raise PortableFault(1, None)
                                                value_28 = value_27.get()
                                                value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                                                if value_29 is None:
                                                    raise PortableFault(1, None)
                                                value_30 = value_29.get()
                                                value_31 = len(value_30.cells)
                                                value_32 = int(value_31) & ((1 << 64) - 1)
                                                value_33 = float(value_32)
                                                value_34 = value_26 < value_33
                                                value_35 = value_34
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_35:
                                                break
                                            try:
                                                def value_36():
                                                    nonlocal local_t2p_l303_3e82642130_6, local_t2p_l305_b60955803d_22, local_t2p_l306_e215249c92_23, local_t2p_l307_165bfd6498_24
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_37 = local_t2p_l304_f7bf752b09_21.get()
                                                            if value_37 is None:
                                                                raise PortableFault(1, None)
                                                            value_38 = value_37.get()
                                                            value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                                                            if value_39 is None:
                                                                raise PortableFault(1, None)
                                                            value_40 = value_39.get()
                                                            value_41 = local_t2p_l307_165bfd6498_24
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
                                                            value_44 = value_40.cells[value_43].get()
                                                            local_t2p_l308_3e54626ab3_44 = _roots.bind(_Cell(value_44))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_46 = local_t2p_l302_10e8864d93_5.get()
                                                            if value_46 is None:
                                                                raise PortableFault(1, None)
                                                            value_47 = value_46.get()
                                                            value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                                                            local_t2p_l309_1a90556cb8_48 = value_48
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_50 = local_t2p_l309_1a90556cb8_48
                                                            value_51 = local_t2p_l308_3e54626ab3_44.get()
                                                            if value_51 is None:
                                                                raise PortableFault(1, None)
                                                            value_52 = value_51.get()
                                                            value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                                                            value_54 = value_50 == value_53
                                                            local_t2p_l310_3975a271aa_54 = value_54
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_56 = local_t2p_l310_3975a271aa_54
                                                                    value_57 = not (value_56)
                                                                    value_58 = value_57
                                                                    if value_57:
                                                                        value_59 = local_t2p_l308_3e54626ab3_44.get()
                                                                        if value_59 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_60 = value_59.get()
                                                                        value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                                                                        value_58 = value_61
                                                                    value_62 = value_58
                                                                    if value_58:
                                                                        value_63 = local_t2p_l309_1a90556cb8_48
                                                                        value_64 = value_63 >= 0.0
                                                                        value_62 = value_64
                                                                    value_65 = value_62
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_65:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        try:
                                                                            local_t2p_l311_53ad2dc0e0_65 = 0.0
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_67 = local_t2p_l311_53ad2dc0e0_65
                                                                                    value_68 = local_t2p_l308_3e54626ab3_44.get()
                                                                                    if value_68 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_69 = value_68.get()
                                                                                    value_70 = (value_69._fields[9].get() if value_69._addressed & (1 << 9) else value_69._fields[9])
                                                                                    if value_70 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_71 = value_70.get()
                                                                                    value_72 = len(value_71.cells)
                                                                                    value_73 = int(value_72) & ((1 << 64) - 1)
                                                                                    value_74 = float(value_73)
                                                                                    value_75 = value_67 < value_74
                                                                                    value_76 = value_75
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_76:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_77 = local_t2p_l308_3e54626ab3_44.get()
                                                                                        _stmt_stack[-1].append(value_77)
                                                                                        if value_77 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_78 = value_77.get()
                                                                                        _stmt_stack[-1].append(value_78)
                                                                                        value_79 = (value_78._fields[9].get() if value_78._addressed & (1 << 9) else value_78._fields[9])
                                                                                        _stmt_stack[-1].append(value_79)
                                                                                        if value_79 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_80 = value_79.get()
                                                                                        _stmt_stack[-1].append(value_80)
                                                                                        value_81 = local_t2p_l311_53ad2dc0e0_65
                                                                                        value_82 = value_81
                                                                                        if math.isnan(value_82):
                                                                                            value_82 = 0
                                                                                        elif math.isinf(value_82):
                                                                                            value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                                                                        else:
                                                                                            value_82 = int(value_82)
                                                                                        value_83 = int(value_82) & ((1 << 64) - 1)
                                                                                        if value_83 < 0 or value_83 >= len(value_80.cells):
                                                                                            raise PortableFault(1, None)
                                                                                        value_84 = value_80.cells[value_83].get()
                                                                                        value_85 = local_t2p_l309_1a90556cb8_48
                                                                                        value_86 = value_84 == value_85
                                                                                        if value_86:
                                                                                            def value_87():
                                                                                                nonlocal local_t2p_l303_3e82642130_6, local_t2p_l305_b60955803d_22, local_t2p_l306_e215249c92_23, local_t2p_l307_165bfd6498_24, local_t2p_l309_1a90556cb8_48, local_t2p_l310_3975a271aa_54, local_t2p_l311_53ad2dc0e0_65
                                                                                                try:
                                                                                                    local_t2p_l310_3975a271aa_54 = True
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                            value_87()
                                                                                        else:
                                                                                            pass
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    try:
                                                                                        value_88 = local_t2p_l311_53ad2dc0e0_65
                                                                                        value_89 = value_88 + 1.0
                                                                                        local_t2p_l311_53ad2dc0e0_65 = value_89
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    with _roots.heap.statement_context:
                                                                        value_90 = local_t2p_l297_2848b409cc_0.get()
                                                                        _stmt_stack[-1].append(value_90)
                                                                        if value_90 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_91 = value_90.get()
                                                                        _stmt_stack[-1].append(value_91)
                                                                        value_92 = (value_91._fields[0].get() if value_91._addressed & (1 << 0) else value_91._fields[0])
                                                                        _stmt_stack[-1].append(value_92)
                                                                        value_93 = _Cell(value_92)
                                                                        _stmt_stack[-1].append(value_93)
                                                                        value_94 = local_t2p_l309_1a90556cb8_48
                                                                        value_95 = _Cell(value_94)
                                                                        _stmt_stack[-1].append(value_95)
                                                                        value_96 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_93, value_95)
                                                                        _stmt_stack[-1].append(value_96)
                                                                        if value_96 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_97 = value_96.get()
                                                                        _stmt_stack[-1].append(value_97)
                                                                        value_98 = (value_97._fields[5].get() if value_97._addressed & (1 << 5) else value_97._fields[5])
                                                                        local_t2p_l309_1a90556cb8_48 = value_98
                                                                    with _roots.heap.statement_context:
                                                                        value_99 = local_t2p_l309_1a90556cb8_48
                                                                        value_100 = local_t2p_l308_3e54626ab3_44.get()
                                                                        _stmt_stack[-1].append(value_100)
                                                                        if value_100 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_101 = value_100.get()
                                                                        _stmt_stack[-1].append(value_101)
                                                                        value_102 = (value_101._fields[0].get() if value_101._addressed & (1 << 0) else value_101._fields[0])
                                                                        value_103 = value_99 == value_102
                                                                        if value_103:
                                                                            try:
                                                                                local_t2p_l310_3975a271aa_54 = True
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                        else:
                                                                            pass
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
                                                        with _roots.heap.statement_context:
                                                            value_104 = local_t2p_l310_3975a271aa_54
                                                            value_105 = not (value_104)
                                                            if value_105:
                                                                with _roots.heap.statement_context:
                                                                    raise _Continue()
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_106 = local_t2p_l302_10e8864d93_5.get()
                                                            _stmt_stack[-1].append(value_106)
                                                            if value_106 is None:
                                                                raise PortableFault(1, None)
                                                            value_107 = value_106.get()
                                                            _stmt_stack[-1].append(value_107)
                                                            value_108 = (value_107._fields[1].get() if value_107._addressed & (1 << 1) else value_107._fields[1])
                                                            value_109 = value_108 == "childList"
                                                            if value_109:
                                                                with _roots.heap.statement_context:
                                                                    value_110 = local_t2p_l308_3e54626ab3_44.get()
                                                                    _stmt_stack[-1].append(value_110)
                                                                    if value_110 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_111 = value_110.get()
                                                                    _stmt_stack[-1].append(value_111)
                                                                    value_112 = (value_111._fields[1].get() if value_111._addressed & (1 << 1) else value_111._fields[1])
                                                                    value_113 = value_112
                                                                    if value_112:
                                                                        value_114 = local_t2p_l302_10e8864d93_5.get()
                                                                        _stmt_stack[-1].append(value_114)
                                                                        if value_114 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_115 = value_114.get()
                                                                        _stmt_stack[-1].append(value_115)
                                                                        value_116 = (value_115._fields[5].get() if value_115._addressed & (1 << 5) else value_115._fields[5])
                                                                        _stmt_stack[-1].append(value_116)
                                                                        if value_116 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_117 = value_116.get()
                                                                        _stmt_stack[-1].append(value_117)
                                                                        value_118 = len(value_117.cells)
                                                                        value_119 = int(value_118) & ((1 << 64) - 1)
                                                                        value_120 = float(value_119)
                                                                        value_121 = value_120 > 0.0
                                                                        value_113 = value_121
                                                                    if value_113:
                                                                        with _roots.heap.statement_context:
                                                                            try:
                                                                                local_t2p_l312_ab6f8b126c_121 = 0.0
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                while True:
                                                                                    try:
                                                                                        value_123 = local_t2p_l312_ab6f8b126c_121
                                                                                        value_124 = local_t2p_l302_10e8864d93_5.get()
                                                                                        if value_124 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_125 = value_124.get()
                                                                                        value_126 = (value_125._fields[5].get() if value_125._addressed & (1 << 5) else value_125._fields[5])
                                                                                        if value_126 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_127 = value_126.get()
                                                                                        value_128 = len(value_127.cells)
                                                                                        value_129 = int(value_128) & ((1 << 64) - 1)
                                                                                        value_130 = float(value_129)
                                                                                        value_131 = value_123 < value_130
                                                                                        value_132 = value_131
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    if not value_132:
                                                                                        break
                                                                                    try:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_133 = local_t2p_l308_3e54626ab3_44.get()
                                                                                            _stmt_stack[-1].append(value_133)
                                                                                            if value_133 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_134 = value_133.get()
                                                                                            _stmt_stack[-1].append(value_134)
                                                                                            value_135 = (value_134._fields[9].get() if value_134._addressed & (1 << 9) else value_134._fields[9])
                                                                                            _stmt_stack[-1].append(value_135)
                                                                                            if value_135 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_136 = value_135.get()
                                                                                            _stmt_stack[-1].append(value_136)
                                                                                            value_137 = local_t2p_l302_10e8864d93_5.get()
                                                                                            _stmt_stack[-1].append(value_137)
                                                                                            if value_137 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_138 = value_137.get()
                                                                                            _stmt_stack[-1].append(value_138)
                                                                                            value_139 = (value_138._fields[5].get() if value_138._addressed & (1 << 5) else value_138._fields[5])
                                                                                            _stmt_stack[-1].append(value_139)
                                                                                            if value_139 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_140 = value_139.get()
                                                                                            _stmt_stack[-1].append(value_140)
                                                                                            value_141 = local_t2p_l312_ab6f8b126c_121
                                                                                            value_142 = value_141
                                                                                            if math.isnan(value_142):
                                                                                                value_142 = 0
                                                                                            elif math.isinf(value_142):
                                                                                                value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                                                                                            else:
                                                                                                value_142 = int(value_142)
                                                                                            value_143 = int(value_142) & ((1 << 64) - 1)
                                                                                            if value_143 < 0 or value_143 >= len(value_140.cells):
                                                                                                raise PortableFault(1, None)
                                                                                            value_144 = value_140.cells[value_143].get()
                                                                                            value_145 = value_136.capacity
                                                                                            try:
                                                                                                value_136.cells.append(_Cell(value_144))
                                                                                                value_146 = len(value_136.cells)
                                                                                                value_136.capacity = value_145 if value_146 <= value_145 else max(value_146, max(1, value_145 * 2))
                                                                                                if value_136.capacity != value_145:
                                                                                                    value_136.owner = object()
                                                                                            except (MemoryError, OverflowError):
                                                                                                raise PortableFault(1, None)
                                                                                    except _Continue:
                                                                                        pass
                                                                                    except _Break:
                                                                                        break
                                                                                    try:
                                                                                        try:
                                                                                            value_147 = local_t2p_l312_ab6f8b126c_121
                                                                                            value_148 = value_147 + 1.0
                                                                                            local_t2p_l312_ab6f8b126c_121 = value_148
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                    except _Continue:
                                                                                        continue
                                                                                    except _Break:
                                                                                        break
                                                                        with _roots.heap.statement_context:
                                                                            value_149 = local_t2p_l301_ffbfeb1fe0_4.get()
                                                                            _stmt_stack[-1].append(value_149)
                                                                            value_150 = local_t2p_l304_f7bf752b09_21.get()
                                                                            _stmt_stack[-1].append(value_150)
                                                                            if value_149 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_151 = value_149.invoke(value_150)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_152 = local_t2p_l308_3e54626ab3_44.get()
                                                                    _stmt_stack[-1].append(value_152)
                                                                    if value_152 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_153 = value_152.get()
                                                                    _stmt_stack[-1].append(value_153)
                                                                    value_154 = (value_153._fields[2].get() if value_153._addressed & (1 << 2) else value_153._fields[2])
                                                                    if value_154:
                                                                        try:
                                                                            local_t2p_l305_b60955803d_22 = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_155 = local_t2p_l302_10e8864d93_5.get()
                                                                    _stmt_stack[-1].append(value_155)
                                                                    if value_155 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_156 = value_155.get()
                                                                    _stmt_stack[-1].append(value_156)
                                                                    value_157 = (value_156._fields[1].get() if value_156._addressed & (1 << 1) else value_156._fields[1])
                                                                    value_158 = value_157 == "characterData"
                                                                    value_159 = value_158
                                                                    if value_158:
                                                                        value_160 = local_t2p_l308_3e54626ab3_44.get()
                                                                        _stmt_stack[-1].append(value_160)
                                                                        if value_160 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_161 = value_160.get()
                                                                        _stmt_stack[-1].append(value_161)
                                                                        value_162 = (value_161._fields[4].get() if value_161._addressed & (1 << 4) else value_161._fields[4])
                                                                        value_159 = value_162
                                                                    if value_159:
                                                                        try:
                                                                            local_t2p_l305_b60955803d_22 = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            value_163 = local_t2p_l306_e215249c92_23
                                                                            value_164 = value_163
                                                                            if not value_163:
                                                                                value_165 = local_t2p_l308_3e54626ab3_44.get()
                                                                                if value_165 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_166 = value_165.get()
                                                                                value_167 = (value_166._fields[6].get() if value_166._addressed & (1 << 6) else value_166._fields[6])
                                                                                value_164 = value_167
                                                                            local_t2p_l306_e215249c92_23 = value_164
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_168 = local_t2p_l302_10e8864d93_5.get()
                                                                            _stmt_stack[-1].append(value_168)
                                                                            if value_168 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_169 = value_168.get()
                                                                            _stmt_stack[-1].append(value_169)
                                                                            value_170 = (value_169._fields[1].get() if value_169._addressed & (1 << 1) else value_169._fields[1])
                                                                            value_171 = value_170 == "attributes"
                                                                            value_172 = value_171
                                                                            if value_171:
                                                                                value_173 = local_t2p_l308_3e54626ab3_44.get()
                                                                                _stmt_stack[-1].append(value_173)
                                                                                if value_173 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_174 = value_173.get()
                                                                                _stmt_stack[-1].append(value_174)
                                                                                value_175 = (value_174._fields[3].get() if value_174._addressed & (1 << 3) else value_174._fields[3])
                                                                                value_172 = value_175
                                                                            if value_172:
                                                                                try:
                                                                                    value_176 = local_t2p_l308_3e54626ab3_44.get()
                                                                                    if value_176 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_177 = value_176.get()
                                                                                    value_178 = (value_177._fields[7].get() if value_177._addressed & (1 << 7) else value_177._fields[7])
                                                                                    value_179 = not (value_178)
                                                                                    local_t2p_l313_f74b5ddcdd_179 = value_179
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    try:
                                                                                        local_t2p_l314_1c638b37ab_180 = 0.0
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        while True:
                                                                                            try:
                                                                                                value_182 = local_t2p_l314_1c638b37ab_180
                                                                                                value_183 = local_t2p_l308_3e54626ab3_44.get()
                                                                                                if value_183 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_184 = value_183.get()
                                                                                                value_185 = (value_184._fields[8].get() if value_184._addressed & (1 << 8) else value_184._fields[8])
                                                                                                if value_185 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_186 = value_185.get()
                                                                                                value_187 = len(value_186.cells)
                                                                                                value_188 = int(value_187) & ((1 << 64) - 1)
                                                                                                value_189 = float(value_188)
                                                                                                value_190 = value_182 < value_189
                                                                                                value_191 = value_190
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            if not value_191:
                                                                                                break
                                                                                            try:
                                                                                                def value_192():
                                                                                                    nonlocal local_t2p_l303_3e82642130_6, local_t2p_l305_b60955803d_22, local_t2p_l306_e215249c92_23, local_t2p_l307_165bfd6498_24, local_t2p_l309_1a90556cb8_48, local_t2p_l310_3975a271aa_54, local_t2p_l313_f74b5ddcdd_179, local_t2p_l314_1c638b37ab_180
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_193 = local_t2p_l308_3e54626ab3_44.get()
                                                                                                        _stmt_stack[-1].append(value_193)
                                                                                                        if value_193 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_194 = value_193.get()
                                                                                                        _stmt_stack[-1].append(value_194)
                                                                                                        value_195 = (value_194._fields[8].get() if value_194._addressed & (1 << 8) else value_194._fields[8])
                                                                                                        _stmt_stack[-1].append(value_195)
                                                                                                        if value_195 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_196 = value_195.get()
                                                                                                        _stmt_stack[-1].append(value_196)
                                                                                                        value_197 = local_t2p_l314_1c638b37ab_180
                                                                                                        value_198 = value_197
                                                                                                        if math.isnan(value_198):
                                                                                                            value_198 = 0
                                                                                                        elif math.isinf(value_198):
                                                                                                            value_198 = ((1 << 64) - 1) if value_198 > 0 else 0
                                                                                                        else:
                                                                                                            value_198 = int(value_198)
                                                                                                        value_199 = int(value_198) & ((1 << 64) - 1)
                                                                                                        if value_199 < 0 or value_199 >= len(value_196.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_200 = value_196.cells[value_199].get()
                                                                                                        value_201 = local_t2p_l302_10e8864d93_5.get()
                                                                                                        _stmt_stack[-1].append(value_201)
                                                                                                        if value_201 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_202 = value_201.get()
                                                                                                        _stmt_stack[-1].append(value_202)
                                                                                                        value_203 = (value_202._fields[2].get() if value_202._addressed & (1 << 2) else value_202._fields[2])
                                                                                                        value_204 = value_200 == value_203
                                                                                                        if value_204:
                                                                                                            try:
                                                                                                                local_t2p_l313_f74b5ddcdd_179 = True
                                                                                                            finally:
                                                                                                                if _stmt_heap.tables:
                                                                                                                    _stmt_heap.work += 1
                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                        _stmt_heap.collect()
                                                                                                        else:
                                                                                                            pass
                                                                                                value_192()
                                                                                            except _Continue:
                                                                                                pass
                                                                                            except _Break:
                                                                                                break
                                                                                            try:
                                                                                                def value_205():
                                                                                                    nonlocal local_t2p_l303_3e82642130_6, local_t2p_l305_b60955803d_22, local_t2p_l306_e215249c92_23, local_t2p_l307_165bfd6498_24, local_t2p_l309_1a90556cb8_48, local_t2p_l310_3975a271aa_54, local_t2p_l313_f74b5ddcdd_179, local_t2p_l314_1c638b37ab_180
                                                                                                    try:
                                                                                                        value_206 = local_t2p_l314_1c638b37ab_180
                                                                                                        value_207 = value_206 + 1.0
                                                                                                        local_t2p_l314_1c638b37ab_180 = value_207
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                value_205()
                                                                                            except _Continue:
                                                                                                continue
                                                                                            except _Break:
                                                                                                break
                                                                                with _roots.heap.statement_context:
                                                                                    value_208 = local_t2p_l313_f74b5ddcdd_179
                                                                                    if value_208:
                                                                                        try:
                                                                                            local_t2p_l305_b60955803d_22 = True
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        try:
                                                                                            value_209 = local_t2p_l306_e215249c92_23
                                                                                            value_210 = value_209
                                                                                            if not value_209:
                                                                                                value_211 = local_t2p_l308_3e54626ab3_44.get()
                                                                                                if value_211 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_212 = value_211.get()
                                                                                                value_213 = (value_212._fields[5].get() if value_212._addressed & (1 << 5) else value_212._fields[5])
                                                                                                value_210 = value_213
                                                                                            local_t2p_l306_e215249c92_23 = value_210
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                    else:
                                                                                        pass
                                                                            else:
                                                                                pass
                                                value_36()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_214():
                                                    nonlocal local_t2p_l303_3e82642130_6, local_t2p_l305_b60955803d_22, local_t2p_l306_e215249c92_23, local_t2p_l307_165bfd6498_24
                                                    try:
                                                        value_215 = local_t2p_l307_165bfd6498_24
                                                        value_216 = value_215 + 1.0
                                                        local_t2p_l307_165bfd6498_24 = value_216
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_214()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_217 = local_t2p_l305_b60955803d_22
                                    value_218 = not (value_217)
                                    if value_218:
                                        def value_219():
                                            nonlocal local_t2p_l303_3e82642130_6, local_t2p_l305_b60955803d_22, local_t2p_l306_e215249c92_23
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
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
                                        value_219()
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
                                _stmt_stack.append([])
                                try:
                                    value_220 = local_t2p_l298_485020c907_1.get()
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = _Cell(value_222)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_221, value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell(value_224)
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_225)
                                    _stmt_stack[-1].append(value_226)
                                    local_t2p_l315_124c45f2b1_226 = _roots.bind(_Cell(value_226))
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
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_228():
                                                nonlocal local_t2p_l303_3e82642130_6, local_t2p_l305_b60955803d_22, local_t2p_l306_e215249c92_23
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_229 = local_t2p_l302_10e8864d93_5.get()
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = local_t2p_l297_2848b409cc_0.get()
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = _Cell(value_230)
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = local_t2p_l302_10e8864d93_5.get()
                                                        _stmt_stack[-1].append(value_232)
                                                        if value_232 is None:
                                                            raise PortableFault(1, None)
                                                        value_233 = value_232.get()
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = (value_233._fields[4].get() if value_233._addressed & (1 << 4) else value_233._fields[4])
                                                        _stmt_stack[-1].append(value_234)
                                                        value_235 = _Cell(value_234)
                                                        _stmt_stack[-1].append(value_235)
                                                        value_236 = unit_8be3088411c7.fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42(state, value_231, value_235)
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = local_t2p_l297_2848b409cc_0.get()
                                                        _stmt_stack[-1].append(value_237)
                                                        value_238 = _Cell(value_237)
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = local_t2p_l302_10e8864d93_5.get()
                                                        _stmt_stack[-1].append(value_239)
                                                        if value_239 is None:
                                                            raise PortableFault(1, None)
                                                        value_240 = value_239.get()
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = (value_240._fields[5].get() if value_240._addressed & (1 << 5) else value_240._fields[5])
                                                        _stmt_stack[-1].append(value_241)
                                                        value_242 = _Cell(value_241)
                                                        _stmt_stack[-1].append(value_242)
                                                        value_243 = unit_8be3088411c7.fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42(state, value_238, value_242)
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = local_t2p_l306_e215249c92_23
                                                        if value_244:
                                                            value_246 = local_t2p_l302_10e8864d93_5.get()
                                                            _stmt_stack[-1].append(value_246)
                                                            if value_246 is None:
                                                                raise PortableFault(1, None)
                                                            value_247 = value_246.get()
                                                            _stmt_stack[-1].append(value_247)
                                                            value_248 = (value_247._fields[3].get() if value_247._addressed & (1 << 3) else value_247._fields[3])
                                                            _stmt_stack[-1].append(value_248)
                                                            value_245 = value_248
                                                        else:
                                                            value_249 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                                                            _stmt_stack[-1].append(value_249)
                                                            value_245 = value_249
                                                        value_250 = _roots.keep(unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_RecordD_61cd5b7bed(value_229, value_236, value_243, value_245))
                                                        local_t2p_l316_152145f1e3_250 = _roots.bind(_Cell(value_250))
                                                    value_252 = _roots.keep(local_t2p_l316_152145f1e3_250)
                                                    value_253 = value_252
                                                return value_253
                                            value_254 = _roots.keep(value_228())
                                            value_255 = _Cell(value_254)
                                            _stmt_stack[-1].append(value_255)
                                            value_256 = _roots.keep(_Vector([value_255], 1))
                                            local_t2p_l317_421895d534_256 = _roots.bind(_Cell(value_256))
                                        value_258 = _roots.keep(local_t2p_l317_421895d534_256)
                                        value_259 = value_258
                                    local_t2p_l318_9016ab678c_259 = _roots.bind(_Cell(value_259))
                                with _roots.heap.statement_context:
                                    value_261 = local_t2p_l315_124c45f2b1_226.get()
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = value_261.tag
                                    value_263 = value_262 == 7
                                    if value_263:
                                        def value_264():
                                            nonlocal local_t2p_l303_3e82642130_6, local_t2p_l305_b60955803d_22, local_t2p_l306_e215249c92_23
                                            try:
                                                value_265 = None
                                                try:
                                                    value_267 = local_t2p_l315_124c45f2b1_226.get()
                                                    if value_267.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_268 = value_267._read(0)
                                                    if value_268 is None:
                                                        raise PortableFault(1, None)
                                                    value_269 = value_268.get()
                                                    value_266 = value_269
                                                except PortableFault as value_270:
                                                    value_265 = value_270
                                                    value_266 = None
                                                if value_265 is not None:
                                                    raise value_265
                                                value_266._cell(9).value = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                value_271 = local_t2p_l300_5837fcac6d_3.get()
                                                _stmt_stack[-1].append(value_271)
                                                value_272 = local_t2p_l315_124c45f2b1_226.get()
                                                _stmt_stack[-1].append(value_272)
                                                if value_272.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_273 = value_272._read(0)
                                                _stmt_stack[-1].append(value_273)
                                                value_274 = local_t2p_l318_9016ab678c_259.get()
                                                _stmt_stack[-1].append(value_274)
                                                if not isinstance(value_271, _WeakMap):
                                                    raise PortableFault(1, "t2p: invalid weak-table handle")
                                                value_271.check(state._heap, value_273, 1, "t2p: invalid weak-table handle")
                                                value_271.set_entry(value_273, value_274)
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
                                        value_264()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_275 = local_t2p_l304_f7bf752b09_21.get()
                                    _stmt_stack[-1].append(value_275)
                                    if value_275 is None:
                                        raise PortableFault(1, None)
                                    value_276 = value_275.get()
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = (value_276._fields[3].get() if value_276._addressed & (1 << 3) else value_276._fields[3])
                                    _stmt_stack[-1].append(value_277)
                                    if value_277 is None:
                                        raise PortableFault(1, None)
                                    value_278 = value_277.get()
                                    _stmt_stack[-1].append(value_278)
                                    value_279 = local_t2p_l315_124c45f2b1_226.get()
                                    _stmt_stack[-1].append(value_279)
                                    value_280 = value_278.capacity
                                    try:
                                        value_278.cells.append(_Cell(value_279))
                                        value_281 = len(value_278.cells)
                                        value_278.capacity = value_280 if value_281 <= value_280 else max(value_281, max(1, value_280 * 2))
                                        if value_278.capacity != value_280:
                                            value_278.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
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
                                    value_282 = local_t2p_l301_ffbfeb1fe0_4.get()
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = local_t2p_l304_f7bf752b09_21.get()
                                    _stmt_stack[-1].append(value_283)
                                    if value_282 is None:
                                        raise PortableFault(1, None)
                                    value_284 = value_282.invoke(value_283)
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
                                value_285 = local_t2p_l303_3e82642130_6
                                value_286 = value_285 + 1.0
                                local_t2p_l303_3e82642130_6 = value_286
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cdba6fae5 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cdba6fae5(state, local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, local_t2p_l400_502dc902b0_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cdba6fae5"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cdba6fae5, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cdba6fae5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4cdba6fae5 = True
    with state._heap.frame(state, (local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, local_t2p_l400_502dc902b0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l401_708029a851_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l401_708029a851_4)
                    value_7 = value_6
                local_t2p_l402_f15f260e94_7 = value_7
                _roots.scopes[-1].append(local_t2p_l402_f15f260e94_7)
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
                value_9 = local_t2p_l399_3667e9a70a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = value_9.tag
                value_11 = value_10 == 7
                if value_11:
                    value_13 = local_t2p_l398_6356d2a8f4_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l399_3667e9a70a_1.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14.tag != 7:
                        raise PortableFault(1, None)
                    value_15 = value_14._read(0)
                    _stmt_stack[-1].append(value_15)
                    value_16 = local_t2p_l402_f15f260e94_7
                    if not isinstance(value_13, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_13.check(state._heap, value_15, 1, "t2p: invalid weak-table handle")
                    value_17 = _roots.keep(value_13.entries.get(id(value_15)))
                    if value_17 is None:
                        value_18 = value_16
                    else:
                        value_18 = value_17[1]
                    value_19 = _roots.keep(value_18)
                    value_12 = value_19
                else:
                    value_20 = local_t2p_l402_f15f260e94_7
                    value_12 = value_20
                local_t2p_l403_6b35d8057f_20 = value_12
                _roots.scopes[-1].append(local_t2p_l403_6b35d8057f_20)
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
                value_22 = local_t2p_l403_6b35d8057f_20
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = len(value_23.cells)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                value_27 = value_26 == 0.0
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l400_502dc902b0_2.get()
                    value_30 = value_29
                    if value_29:
                        value_31 = local_t2p_l403_6b35d8057f_20
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _stmt_stack[-1].append(value_32)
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
                        value_35 = value_32.cells[value_34].get()
                        _stmt_stack[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                        value_38 = not (value_37)
                        value_30 = value_38
                    value_28 = value_30
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_39 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_39)
                        _stmt_stack[-1].append(value_40)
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
                        with _roots.heap.scope_context:
                            try:
                                value_41 = _Vector([], 0)
                                local_t2p_l404_5f22ac6c13_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l404_5f22ac6c13_41)
                            value_44 = value_43
                        _roots.operands[0].append(value_44)
                        return value_44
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
            try:
                value_45 = local_t2p_l403_6b35d8057f_20
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                value_47 = 0.0
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 64) - 1)
                if value_48 < 0 or value_48 >= len(value_46.cells):
                    raise PortableFault(1, None)
                value_49 = value_46.cells[value_48].get()
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                _roots.operands[0].append(value_51)
                return value_51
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
