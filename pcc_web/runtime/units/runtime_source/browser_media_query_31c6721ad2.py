# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_media_query_ts_JsBrowserM_c7938c7313(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566366436353634363936313566373137353635373237393566373437335f7334613733343237323666373737333635373234643635363436393631353137353635373237393566333433383331"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_media_721c9525ad(self):
        return self._cell(0)

    @property
    def _slot_light_99a7026172(self):
        return self._cell(1)

    @property
    def _slot_dark_e6bb5689be(self):
        return self._cell(2)

class Type_t2p_rt_browser_media_query_ts_Tokens_134_f6f6c729d1(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566366436353634363936313566373137353635373237393566373437335f7335343666366236353665373335663331333333343338"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_values_89445ea08b(self):
        return self._cell(0)

    @property
    def _slot_at_b1d6b91b67(self):
        return self._cell(1)

    @property
    def _slot_valid_ec654fac95(self):
        return self._cell(2)

_linked_fn_t2p_rt_browser_media_query_ts_jsBrowserD_cfe65ef68d = False
def fn_t2p_rt_browser_media_query_ts_jsBrowserD_cfe65ef68d(state, local_t2p_l6699_2ade193668_0, local_t2p_l6700_e1f23c1dec_1) -> float:
    "Generated function: fn_t2p_rt_browser_media_query_ts_jsBrowserD_cfe65ef68d"
    global _linked_fn_t2p_rt_browser_media_query_ts_jsBrowserD_cfe65ef68d, unit_3e8550d7330a
    if not _linked_fn_t2p_rt_browser_media_query_ts_jsBrowserD_cfe65ef68d:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        _linked_fn_t2p_rt_browser_media_query_ts_jsBrowserD_cfe65ef68d = True
    with state._heap.frame(state, (local_t2p_l6699_2ade193668_0, local_t2p_l6700_e1f23c1dec_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6699_2ade193668_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6700_e1f23c1dec_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_2ba2b1cb8f(state, value_4, value_6)
                local_t2p_l6701_b3ea44cd86_7 = value_7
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
                value_9 = local_t2p_l6701_b3ea44cd86_7
                value_10 = value_9 >= 0.0
                if value_10:
                    try:
                        value_11 = local_t2p_l6701_b3ea44cd86_7
                        return value_11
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
                value_12 = local_t2p_l6699_2ade193668_0.get()
                value_13 = value_12 == "hover"
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l6699_2ade193668_0.get()
                    value_16 = value_15 == "any-hover"
                    value_14 = value_16
                value_17 = value_14
                if value_14:
                    value_18 = local_t2p_l6700_e1f23c1dec_1.get()
                    value_19 = value_18 == "none"
                    value_17 = value_19
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l6699_2ade193668_0.get()
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("hover")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_2ba2b1cb8f(state, value_21, value_22)
                        local_t2p_l6702_e989d83d40_23 = value_23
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
                        value_25 = local_t2p_l6702_e989d83d40_23
                        value_26 = value_25 >= 0.0
                        if value_26:
                            try:
                                value_27 = local_t2p_l6702_e989d83d40_23
                                value_28 = 1.0 - value_27
                                return value_28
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
                value_29 = local_t2p_l6699_2ade193668_0.get()
                value_30 = value_29 == "pointer"
                value_31 = value_30
                if not value_30:
                    value_32 = local_t2p_l6699_2ade193668_0.get()
                    value_33 = value_32 == "any-pointer"
                    value_31 = value_33
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l6700_e1f23c1dec_1.get()
                        value_35 = value_34 == "fine"
                        if value_35:
                            try:
                                return 1.0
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
                        value_36 = local_t2p_l6700_e1f23c1dec_1.get()
                        value_37 = value_36 == "coarse"
                        value_38 = value_37
                        if not value_37:
                            value_39 = local_t2p_l6700_e1f23c1dec_1.get()
                            value_40 = value_39 == "none"
                            value_38 = value_40
                        if value_38:
                            try:
                                return 0.0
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
                value_41 = local_t2p_l6699_2ade193668_0.get()
                value_42 = value_41 == "forced-colors"
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l6700_e1f23c1dec_1.get()
                        value_44 = value_43 == "active"
                        if value_44:
                            try:
                                return 0.0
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
                        value_45 = local_t2p_l6700_e1f23c1dec_1.get()
                        value_46 = value_45 == "none"
                        if value_46:
                            try:
                                return 1.0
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
                value_47 = -(1.0)
                return value_47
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

def fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, local_t2p_l6703_7b0bdbe730_0, local_t2p_l6704_46f5013c8e_1, local_t2p_l6705_a9ea99bc5f_2):
    "Generated function: fn_t2p_rt_browser_media_query_ts_node_1415__a282048914"
    with state._heap.frame(state, (local_t2p_l6703_7b0bdbe730_0, local_t2p_l6704_46f5013c8e_1, local_t2p_l6705_a9ea99bc5f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l6703_7b0bdbe730_0.get()
                        value_5 = local_t2p_l6704_46f5013c8e_1.get()
                        value_6 = local_t2p_l6705_a9ea99bc5f_2.get()
                        value_7 = Type_t2p_rt_browser_media_query_ts_JsBrowserM_c7938c7313(value_4, value_5, value_6)
                        local_t2p_l6706_dc4cecd325_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l6706_dc4cecd325_7)
                    value_10 = value_9
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_browser_media_query_ts_tokens_151_81c0be3b25 = False
def fn_t2p_rt_browser_media_query_ts_tokens_151_81c0be3b25(state, local_t2p_l6707_4efd147c80_0):
    "Generated function: fn_t2p_rt_browser_media_query_ts_tokens_151_81c0be3b25"
    global _linked_fn_t2p_rt_browser_media_query_ts_tokens_151_81c0be3b25, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_media_query_ts_tokens_151_81c0be3b25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_media_query_ts_tokens_151_81c0be3b25 = True
    with state._heap.frame(state, (local_t2p_l6707_4efd147c80_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l6707_4efd147c80_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l6708_e4c04f3b7d_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l6708_e4c04f3b7d_5)
                    value_8 = value_7
                local_t2p_l6709_58f17d9fb6_8 = value_8
                _roots.scopes[-1].append(local_t2p_l6709_58f17d9fb6_8)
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
                        value_10 = _Vector([], 0)
                        local_t2p_l6710_885dd1f18e_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l6710_885dd1f18e_10)
                    value_13 = value_12
                local_t2p_l6711_329027dbb9_13 = value_13
                _roots.scopes[-1].append(local_t2p_l6711_329027dbb9_13)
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
                local_t2p_l6712_9537559940_14 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_16 = local_t2p_l6712_9537559940_14
                        value_17 = local_t2p_l6709_58f17d9fb6_8
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        value_19 = len(value_18.cells)
                        value_20 = int(value_19) & ((1 << 64) - 1)
                        value_21 = float(value_20)
                        value_22 = value_16 < value_21
                        value_23 = value_22
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_23:
                        break
                    try:
                        try:
                            value_24 = local_t2p_l6709_58f17d9fb6_8
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = local_t2p_l6712_9537559940_14
                            value_27 = value_26
                            if math.isnan(value_27):
                                value_27 = 0
                            elif math.isinf(value_27):
                                value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                            else:
                                value_27 = int(value_27)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            if value_28 < 0 or value_28 >= len(value_25.cells):
                                raise PortableFault(1, None)
                            value_29 = value_25.cells[value_28].get()
                            local_t2p_l6713_a973fb581c_29 = value_29
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l6713_a973fb581c_29
                            value_32 = value_31 == 9.0
                            value_33 = value_32
                            if not value_32:
                                value_34 = local_t2p_l6713_a973fb581c_29
                                value_35 = value_34 == 10.0
                                value_33 = value_35
                            value_36 = value_33
                            if not value_33:
                                value_37 = local_t2p_l6713_a973fb581c_29
                                value_38 = value_37 == 12.0
                                value_36 = value_38
                            value_39 = value_36
                            if not value_36:
                                value_40 = local_t2p_l6713_a973fb581c_29
                                value_41 = value_40 == 13.0
                                value_39 = value_41
                            value_42 = value_39
                            if not value_39:
                                value_43 = local_t2p_l6713_a973fb581c_29
                                value_44 = value_43 == 32.0
                                value_42 = value_44
                            if value_42:
                                try:
                                    value_45 = local_t2p_l6712_9537559940_14
                                    value_46 = value_45 + 1.0
                                    local_t2p_l6712_9537559940_14 = value_46
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                            value_47 = local_t2p_l6713_a973fb581c_29
                            value_48 = value_47 == 40.0
                            value_49 = value_48
                            if not value_48:
                                value_50 = local_t2p_l6713_a973fb581c_29
                                value_51 = value_50 == 41.0
                                value_49 = value_51
                            value_52 = value_49
                            if not value_49:
                                value_53 = local_t2p_l6713_a973fb581c_29
                                value_54 = value_53 == 58.0
                                value_52 = value_54
                            value_55 = value_52
                            if not value_52:
                                value_56 = local_t2p_l6713_a973fb581c_29
                                value_57 = value_56 == 44.0
                                value_55 = value_57
                            if value_55:
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l6711_329027dbb9_13
                                    if value_58 is None:
                                        raise PortableFault(1, None)
                                    value_59 = value_58.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l6709_58f17d9fb6_8
                                    if value_60 is None:
                                        raise PortableFault(1, None)
                                    value_61 = value_60.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l6712_9537559940_14
                                    value_63 = value_62
                                    if math.isnan(value_63):
                                        value_63 = 0
                                    elif math.isinf(value_63):
                                        value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                                    else:
                                        value_63 = int(value_63)
                                    value_64 = int(value_63) & ((1 << 64) - 1)
                                    value_65 = local_t2p_l6712_9537559940_14
                                    value_66 = value_65 + 1.0
                                    value_67 = value_66
                                    if math.isnan(value_67):
                                        value_67 = 0
                                    elif math.isinf(value_67):
                                        value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                    else:
                                        value_67 = int(value_67)
                                    value_68 = int(value_67) & ((1 << 64) - 1)
                                    if value_64 < 0 or value_68 < value_64 or value_68 > len(value_61.cells):
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_69 = _roots.keep(bytearray())
                                    for value_70 in range(value_64, value_68):
                                        value_71 = _roots.keep(value_61.cells[value_70].get())
                                        if not (0 <= value_71 <= 65535) or int(value_71) != value_71:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_72 = int(value_71)
                                        value_69.append(value_72 & 255)
                                        value_69.append(value_72 >> 8)
                                    try:
                                        value_73 = value_69.decode('utf-16-le')
                                    except UnicodeDecodeError:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_74 = value_59.capacity
                                    try:
                                        value_59.cells.append(_Cell(value_73))
                                        value_75 = len(value_59.cells)
                                        value_59.capacity = value_74 if value_75 <= value_74 else max(value_75, max(1, value_74 * 2))
                                        if value_59.capacity != value_74:
                                            value_59.owner = object()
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
                                try:
                                    value_76 = local_t2p_l6712_9537559940_14
                                    value_77 = value_76 + 1.0
                                    local_t2p_l6712_9537559940_14 = value_77
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                            value_78 = local_t2p_l6712_9537559940_14
                            local_t2p_l6714_a40bc0c374_78 = value_78
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_80 = local_t2p_l6711_329027dbb9_13
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = len(value_81.cells)
                            value_83 = int(value_82) & ((1 << 64) - 1)
                            value_84 = float(value_83)
                            value_85 = value_84 >= 2.0
                            value_86 = value_85
                            if value_85:
                                value_87 = local_t2p_l6711_329027dbb9_13
                                if value_87 is None:
                                    raise PortableFault(1, None)
                                value_88 = value_87.get()
                                _stmt_stack[-1].append(value_88)
                                value_89 = local_t2p_l6711_329027dbb9_13
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89.get()
                                _stmt_stack[-1].append(value_90)
                                value_91 = len(value_90.cells)
                                value_92 = int(value_91) & ((1 << 64) - 1)
                                value_93 = float(value_92)
                                value_94 = value_93 - 2.0
                                value_95 = value_94
                                if math.isnan(value_95):
                                    value_95 = 0
                                elif math.isinf(value_95):
                                    value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                                else:
                                    value_95 = int(value_95)
                                value_96 = int(value_95) & ((1 << 64) - 1)
                                if value_96 < 0 or value_96 >= len(value_88.cells):
                                    raise PortableFault(1, None)
                                value_97 = value_88.cells[value_96].get()
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_98)
                                value_100 = value_99 == "resolution"
                                value_86 = value_100
                            value_101 = value_86
                            if value_86:
                                value_102 = local_t2p_l6711_329027dbb9_13
                                if value_102 is None:
                                    raise PortableFault(1, None)
                                value_103 = value_102.get()
                                _stmt_stack[-1].append(value_103)
                                value_104 = local_t2p_l6711_329027dbb9_13
                                if value_104 is None:
                                    raise PortableFault(1, None)
                                value_105 = value_104.get()
                                _stmt_stack[-1].append(value_105)
                                value_106 = len(value_105.cells)
                                value_107 = int(value_106) & ((1 << 64) - 1)
                                value_108 = float(value_107)
                                value_109 = value_108 - 1.0
                                value_110 = value_109
                                if math.isnan(value_110):
                                    value_110 = 0
                                elif math.isinf(value_110):
                                    value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                                else:
                                    value_110 = int(value_110)
                                value_111 = int(value_110) & ((1 << 64) - 1)
                                if value_111 < 0 or value_111 >= len(value_103.cells):
                                    raise PortableFault(1, None)
                                value_112 = value_103.cells[value_111].get()
                                value_113 = value_112 == ":"
                                value_101 = value_113
                            local_t2p_l6715_632d87a775_113 = value_101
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
                            while True:
                                try:
                                    value_115 = local_t2p_l6712_9537559940_14
                                    value_116 = local_t2p_l6709_58f17d9fb6_8
                                    if value_116 is None:
                                        raise PortableFault(1, None)
                                    value_117 = value_116.get()
                                    value_118 = len(value_117.cells)
                                    value_119 = int(value_118) & ((1 << 64) - 1)
                                    value_120 = float(value_119)
                                    value_121 = value_115 < value_120
                                    value_122 = value_121
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_122:
                                    break
                                try:
                                    try:
                                        value_123 = local_t2p_l6709_58f17d9fb6_8
                                        if value_123 is None:
                                            raise PortableFault(1, None)
                                        value_124 = value_123.get()
                                        value_125 = local_t2p_l6712_9537559940_14
                                        value_126 = value_125
                                        if math.isnan(value_126):
                                            value_126 = 0
                                        elif math.isinf(value_126):
                                            value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                                        else:
                                            value_126 = int(value_126)
                                        value_127 = int(value_126) & ((1 << 64) - 1)
                                        if value_127 < 0 or value_127 >= len(value_124.cells):
                                            raise PortableFault(1, None)
                                        value_128 = value_124.cells[value_127].get()
                                        local_t2p_l6716_997ced5d00_128 = value_128
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_130 = local_t2p_l6716_997ced5d00_128
                                        value_131 = value_130 >= 65.0
                                        value_132 = value_131
                                        if value_131:
                                            value_133 = local_t2p_l6716_997ced5d00_128
                                            value_134 = value_133 <= 90.0
                                            value_132 = value_134
                                        value_135 = value_132
                                        if not value_132:
                                            value_136 = local_t2p_l6716_997ced5d00_128
                                            value_137 = value_136 >= 97.0
                                            value_138 = value_137
                                            if value_137:
                                                value_139 = local_t2p_l6716_997ced5d00_128
                                                value_140 = value_139 <= 122.0
                                                value_138 = value_140
                                            value_135 = value_138
                                        value_141 = value_135
                                        if not value_135:
                                            value_142 = local_t2p_l6716_997ced5d00_128
                                            value_143 = value_142 == 45.0
                                            value_141 = value_143
                                        value_144 = value_141
                                        if not value_141:
                                            value_145 = local_t2p_l6716_997ced5d00_128
                                            value_146 = value_145 == 95.0
                                            value_144 = value_146
                                        value_147 = value_144
                                        if not value_144:
                                            value_148 = local_t2p_l6715_632d87a775_113
                                            value_149 = value_148
                                            if value_148:
                                                value_150 = local_t2p_l6716_997ced5d00_128
                                                value_151 = value_150 >= 48.0
                                                value_149 = value_151
                                            value_152 = value_149
                                            if value_149:
                                                value_153 = local_t2p_l6716_997ced5d00_128
                                                value_154 = value_153 <= 57.0
                                                value_152 = value_154
                                            value_147 = value_152
                                        value_155 = not (value_147)
                                        if value_155:
                                            def value_156():
                                                nonlocal local_t2p_l6712_9537559940_14, local_t2p_l6713_a973fb581c_29, local_t2p_l6714_a40bc0c374_78, local_t2p_l6715_632d87a775_113, local_t2p_l6716_997ced5d00_128
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Break()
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
                                            value_156()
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
                                        value_157 = local_t2p_l6712_9537559940_14
                                        value_158 = value_157 + 1.0
                                        local_t2p_l6712_9537559940_14 = value_158
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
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
                            value_159 = local_t2p_l6712_9537559940_14
                            value_160 = local_t2p_l6714_a40bc0c374_78
                            value_161 = value_159 == value_160
                            if value_161:
                                _stmt_stack.append([])
                                try:
                                    value_162 = _Cell("t2p: media query token/feature is outside the qualified browser grammar")
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_162)
                                    _stmt_stack[-1].append(value_163)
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
                                            def value_164():
                                                nonlocal local_t2p_l6712_9537559940_14, local_t2p_l6713_a973fb581c_29, local_t2p_l6714_a40bc0c374_78, local_t2p_l6715_632d87a775_113
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_165 = _Vector([], 0)
                                                        local_t2p_l6717_55cf8a9348_165 = _roots.bind(_Cell(value_165))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_167 = _roots.keep(local_t2p_l6717_55cf8a9348_165)
                                                    value_168 = value_167
                                                return value_168
                                            value_169 = _roots.keep(value_164())
                                            value_170 = _roots.keep(Type_t2p_rt_browser_media_query_ts_Tokens_134_f6f6c729d1(value_169, 0.0, False))
                                            local_t2p_l6718_db13ba05e1_170 = _roots.bind(_Cell(value_170))
                                        value_172 = _roots.keep(local_t2p_l6718_db13ba05e1_170)
                                        value_173 = value_172
                                    _roots.operands[0].append(value_173)
                                    return value_173
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_174 = local_t2p_l6711_329027dbb9_13
                            if value_174 is None:
                                raise PortableFault(1, None)
                            value_175 = value_174.get()
                            _stmt_stack[-1].append(value_175)
                            value_176 = local_t2p_l6709_58f17d9fb6_8
                            if value_176 is None:
                                raise PortableFault(1, None)
                            value_177 = value_176.get()
                            _stmt_stack[-1].append(value_177)
                            value_178 = local_t2p_l6714_a40bc0c374_78
                            value_179 = value_178
                            if math.isnan(value_179):
                                value_179 = 0
                            elif math.isinf(value_179):
                                value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                            else:
                                value_179 = int(value_179)
                            value_180 = int(value_179) & ((1 << 64) - 1)
                            value_181 = local_t2p_l6712_9537559940_14
                            value_182 = value_181
                            if math.isnan(value_182):
                                value_182 = 0
                            elif math.isinf(value_182):
                                value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                            else:
                                value_182 = int(value_182)
                            value_183 = int(value_182) & ((1 << 64) - 1)
                            if value_180 < 0 or value_183 < value_180 or value_183 > len(value_177.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_184 = _roots.keep(bytearray())
                            for value_185 in range(value_180, value_183):
                                value_186 = _roots.keep(value_177.cells[value_185].get())
                                if not (0 <= value_186 <= 65535) or int(value_186) != value_186:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_187 = int(value_186)
                                value_184.append(value_187 & 255)
                                value_184.append(value_187 >> 8)
                            try:
                                value_188 = value_184.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_189 = value_175.capacity
                            try:
                                value_175.cells.append(_Cell(value_188))
                                value_190 = len(value_175.cells)
                                value_175.capacity = value_189 if value_190 <= value_189 else max(value_190, max(1, value_189 * 2))
                                if value_175.capacity != value_189:
                                    value_175.owner = object()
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_191 = local_t2p_l6711_329027dbb9_13
                        value_192 = Type_t2p_rt_browser_media_query_ts_Tokens_134_f6f6c729d1(value_191, 0.0, True)
                        local_t2p_l6719_13e19d4e62_192 = _roots.bind(_Cell(value_192))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_194 = _roots.keep(local_t2p_l6719_13e19d4e62_192)
                    value_195 = value_194
                _roots.operands[0].append(value_195)
                return value_195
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

_linked_fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6 = False
def fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, local_t2p_l6720_01f38a7cc9_0) -> str:
    "Generated function: fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6"
    global _linked_fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6:
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6 = True
    with state._heap.frame(state, (local_t2p_l6720_01f38a7cc9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6720_01f38a7cc9_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = local_t2p_l6720_01f38a7cc9_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_4 < value_11
                if value_12:
                    value_14 = local_t2p_l6720_01f38a7cc9_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l6720_01f38a7cc9_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                    value_21 = value_20
                    if math.isnan(value_21):
                        value_21 = 0
                    elif math.isinf(value_21):
                        value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                    else:
                        value_21 = int(value_21)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    if value_22 < 0 or value_22 >= len(value_17.cells):
                        raise PortableFault(1, None)
                    value_23 = value_17.cells[value_22].get()
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_24)
                    value_13 = value_25
                else:
                    value_13 = ""
                return value_13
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

def fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, local_t2p_l6721_38cfd6ce59_0) -> str:
    "Generated function: fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968"
    with state._heap.frame(state, (local_t2p_l6721_38cfd6ce59_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6721_38cfd6ce59_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_3)
                local_t2p_l6722_cc4a912116_4 = value_4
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
                value_6 = None
                try:
                    value_8 = local_t2p_l6721_38cfd6ce59_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l6721_38cfd6ce59_0.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = value_13 + 1.0
                if value_6 is not None:
                    raise value_6
                value_7._cell(1).value = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l6722_cc4a912116_4
                return value_15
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

def fn_t2p_rt_browser_media_query_ts_original_2_096c952d30(state, local_t2p_l6723_b7ed796c7f_0) -> str:
    "Generated function: fn_t2p_rt_browser_media_query_ts_original_2_096c952d30"
    with state._heap.frame(state, (local_t2p_l6723_b7ed796c7f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6723_b7ed796c7f_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = local_t2p_l6723_b7ed796c7f_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_4 < value_11
                if value_12:
                    value_14 = local_t2p_l6723_b7ed796c7f_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l6723_b7ed796c7f_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                    value_21 = value_20
                    if math.isnan(value_21):
                        value_21 = 0
                    elif math.isinf(value_21):
                        value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                    else:
                        value_21 = int(value_21)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    if value_22 < 0 or value_22 >= len(value_17.cells):
                        raise PortableFault(1, None)
                    value_23 = value_17.cells[value_22].get()
                    value_13 = value_23
                else:
                    value_13 = ""
                local_t2p_l6724_df1064e9cd_23 = value_13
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
                value_25 = None
                try:
                    value_27 = local_t2p_l6723_b7ed796c7f_0.get()
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                value_30 = local_t2p_l6723_b7ed796c7f_0.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                value_33 = value_32 + 1.0
                if value_25 is not None:
                    raise value_25
                value_26._cell(1).value = value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_34 = local_t2p_l6724_df1064e9cd_23
                return value_34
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

_linked_fn_t2p_rt_browser_media_query_ts_feature_26_911f4a5cf2 = False
def fn_t2p_rt_browser_media_query_ts_feature_26_911f4a5cf2(state, local_t2p_l6725_119bd5e578_0):
    "Generated function: fn_t2p_rt_browser_media_query_ts_feature_26_911f4a5cf2"
    global _linked_fn_t2p_rt_browser_media_query_ts_feature_26_911f4a5cf2, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_media_query_ts_feature_26_911f4a5cf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_media_query_ts_feature_26_911f4a5cf2 = True
    with state._heap.frame(state, (local_t2p_l6725_119bd5e578_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6725_119bd5e578_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_3)
                value_5 = value_4 != "("
                if value_5:
                    try:
                        value_6 = None
                        try:
                            value_8 = local_t2p_l6725_119bd5e578_0.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_7 = value_9
                        except PortableFault as value_10:
                            value_6 = value_10
                            value_7 = None
                        if value_6 is not None:
                            raise value_6
                        value_7._cell(2).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("not all")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_11, value_12, value_13)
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
                value_15 = local_t2p_l6725_119bd5e578_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_16)
                value_18 = value_17 == ")"
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l6725_119bd5e578_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_20)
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
                        value_22 = _Cell("()")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_22, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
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
                value_26 = local_t2p_l6725_119bd5e578_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_27)
                local_t2p_l6726_237bcb7ee3_28 = value_28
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
                value_30 = local_t2p_l6726_237bcb7ee3_28
                value_31 = value_30 == ""
                value_32 = value_31
                if not value_31:
                    value_33 = local_t2p_l6726_237bcb7ee3_28
                    value_34 = value_33 == ")"
                    value_32 = value_34
                value_35 = value_32
                if not value_32:
                    value_36 = local_t2p_l6726_237bcb7ee3_28
                    value_37 = value_36 == "("
                    value_35 = value_37
                value_38 = value_35
                if not value_35:
                    value_39 = local_t2p_l6726_237bcb7ee3_28
                    value_40 = value_39 == ","
                    value_38 = value_40
                value_41 = value_38
                if not value_38:
                    value_42 = local_t2p_l6726_237bcb7ee3_28
                    value_43 = value_42 == ":"
                    value_41 = value_43
                if value_41:
                    try:
                        value_44 = None
                        try:
                            value_46 = local_t2p_l6725_119bd5e578_0.get()
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46.get()
                            value_45 = value_47
                        except PortableFault as value_48:
                            value_44 = value_48
                            value_45 = None
                        if value_44 is not None:
                            raise value_44
                        value_45._cell(2).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = _Cell("not all")
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(False)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(False)
                        _stmt_stack[-1].append(value_51)
                        value_52 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_49, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        _roots.operands[0].append(value_52)
                        return value_52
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
                value_53 = local_t2p_l6726_237bcb7ee3_28
                value_54 = value_53 != "prefers-color-scheme"
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l6725_119bd5e578_0.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_56)
                        value_58 = value_57 == ")"
                        value_59 = value_58
                        if value_58:
                            value_60 = local_t2p_l6726_237bcb7ee3_28
                            value_61 = value_60 == "hover"
                            value_62 = value_61
                            if not value_61:
                                value_63 = local_t2p_l6726_237bcb7ee3_28
                                value_64 = value_63 == "any-hover"
                                value_62 = value_64
                            value_65 = value_62
                            if not value_62:
                                value_66 = local_t2p_l6726_237bcb7ee3_28
                                value_67 = value_66 == "pointer"
                                value_65 = value_67
                            value_68 = value_65
                            if not value_65:
                                value_69 = local_t2p_l6726_237bcb7ee3_28
                                value_70 = value_69 == "any-pointer"
                                value_68 = value_70
                            value_71 = value_68
                            if not value_68:
                                value_72 = local_t2p_l6726_237bcb7ee3_28
                                value_73 = value_72 == "forced-colors"
                                value_71 = value_73
                            value_59 = value_71
                        if value_59:
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l6726_237bcb7ee3_28
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell("none")
                                _stmt_stack[-1].append(value_76)
                                value_77 = fn_t2p_rt_browser_media_query_ts_jsBrowserD_cfe65ef68d(state, value_75, value_76)
                                local_t2p_l6727_76c29c5e5e_77 = value_77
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
                                value_79 = local_t2p_l6727_76c29c5e5e_77
                                value_80 = value_79 >= 0.0
                                if value_80:
                                    with _roots.heap.statement_context:
                                        value_81 = local_t2p_l6725_119bd5e578_0.get()
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_82)
                                    with _roots.heap.statement_context:
                                        value_84 = local_t2p_l6726_237bcb7ee3_28
                                        value_85 = "(" + value_84
                                        value_86 = value_85 + ")"
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = local_t2p_l6727_76c29c5e5e_77
                                        value_89 = value_88 == 0.0
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = local_t2p_l6727_76c29c5e5e_77
                                        value_92 = value_91 == 0.0
                                        value_93 = _Cell(value_92)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_87, value_90, value_93)
                                        _stmt_stack[-1].append(value_94)
                                        _roots.operands[0].append(value_94)
                                        return value_94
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
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l6725_119bd5e578_0.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_96)
                        value_98 = value_97 == ":"
                        if value_98:
                            _stmt_stack.append([])
                            try:
                                value_99 = local_t2p_l6725_119bd5e578_0.get()
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_100)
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
                                value_102 = local_t2p_l6725_119bd5e578_0.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_103)
                                local_t2p_l6728_f453f63465_104 = value_104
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
                                value_106 = local_t2p_l6726_237bcb7ee3_28
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l6728_f453f63465_104
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = fn_t2p_rt_browser_media_query_ts_jsBrowserD_cfe65ef68d(state, value_107, value_109)
                                local_t2p_l6729_6d2187235c_110 = value_110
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
                                value_112 = local_t2p_l6729_6d2187235c_110
                                value_113 = value_112 >= 0.0
                                value_114 = value_113
                                if value_113:
                                    value_115 = local_t2p_l6725_119bd5e578_0.get()
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_116)
                                    value_118 = value_117 == ")"
                                    value_114 = value_118
                                if value_114:
                                    with _roots.heap.statement_context:
                                        value_119 = local_t2p_l6726_237bcb7ee3_28
                                        value_120 = "(" + value_119
                                        value_121 = value_120 + ": "
                                        value_122 = local_t2p_l6728_f453f63465_104
                                        value_123 = value_121 + value_122
                                        value_124 = value_123 + ")"
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = local_t2p_l6729_6d2187235c_110
                                        value_127 = value_126 == 1.0
                                        value_128 = _Cell(value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = local_t2p_l6729_6d2187235c_110
                                        value_130 = value_129 == 1.0
                                        value_131 = _Cell(value_130)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_125, value_128, value_131)
                                        _stmt_stack[-1].append(value_132)
                                        _roots.operands[0].append(value_132)
                                        return value_132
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
                    _stmt_stack.append([])
                    try:
                        value_133 = _Cell("t2p: media feature needs original evaluation and serialization admission")
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_133)
                        _stmt_stack[-1].append(value_134)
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
                        value_135 = None
                        try:
                            value_137 = local_t2p_l6725_119bd5e578_0.get()
                            if value_137 is None:
                                raise PortableFault(1, None)
                            value_138 = value_137.get()
                            value_136 = value_138
                        except PortableFault as value_139:
                            value_135 = value_139
                            value_136 = None
                        if value_135 is not None:
                            raise value_135
                        value_136._cell(2).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_140 = _Cell("")
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(False)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(False)
                        _stmt_stack[-1].append(value_142)
                        value_143 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_140, value_141, value_142)
                        _stmt_stack[-1].append(value_143)
                        _roots.operands[0].append(value_143)
                        return value_143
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
                value_144 = local_t2p_l6725_119bd5e578_0.get()
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_145)
                value_147 = value_146 == ")"
                if value_147:
                    _stmt_stack.append([])
                    try:
                        value_148 = local_t2p_l6725_119bd5e578_0.get()
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_149)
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
                        value_151 = _Cell("(prefers-color-scheme)")
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(True)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(True)
                        _stmt_stack[-1].append(value_153)
                        value_154 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_151, value_152, value_153)
                        _stmt_stack[-1].append(value_154)
                        _roots.operands[0].append(value_154)
                        return value_154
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
                value_155 = local_t2p_l6725_119bd5e578_0.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_156)
                value_158 = value_157 != ":"
                if value_158:
                    try:
                        value_159 = None
                        try:
                            value_161 = local_t2p_l6725_119bd5e578_0.get()
                            if value_161 is None:
                                raise PortableFault(1, None)
                            value_162 = value_161.get()
                            value_160 = value_162
                        except PortableFault as value_163:
                            value_159 = value_163
                            value_160 = None
                        if value_159 is not None:
                            raise value_159
                        value_160._cell(2).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_164 = _Cell("not all")
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(False)
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(False)
                        _stmt_stack[-1].append(value_166)
                        value_167 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_164, value_165, value_166)
                        _stmt_stack[-1].append(value_167)
                        _roots.operands[0].append(value_167)
                        return value_167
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
                value_168 = local_t2p_l6725_119bd5e578_0.get()
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = fn_t2p_rt_browser_media_query_ts_original_2_096c952d30(state, value_169)
                local_t2p_l6730_a396e41544_170 = value_170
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
                value_172 = local_t2p_l6730_a396e41544_170
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_173)
                local_t2p_l6731_e039867fe4_174 = value_174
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
                value_176 = local_t2p_l6731_e039867fe4_174
                value_177 = value_176 == "dark"
                value_178 = value_177
                if not value_177:
                    value_179 = local_t2p_l6731_e039867fe4_174
                    value_180 = value_179 == "light"
                    value_178 = value_180
                if value_178:
                    value_182 = local_t2p_l6731_e039867fe4_174
                    value_181 = value_182
                else:
                    value_183 = local_t2p_l6730_a396e41544_170
                    value_181 = value_183
                local_t2p_l6732_1f2bf46478_183 = value_181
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
                value_185 = local_t2p_l6725_119bd5e578_0.get()
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_186)
                value_188 = value_187 != ")"
                value_189 = value_188
                if not value_188:
                    value_190 = local_t2p_l6732_1f2bf46478_183
                    value_191 = value_190 == ""
                    value_189 = value_191
                value_192 = value_189
                if not value_189:
                    value_193 = local_t2p_l6732_1f2bf46478_183
                    value_194 = value_193 == "("
                    value_192 = value_194
                value_195 = value_192
                if not value_192:
                    value_196 = local_t2p_l6732_1f2bf46478_183
                    value_197 = value_196 == ","
                    value_195 = value_197
                value_198 = value_195
                if not value_195:
                    value_199 = local_t2p_l6732_1f2bf46478_183
                    value_200 = value_199 == ":"
                    value_198 = value_200
                if value_198:
                    try:
                        value_201 = None
                        try:
                            value_203 = local_t2p_l6725_119bd5e578_0.get()
                            if value_203 is None:
                                raise PortableFault(1, None)
                            value_204 = value_203.get()
                            value_202 = value_204
                        except PortableFault as value_205:
                            value_201 = value_205
                            value_202 = None
                        if value_201 is not None:
                            raise value_201
                        value_202._cell(2).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_206 = _Cell("not all")
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell(False)
                        _stmt_stack[-1].append(value_207)
                        value_208 = _Cell(False)
                        _stmt_stack[-1].append(value_208)
                        value_209 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_206, value_207, value_208)
                        _stmt_stack[-1].append(value_209)
                        _roots.operands[0].append(value_209)
                        return value_209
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
                value_210 = local_t2p_l6732_1f2bf46478_183
                value_211 = "(prefers-color-scheme: " + value_210
                value_212 = value_211 + ")"
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = local_t2p_l6732_1f2bf46478_183
                value_215 = value_214 == "light"
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = local_t2p_l6732_1f2bf46478_183
                value_218 = value_217 == "dark"
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_213, value_216, value_219)
                _stmt_stack[-1].append(value_220)
                _roots.operands[0].append(value_220)
                return value_220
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

