# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718 = False
def fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718(state, local_t2p_l7642_66a3019bdf_0, local_t2p_l7643_64d97006eb_1, local_t2p_l7644_38db42d70d_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718, unit_4f1e510ba41f, unit_557cc4ea44b0, unit_8be3088411c7, unit_a3d24487e414
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718:
        from pcc_web.runtime.units.runtime_source import browser_html_attributes_9a43781266 as unit_4f1e510ba41f
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_2 as unit_8be3088411c7
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266 import types as unit_a3d24487e414
        _linked_fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718 = True
    with state._heap.frame(state, (local_t2p_l7642_66a3019bdf_0, local_t2p_l7643_64d97006eb_1, local_t2p_l7644_38db42d70d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7642_66a3019bdf_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7643_64d97006eb_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7642_66a3019bdf_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("NodeList")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7644_38db42d70d_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8be3088411c7.fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125(state, value_5, value_7, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l7645_2a440978a9_16 = value_16
                _roots.scopes[-1].append(local_t2p_l7645_2a440978a9_16)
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_18 = local_t2p_l7642_66a3019bdf_0.get()
                                value_19 = local_t2p_l7643_64d97006eb_1.get()
                                value_20 = local_t2p_l7644_38db42d70d_2.get()
                                value_21 = unit_a3d24487e414.Type_t2p_rt_browser_html_attributes_ts_NodeSe_b67bf5517e(value_18, value_19, value_20)
                                local_t2p_l7646_56ef597d7d_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l7646_56ef597d7d_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _roots.keep(_Vector([value_25], 1))
                        local_t2p_l7647_0fa9b49518_26 = _roots.bind(_Cell(value_26))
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
                    value_28 = _roots.keep(local_t2p_l7647_0fa9b49518_26)
                    value_29 = value_28
                local_t2p_l7648_103397d968_29 = value_29
                _roots.scopes[-1].append(local_t2p_l7648_103397d968_29)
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
                value_31 = local_t2p_l7645_2a440978a9_16
                value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                value_33 = value_32 == 7
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = state.global_t2p_rt_browser_html_attributes_ts_sequen_36e96cf5c3.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l7645_2a440978a9_16
                        if value_35.tag != 7:
                            raise PortableFault(1, None)
                        value_36 = value_35._read(0)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l7648_103397d968_29
                        if not isinstance(value_34, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_34.check(state._heap, value_36, 1, "t2p: invalid weak-table handle")
                        value_34.set_entry(value_36, value_37)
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
                value_38 = local_t2p_l7645_2a440978a9_16
                value_39 = _storage._copy_722c8d56560652(value_38, False)
                _roots.operands[0].append(value_39)
                return value_39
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

_linked_fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c = False
def fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c(state, local_t2p_l7651_33625f5a10_0):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c, unit_4f1e510ba41f, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c:
        from pcc_web.runtime.units.runtime_source import browser_html_attributes_9a43781266 as unit_4f1e510ba41f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c = True
    with state._heap.frame(state, (local_t2p_l7651_33625f5a10_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l7652_2a7c323ae3_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l7652_2a7c323ae3_2)
                    value_5 = value_4
                local_t2p_l7653_82bdffef92_5 = value_5
                _roots.scopes[-1].append(local_t2p_l7653_82bdffef92_5)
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
                value_7 = local_t2p_l7651_33625f5a10_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 7
                if value_9:
                    value_11 = state.global_t2p_rt_browser_html_attributes_ts_sequen_36e96cf5c3.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = local_t2p_l7651_33625f5a10_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12.tag != 7:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l7653_82bdffef92_5
                    if not isinstance(value_11, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_11.check(state._heap, value_13, 1, "t2p: invalid weak-table handle")
                    value_15 = _roots.keep(value_11.entries.get(id(value_13)))
                    if value_15 is None:
                        value_16 = value_14
                    else:
                        value_16 = value_15[1]
                    value_17 = _roots.keep(value_16)
                    value_10 = value_17
                else:
                    value_18 = local_t2p_l7653_82bdffef92_5
                    value_10 = value_18
                local_t2p_l7654_259862d160_18 = value_10
                _roots.scopes[-1].append(local_t2p_l7654_259862d160_18)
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
                value_20 = local_t2p_l7654_259862d160_18
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_24 == 0.0
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_26)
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
                value_28 = local_t2p_l7654_259862d160_18
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = 0.0
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                if value_31 < 0 or value_31 >= len(value_29.cells):
                    raise PortableFault(1, None)
                value_32 = value_29.cells[value_31].get()
                _roots.operands[0].append(value_32)
                return value_32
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

_linked_fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58 = False
def fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58(state, local_t2p_l7717_594a4036fe_0, local_t2p_l7718_611dcb08bb_1) -> float:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58, unit_7dbcdaa0f0fa, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58 = True
    with state._heap.frame(state, (local_t2p_l7717_594a4036fe_0, local_t2p_l7718_611dcb08bb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7718_611dcb08bb_1.get()
                value_4 = value_3 == ""
                if value_4:
                    try:
                        value_5 = -(1.0)
                        return value_5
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
                value_6 = local_t2p_l7717_594a4036fe_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l7719_928a018c8f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l7719_928a018c8f_8)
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
                value_10 = local_t2p_l7717_594a4036fe_0.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                local_t2p_l7720_870006be69_14 = _roots.bind(_Cell(value_14))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7721_6124e42494_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l7721_6124e42494_15
                            value_18 = local_t2p_l7719_928a018c8f_8
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_25 = local_t2p_l7719_928a018c8f_8
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l7721_6124e42494_15
                                    value_28 = value_27
                                    if math.isnan(value_28):
                                        value_28 = 0
                                    elif math.isinf(value_28):
                                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                    else:
                                        value_28 = int(value_28)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    if value_29 < 0 or value_29 >= len(value_26.cells):
                                        raise PortableFault(1, None)
                                    value_30 = value_26.cells[value_29].get()
                                    local_t2p_l7722_25b33ece3a_30 = value_30
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l7720_870006be69_14.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l7722_25b33ece3a_30
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("id")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_33, value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l7723_633e80ddc7_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l7723_633e80ddc7_37)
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
                                    value_39 = local_t2p_l7723_633e80ddc7_37
                                    value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                                    value_41 = value_40 == 4
                                    value_42 = value_41
                                    if value_41:
                                        value_43 = local_t2p_l7723_633e80ddc7_37
                                        if value_43.tag != 4:
                                            raise PortableFault(1, None)
                                        value_44 = value_43._read(0)
                                        value_45 = local_t2p_l7718_611dcb08bb_1.get()
                                        value_46 = value_44 == value_45
                                        value_42 = value_46
                                    if value_42:
                                        def value_47():
                                            nonlocal local_t2p_l7721_6124e42494_15, local_t2p_l7722_25b33ece3a_30
                                            _stmt_stack.append([])
                                            try:
                                                value_48 = local_t2p_l7722_25b33ece3a_30
                                                return (value_48,)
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
                                        _forwarded = value_47()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                    value_49 = local_t2p_l7720_870006be69_14.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l7722_25b33ece3a_30
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_50, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
                                    value_56 = value_55 == "http://www.w3.org/1999/xhtml"
                                    if value_56:
                                        def value_57():
                                            nonlocal local_t2p_l7721_6124e42494_15, local_t2p_l7722_25b33ece3a_30
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_58 = local_t2p_l7720_870006be69_14.get()
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = _Cell(value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = local_t2p_l7722_25b33ece3a_30
                                                    value_61 = _Cell(value_60)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = _Cell("name")
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_59, value_61, value_62)
                                                    _stmt_stack[-1].append(value_63)
                                                    local_t2p_l7724_857f34d5d9_63 = value_63
                                                    _roots.scopes[-1].append(local_t2p_l7724_857f34d5d9_63)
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
                                                    value_65 = local_t2p_l7724_857f34d5d9_63
                                                    value_66 = _storage._read_tag_722c8d56560652(value_65, _roots.operands[-1])
                                                    value_67 = value_66 == 4
                                                    value_68 = value_67
                                                    if value_67:
                                                        value_69 = local_t2p_l7724_857f34d5d9_63
                                                        if value_69.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_70 = value_69._read(0)
                                                        value_71 = local_t2p_l7718_611dcb08bb_1.get()
                                                        value_72 = value_70 == value_71
                                                        value_68 = value_72
                                                    if value_68:
                                                        with _roots.heap.statement_context:
                                                            value_73 = local_t2p_l7722_25b33ece3a_30
                                                            return (value_73,)
                                                    else:
                                                        pass
                                        _forwarded = value_57()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_74 = local_t2p_l7721_6124e42494_15
                                value_75 = value_74 + 1.0
                                local_t2p_l7721_6124e42494_15 = value_75
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_76 = -(1.0)
                return value_76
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e(state, local_t2p_l7754_f5ad90f00e_0, local_t2p_l7755_fa31fb8e16_1, local_t2p_l7756_1cf8bab536_2) -> bool:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e, unit_bc6bfd611a40, unit_c234f01b7e3f
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_91a5470f1e = True
    with state._heap.frame(state, (local_t2p_l7754_f5ad90f00e_0, local_t2p_l7755_fa31fb8e16_1, local_t2p_l7756_1cf8bab536_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7756_1cf8bab536_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 4
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l7756_1cf8bab536_2.get()
                        _stmt_stack[-1].append(value_7)
                        if value_7.tag != 4:
                            raise PortableFault(1, None)
                        value_8 = value_7._read(0)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_dataNa_4d5b21dbe2(state, value_9)
                        local_t2p_l7757_0ef5cb8253_10 = value_10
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
                        value_12 = local_t2p_l7757_0ef5cb8253_10
                        value_13 = value_12 != ""
                        if value_13:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l7754_f5ad90f00e_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l7755_fa31fb8e16_1.get()
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l7757_0ef5cb8253_10
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, value_17, value_19, value_21)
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
                return True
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb(state, local_t2p_l7835_bf0c741edb_0, local_t2p_l7836_437788b48a_1):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb, unit_97cda5313dde, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_d as unit_97cda5313dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb = True
    with state._heap.frame(state, (local_t2p_l7835_bf0c741edb_0, local_t2p_l7836_437788b48a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7835_bf0c741edb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_browser_html_attributes_ts_listOw_40d730976c(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_listIt_a7da3a095e(state, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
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
