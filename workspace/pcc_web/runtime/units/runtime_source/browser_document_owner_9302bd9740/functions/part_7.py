# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_621c48ae6e(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_621c48ae6e"
    with state._heap.frame(state, (local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l213_82c75efeee_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.invoke()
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
                value_7 = local_t2p_l213_82c75efeee_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l214_0cab2ba1c0_1.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_11 = value_9.invoke(value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_404388031b = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_404388031b(state, local_t2p_l269_2fffba3d24_0, local_t2p_l270_e75ef8568a_1, local_t2p_l271_bf8de92c10_2, local_t2p_l272_de3e04135b_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_404388031b"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_404388031b, unit_2df50d0e8abb, unit_557cc4ea44b0, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_404388031b:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_1 as unit_2df50d0e8abb
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_404388031b = True
    with state._heap.frame(state, (local_t2p_l269_2fffba3d24_0, local_t2p_l270_e75ef8568a_1, local_t2p_l271_bf8de92c10_2, local_t2p_l272_de3e04135b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l270_e75ef8568a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l271_bf8de92c10_2.get()
                _stmt_stack[-1].append(value_6)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l273_599ca134c8_7 = value_7
                _roots.scopes[-1].append(local_t2p_l273_599ca134c8_7)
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
                value_9 = local_t2p_l269_2fffba3d24_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l272_de3e04135b_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("Node")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_10, value_15, value_16)
                local_t2p_l274_814c01004e_17 = value_17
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
                value_19 = local_t2p_l274_814c01004e_17
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l272_de3e04135b_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_mutatio_b838bb3894(state, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l275_13f950b6f8_26 = value_26
                _roots.scopes[-1].append(local_t2p_l275_13f950b6f8_26)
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
                    local_t2p_l276_55f02fefb6_27 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_29 = local_t2p_l276_55f02fefb6_27
                            value_30 = local_t2p_l273_599ca134c8_7
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_29 < value_36
                            value_38 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_38:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l273_599ca134c8_7
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l276_55f02fefb6_27
                                value_44 = value_43
                                if math.isnan(value_44):
                                    value_44 = 0
                                elif math.isinf(value_44):
                                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                else:
                                    value_44 = int(value_44)
                                value_45 = int(value_44) & ((1 << 64) - 1)
                                if value_45 < 0 or value_45 >= len(value_42.cells):
                                    raise PortableFault(1, None)
                                value_46 = value_42.cells[value_45].get()
                                _stmt_stack[-1].append(value_46)
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                                value_49 = local_t2p_l274_814c01004e_17
                                value_50 = value_48 == value_49
                                if value_50:
                                    try:
                                        value_51 = None
                                        try:
                                            value_53 = local_t2p_l273_599ca134c8_7
                                            if value_53 is None:
                                                raise PortableFault(1, None)
                                            value_54 = value_53.get()
                                            value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                                            if value_55 is None:
                                                raise PortableFault(1, None)
                                            value_56 = value_55.get()
                                            value_52 = value_56
                                        except PortableFault as value_57:
                                            value_51 = value_57
                                            value_52 = None
                                        value_58 = local_t2p_l276_55f02fefb6_27
                                        value_59 = value_58
                                        if math.isnan(value_59):
                                            value_59 = 0
                                        elif math.isinf(value_59):
                                            value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                        else:
                                            value_59 = int(value_59)
                                        value_60 = int(value_59) & ((1 << 64) - 1)
                                        value_61 = local_t2p_l275_13f950b6f8_26
                                        if value_51 is not None:
                                            raise value_51
                                        if value_60 < 0 or value_60 >= len(value_52.cells):
                                            raise PortableFault(1, None)
                                        value_52.cells[value_60].value = value_61
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                        _stmt_stack[-1].append(value_62)
                                        _roots.operands[0].append(value_62)
                                        return value_62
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_63 = local_t2p_l276_55f02fefb6_27
                                value_64 = value_63 + 1.0
                                local_t2p_l276_55f02fefb6_27 = value_64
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
                value_65 = local_t2p_l273_599ca134c8_7
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
                _stmt_stack[-1].append(value_67)
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l275_13f950b6f8_26
                value_70 = value_68.capacity
                try:
                    value_68.cells.append(_Cell(value_69))
                    value_71 = len(value_68.cells)
                    value_68.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                    if value_68.capacity != value_70:
                        value_68.owner = object()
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
                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_72)
                _roots.operands[0].append(value_72)
                return value_72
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5f259e6310 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_5f259e6310(state, local_t2p_l287_01dde00aec_0, local_t2p_l288_8122bdc4d3_1, local_t2p_l289_4cb4af9464_2, local_t2p_l290_3751000242_3, local_t2p_l291_5809a249c8_4):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_5f259e6310"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5f259e6310, unit_232313f05355, unit_51fda80c043a, unit_557cc4ea44b0, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5f259e6310:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_5f259e6310 = True
    with state._heap.frame(state, (local_t2p_l287_01dde00aec_0, local_t2p_l288_8122bdc4d3_1, local_t2p_l289_4cb4af9464_2, local_t2p_l290_3751000242_3, local_t2p_l291_5809a249c8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l292_88a9b18506_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l292_88a9b18506_6)
                    value_9 = value_8
                local_t2p_l293_f687b2b006_9 = value_9
                _roots.scopes[-1].append(local_t2p_l293_f687b2b006_9)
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
                value_11 = local_t2p_l290_3751000242_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 == 7
                if value_13:
                    value_15 = local_t2p_l288_8122bdc4d3_1.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = local_t2p_l290_3751000242_3.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16.tag != 7:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l293_f687b2b006_9
                    if not isinstance(value_15, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_15.check(state._heap, value_17, 1, "t2p: invalid weak-table handle")
                    value_19 = _roots.keep(value_15.entries.get(id(value_17)))
                    if value_19 is None:
                        value_20 = value_18
                    else:
                        value_20 = value_19[1]
                    value_21 = _roots.keep(value_20)
                    value_14 = value_21
                else:
                    value_22 = local_t2p_l293_f687b2b006_9
                    value_14 = value_22
                local_t2p_l294_45012bf809_22 = value_14
                _roots.scopes[-1].append(local_t2p_l294_45012bf809_22)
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
                value_24 = local_t2p_l294_45012bf809_22
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = len(value_25.cells)
                value_27 = int(value_26) & ((1 << 64) - 1)
                value_28 = float(value_27)
                value_29 = value_28 == 0.0
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        _roots.operands[0].append(value_31)
                        return value_31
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
                value_32 = local_t2p_l294_45012bf809_22
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = 0.0
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_36 = value_33.cells[value_35].get()
                local_t2p_l295_2000fa4f39_36 = value_36
                _roots.scopes[-1].append(local_t2p_l295_2000fa4f39_36)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_38 = local_t2p_l295_2000fa4f39_36
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                local_t2p_l296_e9b6d1fa5b_40 = value_40
                _roots.scopes[-1].append(local_t2p_l296_e9b6d1fa5b_40)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l289_4cb4af9464_2.get()
                value_43 = value_42 == "type"
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l296_e9b6d1fa5b_40
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_47)
                        _stmt_stack[-1].append(value_48)
                        _roots.operands[0].append(value_48)
                        return value_48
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
                value_49 = local_t2p_l289_4cb4af9464_2.get()
                value_50 = value_49 == "target"
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l287_01dde00aec_0.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l296_e9b6d1fa5b_40
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_52, value_56)
                        _stmt_stack[-1].append(value_57)
                        _roots.operands[0].append(value_57)
                        return value_57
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
                value_58 = local_t2p_l289_4cb4af9464_2.get()
                value_59 = value_58 == "addedNodes"
                if value_59:
                    try:
                        value_60 = local_t2p_l295_2000fa4f39_36
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                        _roots.operands[0].append(value_62)
                        return value_62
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
                value_63 = local_t2p_l289_4cb4af9464_2.get()
                value_64 = value_63 == "removedNodes"
                if value_64:
                    try:
                        value_65 = local_t2p_l295_2000fa4f39_36
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65.get()
                        value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
                        _roots.operands[0].append(value_67)
                        return value_67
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
                value_68 = local_t2p_l289_4cb4af9464_2.get()
                value_69 = value_68 == "previousSibling"
                if value_69:
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l287_01dde00aec_0.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l296_e9b6d1fa5b_40
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = (value_73._fields[6].get() if value_73._addressed & (1 << 6) else value_73._fields[6])
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_71, value_75)
                        _stmt_stack[-1].append(value_76)
                        _roots.operands[0].append(value_76)
                        return value_76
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
                value_77 = local_t2p_l289_4cb4af9464_2.get()
                value_78 = value_77 == "nextSibling"
                if value_78:
                    _stmt_stack.append([])
                    try:
                        value_79 = local_t2p_l287_01dde00aec_0.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l296_e9b6d1fa5b_40
                        if value_81 is None:
                            raise PortableFault(1, None)
                        value_82 = value_81.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = (value_82._fields[7].get() if value_82._addressed & (1 << 7) else value_82._fields[7])
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_80, value_84)
                        _stmt_stack[-1].append(value_85)
                        _roots.operands[0].append(value_85)
                        return value_85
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
                value_86 = local_t2p_l289_4cb4af9464_2.get()
                value_87 = value_86 == "attributeName"
                value_88 = value_87
                if value_87:
                    value_89 = local_t2p_l296_e9b6d1fa5b_40
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89.get()
                    _stmt_stack[-1].append(value_90)
                    value_91 = (value_90._fields[1].get() if value_90._addressed & (1 << 1) else value_90._fields[1])
                    value_92 = value_91 == "attributes"
                    value_88 = value_92
                if value_88:
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l296_e9b6d1fa5b_40
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = (value_94._fields[2].get() if value_94._addressed & (1 << 2) else value_94._fields[2])
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_96)
                        _stmt_stack[-1].append(value_97)
                        _roots.operands[0].append(value_97)
                        return value_97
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
                value_98 = local_t2p_l289_4cb4af9464_2.get()
                value_99 = value_98 == "oldValue"
                if value_99:
                    try:
                        value_100 = local_t2p_l295_2000fa4f39_36
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100.get()
                        value_102 = (value_101._fields[3].get() if value_101._addressed & (1 << 3) else value_101._fields[3])
                        _roots.operands[0].append(value_102)
                        return value_102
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
                value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                _stmt_stack[-1].append(value_103)
                _roots.operands[0].append(value_103)
                return value_103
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2fe75a2317 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_2fe75a2317(state, local_t2p_l501_1fb8749e80_0, local_t2p_l502_99e128b1e4_1, local_t2p_l503_ed16e6bea3_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_2fe75a2317"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2fe75a2317, unit_232313f05355, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2fe75a2317:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2fe75a2317 = True
    with state._heap.frame(state, (local_t2p_l501_1fb8749e80_0, local_t2p_l502_99e128b1e4_1, local_t2p_l503_ed16e6bea3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l501_1fb8749e80_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l504_6040cb87d3_8 = value_8
                _roots.scopes[-1].append(local_t2p_l504_6040cb87d3_8)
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
                value_10 = None
                try:
                    value_12 = local_t2p_l504_6040cb87d3_8
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                if value_10 is not None:
                    raise value_10
                value_11._cell(9).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l502_99e128b1e4_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l504_6040cb87d3_8
                value_17 = local_t2p_l503_ed16e6bea3_2.get()
                _stmt_stack[-1].append(value_17)
                if not isinstance(value_15, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_15.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
                value_15.set_entry(value_16, value_17)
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
                value_18 = local_t2p_l504_6040cb87d3_8
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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