_linked_fn_t2p_rt_browser_media_query_ts_query_3989_9534077200 = False
def fn_t2p_rt_browser_media_query_ts_query_3989_9534077200(state, local_t2p_l6733_e0b60e0664_0):
    "Generated function: fn_t2p_rt_browser_media_query_ts_query_3989_9534077200"
    global _linked_fn_t2p_rt_browser_media_query_ts_query_3989_9534077200, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_media_query_ts_query_3989_9534077200:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_media_query_ts_query_3989_9534077200 = True
    with state._heap.frame(state, (local_t2p_l6733_e0b60e0664_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l6734_eecfc4451d_1 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6733_e0b60e0664_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_4)
                value_6 = value_5 == "not"
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l6733_e0b60e0664_0.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_9)
                    value_11 = value_10 == "only"
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l6733_e0b60e0664_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_13)
                        local_t2p_l6734_eecfc4451d_1 = value_14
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
                value_15 = _Cell("")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_15, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l6735_6cb48b2264_18 = _roots.bind(_Cell(value_18))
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
                local_t2p_l6736_4386d38628_19 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l6737_ec57f7d777_20 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l6733_e0b60e0664_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_23)
                value_25 = value_24 != "("
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l6733_e0b60e0664_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_27)
                        local_t2p_l6738_d3a33f0bda_28 = value_28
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
                        local_t2p_l6736_4386d38628_19 = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l6738_d3a33f0bda_28
                        value_31 = value_30 == ""
                        value_32 = value_31
                        if not value_31:
                            value_33 = local_t2p_l6738_d3a33f0bda_28
                            value_34 = value_33 == ","
                            value_32 = value_34
                        value_35 = value_32
                        if not value_32:
                            value_36 = local_t2p_l6738_d3a33f0bda_28
                            value_37 = value_36 == ")"
                            value_35 = value_37
                        value_38 = value_35
                        if not value_35:
                            value_39 = local_t2p_l6738_d3a33f0bda_28
                            value_40 = value_39 == ":"
                            value_38 = value_40
                        value_41 = value_38
                        if not value_38:
                            value_42 = local_t2p_l6738_d3a33f0bda_28
                            value_43 = value_42 == "not"
                            value_41 = value_43
                        value_44 = value_41
                        if not value_41:
                            value_45 = local_t2p_l6738_d3a33f0bda_28
                            value_46 = value_45 == "only"
                            value_44 = value_46
                        value_47 = value_44
                        if not value_44:
                            value_48 = local_t2p_l6738_d3a33f0bda_28
                            value_49 = value_48 == "and"
                            value_47 = value_49
                        value_50 = value_47
                        if not value_47:
                            value_51 = local_t2p_l6738_d3a33f0bda_28
                            value_52 = value_51 == "or"
                            value_50 = value_52
                        if value_50:
                            try:
                                value_53 = None
                                try:
                                    value_55 = local_t2p_l6733_e0b60e0664_0.get()
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    value_54 = value_56
                                except PortableFault as value_57:
                                    value_53 = value_57
                                    value_54 = None
                                if value_53 is not None:
                                    raise value_53
                                value_54._cell(2).value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_58 = _Cell("not all")
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(False)
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(False)
                                _stmt_stack[-1].append(value_60)
                                value_61 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_58, value_59, value_60)
                                _stmt_stack[-1].append(value_61)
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
                        value_62 = local_t2p_l6738_d3a33f0bda_28
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l6738_d3a33f0bda_28
                        value_65 = value_64 == "all"
                        value_66 = value_65
                        if not value_65:
                            value_67 = local_t2p_l6738_d3a33f0bda_28
                            value_68 = value_67 == "screen"
                            value_66 = value_68
                        value_69 = _Cell(value_66)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l6738_d3a33f0bda_28
                        value_71 = value_70 == "all"
                        value_72 = value_71
                        if not value_71:
                            value_73 = local_t2p_l6738_d3a33f0bda_28
                            value_74 = value_73 == "screen"
                            value_72 = value_74
                        value_75 = _Cell(value_72)
                        _stmt_stack[-1].append(value_75)
                        value_76 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_63, value_69, value_75)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l6735_6cb48b2264_18.value = value_76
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
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l6733_e0b60e0664_0.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = fn_t2p_rt_browser_media_query_ts_feature_26_911f4a5cf2(state, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l6735_6cb48b2264_18.value = value_79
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
                        value_80 = local_t2p_l6735_6cb48b2264_18.get()
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                        value_83 = not (value_82)
                        value_84 = value_83
                        if value_83:
                            value_85 = local_t2p_l6735_6cb48b2264_18.get()
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85.get()
                            value_87 = (value_86._fields[2].get() if value_86._addressed & (1 << 2) else value_86._fields[2])
                            value_88 = not (value_87)
                            value_84 = value_88
                        local_t2p_l6737_ec57f7d777_20 = value_84
                    finally:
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
                value_89 = local_t2p_l6736_4386d38628_19
                value_90 = not (value_89)
                value_91 = value_90
                if value_90:
                    value_92 = local_t2p_l6734_eecfc4451d_1
                    value_93 = value_92 == "only"
                    value_91 = value_93
                if value_91:
                    try:
                        value_94 = None
                        try:
                            value_96 = local_t2p_l6733_e0b60e0664_0.get()
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.get()
                            value_95 = value_97
                        except PortableFault as value_98:
                            value_94 = value_98
                            value_95 = None
                        if value_94 is not None:
                            raise value_94
                        value_95._cell(2).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_99 = _Cell("not all")
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(False)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(False)
                        _stmt_stack[-1].append(value_101)
                        value_102 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_99, value_100, value_101)
                        _stmt_stack[-1].append(value_102)
                        _roots.operands[0].append(value_102)
                        return value_102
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
                local_t2p_l6739_0b9a91bdd3_102 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l6733_e0b60e0664_0.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_105)
                        value_107 = value_106 == "and"
                        value_108 = value_107
                        if not value_107:
                            value_109 = local_t2p_l6733_e0b60e0664_0.get()
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_110)
                            value_112 = value_111 == "or"
                            value_108 = value_112
                        value_113 = value_108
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
                    if not value_113:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_114 = local_t2p_l6736_4386d38628_19
                                value_115 = not (value_114)
                                value_116 = value_115
                                if value_115:
                                    value_117 = local_t2p_l6734_eecfc4451d_1
                                    value_118 = value_117 == "not"
                                    value_116 = value_118
                                if value_116:
                                    _stmt_stack.append([])
                                    try:
                                        value_119 = _Cell("t2p: media negation grouping needs its original grammar")
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_119)
                                        _stmt_stack[-1].append(value_120)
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
                                        value_121 = _Cell("")
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = _Cell(False)
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = _Cell(False)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_121, value_122, value_123)
                                        _stmt_stack[-1].append(value_124)
                                        _roots.operands[0].append(value_124)
                                        return value_124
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
                                value_125 = local_t2p_l6733_e0b60e0664_0.get()
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_126)
                                local_t2p_l6740_31dbc6fa04_127 = value_127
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
                                value_129 = local_t2p_l6736_4386d38628_19
                                value_130 = value_129
                                if value_129:
                                    value_131 = local_t2p_l6740_31dbc6fa04_127
                                    value_132 = value_131 != "and"
                                    value_130 = value_132
                                value_133 = value_130
                                if not value_130:
                                    value_134 = local_t2p_l6739_0b9a91bdd3_102
                                    value_135 = value_134 != ""
                                    value_136 = value_135
                                    if value_135:
                                        value_137 = local_t2p_l6740_31dbc6fa04_127
                                        value_138 = local_t2p_l6739_0b9a91bdd3_102
                                        value_139 = value_137 != value_138
                                        value_136 = value_139
                                    value_133 = value_136
                                if value_133:
                                    try:
                                        value_140 = None
                                        try:
                                            value_142 = local_t2p_l6733_e0b60e0664_0.get()
                                            if value_142 is None:
                                                raise PortableFault(1, None)
                                            value_143 = value_142.get()
                                            value_141 = value_143
                                        except PortableFault as value_144:
                                            value_140 = value_144
                                            value_141 = None
                                        if value_140 is not None:
                                            raise value_140
                                        value_141._cell(2).value = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_145 = _Cell("not all")
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = _Cell(False)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = _Cell(False)
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_145, value_146, value_147)
                                        _stmt_stack[-1].append(value_148)
                                        _roots.operands[0].append(value_148)
                                        return value_148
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
                                value_149 = local_t2p_l6740_31dbc6fa04_127
                                local_t2p_l6739_0b9a91bdd3_102 = value_149
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_150 = local_t2p_l6733_e0b60e0664_0.get()
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = fn_t2p_rt_browser_media_query_ts_feature_26_911f4a5cf2(state, value_151)
                                _stmt_stack[-1].append(value_152)
                                local_t2p_l6741_0cdf7f602c_152 = value_152
                                _roots.scopes[-1].append(local_t2p_l6741_0cdf7f602c_152)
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
                                value_154 = local_t2p_l6741_0cdf7f602c_152
                                if value_154 is None:
                                    raise PortableFault(1, None)
                                value_155 = value_154.get()
                                _stmt_stack[-1].append(value_155)
                                value_156 = (value_155._fields[1].get() if value_155._addressed & (1 << 1) else value_155._fields[1])
                                value_157 = not (value_156)
                                value_158 = value_157
                                if value_157:
                                    value_159 = local_t2p_l6741_0cdf7f602c_152
                                    if value_159 is None:
                                        raise PortableFault(1, None)
                                    value_160 = value_159.get()
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = (value_160._fields[2].get() if value_160._addressed & (1 << 2) else value_160._fields[2])
                                    value_162 = not (value_161)
                                    value_158 = value_162
                                if value_158:
                                    try:
                                        local_t2p_l6737_ec57f7d777_20 = True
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
                                value_163 = local_t2p_l6735_6cb48b2264_18.get()
                                _stmt_stack[-1].append(value_163)
                                if value_163 is None:
                                    raise PortableFault(1, None)
                                value_164 = value_163.get()
                                _stmt_stack[-1].append(value_164)
                                value_165 = (value_164._fields[0].get() if value_164._addressed & (1 << 0) else value_164._fields[0])
                                value_166 = value_165 + " "
                                value_167 = local_t2p_l6740_31dbc6fa04_127
                                value_168 = value_166 + value_167
                                value_169 = value_168 + " "
                                value_170 = local_t2p_l6741_0cdf7f602c_152
                                if value_170 is None:
                                    raise PortableFault(1, None)
                                value_171 = value_170.get()
                                _stmt_stack[-1].append(value_171)
                                value_172 = (value_171._fields[0].get() if value_171._addressed & (1 << 0) else value_171._fields[0])
                                value_173 = value_169 + value_172
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = local_t2p_l6740_31dbc6fa04_127
                                value_176 = value_175 == "and"
                                if value_176:
                                    value_178 = local_t2p_l6735_6cb48b2264_18.get()
                                    _stmt_stack[-1].append(value_178)
                                    if value_178 is None:
                                        raise PortableFault(1, None)
                                    value_179 = value_178.get()
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = (value_179._fields[1].get() if value_179._addressed & (1 << 1) else value_179._fields[1])
                                    value_181 = value_180
                                    if value_180:
                                        value_182 = local_t2p_l6741_0cdf7f602c_152
                                        if value_182 is None:
                                            raise PortableFault(1, None)
                                        value_183 = value_182.get()
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = (value_183._fields[1].get() if value_183._addressed & (1 << 1) else value_183._fields[1])
                                        value_181 = value_184
                                    value_177 = value_181
                                else:
                                    value_185 = local_t2p_l6735_6cb48b2264_18.get()
                                    _stmt_stack[-1].append(value_185)
                                    if value_185 is None:
                                        raise PortableFault(1, None)
                                    value_186 = value_185.get()
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = (value_186._fields[1].get() if value_186._addressed & (1 << 1) else value_186._fields[1])
                                    value_188 = value_187
                                    if not value_187:
                                        value_189 = local_t2p_l6741_0cdf7f602c_152
                                        if value_189 is None:
                                            raise PortableFault(1, None)
                                        value_190 = value_189.get()
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = (value_190._fields[1].get() if value_190._addressed & (1 << 1) else value_190._fields[1])
                                        value_188 = value_191
                                    value_177 = value_188
                                value_192 = _Cell(value_177)
                                _stmt_stack[-1].append(value_192)
                                value_193 = local_t2p_l6740_31dbc6fa04_127
                                value_194 = value_193 == "and"
                                if value_194:
                                    value_196 = local_t2p_l6735_6cb48b2264_18.get()
                                    _stmt_stack[-1].append(value_196)
                                    if value_196 is None:
                                        raise PortableFault(1, None)
                                    value_197 = value_196.get()
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = (value_197._fields[2].get() if value_197._addressed & (1 << 2) else value_197._fields[2])
                                    value_199 = value_198
                                    if value_198:
                                        value_200 = local_t2p_l6741_0cdf7f602c_152
                                        if value_200 is None:
                                            raise PortableFault(1, None)
                                        value_201 = value_200.get()
                                        _stmt_stack[-1].append(value_201)
                                        value_202 = (value_201._fields[2].get() if value_201._addressed & (1 << 2) else value_201._fields[2])
                                        value_199 = value_202
                                    value_195 = value_199
                                else:
                                    value_203 = local_t2p_l6735_6cb48b2264_18.get()
                                    _stmt_stack[-1].append(value_203)
                                    if value_203 is None:
                                        raise PortableFault(1, None)
                                    value_204 = value_203.get()
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = (value_204._fields[2].get() if value_204._addressed & (1 << 2) else value_204._fields[2])
                                    value_206 = value_205
                                    if not value_205:
                                        value_207 = local_t2p_l6741_0cdf7f602c_152
                                        if value_207 is None:
                                            raise PortableFault(1, None)
                                        value_208 = value_207.get()
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = (value_208._fields[2].get() if value_208._addressed & (1 << 2) else value_208._fields[2])
                                        value_206 = value_209
                                    value_195 = value_206
                                value_210 = _Cell(value_195)
                                _stmt_stack[-1].append(value_210)
                                value_211 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_174, value_192, value_210)
                                _stmt_stack[-1].append(value_211)
                                local_t2p_l6735_6cb48b2264_18.value = value_211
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
                        pass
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
            _stmt_stack.append([])
            try:
                value_212 = local_t2p_l6734_eecfc4451d_1
                value_213 = value_212 == "not"
                value_214 = value_213
                if value_213:
                    value_215 = local_t2p_l6737_ec57f7d777_20
                    value_214 = value_215
                if value_214:
                    _stmt_stack.append([])
                    try:
                        value_216 = _Cell("t2p: negation of an unknown media condition needs its original three-valued semantics")
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_216)
                        _stmt_stack[-1].append(value_217)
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
                value_218 = local_t2p_l6734_eecfc4451d_1
                value_219 = value_218 != ""
                if value_219:
                    _stmt_stack.append([])
                    try:
                        value_220 = local_t2p_l6734_eecfc4451d_1
                        value_221 = value_220 + " "
                        value_222 = local_t2p_l6735_6cb48b2264_18.get()
                        _stmt_stack[-1].append(value_222)
                        if value_222 is None:
                            raise PortableFault(1, None)
                        value_223 = value_222.get()
                        _stmt_stack[-1].append(value_223)
                        value_224 = (value_223._fields[0].get() if value_223._addressed & (1 << 0) else value_223._fields[0])
                        value_225 = value_221 + value_224
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = local_t2p_l6734_eecfc4451d_1
                        value_228 = value_227 == "not"
                        if value_228:
                            value_230 = local_t2p_l6735_6cb48b2264_18.get()
                            _stmt_stack[-1].append(value_230)
                            if value_230 is None:
                                raise PortableFault(1, None)
                            value_231 = value_230.get()
                            _stmt_stack[-1].append(value_231)
                            value_232 = (value_231._fields[1].get() if value_231._addressed & (1 << 1) else value_231._fields[1])
                            value_233 = not (value_232)
                            value_229 = value_233
                        else:
                            value_234 = local_t2p_l6735_6cb48b2264_18.get()
                            _stmt_stack[-1].append(value_234)
                            if value_234 is None:
                                raise PortableFault(1, None)
                            value_235 = value_234.get()
                            _stmt_stack[-1].append(value_235)
                            value_236 = (value_235._fields[1].get() if value_235._addressed & (1 << 1) else value_235._fields[1])
                            value_229 = value_236
                        value_237 = _Cell(value_229)
                        _stmt_stack[-1].append(value_237)
                        value_238 = local_t2p_l6734_eecfc4451d_1
                        value_239 = value_238 == "not"
                        if value_239:
                            value_241 = local_t2p_l6735_6cb48b2264_18.get()
                            _stmt_stack[-1].append(value_241)
                            if value_241 is None:
                                raise PortableFault(1, None)
                            value_242 = value_241.get()
                            _stmt_stack[-1].append(value_242)
                            value_243 = (value_242._fields[2].get() if value_242._addressed & (1 << 2) else value_242._fields[2])
                            value_244 = not (value_243)
                            value_240 = value_244
                        else:
                            value_245 = local_t2p_l6735_6cb48b2264_18.get()
                            _stmt_stack[-1].append(value_245)
                            if value_245 is None:
                                raise PortableFault(1, None)
                            value_246 = value_245.get()
                            _stmt_stack[-1].append(value_246)
                            value_247 = (value_246._fields[2].get() if value_246._addressed & (1 << 2) else value_246._fields[2])
                            value_240 = value_247
                        value_248 = _Cell(value_240)
                        _stmt_stack[-1].append(value_248)
                        value_249 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_226, value_237, value_248)
                        _stmt_stack[-1].append(value_249)
                        local_t2p_l6735_6cb48b2264_18.value = value_249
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
                value_250 = local_t2p_l6735_6cb48b2264_18.get()
                _roots.operands[0].append(value_250)
                return value_250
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

def fn_t2p_rt_browser_media_query_ts_jsBrowserP_84df42f593(state, local_t2p_l6742_d0b0b8387d_0):
    "Generated function: fn_t2p_rt_browser_media_query_ts_jsBrowserP_84df42f593"
    with state._heap.frame(state, (local_t2p_l6742_d0b0b8387d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6742_d0b0b8387d_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_media_query_ts_tokens_151_81c0be3b25(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l6743_583437e1f1_4 = _roots.bind(_Cell(value_4))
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
                value_6 = local_t2p_l6743_583437e1f1_4.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_12 == 0.0
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(True)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(True)
                        _stmt_stack[-1].append(value_16)
                        value_17 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_14, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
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
                local_t2p_l6744_c3f0eb4586_17 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l6745_cbaf797fd2_18 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l6746_6b84bc6a2c_19 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_21 = local_t2p_l6743_583437e1f1_4.get()
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                        value_24 = local_t2p_l6743_583437e1f1_4.get()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        value_28 = len(value_27.cells)
                        value_29 = int(value_28) & ((1 << 64) - 1)
                        value_30 = float(value_29)
                        value_31 = value_23 < value_30
                        value_32 = value_31
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_32:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_33 = None
                                try:
                                    value_35 = local_t2p_l6743_583437e1f1_4.get()
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    value_34 = value_36
                                except PortableFault as value_37:
                                    value_33 = value_37
                                    value_34 = None
                                if value_33 is not None:
                                    raise value_33
                                value_34._cell(2).value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l6743_583437e1f1_4.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_39)
                                value_41 = value_40 == ","
                                if value_41:
                                    value_43 = _Cell("not all")
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(False)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(False)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_43, value_44, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_42 = value_46
                                else:
                                    value_47 = local_t2p_l6743_583437e1f1_4.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = fn_t2p_rt_browser_media_query_ts_query_3989_9534077200(state, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_42 = value_49
                                local_t2p_l6747_e852400081_49 = _roots.bind(_Cell(value_42))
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
                                value_51 = local_t2p_l6743_583437e1f1_4.get()
                                _stmt_stack[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
                                value_54 = not (value_53)
                                value_55 = value_54
                                if not value_54:
                                    value_56 = local_t2p_l6743_583437e1f1_4.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_57)
                                    value_59 = value_58 != ""
                                    value_60 = value_59
                                    if value_59:
                                        value_61 = local_t2p_l6743_583437e1f1_4.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_62)
                                        value_64 = value_63 != ","
                                        value_60 = value_64
                                    value_55 = value_60
                                if value_55:
                                    with _roots.heap.statement_context:
                                        while True:
                                            _stmt_stack.append([])
                                            try:
                                                value_65 = local_t2p_l6743_583437e1f1_4.get()
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = _Cell(value_65)
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_66)
                                                value_68 = value_67 != ""
                                                value_69 = value_68
                                                if value_68:
                                                    value_70 = local_t2p_l6743_583437e1f1_4.get()
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = _Cell(value_70)
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_71)
                                                    value_73 = value_72 != ","
                                                    value_69 = value_73
                                                value_74 = value_69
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
                                            if not value_74:
                                                break
                                            try:
                                                def value_75():
                                                    nonlocal local_t2p_l6744_c3f0eb4586_17, local_t2p_l6745_cbaf797fd2_18, local_t2p_l6746_6b84bc6a2c_19
                                                    with _roots.heap.statement_context:
                                                        value_76 = local_t2p_l6743_583437e1f1_4.get()
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_77)
                                                value_75()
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
                                    _stmt_stack.append([])
                                    try:
                                        value_79 = _Cell("not all")
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell(False)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _Cell(False)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_79, value_80, value_81)
                                        _stmt_stack[-1].append(value_82)
                                        local_t2p_l6747_e852400081_49.value = value_82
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
                            _stmt_stack.append([])
                            try:
                                value_83 = local_t2p_l6744_c3f0eb4586_17
                                value_84 = local_t2p_l6744_c3f0eb4586_17
                                value_85 = value_84 == ""
                                if value_85:
                                    value_86 = ""
                                else:
                                    value_86 = ", "
                                value_87 = local_t2p_l6747_e852400081_49.get()
                                _stmt_stack[-1].append(value_87)
                                if value_87 is None:
                                    raise PortableFault(1, None)
                                value_88 = value_87.get()
                                _stmt_stack[-1].append(value_88)
                                value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
                                value_90 = value_86 + value_89
                                value_91 = value_83 + value_90
                                local_t2p_l6744_c3f0eb4586_17 = value_91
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
                                value_92 = local_t2p_l6745_cbaf797fd2_18
                                value_93 = value_92
                                if not value_92:
                                    value_94 = local_t2p_l6747_e852400081_49.get()
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.get()
                                    value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                                    value_93 = value_96
                                local_t2p_l6745_cbaf797fd2_18 = value_93
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_97 = local_t2p_l6746_6b84bc6a2c_19
                                value_98 = value_97
                                if not value_97:
                                    value_99 = local_t2p_l6747_e852400081_49.get()
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    value_101 = (value_100._fields[2].get() if value_100._addressed & (1 << 2) else value_100._fields[2])
                                    value_98 = value_101
                                local_t2p_l6746_6b84bc6a2c_19 = value_98
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_102 = local_t2p_l6743_583437e1f1_4.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_103)
                                value_105 = value_104 == ","
                                if value_105:
                                    _stmt_stack.append([])
                                    try:
                                        value_106 = local_t2p_l6743_583437e1f1_4.get()
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = _Cell(value_106)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = fn_t2p_rt_browser_media_query_ts_take_2456__30f5f02968(state, value_107)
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
                                        value_109 = local_t2p_l6743_583437e1f1_4.get()
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = fn_t2p_rt_browser_media_query_ts_peek_2357__1dec9acfe6(state, value_110)
                                        value_112 = value_111 == ""
                                        if value_112:
                                            def value_113():
                                                nonlocal local_t2p_l6744_c3f0eb4586_17, local_t2p_l6745_cbaf797fd2_18, local_t2p_l6746_6b84bc6a2c_19
                                                try:
                                                    value_114 = local_t2p_l6744_c3f0eb4586_17
                                                    value_115 = value_114 + ", not all"
                                                    local_t2p_l6744_c3f0eb4586_17 = value_115
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Break()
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
                                            value_113()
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
            _stmt_stack.append([])
            try:
                value_116 = local_t2p_l6744_c3f0eb4586_17
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l6745_cbaf797fd2_18
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l6746_6b84bc6a2c_19
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = fn_t2p_rt_browser_media_query_ts_node_1415__a282048914(state, value_117, value_119, value_121)
                _stmt_stack[-1].append(value_122)
                _roots.operands[0].append(value_122)
                return value_122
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
